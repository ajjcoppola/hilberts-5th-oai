#!/usr/bin/env python3
"""circle_lens_spectrum.py -- Loop 2 (ii),(iii) for circle_lens_digest.md

(ii)  Free C_n-manifold: X = n-fold cyclic cover of B = CP^2 # (S^1 x S^3)
      (pi_1 B = Z -> C_n).  X = #_n CP^2 # (S^1 x S^3); H_2(X) = Z^n with the
      identity form, C_n permuting the n CP^2-summands regularly.
      Sign_G = regular representation, m(chi) = sigma(B) = 1 for every chi
      (uniform spectrum), sigma(X) = n = n sigma(X/G).
      Also: Gordon Lemma 1 (no invariant component => Sign(g)=0), and the
      Pardon-mirror: the invariant sublattice has self-pairings divisible by n.
(ii') ALGEBRA ALONE DOES NOT GIVE UNIFORMITY: a random G-invariant symmetric
      form on a FREE module Q[G]^r has non-uniform spectrum.  The vanishing
      Sign(g)=0 (g != 1) is geometric input (G-signature theorem / sheet-peeling),
      not a property of free modules.
(iii) Fourier picture: Sign(g) = 0 for g notin Q = p^k G  <=>  m is invariant
      under multiplication by the p^k-th roots of unity (rotation by 2pi/p^k)
      => p^k | sum m.  Exhaustive small search: no integer spectrum with
      total 1 or 2 is p^k-periodic.  Figure fig_spectrum_on_circle.png.
"""
import itertools, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures", "fig_spectrum_on_circle.png")

def perm_matrix(n, shift=1):
    P = np.zeros((n, n))
    for i in range(n):
        P[(i + shift) % n, i] = 1
    return P

def g_signatures(B, gens):
    """B: real symmetric invariant form on R^d; gens[r] = matrix of g^r.
    Returns Sign(g^r) = tr(g|H+) - tr(g|H-), computed by projecting onto the
    +/- eigenspaces of B (G-invariant decomposition since g is B-orthogonal
    and here also Euclidean-orthogonal)."""
    w, V = np.linalg.eigh(B)
    Pp = V[:, w > 1e-9] @ V[:, w > 1e-9].T
    Pm = V[:, w < -1e-9] @ V[:, w < -1e-9].T
    return np.array([np.trace(Pp @ g) - np.trace(Pm @ g) for g in gens])

def spectrum_from_signs(S):
    n = len(S)
    return np.array([sum(S[r] * np.exp(-2j * np.pi * j * r / n) for r in range(n)) / n
                     for j in range(n)])

def part_ii():
    print("=== (ii) free C_n on X = #_n CP^2 # S^1xS^3 : uniform spectrum ===")
    for n in [2, 3, 4, 5, 8, 9, 25, 27]:
        P = perm_matrix(n)
        gens = [np.linalg.matrix_power(P, r) for r in range(n)]
        B = np.eye(n)
        S = g_signatures(B, gens)
        m = spectrum_from_signs(S)
        assert abs(S[0] - n) < 1e-9 and np.allclose(S[1:], 0)
        assert np.allclose(m, 1)
        # Pardon mirror: invariant sublattice spanned by (1,...,1)
        h = np.ones(n)
        assert int(round(h @ B @ h)) % n == 0
        print(f" n={n:2d}: Sign(1)={S[0]:.0f}, Sign(g!=1)=0, m(chi)=1 for all chi;"
              f" invariant class h.h = {int(h@B@h)} = 0 mod n")
    # signature sigma(B)=s: H_2(X) = (Z^n)^{a} + (Z^n)^{b} with form I_a x I_n (+) -I_b x I_n
    for n, a, b in [(5, 3, 1), (8, 2, 2), (9, 4, 0)]:
        P = perm_matrix(n)
        G = [np.kron(np.eye(a + b), np.linalg.matrix_power(P, r)) for r in range(n)]
        B = np.kron(np.diag([1] * a + [-1] * b), np.eye(n))
        m = spectrum_from_signs(g_signatures(B, G))
        assert np.allclose(m, a - b)
        print(f" n={n}, sigma(X/G)={a-b}: m(chi) = {a-b} for all chi  (sigma(X) = {n*(a-b)})")
    # Gordon Lemma 1: g permutes components, no invariant component -> Sign(g)=0
    print(" Gordon Lemma 1 (sheets): Sign(g)=0 whenever g fixes no component -- verified above")

def part_ii_prime(rng):
    print("=== (ii') random invariant forms on free modules Q[C_n]^r: NOT uniform ===")
    for n, r in [(4, 1), (5, 2), (9, 1)]:
        P = perm_matrix(n)
        d = n * r
        # invariant symmetric form: sum_g g^T A g with A symmetric random
        A = rng.normal(size=(d, d)); A = A + A.T
        Gs = [np.kron(np.eye(r), np.linalg.matrix_power(P, s)) for s in range(n)]
        B = sum(g.T @ A @ g for g in Gs)
        S = g_signatures(B, Gs)
        m = np.round(spectrum_from_signs(S).real, 6)
        print(f" n={n}, r={r}: Sign(g^s) = {np.round(S,3)}  m = {m}")
    print(" => uniformity is NOT automatic for free modules; it is the geometric G-signature input.")

