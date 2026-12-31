#!/usr/bin/env python3
"""Area 08: orbit spaces of p-adic actions and dimension theory.

Hand computations reproduced here (all finite, exact integer arithmetic):
  1. Cech H^1 of the solenoid as the direct limit Z --xp--> Z --xp--> ... = Z[1/p].
  2. H^{2r}(B Z_p; Z) as the direct limit of H^{2r}(lens space L(p^j)) = Z/p^j with
     bonding maps 1 -> p^r (BRW 1961, Section 1, p. 490-491): Z[1/p]/Z for r = 1, zero for r >= 2.
  3. Cellular cochains of the standard lens space L^{2N+1}(m): H^{2r} = Z/m for 1 <= r <= N.
  4. Support of the E_2 page H^s(B Z_p; H^t_c(M')) with s in {0, 1, 2} (H^1 = Tor(Z[1/p]/Z, A) may be
     nonzero for constant coefficients A), t <= n + 1, as in
     BRW Lemma 3.1 / Section 4 (p. 494-496): top total degree n + 3 for M'/G = M/G x S^1, so n + 2 for M/G.
  5. Free Z/p^i action on a Hausdorff quotient tower: the solenoid's finite quotients are circles and the
     maps are degree-p covers; the fibre over a point has p^i points (Cantor set in the limit).

Run from repo root:  python3 -B endgame-geometry/checks/area08_padic_orbit_spaces.py [--figure]
"""
import sys
from fractions import Fraction

import sympy as sp

FAIL = 0


def check(name, cond):
    global FAIL
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAIL += 1


# ---------------------------------------------------------------- 1. solenoid Cech H^1
def solenoid_h1(p, depth=6):
    # element (j, a) at stage j represents a / p^j; bonding map stage j -> j+1 is multiplication by p
    ok_compat = all(Fraction(a, p**j) == Fraction(p * a, p**(j + 1)) for j in range(depth) for a in range(-5, 6))
    # 1/p^j is not in the image of stage j-1 (so the limit is not finitely generated over Z by early stages)
    ok_new = all(Fraction(1, p**j) * p**(j - 1) not in [Fraction(k) for k in range(-50, 51)] or j == 0
                 for j in range(1, depth))
    return ok_compat and ok_new


# ---------------------------------------------------------------- 2. H^*(B Z_p) as a direct limit
def colimit_survivors(p, r, depth=8, steps=40):
    """Elements of Z/p^j at stage j map to Z/p^{j+s} by a -> a * p^{r s}. Return list of surviving
    (never zero) classes 'a' at stage j, for each j."""
    out = {}
    for j in range(1, depth + 1):
        surv = []
        for a in range(1, p**j):
            alive = True
            for s in range(1, steps + 1):
                if (a * p**(r * s)) % p**(j + s) == 0:
                    alive = False
                    break
            if alive:
                surv.append(a)
        out[j] = surv
    return out


def first_death_step(p, r, j):
    """Steps until the generator 1 of Z/p^j dies under 1 -> p^r per step."""
    s = 0
    while True:
        s += 1
        if (p**(r * s)) % p**(j + s) == 0:
            return s


# ---------------------------------------------------------------- 3. lens space cochains
def lens_cohomology(m, N):
    """Standard CW structure on L^{2N+1}(m): one cell e_k in each dim 0..2N+1; cellular boundary
    d(e_{2i}) = m e_{2i-1}, d(e_{2i+1}) = 0. Cochain differential delta^k: C^k -> C^{k+1} is the transpose.
    Return list of cohomology groups as (free rank, torsion list)."""
    dims = 2 * N + 2
    # delta^k as 1x1 integer matrices
    def delta(k):
        # boundary d_{k+1}: C_{k+1} -> C_k
        if k + 1 > 2 * N + 1:
            return None
        return sp.Matrix([[m if (k + 1) % 2 == 0 else 0]])
    groups = []
    for k in range(dims):
        dk = delta(k)
        dkm1 = delta(k - 1) if k >= 1 else None
        ker = 1 if (dk is None or dk[0, 0] == 0) else 0
        im = 0 if (dkm1 is None) else abs(int(dkm1[0, 0]))
        if ker == 1 and im == 0:
            groups.append(("Z",))
        elif ker == 1 and im > 1:
            groups.append(("Z/%d" % im,))
        elif ker == 1 and im == 1:
            groups.append(("0",))
        else:
            groups.append(("0",))
    return groups


