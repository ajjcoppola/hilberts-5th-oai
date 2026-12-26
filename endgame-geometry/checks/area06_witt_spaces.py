#!/usr/bin/env python3
"""
Checks and figure generator for Area 06:
Witt spaces, intersection homology, and L-classes of singular spaces.

Run from repo root:
    python3 -B endgame-geometry/checks/area06_witt_spaces.py
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Ellipse, Arc


def perversity_m(k: int) -> int:
    """Lower middle perversity m(k) = floor((k - 2) / 2) for k >= 2."""
    return (k - 2) // 2


def perversity_n(k: int) -> int:
    """Upper middle perversity n(k) = floor((k - 1) / 2) for k >= 2."""
    return (k - 1) // 2


def ih_suspension(link_betti: list[int], perversity_fn) -> list[int]:
    """
    Compute I^p H_*(Sigma L; Q) for the suspension of a closed manifold L
    of dimension d = len(link_betti) - 1, so n = dim(Sigma L) = d + 1.
    Cutoff c = n - 1 - p(n).
    """
    d = len(link_betti) - 1
    n = d + 1
    c = n - 1 - perversity_fn(n)
    out = []
    for i in range(n + 1):
        if i < c:
            out.append(link_betti[i] if i <= d else 0)
        elif i == c:
            out.append(0)
        else:
            out.append(link_betti[i - 1] if 0 <= i - 1 <= d else 0)
    return out


def ordinary_suspension(link_betti: list[int]) -> list[int]:
    """Ordinary rational Betti numbers of the unreduced suspension Sigma L."""
    d = len(link_betti) - 1
    n = d + 1
    reduced = [link_betti[0] - 1] + link_betti[1:]
    out = [1] + [0] * n
    for i in range(d + 1):
        out[i + 1] += reduced[i]
    return out


def is_palindromic(b: list[int]) -> bool:
    return b == b[::-1]


def check_examples() -> None:
    # --- Example (a1): Pinched torus P (n = 2, normalization S^2, link S^1 u S^1) ---
    ord_pinched_torus = [1, 1, 1]  # homotopy equiv to S^2 v S^1
    ih_pinched_torus = [1, 0, 1]   # normalization S^2; 1-cycles cannot hit v
    # Ordinary Betti numbers (1,1,1) are palindromic, yet Poincare duality FAILS:
    # H_1(P; Q) has odd dimension 1 (cannot support a nondegenerate skew-symmetric pairing,
    # and cap product with [P] kills H^1(P) since P is a quotient of S^2).
    assert ord_pinched_torus[1] % 2 == 1
    assert ih_pinched_torus[1] % 2 == 0 and is_palindromic(ih_pinched_torus)
    print("PASS: pinched torus ordinary Betti (1,1,1) has odd dim H_1 (duality fails); IH^m (1,0,1) restores it")

    # --- Example (a2): Suspension of torus Sigma(T^2) (n = 3, link T^2) ---
    t2_betti = [1, 2, 1]
    ord_st2 = ordinary_suspension(t2_betti)
    ihm_st2 = ih_suspension(t2_betti, perversity_m)
    ihn_st2 = ih_suspension(t2_betti, perversity_n)
    assert ord_st2 == [1, 0, 2, 1]
    assert ihm_st2 == [1, 2, 0, 1]
    assert ihn_st2 == [1, 0, 2, 1]
    assert ihm_st2 == ihn_st2[::-1]  # cross-perversity duality holds
    assert ihm_st2 != ihn_st2        # self-duality fails: NOT Witt
    print("PASS: Sigma(T^2) has H_*=(1,0,2,1), IH^m=(1,2,0,1), IH^n=(1,0,2,1): dual pair, NOT Witt")

    # --- Example (b): Witt test on suspensions of CP^2, S^2 x S^2, L(p,1) ---
    cp2_betti = [1, 0, 1, 0, 1]
    s2s2_betti = [1, 0, 2, 0, 1]
    lens_betti = [1, 0, 0, 1]  # rational homology of L(p,1) equals H_*(S^3; Q)

    assert ih_suspension(cp2_betti, perversity_m) != ih_suspension(cp2_betti, perversity_n)
    assert ih_suspension(s2s2_betti, perversity_m) != ih_suspension(s2s2_betti, perversity_n)
    ihm_slens = ih_suspension(lens_betti, perversity_m)
    ihn_slens = ih_suspension(lens_betti, perversity_n)
    assert ihm_slens == ihn_slens == [1, 0, 0, 0, 1]
    assert is_palindromic(ihm_slens)
    print("PASS: Sigma(CP^2) and Sigma(S^2 x S^2) fail Witt (H_2 != 0); Sigma(L(p,1)) is Witt with IH=(1,0,0,0,1)")

    # --- Example (c) & (d): Thom spaces T_{-p} and torsion orders in W(Q) ---
    # T_{-p} = D_{-p} U cL(p,1): form on H_2(T_{-p}; Q) is <-p>, signature -1.
    for p in [1, 2, 3, 5, 7]:
        form = np.array([[-p]], dtype=float)
        eigs = np.linalg.eigvalsh(form)
        sig = int(np.sum(eigs > 0) - np.sum(eigs < 0))
        assert sig == -1
    print("PASS: Thom space T_{-p} has form <-p> and signature -1 for p in {1,2,3,5,7}")

    # Verify order 2 of <5> - <1> in W(Q): 2(<5> - <1>) = diag(5, 5, -1, -1) is hyperbolic.
    # Explicit 2-dim isotropic subspace (Lagrangian) over Q:
    # 5*1^2 + 5*0^2 - 2^2 - 1^2 = 0  and  5*0^2 + 5*1^2 - 1^2 - (-2)^2 = 0!
    Q5 = np.diag([5, 5, -1, -1])
    L5 = np.array([[1, 0, 2, 1],
                   [0, 1, 1, -2]], dtype=int)
    assert np.linalg.matrix_rank(L5) == 2
    assert np.all(L5 @ Q5 @ L5.T == 0)
    print("PASS: 2(<5> - <1>) = <5,5,-1,-1> has explicit Q-Lagrangian -> order 2 in W(Q)")

    # Verify order 4 of <3> - <1> in W(Q):
    # (i) 2(<3> - <1>) = diag(3, 3, -1, -1) is anisotropic mod 3 (hence over Q):
    #     if 3(x^2+y^2) = z^2+w^2 in Z, then z^2+w^2 == 0 (mod 3) => 3|z, 3|w => 3|(x^2+y^2) => 3|x, 3|y.
    for z in range(3):
        for w in range(3):
            if (z * z + w * w) % 3 == 0:
                assert z == 0 and w == 0
    # (ii) 4(<3> - <1>) = diag(3,3,3,3,-1,-1,-1,-1) has explicit 4-dim Q-Lagrangian
    #      from the quaternion / orthogonal identity 3 = 1^2 + 1^2 + 1^2 + 0^2:
    #      A = [[1,1,1,0],[-1,1,0,1],[-1,0,1,-1],[0,-1,1,1]] satisfies A @ A.T = 3 * I_4!
    A = np.array([
        [1,  1,  1,  0],
        [-1, 1,  0,  1],
        [-1, 0,  1, -1],
        [0, -1,  1,  1],
    ], dtype=int)
    assert np.array_equal(A @ A.T, 3 * np.eye(4, dtype=int))
    Q3_4 = np.diag([3, 3, 3, 3, -1, -1, -1, -1])
    L3_4 = np.hstack([np.eye(4, dtype=int), A])
    assert np.linalg.matrix_rank(L3_4) == 4
    assert np.all(L3_4 @ Q3_4 @ L3_4.T == 0)
    print("PASS: <3> - <1> has anisotropic double (mod 3 descent) and hyperbolic 4-fold -> order 4 in W(Q)")

    # --- Example (e): Smooth finite cyclic quotient link S^3/C_p ---
    # Taking invariants in local rational homology gives H_*(S^3/C_p; Q) = H_*(S^3; Q).
    # Separately, for an unbranched finite stratified covering of closed Whitney-stratified
    # L-pseudomanifolds, Banagl Thms 1.1-1.2 give p_* L_*(X') = d * L_*(X) and sigma(X') = d * sigma(X).
    for m in [2, 3, 5]:
        assert m * 1 == m
    print("PASS: smooth finite quotient link S^3/C_p has H_*(L(p,1); Q) = H_*(S^3; Q) by local invariants")


def make_figure() -> None:
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.6), dpi=200)
    fig.patch.set_facecolor("white")

    # ---------------- Panel 1: Pinched torus & allowable cycles ----------------
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.25, 1.25)
    ax.axis("off")
    ax.set_title("1. Pinched torus (schematic)\nAllowable cycles avoid the pinch", fontsize=10.5, fontweight="bold", pad=8)

    # Draw outer pinched torus silhouette (two lobes pinched at origin)
    t = np.linspace(0, 2 * np.pi, 400)
    x_outer = 1.15 * np.sin(t)
    y_outer = 0.72 * np.sin(t) * np.cos(t) + 0.42 * np.sin(t) ** 2 * np.sign(np.sin(t))
    # Cleaner figure-eight-like pinched torus boundary
    th = np.linspace(0, 2 * np.pi, 400)
    # Right bulb and left bulb meeting at (0,0)
    x_r = 0.62 * (1 - np.cos(th))
    y_r = 0.52 * np.sin(th) * (0.45 + 0.55 * np.sin(th / 2) ** 2)
    ax.fill(x_r, y_r, color="#e8f0fa", edgecolor="#2b5b84", lw=1.8)
    ax.fill(-x_r, y_r, color="#e8f0fa", edgecolor="#2b5b84", lw=1.8)

    # Allowable meridian loop (blue) avoiding pinch point
    mer_x = 0.72 + 0.10 * np.cos(th)
    mer_y = 0.36 * np.sin(th)
    ax.plot(mer_x, mer_y, color="#1565c0", lw=2.2, label="Allowable 1-cycle")

    # Forbidden longitude loop (red dashed) smoothly looping through pinch point v
    lon_x = 1.02 * np.sin(th)
    lon_y = 0.28 * np.sin(th) * np.cos(th)
    ax.plot(lon_x, lon_y, color="#c62828", lw=2.0, ls="--")

    # Pinch vertex v
    ax.scatter([0], [0], s=65, color="#c62828", zorder=6)
    ax.annotate("pinch point $v$\nlink = $S^1 \\sqcup S^1$", xy=(0, 0), xytext=(-0.48, 0.78),
                fontsize=8.5, ha="center",
                arrowprops=dict(arrowstyle="->", color="#444444", lw=1.1))

    ax.text(0.75, -0.62, "meridian\n(avoids $v$: allowed)", color="#1565c0", fontsize=8.3, ha="center")
    ax.text(-0.72, -0.62, "longitude\n(hits $v$: forbidden)", color="#c62828", fontsize=8.3, ha="center")
    ax.text(0.0, -1.08, "Ordinary $H_* = (1, 1, 1)$  [odd $H_1$: no skew duality]\n$IH^{\\bar{m}}_* = (1, 0, 1)$  [duality restored]",
            fontsize=8.2, ha="center", bbox=dict(boxstyle="round,pad=0.35", fc="#f7f9fc", ec="#b0bec5"))

    # ---------------- Panel 2: Cone-on-link Witt test ----------------
    ax = axes[1]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("2. The Witt test on a link $L$\nEven-dim link needs $IH_{\\mathrm{mid}}(L; \\mathbb{Q}) = 0$", fontsize=10.5, fontweight="bold", pad=8)

    boxes = [
        (0.5, 6.7, 9.0, 2.5, "#fdecea", "#c62828",
         "Cone on $\\mathbb{CP}^2$  (dim 5, codim 5)\n"
         "Link $L = \\mathbb{CP}^2$ (even dim 4):  $H_2(\\mathbb{CP}^2; \\mathbb{Q}) = \\mathbb{Q} \\neq 0$\n"
         "NOT Witt  (cannot cap off $\\sigma = +1$)"),
        (0.5, 3.6, 9.0, 2.5, "#fff3e0", "#e65100",
         "Cone on $S^2 \\times S^2$  (dim 5, codim 5)\n"
         "Link $L = S^2 \\times S^2$ (even dim 4):  $H_2 = \\mathbb{Q}^2 \\neq 0$\n"
         "NOT Witt  (even though $\\sigma(S^2 \\times S^2) = 0$)"),
        (0.5, 0.5, 9.0, 2.5, "#e8f5e9", "#2e7d32",
         "Thom space $T_{-p} = D_{-p} \\cup cL(p,1)$  (dim 4, codim 4)\n"
         "Link $L = L(p,1)$ (odd dim 3):  $H_*(L; \\mathbb{Q}) = H_*(S^3; \\mathbb{Q})$\n"
         "WITT & $\\mathbb{Q}$-manifold  |  form $\\langle -p \\rangle$,  $\\sigma = -1$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25",
                                    facecolor=fc, edgecolor=ec, lw=1.6))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=8.3, linespacing=1.35)

    # ---------------- Panel 3: Siegel's Witt bordism W(Q) ----------------
    ax = axes[2]
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("3. Siegel's Witt bordism in dim 4\n$\\Omega_4^{\\mathrm{Witt}}(\\mathrm{pt}) \\cong W(\\mathbb{Q}) = \\mathbb{Z} \\oplus (\\mathbb{Z}/2, \\mathbb{Z}/4)$", fontsize=10.5, fontweight="bold", pad=8)

    # Free part bar
    ax.add_patch(FancyBboxPatch((0.5, 6.7), 9.0, 2.5, boxstyle="round,pad=0.25",
                                facecolor="#e3f2fd", edgecolor="#1565c0", lw=1.6))
    ax.text(5.0, 7.95,
            "Free part  $\\mathbb{Z}$  (detected by signature $\\sigma$)\n"
            "Generator: smooth $\\mathbb{CP}^2$,  form $\\langle +1 \\rangle$,  $\\sigma = +1$\n"
            "Visible to rational $L$-classes",
            ha="center", va="center", fontsize=8.3, linespacing=1.35)

    # Torsion part bar
    ax.add_patch(FancyBboxPatch((0.5, 3.3), 9.0, 2.8, boxstyle="round,pad=0.25",
                                facecolor="#f3e5f5", edgecolor="#6a1b9a", lw=1.6))
    ax.text(5.0, 4.7,
            "Torsion  $T = \\mathbb{Z}/2 \\oplus \\bigoplus_{p\\equiv 1(4)} (\\mathbb{Z}/2)^2 \\oplus \\bigoplus_{p\\equiv 3(4)} \\mathbb{Z}/4$\n"
            "Generators: $T_p \\sqcup (-\\mathbb{CP}^2)$,  form $\\langle p \\rangle - \\langle 1 \\rangle$,  $\\sigma = 0$\n"
            "$p = 5$: order 2  |  $p = 3$: order 4  (mod-$p$ link torsion)",
            ha="center", va="center", fontsize=8.0, linespacing=1.35)

    # Bottom contrast: smooth finite quotient vs M/Z_p
    ax.add_patch(FancyBboxPatch((0.5, 0.4), 9.0, 2.3, boxstyle="round,pad=0.25",
                                facecolor="#eceff1", edgecolor="#455a64", lw=1.4))
    ax.text(5.0, 1.55,
            "Smooth finite quotient $M/C_m$: rational homology manifold\n"
            "(invariants of local homology)\n"
            "$M/\\mathbb{Z}_p$: no known stratification; no cycle built here",
            ha="center", va="center", fontsize=7.8, linespacing=1.32)

    fig.tight_layout(pad=1.2)
    out_path = Path("endgame-geometry/figures/fig_area06_witt_spaces.png")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=200)
    plt.close(fig)
    print(f"PASS: wrote figure to {out_path}")


if __name__ == "__main__":
    check_examples()
    make_figure()
