#!/usr/bin/env python3
"""Corner holonomy and the chi-dependence of Wall's Maslov index (Round 3, circle_lens_geometer).

V = H_1(Sigma_1;C) + H_1(Sigma_2;C) = C^{2g} + C^{2g}, with the skew-Hermitian form
Phi(x, y) = x^T Omega conj(y), Omega = J (+) (-J)  (Sigma_2 carries the opposite orientation).
Lagrangians are graphs L(M) = {(x, M x)} with M = u * T, |u| = 1, T in Sp(2g, Z).
Wall (Invent. Math. 7 (1969) p.270): W = A cap (B+C) / (A cap B + A cap C),
psi(a, a') = Phi(a, b') where a' + b' + c' = 0.  We compute psi on the null space of
[A | B | C] (the radical contains the quotient part), check that it is Hermitian, and take
its signature.  numpy only; exits 0 iff all checks pass.

Models:
  S  scalar phases:   T_J = I,  u_A = 1, u_B = chi(g_B), u_C = chi(g_C).
  D  Dehn-twisted:    g = 1, T_A = I, T_B = t (Dehn twist), T_C = given, same phases.
  Z  closing up:      mapping torus of T with flat line twist chi(h): Meyer-type check that
                      the sum of corner terms over a closed nerve depends on chi only through
                      a telescoping (coboundary) term -> see digest.
"""
import itertools
import sys

import numpy as np

TOL = 1e-8
FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)


def J(g):
    j = np.zeros((2 * g, 2 * g))
    for k in range(g):
        j[k, g + k] = 1.0
        j[g + k, k] = -1.0
    return j


def omega(g):
    z = np.zeros((2 * g, 2 * g))
    return np.block([[J(g), z], [z, -J(g)]])


def Phi(Om, x, y):
    return x.T @ Om @ np.conj(y)


def graph(M):
    n = M.shape[0]
    return np.vstack([np.eye(n), M]).astype(complex)


def null_space(Mat, tol=TOL):
    u, s, vh = np.linalg.svd(Mat)
    rank = int((s > tol * max(1.0, s.max() if s.size else 1.0)).sum())
    return np.conj(vh[rank:]).T


def wall(Om, A, B, C):
    """Signature of Wall's form for Lagrangian column-spans A, B, C."""
    for L in (A, B, C):
        check(np.abs(Phi(Om, L, L)).max() < 1e-9, "not Lagrangian")
    N = null_space(np.hstack([A, B, C]))
    if N.shape[1] == 0:
        return 0
    ka, kb = A.shape[1], B.shape[1]
    a = A @ N[:ka]
    b = B @ N[ka:ka + kb]
    G = Phi(Om, a, b)  # G[k, l] = Phi(a_k, b_l)
    # sesquilinear in second slot; psi(a_k, a_l) Hermitian?
    herm_err = np.abs(G - np.conj(G.T)).max()
    check(herm_err < 1e-8, f"Wall form not Hermitian (err {herm_err:.2e})")
    ev = np.linalg.eigvalsh((G + np.conj(G.T)) / 2)
    sc = max(1.0, np.abs(ev).max())
    return int((ev > 1e-7 * sc).sum() - (ev < -1e-7 * sc).sum())


def cyc(u, v, w):
    """Cyclic-order sign of three points on the unit circle (0 if two coincide)."""
    pts = [u, v, w]
    if min(abs(pts[i] - pts[j]) for i, j in [(0, 1), (1, 2), (0, 2)]) < 1e-9:
        return 0
    ang = [np.angle(p) % (2 * np.pi) for p in pts]
    # positive iff going counterclockwise u -> v -> w
    d1 = (ang[1] - ang[0]) % (2 * np.pi)
    d2 = (ang[2] - ang[0]) % (2 * np.pi)
    return 1 if d1 < d2 else -1


# ---------------------------------------------------------------- sanity: Wall's 2-dim example
def sanity_real_lines():
    Om = J(1)
    rng = np.random.default_rng(0)
    signs = set()
    for _ in range(300):
        a, b, c = (rng.normal(size=(2, 1)).astype(complex) for _ in range(3))
        s = wall(Om, a, b, c)
        phi = lambda x, y: (x.T @ Om @ y).real.item()
        closed = int(np.sign(phi(a.real, b.real) * phi(b.real, c.real) * phi(c.real, a.real)))
        check(abs(s) == 1, "three distinct lines must give |sigma| = 1")
        signs.add(s * closed)
        check(wall(Om, b, a, c) == -s, "odd permutation must negate")
        check(wall(Om, b, c, a) == s, "even permutation must preserve")
    check(len(signs) == 1, "closed form sign(Phi Phi Phi) up to one global sign")
    # CP^2 corner triple (1,0),(0,1),(1,1)
    s = wall(Om, np.array([[1], [0]], complex), np.array([[0], [1]], complex), np.array([[1], [1]], complex))
    check(abs(s) == 1, "CP2 triple has |sigma| = 1")
    print(f"sanity: random real line triples OK; global convention sign = {signs.pop():+d}; CP2 triple -> {s:+d}")


