# Area 08. Orbit spaces of p-adic actions and dimension theory

Labels: [CLASSICAL] standard, source opened this session; [RECALLED] standard, not opened; [COMPUTED] by
`checks/area08_padic_orbit_spaces.py`; [DERIVED] argument written here; [HEURISTIC]; [OPEN]; [KILLED].
Short names. BRW = [Bredon–Raymond–Williams 1961](https://www.ams.org/journals/tran/1961-099-03/S0002-9947-1961-0142682-8/S0002-9947-1961-0142682-8.pdf).
Ray = [Raymond 1961](https://www.ams.org/journals/proc/1961-012-01/S0002-9939-1961-0141730-4/S0002-9939-1961-0141730-4.pdf).
P2 = [Pardon, dimension two](https://arxiv.org/abs/1811.08748). P3 = [Pardon, dimension three](https://arxiv.org/abs/1112.2324).
Dr = [Dranishnikov](https://arxiv.org/abs/1504.07277). Lev = [Levin](https://arxiv.org/abs/1910.01476).
Bil = [Biller 2003](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf).
D = [Dabrowski, expanded manuscript](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf),
O = [OpenAI preprint](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf),
as listed in `open-problems/ONE_SECTOR_BORDISM.md`. Statements about D depend on its Interface 7.1.
Nothing here proves or suggests a proof of Hilbert–Smith.

## The one picture

![Orbit spaces of p-adic actions](../figures/fig_area08_padic_orbit_spaces.png)

Panel A is the honest model. It shows a tower of circles, each wrapping three times around the one below it,
with a single fibre drawn in orange. The fibre has 1, 3, 9, 27 points and becomes the Cantor set Z_3 in the
limit. The limit is the solenoid. Panel B shows what a hypothetical free Z_p action on an n-manifold M would
give: finite quotients M/K_i that cover one another with p sheets, going down to the orbit space M/Z_p. Here
M → M/K_i is not a cover; its fibres are Cantor sets. Every space below M in the tower has rational dimension n and
integral dimension n + 2 (free action; Raymond Thm 2, BRW Thm 3). Panel C shows where the two extra dimensions live: in the Prüfer group
Z[1/p]/Z = H²(BZ_p), the only cohomology of BZ_p above degree 0. Panel A is exact in its fibre counts and
schematic in its circles. Panels B and C are schematic. Compare `figures/fig_prufer_tower.png`. That figure
tracks signed totals on roots of unity. This one tracks the spaces that carry those roots.

## Worked examples

### (a) The solenoid, by hand

Picture first. Σ_p = lim (S¹ ← S¹ ← S¹ ← …), every map z ↦ z^p. A point of Σ_p is a sequence of points,
each a p-th root of the one below. Over one point of the bottom circle there are p^i choices at stage i, so
the fibre is lim Z/p^i = Z_p (panel A).

1. Čech H¹. Čech cohomology turns inverse limits into direct limits. H¹(S¹) = Z, and z ↦ z^p induces
   multiplication by p. So Ȟ¹(Σ_p) = colim (Z →p Z →p …). Send a at stage j to a/p^j. The maps are
   compatible, since a/p^j = pa/p^{j+1}, and every element of Z[1/p] is hit. So Ȟ¹(Σ_p) = Z[1/p].
   [COMPUTED for p = 2, 3, 5]
2. Singular H₁. Each path component of Σ_p is a one-to-one image of the line, and singular H₁(Σ_p) = 0.
   [RECALLED] So Čech sees a "circle-like" class that no loop carries.
3. Z_p acts freely on Σ_p. Σ_p is a compact group containing Z_p as a closed subgroup, with Σ_p/Z_p = S¹
   [CLASSICAL: BRW §2, p. 491]. Translation is free. The orbit space is the bottom circle: dimension 1 upstairs,
   dimension 1 downstairs.
4. The honest non-manifold model. Let N be any closed n−1-manifold and act on Σ_p × N through the first factor.
   The orbit space is S¹ × N, an n-manifold. Upstairs has covering dimension n. There is no jump [DERIVED].
   Yang's +2 needs a generalised manifold upstairs, and Σ_p × N is not one: it is not locally connected.

| space | dim upstairs | orbit space | dim_Z of orbit space |
|---|---|---|---|
| Σ_p, free Z_p | 1 | S¹ | 1 |
| Σ_p × N, free Z_p | n | S¹ × N | n |
| n-manifold, effective Z_p (hypothetical) | n | M/Z_p | n + 2 (BRW Thm 3) |

### (b) H^•(BZ_p; Z) as a direct limit, by hand

BRW compute H^•(BZ_p) as a direct limit over lens spaces L_j = S^{2N+1}/(Z/p^j) [CLASSICAL: BRW §1,
pp. 489–491]. BRW use finite-dimensional approximations in a fixed cohomological range, increasing N as
needed; a fixed inverse limit of finite-dimensional lenses is not the full classifying space. The ingredients:

1. Lens space. Cellular cochains of L^{2N+1}(m) have one generator per degree. The differentials alternate
   0 and m. So H^{2r} = Z/m for 1 ≤ r ≤ N, the odd groups below the top vanish, and H^{2N+1} = Z.
   [COMPUTED for m = 3, 9, 27, N = 3]
2. Bonding maps. The generator v of H^{2r}(L_j) = Z/p^j goes to p^r times the generator at stage j+1
   [CLASSICAL: BRW p. 491, "f*(v_{j,r+1}) = p^{r+1} v_{j+1,r+1}"].
3. Degree 2 (r = 1). Z/p → Z/p² → Z/p³ → …, each map 1 ↦ p. This is injective, and a at stage j ↦ a/p^j mod 1
   gives the limit Z[1/p]/Z. [COMPUTED]
4. Degree 4 (r = 2). Each step multiplies by p². After s steps the generator of Z/p^j becomes p^{2s} in
   Z/p^{j+s}. That is zero as soon as 2s ≥ j + s, that is s ≥ j. Every class dies, and H⁴(BZ_p) = 0. The same
   holds in degree 2r for every r ≥ 2. [COMPUTED: the generator of Z/p^j dies after exactly j steps]

| degree | 0 | 1 | 2 | 3 | 4 | ≥ 5 |
|---|---|---|---|---|---|---|
| H^r(BZ_p; Z) | Z | 0 | Z[1/p]/Z | 0 | 0 | 0 |

This is BRW Theorem 1, p. 491. The same page gives the field cases: over a field of characteristic ≠ p,
H^r(BZ_p) = 0 for r > 0. In characteristic p it is the field in degrees 0 and 1.

The universal class and the caveat. H²(BZ_p) = Z[1/p]/Z is the character group of Z_p, the Prüfer group
μ_{p^∞} [CLASSICAL: BRW p. 491, remark after Thm 1]. Choose the degree-two generator as the integral Bockstein of the universal C_{p^i} cover class,
corresponding to 1/p^i. For a free action on X, the quotient X/K_i → X/Z_p is a C_{p^i} cover with class
[c_i] ∈ H¹(X/Z_p; Z/p^i). Pulling back along the finite-cover classifying map gives β[c_i] by naturality
[DERIVED]. No locally trivial Z_p-bundle need be assumed. The pullback has order dividing p^i, and it can be
smaller.
Smallest case: X = Σ_p, with X/Z_p = S¹ and H²(S¹) = 0. Every 1/p^i pulls back to zero, even though the
covers S¹ → S¹ are all nontrivial [DERIVED]. Also u² = 0 in H⁴(BZ_p) = 0, so no power of the class survives.
No class persists down the tower from this source alone. In the manifold case, what survives is a top-degree
statement (Theorem B below), not a pulled-back class.

### (c) The Borel picture: why "fibre BZ_p" gives n + 2

The Borel construction gives two maps out of M_G = M ×_G EG: one to M/G and one to BG [CLASSICAL: Dr §2.2,
pp. 4–5]. When the action is free, the fibre of M_G → M/G over an orbit is EG, which is acyclic in the range
used. So M_G → M/G is a Vietoris map and H^•_c(M/G) = H^•_c(M_G) in that range [CLASSICAL: BRW Remark 3.2,
p. 495]. Now look at the other map, M_G → BG, whose fibre is M.

The sheaf of fibre cohomology need not be constant, because Z_p can act on H^•(M). BRW repair this by
suspension. They replace M by M' = M ×_G Σ_p, an (n+1)-dimensional generalised manifold with M'/G = M/G × S¹
[CLASSICAL: BRW Prop. 2.1, p. 492]. Now G extends to the connected group Σ_p, so it acts trivially on
H^•(M') [CLASSICAL: BRW Lemma 2.2, p. 492]. The E₂ page is H^s(BG; H^t_c(M')), with constant
coefficients A = H^t_c(M'). For constant coefficients A the possible columns are 0,1,2: H¹(BG;A)=Tor(Z[1/p]/Z,A)
may be nonzero. Rows run over t ≤ n + 1. So everything above total degree n + 3 vanishes. That gives n + 3 for
M/G × S¹, hence n + 2 for M/G.

| | s = 0 | s = 1 | s = 2 | s ≥ 3 |
|---|---|---|---|---|
| t = n+1 | H^{n+1}_c(M') = Z (orientable case) | Tor(Z[1/p]/Z, Z) = 0 | H²(BG; Z) = Z[1/p]/Z, the corner | 0 |
| t ≤ n | H^t_c(M') | Tor(Z[1/p]/Z, H^t_c) | H²(BG; H^t_c) | 0 |

[COMPUTED: the support s ∈ {0,1,2}, t ≤ n+1, and the top total degree n + 3, for n = 2, 3, 4, 7]. Compare a
finite group, where B(Z/p^i) has cohomology in every even degree and the differentials cancel it back down
to n. The corner (2,n+1) survives since any incoming differential starts above the top row and any outgoing
one ends beyond column 2. Its image in the cohomology of M/G is the content of BRW Lemma 4.2 (p. 497):
H^{n+3}_c(M'/G)/K ≅ Z[1/p]/Z for some p-primary torsion subgroup K. In the free case BRW's remark on p. 496
gives H^{m+2}_c(M'/G) ≅ H^{m+2}_c(M'_G) ≅ Z[1/p]/Z with m = n + 1, with no quotient by K. The bound is the easy part; identifying the corner with orbit-space
cohomology is the hard part.

### (d) The finite quotients do cover each other

Let Z_p act freely on M and K_i = p^iZ_p. If h K_i fixes the point K_i x, then hx = kx for some k ∈ K_i.
By freeness h = k. So the finite group Z_p/K_i acts freely on the Hausdorff space M/K_i, and
M/K_i → M/Z_p is a regular p^i-sheeted covering [DERIVED]. The map that is not a cover is M → M/K_i, whose
fibres are copies of K_i, a Cantor set (panel B). Each M/K_i is again the orbit space of a free action of
K_i ≅ Z_p, so it has dim_Z = n + 2 by Theorem B.

## The theorem behind the picture

Theorem A [CLASSICAL: BRW Thm 1, p. 491]. H^•(BZ_p; Z) is Z in degree 0, Z[1/p]/Z in degree 2, and 0
otherwise. For the solenoid group, H^•(BΣ_p; Z) is Z[1/p] in each positive even degree.

Theorem B (Yang; proof in BRW) [CLASSICAL: BRW Thm 3, p. 497; Yang's own paper RECALLED, not opened]. Let Z_p
act effectively on an n-dimensional generalised manifold M over Z. Then dim_Z M/Z_p = n + 2. If M is
connected and orientable and the action preserves orientation, then H_c^{n+2}(M/G)/K ≅ Z[1/p]/Z for SOME
p-primary torsion subgroup K (not the quotient by all p-torsion). In the free case use the BRW p. 496 remark (example (c)).
BRW credit Yang for priority (p. 489). BRW Thms 2–3 were read from extracted text and their proofs, not from
page images; the extracted text garbles ≤ and =, and I read Thm 2 as upper bounds and Thm 3 as equality,
which agrees with Dr p. 1.

Field coefficients [CLASSICAL: BRW remarks after Thms 2 and 3, pp. 495, 497; Ray Thms 1(ii) and 2,
pp. 3–4]:
- dim_L M/Z_p = n over a field L of characteristic ≠ p.
- Ray Thm 1(ii) assumes M connected and orientable over L, char L≠p, and trivial top compact-support action;
  then M/Z_p is an orientable generalised n-manifold over L.
- Ray Thm 2 assumes a connected integral generalized manifold and a free action; then M/Z_p is a generalised
  n-manifold over fields of characteristic ≠ p and a generalised (n+1)-manifold over fields of
  characteristic p (Ray p. 4).
- The rational transfer is H^•(M/G; L) ≅ H^•(M; L)^G (BRW Lemma 5.1, p. 497).

Bil Thm 4.4 states the characteristic-0 version for any second-countable totally disconnected compact group.
I opened Bil pp. 407–416, which include Prop. 1.1 (cohomological dimension = covering dimension for coset
spaces) and Remark 1.3(a) (the solenoid as (R × Z_p)/⟨(1,1)⟩). Thm 4.4 itself I take from
`sources/controlled_lit_digest.md` [RECALLED here].

What the extra dimensions cannot do. Every (n+2)-compactum X with n ≥ 2 and dim_{Z[1/p]} X ≤ n is the orbit
space of a Z_p action on an n-dimensional compactum [CLASSICAL: Lev Thm 1.1, p. 2]. Levin's theorem supplies
the +2 jump under a localized dimension hypothesis; it does not assert rational cohomology-manifold
structure. Raymond–Williams gave the
first such examples (cited in Lev, p. 1, and P2, p. 4) [RECALLED]. So the +2 jump is not contradictory on its
own. Covering dimension of M/Z_p is n + 2 or ∞ (Alexandroff) [CLASSICAL: Dr §1, p. 1]. Raymond's closing
remark (Ray p. 5) is the honest motivation. He knew no space that is an n-manifold over some field but has a
different dimension over another coefficient domain, and he expected that constructing one for n = 3 "might
lead to the long sought for action".

## Where it touches the endgame

1. The spaces D works on. D supplies a free residual C_p on Z₊/H′, not a free H-action on a manifold Z₊
   (D §§8.3–5, pp. 23–24, via `sources/endgame_digest.md`). Neither the rational manifold conclusion nor the
   +2 dimension follows for that patch. The theorems of this area do not supply duality there, which is
   consistent with D's use of controlled chains and Interface 7.1 [HEURISTIC reading; D conditional on
   Interface 7.1].
2. The characters both manuscripts sum over. The roots of unity μ_{p^∞} indexing the sectors in D and O are
   exactly H²(BZ_p) = Z[1/p]/Z (Theorem A). Panel C is the cohomological face of the Prüfer circle in
   `fig_prufer_tower.png` [DERIVED identification].
3. Unit against equal parts. Under the hypotheses of Ray Thm 1(ii) or Thm 2, Raymond's theorem makes the
   orbit spaces generalised n-manifolds over fields of characteristic ≠ p, and in compatible rational
   orientations the covering M/K_i → M/Z_p has degree p^i. But p is a unit in Q, so this gives no
   divisibility (Loop 13, item 13). So the unit must come from an integral object upstairs. O uses the
   degree-one composite a∘q∘c on the sphere, not a degree assigned to the quotient (no CP²). In D it is the
   orientation-corrected scalar class, conditional on Interface 7.1.
4. Why the averaging proof of Newman does not extend. Pardon's proof for Z/p (P2, p. 3) averages,
   A(x) = (1/p) Σ g x. The average has degree 1 over 0, and it factors through the p-fold cover
   V → V/(Z/p) of manifolds near a free point, so p divides the degree. For small displacement the Haar
   average has degree one on the isolated test upstairs. For a free H-action it factors through M → M/K_i,
   with Cantor fibres, then the regular p^i-sheeted cover M/K_i → M/H (example (d)). No integral degree-one
   test on M/K_i follows, and in compatible rational orientations the covering degree p^i is a unit [DERIVED;
   matches the corrected Stage 10 of `LEARNING_PATH.md`]. Pardon notes the temptation to adapt this proof
   (P2, p. 3) [CLASSICAL].
5. What low dimensions add. In dimension 2, Pardon fills the complementary holes to get a punctured disk Q;
   after correcting near its outer boundary, the maps yield a nontrivial finite image in
   π₀ Homeo(Q,∂D)=B_n. Braid groups are torsion-free, a contradiction (P2, pp. 4–6) [CLASSICAL]. In
   dimension 3, least-area incompressible surfaces form a lattice, so a fixed isotopy class [F] exists (P3 Lemmas 2.19,
   4.10, pp. 8–9, 17). Then Nielsen realisation bounds the invariant intersection form mod p by rank 2,
   against a fixed rank 4 (P3 Lemmas 4.14, 5.1, pp. 18–20) [CLASSICAL]. Both arguments replace orbit-space
   dimension by a torsion-free or rigid mapping class group, which is unavailable for n ≥ 4.

What the area does not give: any contradiction. The +2 jump and the Prüfer degree-two class occur for
Levin's compacta, which are not manifolds.

## Three things to try next

1. Write the E₂ page for a free Z/p^i on S^{2N+1}, the stage-i lens tower, and find the differential that
   kills H^{2r}(BZ/p^i) above degree 2N+1. Answer: d_{2N+2} goes from row 2N+1 to row 0. It is multiplication by
   u^{N+1}, an isomorphism Z/p^i → Z/p^i in positive degrees, so it kills everything above total degree 2N+1.
   For Z_p the corner (2,n+1) survives since any incoming differential starts above the top row and any
   outgoing one ends beyond column 2.
2. Show that Σ_p × [0,1] with Z_p acting on the first factor is not locally connected, so Yang's theorem does
   not apply. Answer: Σ_p is locally (Cantor set) × (open interval), so small
   neighbourhoods are disconnected [DERIVED from panel A].
3. For X = Σ_p × S², compute the pullback of 1/p to H²(X/Z_p) = H²(S¹ × S²) = Z. Answer: zero. The
   p-sheeted cover is pulled back from S¹, and H²(S¹) = 0, so it maps to zero in H²(S¹ × S²).

## What is still open here

It is open whether the orbit space of a free Z_p action on a manifold can have finite covering dimension;
Dranishnikov reduces the weak conjecture with this hypothesis to two named problems (Dr Thms 1.3–1.4, p. 3).
No known invariant turns the Prüfer top class into an integral unit against equal parts [OPEN].
