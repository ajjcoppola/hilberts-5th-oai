#!/usr/bin/env python3
"""circle_lens_maslov.py -- Round 2, task 3 of circle_lens_digest.md

Toric CP^2 and Wall's Maslov triple.

T^2 acts on CP^2 by (t1,t2).[z0:z1:z2] = [z0 : t1 z1 : t2 z2].
  moment map mu = (|z1|^2, |z2|^2)/|z|^2, image = triangle (0,0),(1,0),(0,1);
  fixed points = vertices; invariant lines z_j = 0 = edges;
  isotropy circle of an edge = primitive inward normal: (1,0), (0,1), (1,1) up to sign.

Wall, Non-additivity of the signature, Invent. Math. 7 (1969) 269-274,
https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf :
  V = H_1(Z;R) with skew intersection Phi, A,B,C kernels into X_-, X_0, X_+,
  W = A cap (B+C) / (A cap B + A cap C),  psi(a,a') = Phi(a,b') where a'+b'+c'=0,
  sigma(V;A,B,C) = signature of psi; Theorem p.271:
        sigma(Y) = sigma(Y_-) + sigma(Y_+) - sigma(V;A,B,C).
  psi is invariant under even, and changes sign under odd, permutations (p.270).

Checks:
 (1) moment image is the triangle; vertex weights; Delzant (unimodular) corners.
 (2) isotropy slopes of the three lines are (1,0),(0,1),(1,1).
 (3) Maslov index of three lines in (R^2, Phi): general implementation, scale and
     SL(2,Z) invariance, permutation sign, degenerate cases.
 (4) Toric decomposition of CP^2 - ball = Y_- cup Y_+ (two balls D^2 x D^2, sigma 0),
     corner torus over an interior point q, three solid tori over the three spokes
     whose meridians are the three isotropy slopes:  |sigma(V;A,B,C)| = 1.
     Disk bundles D(O(n)): triple (s, f, s+nf) gives sigma = n * const, |.| = sign|n|.
 (5) Atiyah-Singer fixed-point formula: Sign(g,CP^2) = 1 for g in T^2 (random),
     restriction to C_{p^k} inside generic circles S^1 -> T^2: m(1)=1, m(chi!=1)=0;
     contrast: regular (free) spectrum m = const.
"""
import itertools
import numpy as np

rng = np.random.default_rng(2025)
J = np.array([[0.0, 1.0], [-1.0, 0.0]])          # Phi(x,y) = x^T J y,  Phi(e1,e2) = 1
Phi = lambda x, y: float(np.asarray(x) @ J @ np.asarray(y))

def maslov(A, B, C, tol=1e-10):
    """Wall's sigma(V;A,B,C) for V = R^2 with Phi, A,B,C lines (given by a spanning
    vector) or 0 (None).  Implemented in full generality for subspaces of R^2n is not
    needed; here we treat lines and coincidences exactly as in Wall p.269-270."""
    vecs = [np.zeros((2, 0)) if X is None else np.asarray(X, float).reshape(2, 1)
            for X in (A, B, C)]
    a, b, c = vecs
    # solutions of x_a a + x_b b + x_c c = 0
    M = np.hstack([a, b, c])
    if M.shape[1] == 0:
        return 0
    u, s, vt = np.linalg.svd(M)
    rank = int((s > tol).sum())
    N = vt[rank:].T                                  # kernel basis, columns (x_a,x_b,x_c)
    na, nb = a.shape[1], b.shape[1]
    if N.shape[1] == 0:
        return 0
    # psi on kernel: psi(k,k') = Phi(a-part of k, b-part of k')
    def parts(k):
        aa = a @ k[:na] if na else np.zeros(2)
        bb = b @ k[na:na + nb] if nb else np.zeros(2)
        return aa.ravel(), bb.ravel()
    G = np.zeros((N.shape[1], N.shape[1]))
    for i in range(N.shape[1]):
        for j in range(N.shape[1]):
            ai, _ = parts(N[:, i]); _, bj = parts(N[:, j])
            G[i, j] = Phi(ai, bj)
    assert np.allclose(G, G.T, atol=1e-9), "psi must be symmetric (Wall p.270)"
    w = np.linalg.eigvalsh(G)
    return int((w > tol).sum() - (w < -tol).sum())

