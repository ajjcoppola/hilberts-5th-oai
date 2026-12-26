# The one-sector bordism problem

An open-problem note from the endgame-geometry workstream. Date: 2026-12-25.

Status: open, in part at the level of formulation. This note proves a closed-manifold model, states one
problem on a defined group (Problem B), one elementary test case (Problem B′) and one schema whose precise
form is itself open (Problem A), and lists calibration cases and dead ends. It proves nothing about p-adic
group actions on manifolds and certifies neither manuscript.

Labels: [CLASSICAL] published, source opened by a reader in this group; [RECALLED] standard, not opened;
[DERIVED] short argument given here or in the cited digest; [COMPUTED] checked by a script in `checks/`;
[HEURISTIC]; [OPEN]; [KILLED].

Short names: D = [Dabrowski, expanded manuscript](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf);
O = [OpenAI preprint](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf).
Statements about D and O are readings of those texts, conditional on their own inputs (for D, the controlled
package called Interface 7.1 in the earlier audit: normalised splitting, natural localisation, Witt
extraction).

---

## 1. The problem in one paragraph

Both manuscripts end by showing that a quantity of unit size is carried in equal parts by m angular
sectors of a circle of roots of unity, and that the parts lie on a lattice too coarse for that. The step
"a sector carries as much as its neighbour" is algebraic in both: in D an operator on controlled L-groups
of a free detector is nilpotent, which makes a signature character vanish off a kernel; in O a
multiplication of sheaves conjugates one sector projector to the next. For a closed manifold with a free
action of a finite cyclic group the same step is a picture. A sector is the quotient manifold with a flat
line bundle, and in dimension four all sectors are compared by one bordism of the quotient, with its
covering, to projective planes carrying the trivial covering, where the sheets are globally named and
there is nothing left to compare.

The problem is to supply that picture where the manuscripts have algebra: geometric cycles for the classes
the manuscripts work with, and a geometric bordism to cycles with globally named sheets.

---

## 2. Notation

- p a prime, m = p^k, G = C_m cyclic with a chosen generator. Its characters are the m-th roots of unity
  μ_m, and λ = exp(2πi/m).
- Sectors at depth k of a finite stage μ_{p^i}, i ≥ k: A_j = { e^{2πit} : j/m ≤ t < (j+1)/m } ∩ μ_{p^i},
  j ∈ Z/m. Each A_j has p^{i−k} points, one in every coset of μ_m in μ_{p^i}; multiplication by λ carries
  A_j to A_{j+1}; each A_j is the disjoint union of p sectors of depth k+1.
  [DERIVED: `sources/endgame_digest.md` Round 4, Q2]
- Sector weights. In the abstract, a list w_j, j ∈ Z/m, in a torsion-free abelian group R, with a total
  c = Σ w_j. In D, at a late finite stage, w_j = Σ_{χ ∈ A_j} m_i(χ), where the m_i(χ) are the signed
  multiplicities of a virtual representation of G_i (the signatures of the isotypic pieces of an invariant
  form), R = Z, and D uses only k = 1. In O the w_j are rational classes of sector projectors; they are not
  sums over single characters.
- For a finite group acting on a rational vector space with an invariant nonsingular symmetric form, the
  signature character is Sign(g) = Σ_χ m(χ) χ(g). For a finite cyclic group, the individual signed
  multiplicities are constant on the orbits of the characters trivial on a subgroup Q exactly when Sign
  vanishes off Q.

---

## 3. The closed model, where the problem is solved

Let X be a closed oriented smooth 4r-manifold with a free orientation-preserving action of G = C_m, let
B = X/G, let f : B → BG classify the covering, and let L_χ be the flat complex line bundle on B with
holonomy χ.

Proposition 1 (a sector is a manifold with a flat line bundle). The χ-isotypic part of H^{2r}(X; C) with its
Hermitian form is H^{2r}(B; L_χ) with its twisted intersection form, up to the positive factor m. So
m(χ) = sign(B; L_χ), and for a set A of characters the weight is sign(B; E_A), E_A = ⊕_{χ ∈ A} L_χ.
Multiplying A by λ is tensoring E_A with L_λ. [DERIVED: H^*(X; C) = H^*(B; π_*C) = ⊕_χ H^*(B; L_χ), and an
eigenfunction on a fibre has m entries of modulus one, so squared norm m. Whether L_χ or its inverse
appears depends on the convention for the action on cohomology; conjugate characters have equal
signatures, so nothing below depends on it.]

