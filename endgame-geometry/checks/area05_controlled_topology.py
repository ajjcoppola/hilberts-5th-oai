"""[COMPUTED] Run: python3 -B endgame-geometry/checks/area05_controlled_topology.py"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "figures" / "fig_area05_controlled_topology.png"
INK = "#142e43"
RED = "#ba3e38"
GREY = "#617483"
BLUE = "#13679c"
ORANGE = "#ae5315"
TEAL = "#00806d"
LIGHT = "#edf1f3"

mpl.rcParams.update({
    "font.size": 10.5,
    "mathtext.fontset": "dejavusans",
    "axes.titleweight": "bold",
    "text.color": INK,
    "axes.labelcolor": INK,
    "axes.edgecolor": GREY,
    "xtick.color": GREY,
    "ytick.color": GREY,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 110,
})


def check(cond, label):
    print("PASS" if cond else "FAIL", label, flush=True)
    if not cond:
        raise AssertionError(label)


def cyclic_bandwidth(M, tol=1e-12):
    n = M.shape[0]
    i, j = np.nonzero(np.abs(M) > tol)
    if len(i) == 0:
        return 0
    d = np.abs(i - j)
    return int(np.minimum(d, n - d).max())


def shift_matrix(n):
    S = np.zeros((n, n), dtype=float)
    for j in range(n):
        S[(j + 1) % n, j] = 1.0
    return S


def example_a_circulant():
    # (a) T_N = I - (1/2) S_N on Z/NZ: bandwidth 1, inverse has full support (bandwidth N//2)
    N = 8
    I = np.eye(N)
    S = shift_matrix(N)
    T = I - 0.5 * S
    Tinv = np.linalg.inv(T)
    exact = np.array([[(2**N / (2**N - 1)) * (2.0 ** (-((i - j) % N))) for j in range(N)] for i in range(N)])
    check(np.allclose(Tinv, exact, atol=1e-13), f"Example (a): T_8 inverse matches 256/255 * 2^(-d)")
    bw_T = cyclic_bandwidth(T)
    bw_inv = cyclic_bandwidth(Tinv)
    check(bw_T == 1 and bw_inv == 4, f"Example (a): cyclic bandwidths T_8={bw_T}, T_8^-1={bw_inv} (max on C_8)")
    print("  T_8^-1 first column (times 255):", [int(round(x * 255)) for x in Tinv[:, 0]])
    return T, Tinv


def example_b_spectral_projection():
    # (b) Banded symmetric integer circulant A = S + S^T on C_66 (bandwidth 1, invertible since 4 does not divide 66).
    # Positive spectral projection P_+ = 1_{A > 0} has exact entry |(P_+)_{0,d}| = 1 / (66 * sin(pi*d/66)) for odd d.
    N = 66
    S = shift_matrix(N)
    A = S + S.T
    evals, evecs = np.linalg.eigh(A)
    check(np.min(np.abs(evals)) > 0.09, f"Example (b): A = S+S^T on C_66 invertible, min |lambda|={np.min(np.abs(evals)):.4f}")
    P_plus = (evecs * (evals > 0).astype(float)) @ evecs.T
    check(np.allclose(P_plus @ P_plus, P_plus, atol=1e-12) and np.allclose(P_plus, P_plus.T, atol=1e-12),
          "Example (b): P_+ is symmetric orthogonal projection")
    check(cyclic_bandwidth(A) == 1, "Example (b): A has cyclic bandwidth 1")

    odd_ds = [1, 3, 5, 9, 15, 25, 33]
    table = []
    for d in odd_ds:
        val = abs(P_plus[0, d])
        exact_closed = 1.0 / (N * np.sin(np.pi * d / N))
        asymp = 1.0 / (np.pi * d)
        check(abs(val - exact_closed) < 1e-12, f"Example (b): exact closed form at d={d}")
        table.append((d, val, asymp, val / asymp))
    print("  Example (b) decay table for |(P_+)_{0,d}| on C_66 (A = S + S^T):")
    for d, val, asymp, ratio in table:
        print(f"    d={d:2d}: |(P_+)_{{0,d}}| = {val:.5f},  1/(pi*d) = {asymp:.5f},  ratio = {ratio:.3f}")
    check(abs(P_plus[0, 33] - 1.0 / 66.0) < 1e-12,
          f"Example (b): antipodal entry |(P_+)_{{0,33}}| = 1/66 = {abs(P_plus[0,33]):.5f}")
    return A, P_plus


def example_c_circle_forms():
    # (c) On C_8 (circumference 1, spacing 1/8):
    # (i) Short form B_short supported on adjacent sites {0,1} (radius 1/8) squeezes to I via radius-1/8 shear E.
    N = 8
    B_short = np.eye(N)
    B_short[0:2, 0:2] = np.array([[1.0, 1.0], [1.0, 2.0]])
    E = np.eye(N)
    E[0, 1] = -1.0
    check(cyclic_bandwidth(B_short) == 1 and cyclic_bandwidth(np.linalg.inv(B_short)) == 1
          and cyclic_bandwidth(E) == 1,
          "Example (c1): B_short, B_short^-1, and shear E all have radius 1/8 (bandwidth 1)")
    check(np.allclose(E.T @ B_short @ E, np.eye(N)),
          "Example (c1): E^T B_short E = I_8 squeezes radius from 1/8 to 0")

    # (ii) [HEURISTIC] Antipodal form B_anti = S^4 on C_8 (radius 1/2): g = S^4 commutes with B_anti,
    # B_anti^2 = I, so sgn(B_anti) = B_anti and tr(g * sgn(B_anti)) = 8 != 0.
    # Prevents a g-equivariantly congruent form from having spectral sign of radius < 1/2 (not necessarily the form itself).
    S = shift_matrix(N)
    g = np.linalg.matrix_power(S, N // 2)
    B_anti = g.copy()
    check(np.allclose(B_anti, B_anti.T) and np.allclose(B_anti @ B_anti, np.eye(N)),
          "Example (c2) [HEURISTIC]: B_anti = S^4 is symmetric and self-inverse (radius 1/2)")
    tr_anti = np.trace(g @ B_anti)
    check(abs(tr_anti - 8.0) < 1e-12,
          f"Example (c2) [HEURISTIC]: tr(g * sgn(B_anti)) = {tr_anti:.0f} != 0 (prevents spectral sign of radius < 1/2)")

    # (iii) [HEURISTIC] Shift S_8 has +1 oriented crossing of edge (0|1), unlike a diagonal permutation
    # (not a proved invariant of controlled L-cobordism).
    cut_flow = sum(1 for j in range(N) if (j == 0 and S[1, 0] != 0)) - sum(1 for j in range(N) if (j == 1 and S[0, 1] != 0))
    check(cut_flow == 1, f"Example (c3) [HEURISTIC]: shift S_8 has {cut_flow} oriented crossing of edge (0|1)")


def make_figure(Tinv, P_plus):
    fig = plt.figure(figsize=(13.6, 5.15), facecolor="white")
    gs = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.05, 1.15], left=0.04, right=0.98, top=0.81, bottom=0.18, wspace=0.26)
    fig.suptitle("Controlled algebra: short arrows, non-local inverses and signs, and the squeezing threshold",
                 fontsize=14.5, weight="bold", y=0.955, color=INK)

    # --- Panel 1: Exact drawing of T_8 and T_8^-1 on C_8 ---
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title("1. Matrix as arrows on $C_8$  (exact)", pad=10, fontsize=11.5)
    ax1.set(xlim=(-1.42, 1.42), ylim=(-1.42, 1.42), aspect="equal")
    ax1.axis("off")

    N = 8
    angles = np.pi / 2 - 2 * np.pi * np.arange(N) / N
    pts = np.column_stack([np.cos(angles), np.sin(angles)])

    # Circle guide
    th = np.linspace(0, 2 * np.pi, 200)
    ax1.plot(np.cos(th), np.sin(th), color="#d9e2e7", lw=1.4, zorder=0)

    # Red arrows: column 0 of T_8^-1 (from vertex 0 to vertices 1..7)
    for k in range(1, N):
        w = Tinv[k, 0]
        rad = 0.22 if k < 4 else (-0.22 if k > 4 else 0.0)
        lw = 0.9 + 2.4 * (w / Tinv[0, 0])
        alpha = 0.35 + 0.65 * (w / Tinv[0, 0])
        arr = FancyArrowPatch(
            pts[0] * 0.93, pts[k] * 0.93,
            connectionstyle=f"arc3,rad={rad}",
            arrowstyle="-|>", mutation_scale=10,
            color=RED, lw=lw, alpha=alpha, zorder=2
        )
        ax1.add_patch(arr)

    # Blue short arrows: T_8 = I - S/2 (j -> j+1)
    for j in range(N):
        k = (j + 1) % N
        p0 = pts[j] * 1.07
        p1 = pts[k] * 1.07
        arr = FancyArrowPatch(
            p0, p1,
            connectionstyle="arc3,rad=-0.18",
            arrowstyle="-|>", mutation_scale=10,
            color=BLUE, lw=2.0, zorder=3
        )
        ax1.add_patch(arr)

    # Vertices
    for j in range(N):
        fc = INK if j == 0 else "white"
        tc = "white" if j == 0 else INK
        ax1.scatter(*pts[j], s=260, facecolor=fc, edgecolor=INK, lw=1.5, zorder=4)
        ax1.text(pts[j, 0], pts[j, 1], str(j), ha="center", va="center", fontsize=9.5, weight="bold", color=tc, zorder=5)

    ax1.text(0, -1.34, "Blue: $T_8 = I - S/2$ ($r = 1/8$).  Red: $T_8^{-1}$ from $0$ ($r = 1/2$).",
             ha="center", va="center", fontsize=9.2, color=INK)

    # --- Panel 2: Exact decay of P_+ on C_66 ---
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title("2. Positive projection $P_+$ on $C_{66}$  (exact)", pad=10, fontsize=11.5)
    ds_odd = np.arange(1, 34, 2)
    vals = np.array([abs(P_plus[0, d]) for d in ds_odd])
    asymp = 1.0 / (np.pi * ds_odd)

    ax2.loglog(ds_odd, asymp, "--", color=GREY, lw=1.6, label=r"$1 / (\pi d)$")
    ax2.loglog(ds_odd, vals, "o-", color=RED, lw=2.0, ms=5.5, label=r"$|(P_+)_{0,d}|$  (odd $d$)")
    ax2.scatter([1], [1.0], s=85, color=BLUE, zorder=5, label=r"$|A_{0,d}|$  ($0$ for $d \geq 2$)")
    ax2.set_xlabel("Cyclic distance $d$ on $C_{66}$", fontsize=10, labelpad=6)
    ax2.set_ylabel("Entry size", fontsize=10)
    ax2.set_xlim(0.85, 38)
    ax2.set_ylim(0.008, 1.5)
    ax2.grid(True, which="major", ls=":", color="#d9e2e7")
    ax2.legend(frameon=False, fontsize=8.8, loc="lower left")
    ax2.text(3.2, 0.55, "$A$ stops at $d = 1$", color=BLUE, fontsize=9, weight="bold")
    ax2.text(4.6, 0.095, "$P_+$ reaches $d = 33$ ($1/66$)", color=RED, fontsize=9, weight="bold")

    # --- Panel 3: Schematic of squeezing threshold & separate Quinn index ---
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_title("3. Squeezing & Quinn index  (schematic)", pad=10, fontsize=11.5)
    ax3.set(xlim=(0, 10), ylim=(0, 10))
    ax3.axis("off")

    # Shaded regimes along control radius epsilon
    ax3.add_patch(FancyBboxPatch((0.2, 5.85), 4.55, 2.85, boxstyle="round,pad=0.14",
                                 facecolor="#e6f4f1", edgecolor=TEAL, lw=1.6))
    ax3.add_patch(FancyBboxPatch((5.3, 5.85), 4.5, 2.85, boxstyle="round,pad=0.14",
                                 facecolor="#fbeceb", edgecolor=RED, lw=1.6))

    # Threshold line
    ax3.plot([5.02, 5.02], [5.1, 9.15], "--", color=INK, lw=1.8)
    ax3.text(5.02, 9.35, r"threshold  $\delta_0(X)$", ha="center", va="bottom", fontsize=9.5, weight="bold", color=INK)

    # Regime text
    ax3.text(2.48, 8.2, "Squeezing regime", ha="center", va="center", fontsize=9.4, weight="bold", color=TEAL)
    ax3.text(2.48, 6.9,
             "κ ε ≤ δ ≤ δ₀ (shorter is free)\n"
             r"$L_n^{\delta,\varepsilon}(X) \cong H_n(X; \mathbb{L})$" + "\n"
             r"($R = \mathbb{Z}$, identity control)",
             ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.32)

    ax3.text(7.55, 8.2, "Above threshold", ha="center", va="center", fontsize=9.4, weight="bold", color=RED)
    ax3.text(7.55, 6.9,
             "stability not guaranteed;\n"
             "antipodal arrows possible\n"
             r"(e.g. $B_{\mathrm{anti}}$, $r = 1/2$)",
             ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.32)

    # Radius axis arrow
    ax3.annotate("", xy=(9.75, 5.25), xytext=(0.25, 5.25),
                 arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.5))
    ax3.text(0.3, 4.78, "smaller δ", ha="left", va="center", fontsize=8.8, weight="bold", color=TEAL)
    ax3.text(9.7, 4.78, "control radius δ", ha="right", va="center", fontsize=8.8, color=INK)

    # Bottom box: Separate local invariant (Quinn's index)
    ax3.add_patch(FancyBboxPatch((0.2, 0.45), 9.6, 3.45, boxstyle="round,pad=0.16",
                                 facecolor=LIGHT, edgecolor=GREY, lw=1.4))
    ax3.text(5.0, 3.35, r"Separate local obstruction: Quinn's index ($n \geq 5$)",
             ha="center", va="center", fontsize=9.0, weight="bold", color=INK)
    ax3.text(5.0, 1.8,
             r"ANR homology $n$-manifold: $I(X) \in 1 + 8\mathbb{Z}$, local:" + "\n"
             r"$I(U) = I(X)$ on open $U$,  $I($cover$) = I(X)$ (not multiplicative)." + "\n"
             r"$I = 1$ ⇔ manifold resolution.  BFMW ($n \geq 6$, $k \neq 0$): no manifold pts.",
             ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.4)

    fig.text(0.5, 0.028,
             "Panels 1–2: exact computations on $C_8$ and $C_{66}$.  Panel 3: schematic of Pedersen–Yamasaki stability and Quinn's local index.",
             ha="center", va="center", fontsize=9.6, color=GREY)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=180, facecolor="white")
    plt.close(fig)
    check(OUT.stat().st_size > 15000, f"Figure saved: {OUT.name} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    T, Tinv = example_a_circulant()
    A, P_plus = example_b_spectral_projection()
    example_c_circle_forms()
    make_figure(Tinv, P_plus)