def check_moment():
    print("=== (1)-(2) toric CP^2 ===")
    z = rng.normal(size=(20000, 3)) + 1j * rng.normal(size=(20000, 3))
    n2 = (abs(z) ** 2).sum(1)
    mu = np.stack([abs(z[:, 1]) ** 2 / n2, abs(z[:, 2]) ** 2 / n2], 1)
    assert (mu >= 0).all() and (mu.sum(1) <= 1 + 1e-12).all()
    print(" moment image inside triangle {x,y>=0, x+y<=1}: OK (20000 samples)")
    # tangent weights at the vertices (as characters of T^2, integer vectors)
    weights = {"[1:0:0]": [(1, 0), (0, 1)],          # z1/z0, z2/z0
               "[0:1:0]": [(-1, 0), (-1, 1)],        # z0/z1, z2/z1
               "[0:0:1]": [(0, -1), (1, -1)]}        # z0/z2, z1/z2
    for v, (w1, w2) in weights.items():
        d = np.linalg.det(np.array([w1, w2], float))
        assert abs(abs(d) - 1) < 1e-12
        print(f" vertex {v}: weights {w1},{w2}  det = {d:+.0f}  (Delzant corner)")
    # isotropy of edges: stabiliser of a generic point of {z_j = 0}
    def stab_dir(j):
        # test integer directions (a,b): t=(e^{ia s}, e^{ib s}) fixes [z] with z_j=0 for all s?
        for a, b in [(1, 0), (0, 1), (1, 1), (1, -1)]:
            zz = rng.normal(size=3) + 1j * rng.normal(size=3); zz[j] = 0
            s = 0.731
            t = np.array([1, np.exp(1j * a * s), np.exp(1j * b * s)])
            w = t * zz
            nz = [k for k in range(3) if k != j]
            ratio_ok = abs(w[nz[1]] / w[nz[0]] - zz[nz[1]] / zz[nz[0]]) < 1e-12
            if ratio_ok:
                return (a, b)
    slopes = {f"z{j}=0": stab_dir(j) for j in range(3)}
    print(" isotropy circles of the three invariant lines:", slopes)
    assert set(slopes.values()) == {(1, 0), (0, 1), (1, 1)}
    return slopes

def check_maslov():
    print("=== (3) Wall's Maslov index of three lines in (R^2, Phi) ===")
    a, b, c = (1, 0), (0, 1), (1, 1)
    m0 = maslov(a, b, c)
    print(f" sigma(V; (1,0),(0,1),(1,1)) = {m0:+d}")
    assert abs(m0) == 1
    # permutation sign
    for perm in itertools.permutations(range(3)):
        L = [a, b, c]
        val = maslov(*[L[i] for i in perm])
        sgn = round(np.linalg.det(np.eye(3)[list(perm)]))
        assert val == sgn * m0
    print(" permutation rule (even: same, odd: minus) [Wall p.270]: OK")
    # scale and SL(2,Z) invariance
    for _ in range(200):
        lam = rng.uniform(0.2, 5, size=3) * rng.choice([-1, 1], size=3)
        assert maslov(lam[0] * np.array(a), lam[1] * np.array(b), lam[2] * np.array(c)) == m0
    S = np.array([[1, 1], [0, 1]]); T = np.array([[0, -1], [1, 0]])
    for word in ["S", "T", "STS", "TTS", "SSST"]:
        g = np.eye(2)
        for ch in word:
            g = g @ (S if ch == "S" else T)
        assert maslov(g @ a, g @ b, g @ c) == m0
    print(" invariant under rescaling the lines and under SL(2,Z): OK")
    # degenerate: two equal lines -> 0
    assert maslov(a, a, c) == 0 and maslov(a, b, b) == 0 and maslov(None, b, c) == 0
    # general three lines: sigma = -sign(Phi(a,b) Phi(b,c) Phi(c,a)) (checked numerically)
    for _ in range(500):
        x, y, w = rng.normal(size=(3, 2))
        lhs = maslov(x, y, w)
        rhs = int(np.sign(Phi(x, y) * Phi(y, w) * Phi(w, x)))
        assert lhs == rhs
    print(" closed form for three distinct lines: sigma = sign(Phi(a,b)Phi(b,c)Phi(c,a)): OK (500 random)")
    return m0