Proposition 2 (equal parts). m(χ) = σ(B) for every χ, so Sign is σ(B) times the regular character and
σ(X) = m σ(B). [CLASSICAL: Atiyah–Singer III Thm 6.12 and Gordon pp. 166–167, as opened in
`sources/circle_lens_digest.md`; Atiyah–Patodi–Singer II Thm 2.2: for a flat unitary bundle of rank n on a
closed manifold the twisted signature is n times the signature. RECALLED through a citing paper: Wall,
Surgery on Compact Manifolds, Prop. 13B.1, the same statement for even-dimensional closed PL manifolds.]

Proposition 3 (the comparison is a bordism). The pair (B, f) defines a class in Ω_{4r}(BG), and the twisted
signatures sign(B; L_χ) are invariants of that class: if (B, f) bounds (W, F), the image of H^{2r}(W; F*L_χ)
is Lagrangian. The reduced group Ω̃_n(BG) is killed by m^n, because each positive-filtration quotient of the
Atiyah–Hirzebruch spectral sequence is killed by m (transfer). So m^{4r} · (B, f) is bordant over BG to
m^{4r} · (B, constant map), and over the constant map every L_χ is trivial. In dimension four no multiple is
needed: Ω̃_4(BC_m) = 0, the signature gives Ω_4(BC_m) ≅ Z, and (B, f) is bordant, as a manifold with a
principal G-bundle, to σ(B) copies of CP² with the trivial bundle. Upstairs: X is bordant, through free
G-manifolds, to σ(B) copies of G × CP² with G permuting the sheets.
[DERIVED: E²_{a,b} = H_a(BC_m; Ω_b); in total degree 4 the only nonzero term is H_0(BC_m; Ω_4) = Z, since
H_4(BC_m; Z) = 0 and Ω_1 = Ω_2 = Ω_3 = 0, and the map to a point splits that term off. Independently checked
in `sources/controlled_lit_digest.md` Round 3, C1–C2. Conner–Floyd (19.1), p. 51 [opened] identifies oriented
principal G-bordism with oriented bordism of BG.]

How two sectors are compared, in dimension four. Let (W, F) be the bordism from (B, f) to
σ(B)·(CP², trivial). Give W the coefficients F*L_χ; at the far end they are trivial. Give −W the
coefficients F*L_{λχ}. Glue W to −W along the far ends by a parallel identification of the trivial
bundles. The result is a bordism from (B; L_χ) to (B; L_{λχ}) that passes through a region where the
sheets are globally named. A cylinder B × [0,1] with a flat bundle cannot join two different holonomies. A
common trivial end is sufficient for the comparison, not necessary. In other dimensions the same is done
with multiples, comparing with trivial coverings of the same base. [DERIVED]

Example [DERIVED]. B = (S¹ × S³) # CP², f the generator of π_1 = Z reduced mod m. Then
X = (S¹ × S³) # m CP², with G rotating the circle and permuting the m projective planes. Take
W = (S¹ × D⁴) ♮ (CP² × [0,1]), the boundary-connected sum formed at the end CP² × {1}: its boundary is
B ⊔ −CP², and f extends over W because W has the homotopy type of S¹ ∨ CP². Its m-fold cover is a bordism
from X to m permuted copies of CP².

Stages finer than the detector. If a larger cyclic group G_i = C_{p^i} acts freely and Q is the kernel of
G_i → G_k, a depth-k sector is a set of p^{i−k} characters, one restricting to each character of Q. Its
bundle E_A lives on B_i = X/G_i and has rank p^{i−k}; multiplication by λ is tensoring with a line bundle
pulled back from BG_k. The bundle E_A itself is defined by characters of G_i and need not be pulled back
from BG_k.

Two readings used later:

- A sector is not a sheet. Sheets are indexed by group elements, sectors by characters. In G × CP² the
  sector χ is the combination Σ_g χ(g)⁻¹ · (line in the g-th plane). The geometric object attached to a
  sector is the quotient with a twisted coefficient system, not a piece of the manifold.