# ---------------------------------------------------------------- model S: scalar phases
def model_S():
    print("\nModel S (cylinder fillings, scalar phases): Maslov index of graphs of u_J * I")
    allzero = True
    for g in (1, 2):
        Om = omega(g)
        I = np.eye(2 * g)
        for m in (3, 5, 7):
            z = np.exp(2j * np.pi / m)
            rows = []
            for gB, gC in itertools.product(range(m), repeat=2):
                vals = []
                for k in range(m):  # chi_k(h) = z^{k h}
                    uB, uC = z ** (k * gB), z ** (k * gC)
                    s = wall(Om, graph(I), graph(uB * I), graph(uC * I))
                    vals.append(s)
                    allzero &= (s == 0)
                rows.append((gB, gC, vals))
            if g == 1:
                print(f"  g=1 m={m}: (g_B,g_C) -> [sigma_chi_k for k=0..{m-1}]")
                for gB, gC, vals in rows[: 2 * m]:
                    print(f"    ({gB},{gC}) {vals}")
                print("    ... (all", m * m, "pairs computed)")
    check(allzero, "model S should vanish identically")
    # direct reason: psi = lambda * (x^T J conj y), lambda imaginary, i*J has signature (g,g)
    print("  model S: identically 0 for g = 1, 2 and m = 3, 5, 7  [COMPUTED]")


# ---------------------------------------------------------------- model D: twisted graphs, g = 1
T_I = np.eye(2)
T_t = np.array([[1.0, 1.0], [0.0, 1.0]])      # Dehn twist
T_s = np.array([[1.0, 0.0], [-1.0, 1.0]])     # other Dehn twist
T_S = np.array([[0.0, -1.0], [1.0, 0.0]])     # order 4
T_R = np.array([[0.0, -1.0], [1.0, 1.0]])     # order 6


def model_D():
    print("\nModel D (g = 1, mapping-cylinder fillings T_A = I, T_B, T_C; phases chi(g_B), chi(g_C))")
    Om = omega(1)
    found = None
    configs = [("I", T_I, "t", T_t), ("t", T_t, "t^2", T_t @ T_t), ("t", T_t, "s", T_s),
               ("t", T_t, "t^-1", np.linalg.inv(T_t)), ("S", T_S, "S^2", T_S @ T_S), ("R", T_R, "R^2", T_R @ T_R)]
    results = {}
    for m in (3, 5, 7):
        z = np.exp(2j * np.pi / m)
        print(f"  m = {m}:  rows (T_B, T_C, g_B, g_C): sigma_chi_k, k = 0..{m-1}")
        for nB, TB, nC, TC in configs:
            for gB, gC in [(0, 0), (1, 0), (0, 1), (1, 1), (1, 2), (2, 1)]:
                vals = [wall(Om, graph(T_I), graph(z ** (k * gB) * TB), graph(z ** (k * gC) * TC)) for k in range(m)]
                results[(m, nB, nC, gB, gC)] = vals
                tag = "" if len(set(vals)) == 1 else "   <- chi-dependent"
                print(f"    ({nB:>3},{nC:>4},{gB},{gC}) {vals}{tag}")
                if len(set(vals)) > 1 and found is None:
                    found = (m, nB, nC, gB, gC, vals)
    return found, results


# ---------------------------------------------------------------- the scalar-phase reason, symbolically
def lambda_check():
    """For A = Delta, B = graph(u), C = graph(v): psi(x, y) = lam * x^T J conj(y) with lam purely imaginary."""
    rng = np.random.default_rng(1)
    for _ in range(200):
        u, v = np.exp(2j * np.pi * rng.random(2))
        lam = -(1 - np.conj(u)) * np.conj(-(1 - v) / (u - v))
        check(abs(lam.real) < 1e-9, "lambda must be purely imaginary")
    print("  lambda = -(1 - conj u) conj((v - 1)/(u - v)) is purely imaginary (200 samples) [COMPUTED]")


def lemma_phase_absorb():
    """Scalar phases can be absorbed: diag(1, u) is unitary AND preserves Omega-form;
    so Wall(I, uT, vS) = Wall(Delta, graph(uT), graph(vS)) and conjugating both factors by
    a common unitary scalar changes nothing. Check: Wall(uT_A, uT_B, uT_C) = Wall(T_A, T_B, T_C)."""
    Om = omega(1)
    rng = np.random.default_rng(2)
    mats = [T_I, T_t, T_s, T_S, T_R, T_t @ T_s, T_s @ T_t @ T_t]
    for _ in range(100):
        TA, TB, TC = (mats[i] for i in rng.integers(0, len(mats), 3))
        u = np.exp(2j * np.pi * rng.random())
        a = wall(Om, graph(TA), graph(TB), graph(TC))
        b = wall(Om, graph(u * TA), graph(u * TB), graph(u * TC))
        check(a == b, "common phase must not matter")
    print("  a common phase u on all three fillings never changes the index (100 samples) [COMPUTED]")


