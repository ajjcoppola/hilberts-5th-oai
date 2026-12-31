#!/usr/bin/env python3
"""circle_lens_tower.py -- Loop 2 (iv) and Loop 3 checks for circle_lens_digest.md

(iv) s = 1 degree toy (seed S5).  C_n acts freely on S^1 by rotation.  Every
     C_n-invariant map f: S^1 -> S^1 factors through S^1/C_n, so deg f in nZ;
     an invariant map can never have degree 1.  Checked by numerical winding
     numbers of random invariant trigonometric maps.  Same for the "Euclidean
     core": invariant map from p^k permuted disks to D^2, local degrees add.

(T1) Bredon-Raymond-Williams direct system (Trans. AMS 99 (1961), Sec. 1):
     H^{2r}(L_j;Z) = Z/p^j  (L_j = S^{2n+1}/C_{p^j}),  g_{j+1}^* = multiplication
     by p^r on H^{2r}.  Direct limit: H^2 = Z[1/p]/Z, H^{2r} = 0 for r >= 2.
     We compute the limit by tracking the image of the generator.

(T2) DERIVED in the digest: on Y = M/Z_p let z_i = c_1(E_i -> Y) be the Euler
     class of the circle bundle E_i = X_i x_{G_i} S^1.  Then p^i z_i = 0 and
     z_k = p^{i-k} z_i, hence z_k^2 = p^{2(i-k)} z_i^2 = p^{i-2k} (p^i z_i) z_i = 0
     once i >= 2k.  Toy check: in the truncated lens model H^*(L_i) =
     Z[z]/(p^i z, z^{n+1}) the pulled back z_k = p^{i-k} z squares to 0 iff i >= 2k.

(T3) Lens-disk tower: D_j = D(O(-p^j) -> CP^1), boundary L(p^j,1) (Orlik-Raymond
     3.9), intersection form <-p^j>, |sigma| = 1 for all j.  The pullback map
     D_j -> D_{j-1} covering the degree-p map CP^1 -> CP^1 has degree p, and
     forms/linking forms scale by the degree: (f_* x).(f_* x) = p^2 (-p^{j-1})
     = p (x.x); linking lambda_j(g^*a, g^*a) = p lambda_{j-1}(a,a) in Q/Z.
     Signature stays 1 at every level: degree-p maps that are NOT coverings.
"""
import math
from fractions import Fraction
import numpy as np

def winding(fvals):
    ang = np.unwrap(np.angle(fvals))
    return (ang[-1] - ang[0]) / (2 * np.pi)

def part_iv(rng):
    print("=== (iv) s=1 degree toy: invariant maps S^1 -> S^1 under free C_n ===")
    t = np.linspace(0, 2 * np.pi, 20001)
    for n in [2, 3, 4, 5, 9]:
        degs = []
        for _ in range(40):
            # random map h: S^1 -> C\{0} of random degree d, then f(z) = h(z^n)
            d = int(rng.integers(-3, 4))
            coeffs = rng.normal(size=5) * 0.15
            w = np.exp(1j * n * t)                    # z^n
            h = w ** d * np.exp(sum(c * np.cos((m + 1) * n * t + m) for m, c in enumerate(coeffs)) * 1j) \
                * (1.2 + 0.3 * np.cos(n * t))
            # make sure invariance f(e^{2 pi i/n} z) = f(z) holds
            degs.append(round(winding(h)))
            assert abs(winding(h) - round(winding(h))) < 1e-6
        assert all(dg % n == 0 for dg in degs)
        print(f" n={n}: degrees of 40 random C_n-invariant maps: {sorted(set(degs))}  (all in {n}Z)")
    # Euclidean core: p^k disks permuted cyclically, F invariant => total degree = p^k * local
    for pk in [3, 4, 5]:
        local = int(rng.integers(-2, 3)) or 1
        print(f" p^k={pk}: invariant F on {pk} permuted disks, local degree {local} => total {pk*local} != 1")

def part_T1():
    print("=== (T1) BRW direct limit H^{2r}(BZ_p) from lens spaces ===")
    p = 3
    for r in [1, 2, 3]:
        # class 1 in H^{2r}(L_j)=Z/p^j ; after m steps it is p^{r m} in Z/p^{j+m}
        j = 4
        survives = all((p ** (r * m)) % (p ** (j + m)) != 0 for m in range(0, 60))
        dies_at = next((m for m in range(0, 200) if (p ** (r * m)) % (p ** (j + m)) == 0), None)
        print(f" r={r}: generator of H^{2*r}(L_{j}) survives forever? {survives}; dies after {dies_at} steps")
        if r == 1:
            assert survives
        else:
            assert dies_at is not None
    print(" => H^2(BZ_p) = Z[1/p]/Z (the class 1/p^j), H^{2r}(BZ_p) = 0 for r>=2  [BRW Thm 1]")

def part_T2():
    print("=== (T2) z_k^2 = 0 once i >= 2k (Euler classes of the circle-bundle tower) ===")
    for p in [2, 3, 5]:
        for k in [1, 2]:
            for i in range(k, 3 * k + 3):
                # z_k = p^{i-k} z ; z^2 generates Z/p^i in H^4 of the truncated lens model
                coeff = (p ** (i - k)) ** 2 % (p ** i)
                zero = coeff == 0
                assert zero == (i >= 2 * k)
            print(f" p={p}, k={k}: z_k^2 = 0 in H^4 exactly for i >= {2*k}  (checked i={k}..{3*k+2})")

def part_T3():
    print("=== (T3) lens-disk tower D_j = D(O(-p^j)), boundary L(p^j,1) ===")
    p = 3
    for j in range(1, 6):
        form_j = -p ** j
        form_jm1 = -p ** (j - 1)
        sig = int(math.copysign(1, form_j))
        # f_*[S_j] = p [S_{j-1}] (base map degree p); (f_* x)^2 = p^2 form_{j-1}
        lhs = p ** 2 * form_jm1
        rhs = p * form_j
        assert lhs == rhs
        lam_j = Fraction(1, form_j) % 1          # linking form on Z/p^j, generator
        lam_jm1 = Fraction(1, form_jm1) % 1
        # g^* : H^2(L_{j-1}) -> H^2(L_j) is multiplication by p: lambda_j(p,p) = p^2 lambda_j(1,1)
        assert (p * p * lam_j) % 1 == (p * lam_jm1) % 1
        print(f" j={j}: form <{form_j}>, sigma={sig}, det={form_j}; degree-p map: "
              f"(f_*x)^2={lhs} = p*(x.x); linking 1/{form_j} mod 1 = {lam_j}, "
              f"pullback scales linking by p: OK")
    print(" => |sigma| = 1 at every level, discriminant p^j grows, maps have degree p (branched/pullback, not coverings)")

if __name__ == "__main__":
    rng = np.random.default_rng(1225)
    part_iv(rng); part_T1(); part_T2(); part_T3()
    print("ALL CHECKS PASSED")