- For free orientation-preserving actions of G_i on closed X_i, with B_i = X_i/G_i, each character has
  weight σ(B_i) and the total is p^i σ(B_i). A total equal to 1 is exactly what a closed free
  G_i-manifold cannot have.

---

## 4. What stands in for the picture in the two manuscripts

Dabrowski [readings: `sources/endgame_digest.md` Loops 1, 7, 8, Round 4 and the Round 4 fact-check].

- G_i acts strictly by left translation on sheet-labelled modules C_i ⊗ Q[G_i], q_i = |G_i|; the residual
  C_p acts on detector labels in T, a sphere covering a lens space (D (1.3); (8.9)–(8.10); (12.1)–(12.3)).
- The signature is that of an extracted nonsingular G_i-form on a finite projective Q[G_i]-module, not of
  the whole sheet complex (D Prop. 6.2). The factor 1/q_i enters once in the average (D (12.2)) and once
  in the split corner (D (12.5)). After forgetting equivariance and T, and replacing the scalar labels by
  a homotopy, the second factor cancels the q_i from summing sheets, and after n cuts one endpoint keeps
  one CP² with orientation-corrected signature +1 for late i (D (12.10)–(12.12), (15.7)–(15.8),
  (16.1)–(16.2)).
- Comparison of sectors: the operator ν = p·id − τ⊗(−) on the controlled L-groups of the free detector is
  zero for one global sheet choice and satisfies ν^s = 0 for a cover of the lens quotient by s compact
  trivialising patches, by a Mayer–Vietoris argument on supports (D Lemmas 7.1–7.2). D tests a generator
  only; the outcome is m_i(λχ) = m_i(χ) for λ ∈ μ_p and all sufficiently late i (D (7.4)). That two local
  sheet choices differ on an overlap by a locally constant function is an elementary deduction made here,
  not a statement of D.
- D obtains equality of signed weights, not an isometry between sector forms, and determines neither the
  individual multiplicities nor anything beyond constancy on orbits of the inflated characters.
- D supplies no manifold representative of the equivariant extracted form or of its isotypic pieces.
  W = S^n × CP² enters before forgetting; its scalar cylinders and the evaluation on its flag come after
  forgetting (D §9.4, §§15.1–15.4).

OpenAI [readings: same digest, Round 4 Q4 and fact-check].

- The sector class z_A(a) lies in a triangular Witt group of test sheaves on the odd sphere S^d with
  shifted Verdier duality. It is built from the pushed-forward sheaf A_a = R(aqc)_* C with its orientation
  pairing and from the germ projector e_A in a localised quotient, through the reflection 2e_A − 1
  (O Def. 6.3, (6.7)).
- Comparison of sectors: at the concentrated test map h, multiplication by a locally constant μ_m-valued
  function β on q⁻¹V conjugates e_j to e_{j−1} (O Lemma 5.6, Prop. 6.7). This is an isometry of sheaves, not
  a bordism. The homotopies of actual maps in O are the slide of the pinch into q⁻¹V upstairs, giving
  h ≃ D_s ∘ a downstairs (O Prop. 5.8), and homotopic projections (O Prop. 6.6). Equality is then carried
  back to a rationally.
- Total 4ū_d, with image contained in (1/L_d)Z ū_d; each of the m sector classes is (4/m)ū_d after
  rationalising; O takes m = p^k > 4L_d (O Thm 4.7, Prop. 6.4, Thm 6.8).
- O constructs no manifold or pseudomanifold cycle for a sector class.

Neither manuscript supplies geometric representatives of its sector classes.

---

## 5. The problems

### 5.1 What a sector bordism has to be

Three observations fix the shape of the problem. [DERIVED]

- A map alone is not enough data. If a cycle is a closed manifold V with a map c to a space carrying the
  flat bundles, then (V, c*E_A) and (V, c*E_{λA}) have the same underlying (V, c), and the cylinder is a
  bordism of maps. The coefficient system on the bordism, with its identifications at the two ends, is
  part of the data. A bordism between different twists may be built through a common end where the
  covering is trivial, as in section 3; that is sufficient, not necessary.