# ---------------------------------------------------------------- 4. E_2 support
def e2_support(n):
    m = n + 1  # dim of M' = M x_G Sigma_p
    cells = [(s, t) for s in (0, 1, 2) for t in range(0, m + 1)]
    top = max(s + t for s, t in cells)
    # corner (2, m): incoming d_r starts at (2 - r, m + r - 1), above the top row; outgoing d_r ends at
    # (2 + r, m - r + 1), beyond column 2. Both are outside the support for every r >= 2.
    corner_ok = all(((2 - r, m + r - 1) not in cells) and ((2 + r, m - r + 1) not in cells) for r in range(2, m + 4))
    return m, cells, top, corner_ok


# ---------------------------------------------------------------- 5. circle tower fibres
def circle_tower_fibres(p, depth):
    # z -> z^p on the circle R/Z is t -> p t mod 1; fibre of the composite S_i -> S_0 over 0
    fib = []
    for i in range(depth + 1):
        pts = sorted({Fraction(k, p**i) for k in range(p**i)})
        # check every point maps to 0 under t -> p^i t mod 1
        ok = all((x * p**i) % 1 == 0 for x in pts)
        fib.append((len(pts), ok))
    return fib


def main():
    for p in (2, 3, 5):
        check(f"p={p}: solenoid Cech H^1 = colim(Z, x{p}) is Z[1/{p}] (compatible, new generators each stage)",
              solenoid_h1(p))

    for p in (2, 3, 5):
        surv1 = colimit_survivors(p, 1, depth=5)
        check(f"p={p}: H^2 stage maps Z/p^j -> Z/p^(j+1), 1 -> p, are injective (all classes survive)",
              all(len(surv1[j]) == p**j - 1 for j in surv1))
        check(f"p={p}: H^2(B Z_p) = Z[1/p]/Z: stage-j generator <-> 1/p^j mod 1, compatible",
              all(Fraction(a, p**j) % 1 == Fraction(a * p, p**(j + 1)) % 1 for j in range(1, 6) for a in range(p**j)))
        for r in (2, 3):
            surv = colimit_survivors(p, r, depth=5)
            check(f"p={p}: H^{2*r}(B Z_p) = 0: every class of Z/p^j dies under 1 -> p^{r} per step",
                  all(len(surv[j]) == 0 for j in surv))
        # explicit death steps for degree 4 (r = 2): s = j
        check(f"p={p}: degree 4, generator of Z/p^j dies after exactly j steps (j=1..5)",
              [first_death_step(p, 2, j) for j in range(1, 6)] == [1, 2, 3, 4, 5])

    for m in (3, 9, 27):
        g = lens_cohomology(m, 3)
        want = [("Z",), ("0",), (f"Z/{m}",), ("0",), (f"Z/{m}",), ("0",), (f"Z/{m}",), ("Z",)]
        check(f"lens space L^7({m}): H^0..H^7 = Z,0,Z/{m},0,Z/{m},0,Z/{m},Z", g == want)

    for n in (2, 3, 4, 7):
        m, cells, top, corner_ok = e2_support(n)
        check(f"n={n}: E_2 support s in {{0,1,2}}, t <= {m}; top total degree {top} = n+3 (M/G x S^1), so n+2 for M/G",
              top == n + 3)
        check(f"n={n}: corner (2,{m}) has no incoming or outgoing differential d_r, r >= 2", corner_ok)

    p = 3
    fib = circle_tower_fibres(p, 4)
    check("p=3: fibre of S_i -> S_0 over a point has 3^i points, i = 0..4 (Cantor set Z_3 in the limit)",
          [k for k, _ in fib] == [1, 3, 9, 27, 81] and all(ok for _, ok in fib))

    # dimension ledger (statements from BRW Thm 3 p.497, Raymond Thm 1-2 pp.3-4); here only bookkeeping
    n = 3
    ledger = {"Q": n, "F_p (free)": n + 1, "Z": n + 2}
    check("dimension ledger for a hypothetical free Z_p on a 3-manifold: dim_Q 3, dim_Fp 4, dim_Z 5",
          ledger == {"Q": 3, "F_p (free)": 4, "Z": 5})

    if "--figure" in sys.argv:
        make_figure()
    print("ALL PASS" if FAIL == 0 else f"{FAIL} FAILURES")
    sys.exit(0 if FAIL == 0 else 1)