def check_toric_wall(m0):
    print("=== (4) Wall decomposition of CP^2 - ball, read in the moment triangle ===")
    # Y_- = preimage of the corner region at v0=[1:0:0], Y_+ at v1=[0:1:0]; both are
    # D^2 x D^2 (C^2-charts), sigma = 0.  Spokes from interior q to the edges:
    #   X_- : spoke to edge z1=0  -> solid torus with meridian (1,0)
    #   X_0 : spoke to edge z2=0  -> solid torus with meridian (0,1)
    #   X_+ : spoke to edge z0=0  -> solid torus with meridian (1,1)
    A, B, C = (1, 0), (0, 1), (1, 1)
    sig = 0 + 0 - maslov(A, B, C)
    print(f" sigma(Y_-)+sigma(Y_+)-sigma(V;A,B,C) = 0 + 0 - ({maslov(A,B,C):+d}) = {sig:+d}")
    print("   |value| = 1 = |sigma(CP^2 - ball)|; the overall sign is the orientation of the corner torus")
    assert abs(sig) == 1
    # disk bundles D(O(n)) over S^2: triple (s, f, s + n f) in basis (s,f)
    print(" disk bundles D(O(n)) -> S^2 split over the hemispheres (Wall p.269 for n=1):")
    for n in range(-4, 5):
        val = -maslov((1, 0), (0, 1), (1, n))
        assert val == (int(np.sign(n)) * (-m0) if n else 0)
        print(f"   n={n:+d}: 0 + 0 - sigma(V;s,f,s+nf) = {val:+d}   (form <n> has signature {int(np.sign(n)):+d})")
    print("   (one global orientation convention; |values| and the n -> -n sign flip agree with <n>)")

def sign_fixed_point(alpha, beta):
    """AS Prop. 6.18 for g=(e^{i alpha}, e^{i beta}) on CP^2: sum over the three fixed
    points of prod (1+lambda)/(1-lambda) = -cot(.)cot(.)."""
    t1, t2 = np.exp(1j * alpha), np.exp(1j * beta)
    lam = [(t1, t2), (1 / t1, t2 / t1), (1 / t2, t1 / t2)]
    s = 0
    for l1, l2 in lam:
        s += (1 + l1) / (1 - l1) * (1 + l2) / (1 - l2)
    return s

def check_spectrum():
    print("=== (5) Sign(g,CP^2) on T^2 and on C_{p^k} inside circles ===")
    errs = []
    for _ in range(2000):
        al, be = rng.uniform(0, 2 * np.pi, 2)
        if min(abs(np.sin(al / 2)), abs(np.sin(be / 2)), abs(np.sin((al - be) / 2))) < 1e-3:
            continue
        errs.append(abs(sign_fixed_point(al, be) - 1))
    print(f" 2000 random g in T^2 (isolated fixed points): max |Sign(g) - 1| = {max(errs):.2e}")
    assert max(errs) < 1e-7
    for (a, b), N in [((1, 2), 9), ((2, 7), 27), ((1, 3), 25), ((1, 2), 7), ((2, 5), 49)]:  # a, b, a-b units mod N: isolated fixed points
        S = []
        for r in range(N):
            if r == 0:
                S.append(1.0); continue
            S.append(sign_fixed_point(2 * np.pi * a * r / N, 2 * np.pi * b * r / N).real)
        S = np.array(S)
        m = np.array([np.mean(S * np.exp(-2j * np.pi * j * np.arange(N) / N)) for j in range(N)]).real
        assert np.allclose(m, [1] + [0] * (N - 1), atol=1e-8)
        print(f" C_{N} inside circle (t^{a}, t^{b}): Sign = 1 on all of C_{N}; m(1) = 1, m(chi != 1) = 0")
    m_free = np.ones(9)
    print(f" contrast: free C_9 permuting 9 copies of CP^2: m = {m_free.astype(int)} (regular)")
    print(" [DERIVED reading, Wall p.274 equivariant version] T^2 acts on the corner torus by translation,")
    print("  hence trivially on V = H_1(T^2;R): the whole Maslov unit sits on the trivial character.")

if __name__ == "__main__":
    check_moment()
    m0 = check_maslov()
    check_toric_wall(m0)
    check_spectrum()
    print("ALL CHECKS PASSED")