- For closed manifolds with a principal bundle the comparison is automatic and the total is the whole
  matter. By Proposition 2 the weights of such a cycle are all σ(V), and their total is m σ(V). In the
  four-dimensional model of D, asking in addition that the total be the unit is asking for m copies of V
  to be bordant to CP² after dropping coefficients, which is impossible on its face. In this class of
  cycles the bordism step is empty and the representation step is the entire endgame. (O has no such
  four-dimensional model.)
- Realising a character once it is known to be regular is tautological: every integer multiple of the
  regular character is the character of permuted projective planes.

So the cycles asked for cannot be bare closed manifolds over BG. They have to carry the data the
manuscripts carry: in D, control over the detector and its quotient; in O, a map to the odd sphere along
which sheaves are pushed forward.

### 5.2 Problem B: the control side, on a defined group

This problem does not involve any p-adic action.

Setting. X a finite connected polyhedron, T → X a regular covering with group G = C_m classified by
f : X → BG. In D, X is a lens space and T an odd sphere. For κε ≤ δ ≤ δ₀ let L_4^{δ,ε}(X; Q) be the
controlled L-group of X with identity control map and coefficients Q: finitely generated ε-connected
ε-quadratic ε-Poincaré complexes of geometric Q-modules on X of dimension 4, under the equivalence
generated by δ-connected δ-Poincaré cobordisms (Ranicki–Yamasaki Def. 3.6; the range of (δ, ε) is that of
Pedersen–Yamasaki Thm 1) [as quoted by the referee and the literature digest]. Lifting the labels, and all
the paths and homotopies in the structure maps, to T before forgetting control gives complexes of free
G-sheets on T, a class in L_4(Q[G]) and a signature character. CP² over a point is the form ⟨1⟩ with zero
control, with quadratic refinement 1/2. For a general closed manifold with a map to X a controlled
construction with estimates is required and is not supplied here [RECALLED: controlled symmetric
signature].

B(a). For X a lens space and δ below the stability threshold, prove that every class of L_4^{δ,ε}(X; Q) ⊗ Q
is the controlled signature of a rational multiple of CP² mapped to a point of X. Consequence: every such
class pulls back to a rational multiple of permuted projective planes with globally named sheets, and its
character is a rational multiple of the regular character.

Expected to follow from published theorems [HEURISTIC until written; hypotheses to be checked against
`sources/controlled_lit_digest.md` Round 3, C5–C6]:

- stability of the controlled groups for small control, for any ring with involution, over a finite
  polyhedron with a polyhedral stratified system of fibrations (Pedersen–Yamasaki Thm 1);
- identification of the stable group with the homology H_4(X; L(Q)). The published identification
  (Ranicki–Yamasaki §8; Mio–Ranicki Thm 10.1) is for integer coefficients and a UV¹ control map. The
  identity map is such a map; the covering T → X, with disconnected fibres, is not, which is why the
  group above is taken over X;
- for a lens space of dimension 2b − 1, rationally H_4(X; L(Q)) ⊗ Q = H_0(X; Q) ⊗ L_4(Q) ⊗ Q = Q, detected
  by the signature over a point; the top class would need L_{5−2b}(Q), which is zero rationally [DERIVED];
- CP² over a point has signature 1.

For general X the statement must change. With X = S⁴ and T = G × S⁴ the identity map of S⁴ is a class that is
not bordant over X to anything over a point; with X = S⁸ periodic L-homology has a class in H_8 ⊗ L_{−4}
that no 4-manifold over X represents. Proposition 3 applies only after forgetting X and keeping BG. The
character is regular in all these cases; what fails is the reduction to planes over a point of X.
[DERIVED: referee Round 4, item 11]

B(b). D has no group at a single control radius. Its objects are sequences whose propagation tends to
zero, and its relation is eventual (D Def. 4.1). Formulate and prove the sequence version: for each late
stage i a geometric representative V_i → X, with the controlled signatures of the V_i agreeing rationally
with D's sequence. Representatives must be allowed to vary with i: over T = G the sequence of permuted
planes alternating with zero is a class with no single representative. The fixed group G of the detector
must also be kept apart from the growing groups G_i of the sheets: a map V_i → T/C_p gives only a
C_p-covering, and comparing classes with G_i-action needs further data on the kernel, for instance a
G_i-bundle with a specified identification of its residual C_p-quotient, when one exists, or equivariant
coefficients with a comparison functor. Two further comparisons are needed and are not in the literature:
D's strict rational free-sheet duality packages against controlled Poincaré complexes, and D's eventual
relation against controlled cobordism. [OPEN]

