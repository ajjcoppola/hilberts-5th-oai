#!/usr/bin/env python3
"""circle_lens_gsig.py -- Loop 2 (i) and Loop 1 (e) checks for circle_lens_digest.md

(A) Sign(g, CP^2) = 1 for every element g of the linear circle action
    (z0:z1:z2) -> (z0 : t^a z1 : t^b z2), computed ONLY from the Atiyah-Singer
    fixed-point formula (AS III Thm 6.12 / Prop 6.18; Gordon Thm 2):
        isolated point, rotation angles al, be :  -cot(al/2) cot(be/2)
        fixed surface F, normal angle psi       :  (F.F) csc^2(psi/2)
    For CP^2 the fixed components are projectivised eigenspaces; a fixed line
    has F.F = +1.
(B) Character multiplicities m(chi) for C_{p^a} subset S^1 acting on CP^2:
    m(trivial) = 1, all others 0.
(C) Lens-space defect (AS III Thm 7.4, p.589-590): free C_n on S^3 with
    weights (1,q).  sigma(g,S^3) computed from the ball D^4 (one fixed point),
    and, for q=1, independently from the disk bundle D(O(-1)) (fixed 2-sphere,
    self-intersection -1, Sign(g,Y) = -1).  The two must agree (Thm 7.4).
(D) Integrality obstruction: if the free C_n-action on S^3 bounded a FREE
    C_n-manifold W, then Sign(g,W) = -sigma(g,S^3) for g != 1 and all
    multiplicities m_W(chi) = (1/n) sum_g Sign(g,W) conj(chi(g)) would be
    integers for some integer sigma(W).  We test this and find the least N
    for which N copies of S^3 could bound (Conner-Floyd: N X bounds, AS III
    p.590 Remark 1).
"""
import itertools, math, cmath
from fractions import Fraction
import numpy as np

TOL = 1e-9

def cot(x):
    return math.cos(x) / math.sin(x)

def csc2(x):
    return 1.0 / math.sin(x) ** 2

def sign_cp2_fixed_point_formula(weights, theta):
    """Sign(g,CP^2) for g = diag(e^{i w0 th}, e^{i w1 th}, e^{i w2 th}).
    Fixed components = P(eigenspace).  Returns (value, description)."""
    ev = [cmath.exp(1j * w * theta) for w in weights]
    # group coordinates with equal eigenvalue
    groups = []
    for i, e in enumerate(ev):
        for gr in groups:
            if abs(ev[gr[0]] - e) < 1e-12:
                gr.append(i); break
        else:
            groups.append([i])
    total, desc = 0.0, []
    for gr in groups:
        d = len(gr) - 1           # complex dim of the fixed component
        if d == 2:                # g = identity on CP^2
            return 1.0, "g acts trivially; Sign = sigma(CP^2) = 1"
        others = [j for j in range(3) if j not in gr]
        i0 = gr[0]
        # tangent/normal rotation angles at the component: weight differences
        angs = [(weights[j] - weights[i0]) * theta for j in others]
        if d == 0:
            c = -cot(angs[0] / 2) * cot(angs[1] / 2)
            desc.append(f"pt  angles=({angs[0]:.3f},{angs[1]:.3f}) -> {c:+.6f}")
        else:                     # fixed line, self-intersection +1
            c = 1.0 * csc2(angs[0] / 2)
            desc.append(f"line normal angle={angs[0]:.3f} -> {c:+.6f}")
        total += c
    return total, "; ".join(desc)

def part_A(rng):
    print("=== (A) Sign(g,CP^2) from the fixed-point formula ===")
    worst = 0.0
    for weights in [(0, 1, 1), (0, 1, 2), (0, 1, 3), (0, 2, 5), (0, 1, -1)]:
        for _ in range(200):
            th = rng.uniform(0.01, 2 * math.pi - 0.01)
            v, _d = sign_cp2_fixed_point_formula(weights, th)
            worst = max(worst, abs(v - 1))
        th = 2 * math.pi / 7 * 3
        v, d = sign_cp2_fixed_point_formula(weights, th)
        print(f" weights {weights}, theta=6pi/7: Sign = {v:.12f}   [{d}]")
    print(f" max |Sign(g)-1| over 1000 random g: {worst:.2e}")
    assert worst < 1e-8
    # explicit seed identity  csc^2 - cot^2 = 1
    th = 1.234
    print(f" seed S4 identity csc^2(t/2) - cot^2(t/2) = {csc2(th/2) - cot(th/2)**2:.15f}")

