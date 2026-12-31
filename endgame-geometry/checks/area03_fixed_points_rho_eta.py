#!/usr/bin/env python3
"""Area 03: fixed-point formulas, rho and eta invariants.  [COMPUTED]

Run from the repo root:  python3 -B endgame-geometry/checks/area03_fixed_points_rho_eta.py
Prints PASS lines, writes figures/fig_area03_fixed_points_rho_eta.png, exits 0.

Conventions (see areas/03_fixed_points_rho_eta.md):
- An isolated fixed point where g rotates the two tangent planes by angles a, b contributes
  (-i cot(a/2)) (-i cot(b/2)) = -cot(a/2) cot(b/2) to Sign(g, X)   (AS III (6.12) p. 582,
  Prop. 6.18 p. 585; the circle-case factor -i cot(theta/2) as quoted in APS II p. 411).
- Lens space L(p,q) = S^3 / C_p, generator acting by (zeta, zeta^q), zeta = exp(2 pi i/p).
  Bounding disc D^4 (not free at 0):  sigma_g(L) = L(g, D^4) - Sign(g, D^4) = -cot(pi k/p) cot(pi k q/p)
  for g = zeta^k != 1  (APS II p. 411-412).
- APS II (2-4), (2-7)-(2-8), pp. 408-410: rho_chi(Y) = eta_chi(Y) - eta(Y)
  = p^-1 sum_{g != 1} sigma_g(Y~) (chi(g) - 1) for a unitary line. These are APS rho-invariants, not
  signature multiplicities; chi and chi-bar give the same numbers for these 3-dimensional lenses.
- APS Lemma (2-5) p. 409 prints chi-bar_alpha(g).
- With the sphere boundary orientation, APS (2-12) p. 412 gives i^(-2) = -1, hence
  eta = -p^-1 sum cot(pi k/p) cot(pi k q/p) = -p^-1 sum_chi rho_chi.
"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys

import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

OK = True


def check(cond, msg):
    global OK
    print(("PASS " if cond else "FAIL ") + msg)
    OK &= bool(cond)


def cot(x):
    return np.cos(x) / np.sin(x)


def frac(x, den):
    return Fraction(x).limit_denominator(den)


# ------------------------------------------------------------------ (a) C_m on CP^2
def cp2_rotation(m, w=(0, 1, 2)):
    """g = zeta^k acts by [z0 : zeta^{k w1} z1 : zeta^{k w2} z2]. Fixed points = coordinate points;
    at the point j the tangent weights are (w_i - w_j) for i != j."""
    rows = []
    for k in range(1, m):
        th = 2 * np.pi * k / m
        terms = []
        for j in range(3):
            a, b = [(w[i] - w[j]) * th for i in range(3) if i != j]
            terms.append(-cot(a / 2) * cot(b / 2))
        rows.append((k, terms, sum(terms)))
    return rows


def char_weights(sign_vals):
    """m(chi_j) = (1/m) sum_k Sign(zeta^k) zeta^{-jk}, sign_vals[k] for k = 0..m-1."""
    m = len(sign_vals)
    z = np.exp(2j * np.pi / m)
    return np.array([sum(sign_vals[k] * z ** (-j * k) for k in range(m)) / m for j in range(m)])


# ------------------------------------------------------------------ (b) lens spaces
def lens_sigma(p, q):
    s = np.zeros(p)
    for k in range(1, p):
        s[k] = -cot(np.pi * k / p) * cot(np.pi * k * q / p)
    s[0] = -s[1:].sum()
    return s


def rho(p, q):
    r = char_weights(lens_sigma(p, q))
    return r


def saw(x):
    x = Fraction(x)
    if x.denominator == 1:
        return Fraction(0)
    return x - (x.numerator // x.denominator) - Fraction(1, 2)


def dedekind(q, p):
    return sum(saw(Fraction(k, p)) * saw(Fraction(k * q, p)) for k in range(1, p))


def main():
    print("=== (a) C_m on CP^2 by rotation with weights (0,1,2): one spike ===")
    for m in (3, 5, 7):
        rows = cp2_rotation(m)
        ok = all(abs(tot - 1) < 1e-10 for _, _, tot in rows)
        if m == 3:
            for k, terms, tot in rows:
                print(f"     m=3, g=zeta^{k}: terms " + ", ".join(str(frac(t, 50)) for t in terms) + f"  sum {tot:.12f}")
        check(ok, f"m={m}: the three fixed-point terms sum to Sign(g, CP^2) = 1 for every g != 1")
        sv = [1.0] + [tot for _, _, tot in rows]
        mw = char_weights(sv)
        check(abs(mw[0] - 1) < 1e-10 and np.abs(mw[1:]).max() < 1e-10,
              f"m={m}: character weights m(chi) = {np.round(mw.real, 10).tolist()}  (all weight on the trivial character)")

    print("=== (b) D^4 with weights (1,q): defect sigma_g(L(p,q)) and rho_chi(L(p,q)) ===")
    tables = {}
    for p in (3, 5, 7):
        for q in range(1, p):
            if gcd(p, q) != 1:
                continue
            s = lens_sigma(p, q)
            r = rho(p, q)
            check(np.abs(r.imag).max() < 1e-10, f"L({p},{q}): rho is real")
            check(abs(r[0]) < 1e-10, f"L({p},{q}): rho of the trivial character is 0")
            check(np.abs(r[1:] - r[1:][::-1]).max() < 1e-10, f"L({p},{q}): rho_chi = rho_(chi bar)")
            # Dedekind sum form: sum_k cot cot = 4 p s(q,p)
            S = sum(cot(np.pi * k / p) * cot(np.pi * k * q / p) for k in range(1, p))
            ds = dedekind(q, p)
            check(abs(S - 4 * p * float(ds)) < 1e-9, f"L({p},{q}): sum_k cot(pi k/p)cot(pi k q/p) = {frac(S, 200)} = 4p s(q,p), s({q},{p}) = {ds}")
            eta = S * (-1.0 / p)
            check(abs(r.real.sum() - (-p * eta)) < 1e-9, f"L({p},{q}): sum_chi rho_chi = sigma_1 = -p eta;  eta = -4 s(q,p) = {frac(eta, 500)}")
            tables[(p, q)] = [frac(x, 1000) for x in r.real]
    print("     rho_chi_j(L(p,q)), j = 0..p-1:")
    for (p, q), row in tables.items():
        print(f"       L({p},{q}): " + "  ".join(str(x) for x in row))
    check(tables[(3, 1)] == [0, Fraction(1, 3), Fraction(1, 3)], "hand case L(3,1): rho = (0, 1/3, 1/3)")

    print("=== (c) free action: no fixed points, Sign(g) = 0 off the identity ===")
    for m in (3, 5, 7):
        # X = (S^1 x S^3) # m CP^2 with C_m rotating S^1 and permuting the m copies: H^2 = Z[C_m],
        # positive definite; Sign(g) = trace of a permutation matrix = number of fixed copies.
        P = np.roll(np.eye(m), 1, axis=0)
        sv = [np.trace(np.linalg.matrix_power(P, k)) for k in range(m)]
        mw = char_weights(sv)
        check(sv[0] == m and all(v == 0 for v in sv[1:]) and np.abs(mw - 1).max() < 1e-10,
              f"m={m}: Sign = {[int(v) for v in sv]}, weights {np.round(mw.real, 10).tolist()} (even spread)")

    print("=== (d) eta of the circle and of L(p,1) ===")
    for a in (Fraction(1, 3), Fraction(1, 4), Fraction(2, 5)):
        t = 1e-5
        af = float(a)
        reg = (np.exp(-t * af) - np.exp(-t * (1 - af))) / (1 - np.exp(-t))
        check(abs(reg - (1 - 2 * af)) < 1e-4, f"circle, holonomy exp(2 pi i {a}): eta = 1 - 2a = {1 - 2 * a} (regularised sum {reg:.6f})")
    for m in (3, 5, 7):
        for l in range(1, m):
            u = np.exp(2j * np.pi * l / m)
            F = sum((1 - 2 * k / m) * u ** k for k in range(1, m))
            target = 1j * cot(np.pi * l / m)
            if not abs(F - target) < 1e-10:
                break
        else:
            check(True, f"m={m}: sum_k (1 - 2k/m) u^k = +i cot(pi l/m), as printed in APS (2-11) p. 411")
            continue
        check(False, f"m={m}: circle Fourier check")
    for p in (3, 5, 7, 11):
        S = sum(cot(np.pi * k / p) ** 2 for k in range(1, p))
        check(abs(S - (p - 1) * (p - 2) / 3) < 1e-9, f"L({p},1): sum cot^2(pi k/p) = (p-1)(p-2)/3 = {frac(S, 10)}; eta = -(p-1)(p-2)/(3p) = {Fraction(-(p - 1) * (p - 2), 3 * p)}")

    print("=== (e) the three bar pictures (m = 7) ===")
    m = 7
    spike = char_weights([1.0] + [t for _, _, t in cp2_rotation(m)]).real
    even = np.ones(m)
    lens = rho(7, 2).real
    print("     CP^2 rotation: ", np.round(spike, 4).tolist())
    print("     free action:   ", even.tolist())
    print("     rho(L(7,2)):   ", [str(frac(x, 1000)) for x in lens])
    draw(spike, even, lens)
    if not OK:
        print("SOME CHECKS FAILED")
        sys.exit(1)
    print("ALL CHECKS PASSED")


# ------------------------------------------------------------------ figure
INK = "#142e43"; GREY = "#496374"; LINE = "#cedce4"
BLUE, ORANGE, GREEN = "#13679c", "#ae5315", "#00806d"
mpl.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})


def draw(spike, even, lens):
    out = Path(__file__).resolve().parents[1] / "figures" / "fig_area03_fixed_points_rho_eta.png"
    fig = plt.figure(figsize=(14, 7), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 14), ylim=(0, 7), aspect="equal")
    ax.axis("off")

    def T(x, y, s, size=13, c=INK, b=False, ha="center"):
        ax.text(x, y, s, ha=ha, va="center", fontsize=size, color=c, weight="bold" if b else "normal", zorder=9)

    T(7, 6.6, "Bars on the circle of characters: one spike, an even spread, a lens-space ρ", 19, b=True)
    ax.plot([.4, 13.6], [6.2, 6.2], color=LINE, lw=1.6)
    m = len(spike)
    panels = [
        (2.4, spike, 1.0, "C₇ rotating CP²", "Sign(g) = 1 for all g:\nall weight on the trivial character", BLUE),
        (7.0, even, 1.0, "free C₇ on (S¹×S³) # 7 CP²", "Sign(g) = 0 for g ≠ 1:\nweight 1 on every character", GREEN),
        (11.6, lens, 1.4, "APS ρ-invariants of L(7,2), one per χ", "not signature multiplicities: the Fourier\ntransform of −cot·cot, bars 1.4 times longer", ORANGE),
    ]
    R0 = 1.15
    for cx, vals, scale, title, cap, col in panels:
        cy = 3.45
        t = np.linspace(0, 2 * np.pi, 200)
        ax.plot(cx + R0 * np.cos(t), cy + R0 * np.sin(t), color=LINE, lw=1.6)
        for j in range(m):
            ang = np.pi / 2 - 2 * np.pi * j / m  # trivial character at the top
            v = vals[j]
            L = abs(v) * scale
            r1 = R0 + L if v >= 0 else R0 - L
            c = col if v >= 0 else GREY
            ax.plot([cx + R0 * np.cos(ang), cx + r1 * np.cos(ang)], [cy + R0 * np.sin(ang), cy + r1 * np.sin(ang)],
                    color=c, lw=7, solid_capstyle="butt", zorder=4)
            ax.plot(cx + R0 * np.cos(ang), cy + R0 * np.sin(ang), "o", color=INK, ms=4.5, zorder=5)
        T(cx, cy, "χ = 1 at top", 10.5, GREY)
        T(cx, 5.75, title, 13.5, b=True)
        T(cx, 1.05, cap, 11.5, GREY)
    # value labels for the lens panel
    lab = ", ".join(str(frac(x, 1000)) for x in lens)
    T(11.6, 0.45, f"ρ = {lab} (grey: negative)", 10.5, GREY)
    T(2.4, 0.45, "spike of height 1 at χ = 1", 10.5, GREY)
    T(7.0, 0.45, "uniform: m(χ) = 1", 10.5, GREY)

    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    boxes = [tt.get_window_extent(rend) for tt in ax.texts]
    inside = all(b.x0 >= 4 and b.x1 <= 1396 and b.y0 >= 4 and b.y1 <= 696 for b in boxes)
    bad = [(ax.texts[i].get_text(), ax.texts[j].get_text()) for i in range(len(boxes)) for j in range(i + 1, len(boxes))
           if boxes[i].overlaps(boxes[j])]
    for a, b in bad:
        print("     overlap:", repr(a), repr(b))
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)
    shape = plt.imread(out).shape[:2]
    check(inside and not bad and shape == (700, 1400), f"figure {out.name}: 1400 x 700, text inside, no text overlaps")


if __name__ == "__main__":
    main()