What B would give: a bordism proof of the detector lemma, rationally. It would not touch the extraction of
a finite form or the computation of the unit.

A remark on why B(a) should be easy and B(b) is the content [HEURISTIC]. Multiplying sectors by λ is
tensoring with a flat line bundle on X. On a patch where the covering is trivial this is multiplication
of the coefficients by a unit complex number, which does nothing to a Hermitian form. A class that is
assembled from pieces small enough to sit in such patches cannot register the twist. That is what the
Mayer–Vietoris argument in D says and what the bordism in section 3 shows.

### 5.3 Problem B′: the first corner

Circle. Let V be a closed oriented 4r-manifold with a map to a circle X and let T → X be the m-fold cover.
After smoothing, cut V along the preimages of two regular values; the pieces lie over arcs, the arcs lift,
and the pulled-back cover of each piece is G × (piece). The cuts are closed hypersurfaces, so Novikov
additivity applies equivariantly with no corner term, and Sign is σ(V) times the regular character.
This gives regularity by cut and paste. It does not realise any controlled package.
[DERIVED from Novikov additivity as stated in Wall 1969, p. 269]

Corners. Let Y be a closed oriented 4-manifold with a free G-action, cut into pieces each of which is
equivariantly G × (piece), with codimension-two corners. Wall's formula, in its equivariant form, gives
Sign(G, Y) as the sum of the regular characters of the pieces minus a Maslov term for each corner, once
an order of the pieces and the signs are fixed. Around a single corner the sheet names can be made to
agree, so there is no holonomy there; holonomy appears only around loops of the decomposition through
several interfaces. The total of the Maslov terms is regular, as a corollary of Proposition 2.

The algebraic corner term need not be regular [COMPUTED: `checks/corner_holonomy_maslov.py`;
`sources/circle_lens_digest.md` Round 3]. Wall's formula has one correction for each gluing, which may
couple several components of the corner. The model computed is an algebraic triple, not a corner
exhibited inside a closed decomposition: two tori downstairs, three Lagrangians that are the graphs of
symplectic maps T_A, T_B, T_C, and sheet names differing by
elements e_B, e_C of G, so that on the χ-part the graphs are multiplied by the phases χ(e_B), χ(e_C).
For m = 3, T_A = T_B = identity, T_C a Dehn twist, e_B a generator and e_C trivial, the Maslov term is 0 on
the trivial character and 1 on the other two: the regular character minus the trivial one. When all three
maps are the identity the term vanishes for every choice of phases, because the form on H_1 of a surface
is skew; so the dependence on χ is not the cyclic order of three phases. It is even under χ ↔ χ̄, and it
satisfies a cocycle identity in the pairs (phase, monodromy), like a twisted form of Meyer's signature
cocycle [cocycle identity COMPUTED; the name HEURISTIC]. On C_m × ⟨R⟩ with R of order 6 and m = 3, 5, 7
the χ-dependent part is a coboundary [COMPUTED]. The script does not test cancellation for closed
decompositions.

The coboundary is there in general [DERIVED by the referee, Round 4b, conditional on the cocycle identity
for graph triples, which is Meyer's cocycle for the unitary group of the Hermitian form on H_1 ⊗ C and is
RECALLED, with finite cases COMPUTED]. Write d = c_χ − c_1 on C_m × Sp(2g, Z), where c_χ(a, b) is the Wall
index of the diagonal and the graphs of a and ab, with the phase of χ included. Then d vanishes on each
factor: on C_m because scalar phases give index zero, on Sp because the twist is absent. The central
extension by Z defined by d therefore splits over each factor. The two splittings commute, since their
commutator is central and its m-th power is trivial in a torsion-free group. So the extension splits, and
d = δφ_χ with φ_χ(h, A) = −d((h, 1), (1, A)).

Problem. Prove that the total of the equivariant Maslov terms of a closed sheeted decomposition is
regular, directly from the Lagrangians at the corners and the holonomy of the sheet names, without the
index theorem and without bordism. What remains after the coboundary statement is geometric: to express
the actual gluing data of a closed decomposition into sheeted pieces, with its order of pieces and signs,
as a closed chain of graph triples on which the φ_χ telescope, including corners whose kernels are not
graphs. [OPEN]

