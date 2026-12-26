# Area 05. Controlled topology and generalised manifolds

## The one picture

Draw a matrix over a metric space by placing each basis vector at a point of the space and drawing
an arrow from point j to point i whenever entry (i, j) is nonzero. The matrix is epsilon-controlled
when every arrow has length at most epsilon. For a quadratic or symmetric form, short arrows on the
form alone are not enough: control must hold for the form, its inverse, and all chain homotopies in
the duality package, not only for the mesh of a triangulation. Squeezing concerns representatives
of controlled cobordism classes under stability hypotheses. Quinn's index is a separate local
obstruction to a manifold resolution, not the entire zero-radius limit or a test of being locally
Euclidean.

![Controlled algebra: short arrows, non-local inverses and signs, and the squeezing threshold](../figures/fig_area05_controlled_topology.png)

Label: Panels 1 and 2 are exact drawings from `endgame-geometry/checks/area05_controlled_topology.py`;
Panel 3 is a schematic.

## Worked examples

All numerical checks below are reproduced by running
`python3 -B endgame-geometry/checks/area05_controlled_topology.py` [COMPUTED].

### (a) A banded matrix whose inverse is not banded

Picture a line of integer sites Z with a shift S sending site j to j + 1. The operator
T = I - S/2 on l^2(Z) has only arrows of length 0 and 1 (bandwidth 1). Its inverse is the
geometric series T^(-1) = sum_{k >= 0} 2^(-k) S^k, which sends site 0 to every site k >= 0 with
weight 2^(-k) > 0. The inverse has arrows of every length and is not banded.

Now wrap the line into a finite 8-cycle C_8 of circumference 1 (spacing 1/8) with cyclic shift S_8.
Set T_8 = I - S_8/2. Every arrow of T_8 has cyclic distance at most 1/8 (cyclic bandwidth 1).
Because S_8^8 = I, we have (I - S_8/2)(sum_{k=0}^{7} 2^(-k) S_8^k) = (1 - 2^(-8)) I = (255/256) I,
so

(T_8^(-1))_{i,j} = (256/255) * 2^(-((i - j) mod 8)).

The first column of 255 * T_8^(-1) is [256, 128, 64, 32, 16, 8, 4, 2]. Every entry is nonzero, so
T_8^(-1) has cyclic bandwidth 4 (radius 1/2, the maximum on C_8; Panel 1).

Even controlling both a form and its inverse is not enough to keep the spectral sign local. In
`endgame-geometry/checks/models.py` ("counterexample: cyclic bands [7, 7], shift 8, trace 4") and
`endgame-geometry/figures/fig_locality_trace.png`, a 16-by-16 symmetric form B on C_16 and its
inverse B^(-1) both have cyclic bandwidth 7 and therefore vanish on the half-turn shift g = S_16^8,
giving tr(g B) = tr(g B^(-1)) = 0, yet the spectral sign sgn(B) puts nonzero entries on the shift 8
and has tr(g sgn(B)) = 4 [COMPUTED].

### (b) A banded symmetric matrix whose positive spectral projection has long range

Picture the 66-cycle C_66 with its nearest-neighbour adjacency matrix A = S_66 + S_66^T. Every
arrow of A has cyclic distance 1 (bandwidth 1). Its eigenvalues are lambda_k = 2 cos(2 pi k / 66)
for k = 0, ..., 65. Because 4 does not divide 66, zero is not an eigenvalue
(min |lambda_k| = 2 sin(pi/66) = 0.0952), so A is invertible with 33 positive and 33 negative
eigenvalues.

Let P_+ = (I + sgn(A))/2 be the orthogonal projection onto the positive eigenspace. Because P_+ is
a step function of A with a jump at 0, its Fourier series is a Dirichlet kernel with exact entry
|(P_+)_{0,d}| = 1 / (66 sin(pi d / 66)) for every odd cyclic distance d (and 0 for even d > 0).
Measured values from the script [COMPUTED]:

| Cyclic distance d | \|A_{0,d}\| | \|(P_+)_{0,d}\| | 1 / (pi d) | Ratio |
|---:|---:|---:|---:|---:|
| 1 | 1.00000 | 0.31843 | 0.31831 | 1.000 |
| 3 | 0.00000 | 0.10646 | 0.10610 | 1.003 |
| 5 | 0.00000 | 0.06427 | 0.06366 | 1.010 |
| 9 | 0.00000 | 0.03647 | 0.03537 | 1.031 |
| 15 | 0.00000 | 0.02314 | 0.02122 | 1.090 |
| 25 | 0.00000 | 0.01632 | 0.01273 | 1.282 |
| 33 (antipode) | 0.00000 | 0.01515 | 0.00965 | 1.571 |

The matrix A stops at d = 1, while P_+ decays only as 1/(pi d) and reaches the antipode d = 33 with
exact height 1/66 = 0.01515 (Panel 2). Taking the positive spectral projection of a banded matrix
destroys bandedness.