def periodic_spectra_exist(N, pk, total, bound=2):
    """Is there an integer vector m on Z/N (N = p^a), invariant under shift by
    N/pk (rotation by 2 pi/pk), entries in [-bound,bound], with sum = total?"""
    period = N // pk
    for base in itertools.product(range(-bound, bound + 1), repeat=period):
        if pk * sum(base) == total:
            return True
    return False

def part_iii():
    print("=== (iii) p^k-periodic spectra cannot have total 1 or 2 ===")
    for p, k, a in [(3, 1, 2), (5, 1, 2), (2, 2, 3), (2, 2, 4), (3, 1, 3), (2, 1, 3)]:
        N, pk = p ** a, p ** k
        # Fourier check: random m that is pk-periodic -> Sign vanishes off Q
        rng = np.random.default_rng(a * 100 + p)
        base = rng.integers(-3, 4, size=N // pk)
        m = np.tile(base, pk)
        S = np.array([sum(m[j] * np.exp(2j * np.pi * j * r / N) for j in range(N)) for r in range(N)])
        offQ = [r for r in range(N) if r % pk != 0]
        assert np.allclose(S[offQ], 0)
        assert sum(m) % pk == 0
        r1 = periodic_spectra_exist(N, pk, 1)
        r2 = periodic_spectra_exist(N, pk, 2)
        print(f" p={p},k={k},|G|={N}: periodic m => Sign=0 off Q (checked); "
              f"total=1 possible? {r1}; total=2 possible? {r2}")
        if pk > 2:
            assert not r1 and not r2
        else:
            assert r2 and not r1   # p=2,k=1: 2 | 2 -- the p=2 gate
    print(" (p=2,k=1 admits total 2: this is Gate 6, why k=2 is needed for sigma=2)")

def make_figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    p, a, k = 3, 2, 1
    N = p ** a
    ang = 2 * np.pi * np.arange(N) / N
    panels = [
        ("Connected-group behaviour\n(CP$^2$ with $C_{9}\\subset S^1$): $\\sigma=1$",
         np.array([1] + [0] * (N - 1)), "all mass on the trivial character"),
        ("Free finite action ($C_9$ free on $X$,\n$\\sigma(X/G)=1$): uniform, $\\sigma=9$",
         np.ones(N, dtype=int), "m($\\chi$)=$\\sigma$(X/G) for every $\\chi$"),
        ("What sheet-peeling forces:\ninvariant under rotation by $2\\pi/p^k$",
         np.tile(np.array([1, 0, -1]), 3), "total $=p^k\\cdot$(sum of one period)\n$\\in 3\\mathbb{Z}$, never 1 or 2"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(15, 5.6))
    for ax, (title, m, foot) in zip(axes, panels):
        t = np.linspace(0, 2 * np.pi, 400)
        ax.plot(np.cos(t), np.sin(t), color="0.75", lw=1.2, zorder=0)
        for j in range(N):
            x, y = np.cos(ang[j]), np.sin(ang[j])
            val = int(m[j])
            col = "#1f5fa8" if val > 0 else ("#b8322c" if val < 0 else "0.55")
            size = 120 + 260 * abs(val)
            ax.scatter([x], [y], s=size, color=col, zorder=2, edgecolor="k", lw=0.6)
            ax.text(1.28 * x, 1.28 * y, f"{val:+d}" if val else "0", ha="center",
                    va="center", fontsize=12, color=col if val else "0.35", weight="bold")
        if "rotation" in title:
            for c in range(p ** k):
                th = 2 * np.pi * c / p ** k
                ax.annotate("", xy=(0.55 * np.cos(th + 2 * np.pi / 3), 0.55 * np.sin(th + 2 * np.pi / 3)),
                            xytext=(0.55 * np.cos(th), 0.55 * np.sin(th)),
                            arrowprops=dict(arrowstyle="->", color="#6a3d9a", lw=1.4,
                                            connectionstyle="arc3,rad=0.35"))
            ax.text(0, 0, "rotate\nby $2\\pi/3$\n\n$\\sum m = %d$" % int(m.sum()), ha="center", va="center", fontsize=10, color="#6a3d9a")
        else:
            ax.text(0, 0, f"total\n$\\sum m = {int(m.sum())}$", ha="center", va="center", fontsize=12)
        ax.text(0, -1.72, foot, ha="center", va="top", fontsize=10.5)
        ax.set_title(title, fontsize=12)
        ax.set_xlim(-1.6, 1.6); ax.set_ylim(-2.15, 1.6)
        ax.set_aspect("equal"); ax.axis("off")
    fig.suptitle("Integer labels m($\\chi$) on the 9th roots of unity (characters of $C_9$, inside the Prüfer dual of $\\mathbb{Z}_3$):\n"
                 "the constraints 'total = 1 or 2' and 'rotation-invariant by $2\\pi/p^k$' are incompatible",
                 fontsize=12.5)
    fig.tight_layout(rect=[0, 0, 1, 0.90])
    os.makedirs(os.path.dirname(FIG), exist_ok=True)
    fig.savefig(FIG, dpi=150)
    print(f" figure written: {os.path.normpath(FIG)}")

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    part_ii(); part_ii_prime(rng); part_iii(); make_figure()
    print("ALL CHECKS PASSED")