### 5.4 Problem A: the hypothetical side, as a schema

Here the formulation is part of the problem. What can be stated precisely is the shape of an answer.

Lemma (what an answer must deliver) [DERIVED]. Let R be a torsion-free abelian group, A ⊂ R a subgroup
fixed in advance, w_j ∈ A for j ∈ Z/m, and c = Σ w_j computed independently. Suppose there are cycles z_j,
a map ρ from bordism classes of cycles to R, and one nonzero integer N with ρ[z_j] = N w_j for all j, and
suppose z_j is bordant to z_{j+1}. Then all w_j are equal and c ∈ mA. For A = (1/L)Z this is a
contradiction as soon as m does not divide Lc.

In D: R = A = Z, m = p, c = 1 at late stages, w_j the sums of signed multiplicities over the sectors of
μ_{p^i}. In O: A = (1/L_d)Z ū_d, c = 4ū_d, m = p^k > 4L_d. The common multiplier N and the lattice fixed
beforehand are both essential; a rational bordism statement about classes that are not known beforehand
to lie on a lattice gives nothing.

Problem A. Under the hypotheses of D (respectively O), define a class of geometric cycles with a bordism
relation that includes coefficient data as in 5.1, and a comparison map ρ to the group where that
manuscript's sector weights live, such that the manuscript's sector weights are, up to a common
multiplier, the values of ρ on cycles constructed from the action, and such that neighbouring sector
cycles are bordant. [OPEN, including the definitions]

Constraints on the definitions, from the fact-check of both texts:

- D side: use the finite twists E_{A ∩ μ_{p^i}} at specified late stages, modulo finitely many stages. A
  full sector of the Prüfer group is infinite and is not a finite-rank bundle; the group G_k does not
  classify the finer twists; D does not provide a rational projector onto a sector in general. D's own
  reduction gives only that stabilisers lie in pH, hence a free residual C_p on Z₊/pH (D §8.3); a region
  on which H itself acts freely, and one quotient serving all k, are additional assumptions.
- O side: the classes live in degree d over the odd sphere, so a cycle must come with a map to S^d along
  which a sheaf is pushed forward; a 4r-manifold with a map to a quotient is not of the right type. The
  total is already geometric there, the sphere with the degree-one map a∘q∘c, and O chooses a patch for
  each k (O Lemma 5.6). A sector cycle would be that sphere with a flat line bundle on the free part
  [HEURISTIC]. O states the degree of a∘q∘c, not a degree on the quotient.
- The local task should be stated on its own domain. If the region were a single free orbit its quotient
  would be a point and every statement above would be empty.

Problem A in any complete form implies the contradiction of the manuscript it is modelled on. Its value
would be to replace the nilpotence argument or the projector conjugation by a bordism, not to shorten the
proof.

---

## 6. Calibration

Tests for any proposed construction.

1. Honest free finite actions [CLASSICAL]. On a closed manifold with a free C_m-action the construction
   must reproduce section 3.
2. Towers of coverings [DERIVED]. A closed 4r-manifold N with a compatible tower of principal cyclic
   coverings N_i → N of degree p^i gives weights σ(N) for every character at every stage and total
   p^i σ(N). For σ(N) = 1 the totals form a sequence divisible by every power of p. This is a scalar
   calibration only: equal weights without a unit are consistent.
3. The comb [COMPUTED: `checks/sector_comb.py`]. On the circle with rotation by 1/p take N positive points
   k/N with p ∣ N and N − 1 negative points k/(N−1). The signed count is 1. After rotation the signed lists
   match again along tracks of length 1/(p(N−1)), far below the displacement 1/p. The matching permutes the
   negative points, and its p-th power is a shift by one slot, not the identity. So matching by short
   tracks does not give an action and does not force divisibility. Only that shortcut is disproved.
4. The invariant line [KILLED as a shortcut: `sources/endgame_digest.md` Loop 5]. Q[G] with the form
   δ_{gh}/m has an invariant vector of square 1 and signature m; for m a square it is isometric over Q to
   the standard regular form. Counting only the invariant line says nothing; the whole form after
   forgetting has to be accounted for.