### (c) Controlled forms on the circle: one that squeezes and toy obstructions

Work on the 8-cycle C_8 of circumference 1 (spacing 1/8).

1. A form that squeezes to radius 0. Put the 2-by-2 block [[1, 1], [1, 2]] on the adjacent pair
   {0, 1} and the identity on vertices 2 through 7. Call this symmetric form B_short. Both B_short
   and B_short^(-1) have arrow length 1/8, which sits inside a contractible arc of the circle. The
   elementary shear E equal to [[1, -1], [0, 1]] on {0, 1} and I elsewhere also has arrow length
   1/8, and E^T B_short E = I_8. The arrows shrink from length 1/8 to length 0 without leaving the
   arc [COMPUTED].
2. Two heuristic toy obstructions [HEURISTIC; numerical traces COMPUTED]. First, take the antipodal
   swap B_anti = S_8^4, which is symmetric and self-inverse (B_anti^2 = I_8) with arrow length 1/2
   and half-turn signature tr(g sgn(B_anti)) = 8 for g = S_8^4. The half-turn signature prevents a
   g-equivariantly congruent form from having spectral sign of radius < 1/2, not necessarily the
   form itself. Second, for the cyclic shift S_8 on C_8, the shift's +1 counts oriented crossings
   of a chosen edge, unlike a diagonal permutation; this is not a proved invariant of controlled
   L-cobordism.
3. The genuine circle class in L-homology [CLASSICAL]. For the 4-periodic quadratic surgery
   spectrum, H_1(S^1; L) = L_1(Z) ⊕ L_0(Z) = Z, with no contribution from a point. A generator uses
   the circle class with a generator of L_0(Z) as coefficient; the bare differential I - S_N
   specifies no quadratic structure.

## The theorem behind the picture

### (d) Controlled L-groups, stability, and why M/Z_p does not obviously meet the hypotheses