# ---------------------------------------------------------------- model Z: closing up
def model_Z():
    """Closing a corner nerve: the triangle of fillings A -> B -> C -> A.
    For a circle of corners, the relative phases are u_AB = chi(e_B e_A^-1) etc.; the cocycle
    condition is e_AB e_BC e_CA = holonomy h of the cover around the triple point.
    Test: for h = 0 (cover trivial near the corner) the chi-dependence is removable by the
    common-phase lemma; for h != 0 it is not, and we tabulate the defect sigma_chi - sigma_1."""
    Om = omega(1)
    print("\nModel Z (phases written as u_A = chi(e_A), u_B = chi(e_B), u_C = chi(e_C))")
    for m in (3, 5, 7):
        z = np.exp(2j * np.pi / m)
        rows = []
        for eA, eB, eC in [(0, 0, 0), (1, 1, 1), (2, 2, 2), (0, 1, 2), (1, 0, 2)]:
            vals = [wall(Om, graph(z ** (k * eA) * T_I), graph(z ** (k * eB) * T_t), graph(z ** (k * eC) * T_t @ T_t))
                    for k in range(m)]
            rows.append(((eA, eB, eC), vals))
        same = all(r[1] == rows[0][1] for r in rows[:3])
        check(same, "equal names (e_A=e_B=e_C) must reproduce the untwisted value for every chi")
        print(f"  m={m}: " + "; ".join(f"e={e} {v}" for e, v in rows))


# ---------------------------------------------------------------- closing up: Meyer-type cocycle
def meyer_closing():
    """c_chi(a, b) := Wall(Delta, graph(a), graph(a b)) on the finite group G' = C_m x <R> (R of order 6),
    a = chi(h) R^j acting on H_1(T^2; C).  Check: (i) 2-cocycle identity; (ii) the chi-dependent part
    d = c_chi - c_1 is the coboundary of phi(a) = (1/|G'|) sum_b d(a, b), with phi(a^-1) = -phi(a), so
    around any closed nerve (every edge used twice with opposite orientations) the phi-terms cancel."""
    print("\nClosing up: c_chi(a,b) = Wall(Delta, graph(a), graph(ab)) on C_m x <R>")
    Om = omega(1)
    Rp = [np.linalg.matrix_power(T_R, j) for j in range(6)]
    for m in (3, 5, 7):
        z = np.exp(2j * np.pi / m)
        els = [(h, j) for h in range(m) for j in range(6)]
        mul = lambda x, y: ((x[0] + y[0]) % m, (x[1] + y[1]) % 6)
        inv = lambda x: ((-x[0]) % m, (-x[1]) % 6)
        def mat(x, k):
            return z ** (k * x[0]) * Rp[x[1]]
        tables = {}
        for k in range(m):
            c = {(a, b): wall(Om, graph(np.eye(2)), graph(mat(a, k)), graph(mat(mul(a, b), k))) for a in els for b in els}
            # cocycle identity in the normalisation c(a,b) + c(ab,x) = c(a,bx) + c(b,x)
            rng = np.random.default_rng(k)
            for _ in range(300):
                a, b, x = (els[i] for i in rng.integers(0, len(els), 3))
                check(c[(a, b)] + c[(mul(a, b), x)] == c[(a, mul(b, x))] + c[(b, x)], f"cocycle identity m={m} k={k}")
            tables[k] = c
        phis = {}
        for k in range(1, m):
            d = {key: tables[k][key] - tables[0][key] for key in tables[0]}
            phi = {a: sum(d[(a, b)] for b in els) / len(els) for a in els}
            ok = all(abs(d[(a, b)] - (phi[a] + phi[b] - phi[mul(a, b)])) < 1e-9 for a in els for b in els)
            check(ok, f"d_chi is the coboundary of phi (m={m}, k={k})")
            check(all(abs(phi[a] + phi[inv(a)]) < 1e-9 for a in els), "phi odd under inversion")
            phis[k] = phi
        nz = sum(1 for k in phis for a in els if abs(phis[k][a]) > 1e-9)
        sample = {a: round(phis[1][a], 4) for a in [(0, 1), (1, 0), (1, 1), (1, 3)]}
        print(f"  m={m}: cocycle OK, d_chi = delta(phi_chi) OK for all chi != 1; phi_chi nonzero on {nz} (chi, a) pairs;"
              f" phi_chi1 sample {sample}")


def main():
    sanity_real_lines()
    model_S()
    lambda_check()
    lemma_phase_absorb()
    found, _ = model_D()
    check(found is not None, "expected a chi-dependent twisted example")
    if found:
        m, nB, nC, gB, gC, vals = found
        print(f"\nfirst chi-dependent example: m={m}, T_B={nB}, T_C={nC}, g_B={gB}, g_C={gC}: {vals}")
    model_Z()
    meyer_closing()
    if FAIL:
        print(f"\n{len(FAIL)} CHECKS FAILED")
        sys.exit(1)
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