5. No invariant regular fibre [KILLED: same digest, Loop 4]. The scalar side moves the test map to a
   homeomorphism, whose fibres are points. The cycle cannot be an invariant level set upstairs.
6. Integrality comes first [DERIVED]. A rational representation statement cannot produce divisibility.
   The weights must be known to lie on a lattice before the bordism is used: integers because they are
   multiplicities of a representation of a finite group, or a lattice (1/L)Z fixed before m is chosen.
7. Corners [CLASSICAL: Wall 1969]. Signatures of pieces do not add at corners. Separately [CLASSICAL: Wall
   1967, Cor. 5.4.1], a Poincaré complex and its p-fold cover can both have signature 8: multiplicativity
   under coverings needs more than duality.
8. The adversaries of the earlier paper: Menger compacta, Walsh-type examples, a finite cyclic group on
   S³ × R^{N−3}, a smooth 4-manifold with fixed points, cut-first transversality, p = 2. For each, say
   which input of the construction is missing. It need not be the same input each time.

---

## 7. What the hypothetical action does give geometrically

[DERIVED; a model made for this note, not taken from D or O.] Assume a degree-one isolated test F on an
oriented chart with an orientation-preserving action of H ≅ Z_p, and a compact invariant buffer Z₊ around
the zero set on which H acts freely. Put K_k = p^k H, G_k = H/K_k, T_k = Z₊/K_k. Fix the invariant isolating
neighbourhood first, then the size of the approximation.

- Upstairs the chart is a manifold. A continuous approximation F′ of F, unchanged off the buffer and
  smooth and transverse near its zeros, has a finite zero set P of signed points with signed count 1, and
  P × CP² is a closed 4-manifold of signature 1. It is not invariant.
- For h in the group, hP is a finite signed point set, the zero set of F′ ∘ h⁻¹, which is continuous and
  need not be smooth. For a fixed h the sets P and hP can be matched, opposite signs cancelling, by paths
  inside each component of a neighbourhood of the zero set, by local degree. Nothing makes these
  matchings coherent in h, and the comb shows that short matchings would not suffice.
- The honest finite object is formal: G_k × P × CP², labelled by (g, x) ↦ g[x] in T_k, with G_k permuting
  the copies and total p^k. The images of different copies may overlap. Weighting the copies by Haar
  measure does not turn the total into 1 (item 4 of section 6).
- So the geometry supplies a single slice of total 1 with no group action, and a formal orbit of slices
  of total p^k with a free action. D's conditional construction produces a tail of finite-group forms
  whose scalar signature is +1 for late i; O produces sector classes of sheaves with rational total 4ū_d.
  Neither of the two geometric objects represents those.

---

## 8. Routes, with the place each breaks or is expected to break

1. Control side (Problem B). B(a) is a matter of checking hypotheses over Q; B(b), the comparison with D's
   sequences and D's relation, is the open part. [HEURISTIC / OPEN]
2. Wall with holonomy (Problem B′). A direct proof would be a cut-and-paste proof of Proposition 2 and a
   template that does not use bordism. Algebraic graph triples are already non-regular, so the proof
   has to be a cancellation around loops. [OPEN]
3. Witt spaces. Witt bordism is a homology theory with Ω^Witt_4(point) = W(Q) and Ω^Witt_q(point) = 0 for
   q = 1, 2, 3 (Siegel); the spectral sequence gives Ω̃^Witt_4(BC_m) = 0, so Ω^Witt_4(BC_m) = W(Q), which
   is larger than the multiples of CP² [DERIVED: `sources/controlled_lit_digest.md` Round 3, C3]. The
   published L-class and self-dual sheaf theories (Cappell–Shaneson–Weinberger, Banagl–Cappell–Shaneson,
   Friedman, Banagl) all assume a stratified pseudomanifold with a dense manifold stratum. None covers
   the quotient of a manifold by a free p-adic action, which would have no manifold points [same digest,
   C4]. A geometric cycle theory for O's sheaf classes is open. [OPEN]
4. Averaging the family of slices over the group. [KILLED: Haar weights do not normalise a signature;
   section 7]
5. Rehearsal in Pardon's dimension three: fill the invariant surface F inside U by a free Z/p
   3-manifold. [KILLED: F bounds abstractly when the action on it is free, since Ω_2(BC_p) = 0, but it
   cannot bound over U, because its class generates H_2(U); Pardon Lemma 4.9]