def part_B():
    print("=== (B) multiplicities m(chi) for C_{p^a} in S^1 on CP^2 ===")
    for p, a in [(2, 3), (3, 2), (5, 2), (7, 1)]:
        n = p ** a
        for weights in [(0, 1, 1), (0, 1, 2)]:
            S = []
            for r in range(n):
                th = 2 * math.pi * r / n
                v, _ = sign_cp2_fixed_point_formula(weights, th) if r else (1.0, "")
                S.append(v)
            m = [sum(S[r] * cmath.exp(-2j * math.pi * j * r / n) for r in range(n)) / n
                 for j in range(n)]
            mr = [round(x.real) for x in m]
            assert all(abs(x - y) < 1e-8 for x, y in zip(m, mr))
            print(f" p^a={n:3d} weights={weights}: m(chi_0)={mr[0]}, "
                  f"sum_(j>0)|m(chi_j)| = {sum(abs(x) for x in mr[1:])}, total sigma={sum(mr)}")
            assert mr[0] == 1 and sum(abs(x) for x in mr[1:]) == 0

def lens_defect_ball(n, q, r):
    """sigma(g^r, S^3) with C_n acting by (z1,z2)->(z z1, z^q z2), via Y=D^4."""
    t1, t2 = 2 * math.pi * r / n, 2 * math.pi * q * r / n
    return -cot(t1 / 2) * cot(t2 / 2) - 0.0   # L(g,Y) - Sign(g,Y), Sign(g,D^4)=0

def lens_defect_diskbundle(n, r):
    """q=1 only: Y = D(O(-1)) -> S^2, C_n rotating fibres; fixed set = zero
    section, F.F = -1, Sign(g,Y) = sigma(Y) = -1 (g acts trivially on H_2)."""
    psi = 2 * math.pi * r / n
    return (-1) * csc2(psi / 2) - (-1)

def part_C():
    print("=== (C) AS sigma-invariant of free C_n on S^3: ball vs disk bundle ===")
    worst = 0.0
    for n in range(2, 40):
        for r in range(1, n):
            a, b = lens_defect_ball(n, 1, r), lens_defect_diskbundle(n, r)
            worst = max(worst, abs(a - b))
    print(f" max |ball - diskbundle| over n<40: {worst:.2e}  (Thm 7.4 independence)")
    assert worst < 1e-8
    for n in [3, 4, 5, 8, 9]:
        vals = [lens_defect_ball(n, 1, r) for r in range(1, n)]
        s = sum(vals)
        print(f" n={n}: sum_r sigma(g^r,S^3) = {s:.6f}  ;  -(n-1)(n-2)/3 = {-(n-1)*(n-2)/3:.6f}")
        assert abs(s + (n - 1) * (n - 2) / 3) < 1e-8

def multiplicities_if_free_bound(n, q, sigmaW, copies=1):
    """m_W(chi_j) for a hypothetical free W with dW = copies x (S^3, C_n)."""
    S = [sigmaW] + [-copies * lens_defect_ball(n, q, r) for r in range(1, n)]
    return [sum(S[r] * cmath.exp(-2j * math.pi * j * r / n) for r in range(n)) / n
            for j in range(n)]

def is_int_vec(v):
    return all(abs(x.imag) < 1e-7 and abs(x.real - round(x.real)) < 1e-7 for x in v)

def part_D():
    print("=== (D) integrality obstruction: can N copies of (S^3,C_n) bound freely? ===")
    for n, q in [(2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (7, 1), (7, 3), (8, 1), (9, 1), (9, 2)]:
        found = None
        for N in range(1, 4 * n + 1):
            for sW in range(-6 * n * N, 6 * n * N + 1):
                if is_int_vec(multiplicities_if_free_bound(n, q, sW, N)):
                    found = (N, sW); break
            if found: break
        print(f" n={n}, q={q}: least N with integral spectrum = {found[0]} "
              f"(sigma(W)={found[1]})")
        if n > 2:
            assert found[0] > 1, "single lens sphere should not bound freely"

if __name__ == "__main__":
    rng = np.random.default_rng(20261225)
    part_A(rng); part_B(); part_C(); part_D()
    print("ALL CHECKS PASSED")