Picture a space X carrying a control map p_X : M -> X, a ring with involution R, and two radii
delta >= epsilon > 0. The controlled L-group L_n^{delta,epsilon}(X; p_X, R) consists of cobordism
classes of n-dimensional epsilon-connected, epsilon-quadratic, epsilon-Poincare complexes of
finitely generated free geometric R-modules over X, modulo delta-connected delta-Poincare
cobordisms [CLASSICAL; OPENED: [Ranicki–Yamasaki (2006), Controlled L-theory, Defs. 2.1–2.2, 3.6 and §§5–7](https://arxiv.org/html/math/0402217v2)].
For the open-cone counterpart see
[Ferry–Pedersen (1995), Epsilon Surgery Theory, §§1–2, pp. 167–171](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/epsilon.pdf)
[CLASSICAL; OPENED].

Stability (squeezing) says that once control is fine enough, shrinking it further changes nothing
[CLASSICAL; OPENED: [Pedersen–Yamasaki (2006), Stability in controlled L-theory, §1 Thm. 1, p. 67](https://arxiv.org/pdf/math/0402218)]:
Pedersen–Yamasaki Thm. 1 gives stability for fixed n and finite polyhedron X, for polyhedral
stratified systems of fibrations and any involutive ring: there exist delta_0 > 0 and kappa > 1
(depending on X and p_X) such that L_n^{delta,epsilon}(X; p_X, R) is independent of (delta,
epsilon) for all kappa * epsilon <= delta <= delta_0. It does not identify D's tail category with
those groups.

Identification with L-homology [CLASSICAL; OPENED]: For identity control and R = Z, assembly
identifies the stable group with H_n(X; L) for compact metric ENRs
([Mio–Ranicki (2006), Thm. 10.1](https://arxiv.org/html/math/0403261v3)).
[Ranicki–Yamasaki (2006), Thm. 8.5, p. 145](https://arxiv.org/html/math/0402217v2) treats finite
polyhedra and fibrations with path-connected fibre F and Wh(pi_1 F × Z^k) = 0 for all k >= 0, with
fibrewise integral L coefficients. Neither theorem gives this identification over Q.

Why the orbit space M/Z_p of a hypothetical free p-adic action on an n-manifold M does not
obviously meet these hypotheses [CLASSICAL / DERIVED]:

- M/Z_p (and every intermediate quotient M/p^i Z_p) is neither a finite polyhedron nor a compact
  metric ANR; it is not even locally 1-connected.
- Its integral cohomological dimension is n + 2 rather than n
  ([Yang 1960, RECALLED; summarized in Raymond 2022, OPENED](https://celebratio.org/Williams_RF/article/1023/)),
  though it is a rational cohomology n-manifold
  ([Biller 2003, §4 Thms. 4.1 & 4.4, OPENED](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf)).
- The quotient map M -> M/Z_p has Cantor fibres Z_p, which are totally disconnected and therefore
  fail path-connectedness and UV^1.

### (e) Quinn's local index and the BFMW examples

Quinn's local index [CLASSICAL; OPENED: [Hegenbarth–Repovs (2006), §1 Thm. 1.4](https://arxiv.org/html/math/0608654v3)]:
Every connected ANR homology n-manifold X (n >= 5) carries a canonical local integer I(X) in
1 + 8Z that is constant on every nonempty open subset (I(U) = I(X)) and invariant under finite
covers (I(cover) = I(X)). For connected ANR homology n-manifolds (n >= 5), I = 1 iff a manifold
resolution exists.

Bryant–Ferry–Mio–Weinberger (BFMW) examples [CLASSICAL; OPENED: [Hegenbarth–Repovs (2006), §§1–2 Thms. 1.1 & 1.4](https://arxiv.org/html/math/0608654v3)]:
BFMW examples (n >= 6) with I = 1 + 8k for k ≠ 0 have no manifold points; ordinary manifolds
realize k = 0 (realizing the full range of all 1 + 8k is [RECALLED]). They are built as inverse
limits of controlled eta_i-Poincare complexes with UV^1 bonding maps and satisfy delta-Poincare
duality for every delta > 0, showing that arbitrarily fine controlled duality alone does not force
local Euclidean structure.

## Where it touches the endgame

Dabrowski's manuscript (D), conditional on its Interface 7.1 package, does not run controlled
L-theory over M/Z_p; it maps into a fixed finite polyhedron X = T/C_p (a lens space) covered by a
sphere T, where Pedersen–Yamasaki stability applies to controlled L-groups over X
[DERIVED: `endgame-geometry/open-problems/ONE_SECTOR_BORDISM.md` §5.2]. The OpenAI manuscript (O)
bypasses metric control altogether: O uses categories generated by proper direct images under
arbitrary continuous maps; the images need not be constructible.

Problem B of `endgame-geometry/open-problems/ONE_SECTOR_BORDISM.md` (§5.2) sits right at the bridge
between controlled L-theory and D's detector lemma:

- Problem B(a) [HEURISTIC / OPEN] asks to verify that for X a lens space and
  kappa * epsilon <= delta <= delta_0, every class in L_4^{delta,epsilon}(X; Q) tensor Q is the
  controlled signature of a rational multiple of CP^2 mapped to a point of X. Because neither
  Mio–Ranicki Thm. 10.1 nor Ranicki–Yamasaki Thm. 8.5 gives the identification with H_4(X; L(Q))
  over R = Q, that rational assembly step must be checked explicitly.
- Problem B(b) [OPEN] is the genuine gap: D has no single fixed radius (delta, epsilon), only a
  tail sequence of G_i-equivariant algebraic duality packages whose propagation tends to 0 under
  an eventual relation (conditional on Interface 7.1), and comparing D's tail relation against
  controlled cobordism while keeping the growing sheet groups G_i separate from the fixed detector
  group C_p is not in the published literature.

What controlled topology does NOT give [KILLED / CLASSICAL]:

- Small mesh alone is not control (Example (a) and `fig_locality_trace.png`).
- Quinn's local index I(X) cannot produce a "1 vs. multiple of p" contradiction on M/p^i Z_p, both
  because I(X) is invariant rather than multiplicative under finite covers and because M/p^i Z_p
  is not an ANR homology manifold [DERIVED: `endgame-geometry/sources/controlled_lit_digest.md` Loop 2].

## Three things to try next

1. On C_8, replace T_8 = I - S_8/2 by T_8(a) = I - a S_8 for 0 < a < 1 and compute the antipodal
   entry (T_8(a)^(-1))_{4,0}.
   Answer: For 0 < a < 1 the entry a^4 / (1 - a^8) is positive and diverges like 1 / [8(1 - a)] as
   a -> 1^-.
2. On C_N with N = 66, verify why |(P_+)_{0,d}| = 0 for every nonzero even d while
   |(P_+)_{0,d}| = 1 / (N sin(pi d / N)) for every odd d.
   Answer: The positive modes k in (-N/4, N/4) form a symmetric block of length N/2 = 33, so the
   discrete Fourier sum is sin(pi d / 2) / (N sin(pi d / N)), which vanishes for even d > 0 and has
   modulus 1 / (N sin(pi d / N)) for odd d.
3. Explain in one line why the lens-space covering T -> X = T/C_m fails the fibre hypotheses of
   Ranicki–Yamasaki Thm. 8.5, and why Problem B(a) takes identity control over X instead.
   Answer: The fibres of T -> X are discrete sets of m points (not path-connected), whereas
   identity control X -> X has point fibres, so for R = Z Mio–Ranicki Thm. 10.1 identifies the
   stable group with H_4(X; L) (though the R = Q version still needs checking).

## What is still open here

For Problem B(a), proving the controlled assembly identification over R = Q on a lens space X
remains open, since Mio–Ranicki Thm. 10.1 and Ranicki–Yamasaki Thm. 8.5 are stated for R = Z
[OPEN]. For Problem B(b), matching D's eventual tail equivalence on G_i-equivariant algebraic
duality packages (conditional on Interface 7.1) to controlled L-theory cobordism over X is
completely open [OPEN].