---

## 9. What would count as progress

- A written proof of B(a) with the hypotheses of the cited theorems checked over Q.
- Definitions making B(b) precise, and a proof or counterexample for the comparison of D's relation with
  controlled cobordism.
- A direct proof of regularity of the total Maslov term in Problem B′: the reduction of a closed sheeted
  decomposition to a closed chain of graph triples.
- Definitions for Problem A on either side that pass section 6 and are not excluded by section 5.1.
- For each adversary in item 8 of section 6, the input that is missing.

What would not count: realising a character already known to be regular. What would count instead is a
realisation that keeps the original controlled or sheaf data. Note also that D has constancy only on
orbits of the inflated characters, so on the D side there is no full regular character to realise.

---

## 10. Sources

- [Dabrowski, expanded manuscript](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf): (1.3) p. 4; Prop. 6.2 pp. 18–19; Lemmas 7.1–7.2 pp. 19–20; Remark 7.4 p. 21; (12.1)–(12.12) pp. 33–36; (15.7)–(16.2) pp. 42–43.
- [OpenAI preprint](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf): Lemma 5.6 p. 32; Prop. 5.8 pp. 33–34; Def. 6.3 p. 37; Props. 6.4–6.7 pp. 37–39; Thm 6.8 p. 40.
- [Wall, Non-additivity of the signature](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf): p. 269, theorem p. 271, equivariant version p. 274.
- [Wall, Poincaré complexes I](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf): Cor. 5.4.1.
- [Milnor–Stasheff](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf): Lemma 19.3, §20.
- [Ranicki–Yamasaki, Controlled L-theory](https://arxiv.org/abs/math/0402217); [Carlsson–Pedersen](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/carlped.pdf).
- [Pardon](https://arxiv.org/abs/1112.2324): Lemmas 4.10–4.14, 5.1.
- [Pedersen–Yamasaki, Stability in controlled L-theory](https://arxiv.org/pdf/math/0402218): Thm 1.
- [Mio–Ranicki](https://arxiv.org/abs/math/0403261): Thm 10.1.
- [Lück–Schick](https://arxiv.org/abs/math/0209161): §2, for the rational symmetric signature.
- [Atiyah–Patodi–Singer II](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/aps002.pdf): Thms 2.2, 2.4, pp. 407–408.
- [Banagl–Cappell–Shaneson](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bacash.pdf): §1.2 p. 592, Thms 1 and 3.
- [Siegel, thesis](https://dspace.mit.edu/bitstream/handle/1721.1/91309/07140379-MIT.pdf): pp. 9–10; [Woolf](https://arxiv.org/abs/math/0510196) §5.1; [Friedman](https://arxiv.org/abs/0804.1933) §4.5; [Banagl](https://arxiv.org/abs/1706.03578) Thms 1.1–1.2.
- [Kasprowski–Powell–Teichner](https://arxiv.org/abs/1802.09811) for Ω_4 = Z generated by CP².
- [Conner–Floyd, Differentiable Periodic Maps](https://www.uio.no/studier/emner/matnat/math/MAT9580/v23/documents/conner-floyd-differentiable-periodic-maps-1964.pdf): §§19–20, pp. 50–54, including (19.1), (19.4), (20.1)–(20.2) [opened, see `areas/04_equivariant_bordism.md`].
- [Wall, Surgery on Compact Manifolds](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/scm.pdf): Prop. 13B.1 [RECALLED; seen through [Bustamante–Krannich–Kupers](https://arxiv.org/abs/2103.13468)].
- [Crowley–Macko](https://arxiv.org/abs/1002.1917) for Atiyah–Singer III Thm 6.12 and Ω_*(BG) ⊗ Q; Gordon: page
  references in `sources/circle_lens_digest.md`.
- Project files: `ENDGAME_GEOMETRY.md`, `LOOP_LEDGER.md` (Loops 10 and 13), `sources/endgame_digest.md`
  (Loops 4–9, Round 4), `review/skeptic_report.md` (Round 4), `checks/sector_comb.py`, `checks/corner_holonomy_maslov.py`,
  `figures/fig_one_sector.png`.