# ---------------------------------------------------------------- figure
def make_figure():
    import os
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

    navy, blue, orange, grey = "#13293d", "#1768ac", "#b5541c", "#6b7a89"
    fig = plt.figure(figsize=(16, 7.2), dpi=150)
    fig.suptitle("Orbit spaces of p-adic actions: a tower that never closes up (p = 3)",
                 fontsize=17, color=navy, weight="bold", y=0.975)

    # ---- panel A: solenoid tower of circles
    ax = fig.add_axes([0.015, 0.06, 0.33, 0.83])
    ax.set_xlim(-1.7, 1.9); ax.set_ylim(-0.6, 7.6); ax.axis("off")
    ax.set_title("A. The solenoid: circles covering circles", fontsize=13, color=navy, loc="left")
    levels = [(0.4, 1, "S$^1$ = solenoid / Z$_3$"), (2.4, 3, "stage 1"), (4.4, 9, "stage 2"), (6.4, 27, "stage 3")]
    for y, k, lab in levels:
        t = np.linspace(0, 2 * np.pi, 300)
        ax.plot(np.cos(t), y + 0.32 * np.sin(t), color="#c9d3dc", lw=2)
        ang = np.pi / 2 + 2 * np.pi * np.arange(k) / k
        ax.scatter(np.cos(ang), y + 0.32 * np.sin(ang), s=max(9, 90 / k**0.75), color=orange, zorder=3)
        ax.text(1.12, y, lab, fontsize=10, color=navy, va="center")
    for y0, y1 in [(6.0, 2.85 + 2.0), (4.0, 2.85), (2.0, 0.85)]:
        ax.add_patch(FancyArrowPatch((0, y0), (0, y1), arrowstyle="-|>", mutation_scale=14, color=grey, lw=1.4))
    for yy in (5.4, 3.4, 1.4):
        ax.text(0.08, yy, "z \u21a6 z$^3$", fontsize=10, color=grey)
    ax.text(-1.65, 7.25, "orange: one fibre, 1, 3, 9, 27 points \u2192 Cantor set Z$_3$", fontsize=9.5, color=orange)
    ax.text(-1.65, -0.35, "\u010cech H$^1$ = colim(Z \u2192$^{\\times 3}$ Z \u2192 \u2026) = Z[1/3];  singular H$_1$ = 0",
            fontsize=10, color=navy)

    # ---- panel B: hypothetical free action, finite quotients
    ax = fig.add_axes([0.355, 0.06, 0.31, 0.83])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("B. A hypothetical free Z$_p$ on an n-manifold M", fontsize=13, color=navy, loc="left")
    boxes = [(8.3, "M  (n-manifold, the limit)", blue),
             (6.2, "M/K$_2$", grey), (4.4, "M/K$_1$", grey),
             (2.2, "M/Z$_p$  (the orbit space)", orange)]
    for y, lab, col in boxes:
        ax.add_patch(FancyBboxPatch((1.0, y - 0.45), 5.2, 0.9, boxstyle="round,pad=0.05", fc="white", ec=col, lw=2))
        ax.text(3.6, y, lab, ha="center", va="center", fontsize=11, color=navy)
    ax.text(3.6, 7.25, "\u22ee", ha="center", va="center", fontsize=16, color=grey)
    for y0, y1, lab in [(5.7, 4.9, "p-sheeted cover"), (3.9, 2.7, "p-sheeted cover")]:
        ax.add_patch(FancyArrowPatch((3.6, y0), (3.6, y1), arrowstyle="-|>", mutation_scale=14, color=grey, lw=1.4))
        ax.text(3.85, (y0 + y1) / 2, lab, fontsize=9.5, color=grey, va="center")
    ax.add_patch(FancyArrowPatch((6.3, 8.2), (6.3, 2.3), arrowstyle="-|>", mutation_scale=14, color=orange, lw=1.4,
                                 connectionstyle="arc3,rad=-0.25"))
    ax.text(7.25, 5.6, "Cantor\nfibres,\nnot a\ncover", fontsize=9.5, color=orange, va="center")
    ax.text(0.2, 1.05, "every M/K$_i$ and M/Z$_p$:", fontsize=10.5, color=navy)
    ax.text(0.2, 0.45, "dim$_\\mathbb{Q}$ = n,   dim$_{\\mathbb{F}_p}$ = n+1,   dim$_\\mathbb{Z}$ = n+2", fontsize=10.5, color=navy)
    ax.text(0.2, -0.1, "(free action; Raymond Thm 2, BRW Thm 3)", fontsize=8, color=grey)

    # ---- panel C: where the extra two dimensions live
    ax = fig.add_axes([0.675, 0.06, 0.315, 0.83])
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
    ax.set_title("C. H*(BZ$_p$) as a direct limit of lens spaces", fontsize=13, color=navy, loc="left")
    ax.text(0.3, 9.0, "stage j", fontsize=10.5, color=grey)
    ax.text(3.1, 9.0, "degree 2", fontsize=10.5, color=blue, weight="bold")
    ax.text(6.6, 9.0, "degree 4", fontsize=10.5, color=orange, weight="bold")
    rows = [("j = 1", "Z/3", "Z/3"), ("j = 2", "Z/9", "Z/9"), ("j = 3", "Z/27", "Z/27")]
    for i, (a, b, c) in enumerate(rows):
        y = 8.0 - 1.45 * i
        ax.text(0.3, y, a, fontsize=10.5, color=navy, va="center")
        ax.text(3.3, y, b, fontsize=11, color=navy, va="center")
        ax.text(6.8, y, c, fontsize=11, color=navy, va="center")
        if i < 2:
            ax.text(3.3, y - 0.72, "\u2193 \u00d73", fontsize=10, color=blue, va="center")
            ax.text(6.8, y - 0.72, "\u2193 \u00d79", fontsize=10, color=orange, va="center")
    ax.text(3.3, 4.55, "\u2193", fontsize=11, color=blue); ax.text(6.8, 4.55, "\u2193", fontsize=11, color=orange)
    ax.text(2.6, 3.75, "Z[1/3]/Z", fontsize=12, color=blue, weight="bold")
    ax.text(7.0, 3.75, "0", fontsize=12, color=orange, weight="bold")
    ax.text(0.3, 2.65, "The Pr\u00fcfer group Z[1/3]/Z = H$^2$(BZ$_3$; Z) is all there is", fontsize=10, color=navy)
    ax.text(0.3, 2.05, "in degree > 0. With coefficients: columns s = 0, 1, 2;", fontsize=10, color=navy)
    ax.text(0.3, 1.45, "the corner (2, n+1) survives. BRW Thm 3 (M connected,", fontsize=10, color=navy)
    ax.text(0.3, 0.85, "orientable, action orientation-preserving):", fontsize=10, color=navy)
    ax.text(0.3, 0.3, "H$^{n+2}_c$(M/Z$_p$)/K \u2245 Z[1/p]/Z for SOME p-primary K.", fontsize=10, color=navy)
    ax.text(0.3, -0.4, "Panel A: exact fibre counts (schematic circles). Panels B, C: schematic.", fontsize=9, color=grey)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures", "fig_area08_padic_orbit_spaces.png")
    fig.savefig(os.path.normpath(out), facecolor="white")
    print("wrote", os.path.normpath(out))


if __name__ == "__main__":
    main()
