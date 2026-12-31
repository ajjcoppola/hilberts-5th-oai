# Loop ledger: a geometric reading of the last third of the Hilbert–Smith argument

Date: 2026-12-25. Branch: `endgame-geometry-2026-12-25`. Mode: Sherlock (Reflect, Distill, Investigate, Analysis, Suggestion, Cleanup).

Nothing in this ledger claims a proof of the Hilbert–Smith conjecture. The two manuscripts under study are
unrefereed preprints; every statement about them is conditional on their stated inputs (for Dabrowski, the
controlled-algebra package the earlier audit called Interface 7.1).

Status labels: [CLASSICAL] published and opened; [COMPUTED] checked by a script in `checks/`;
[DERIVED] short deduction written out in a peer file; [HEURISTIC] picture only; [OPEN]; [KILLED] refuted, with the reason.

Sources, with the short names used below:

- P = J. Pardon, The Hilbert–Smith conjecture for three-manifolds, JAMS 26 (2013): https://arxiv.org/abs/1112.2324
- D = A. Dabrowski, expanded tail-signature manuscript (49 pp.): https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf
- O = OpenAI preprint (45 pp.): https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf
- MS = Milnor–Stasheff, Characteristic Classes: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf
- W67 = Wall, Poincaré complexes I: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf
- W69 = Wall, Non-additivity of the signature: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf
- LS = Lück–Schick, L²-signatures: https://arxiv.org/abs/math/0110328 and https://arxiv.org/abs/math/0209161

Peer files (each contains its own Sherlock loops; 40 loops in total across the group):
`sources/pardon_digest.md`, `sources/endgame_digest.md`, `sources/milnor_stasheff_digest.md`,
`sources/circle_lens_digest.md`, `sources/controlled_lit_digest.md`, `checks/TOY_MODELS.md`, `review/skeptic_report.md`.

Notation: H ≅ Z_p the small group; K_i = p^i H; G_i = H/K_i ≅ C_{p^i}; Λ = ⋃_k μ_{p^k} the Prüfer group
(the characters of H); σ = signature; Sign_G = signature character.

---

## Loop 1 — What does Pardon actually do at the end?

Reflect. (1) Lefschetz or Euler-characteristic count on the invariant surface. (2) Torsion-freeness of a Torelli
group. (3) A lattice statement about the intersection form on invariants. (4) A hyperbolic-isometry argument.
(5) A Smith-theory dimension count. (6) Something that only works for free actions.

Distill. Test (1) against the text; read the final two lemmas line by line.

Investigate. TeX source of P read by the lead and independently by `pardon_reader`.

Analysis.

| Step in P | What it gives | Status |
|---|---|---|
| §4.1 | Z_p acts on an open M ⊂ R³, B(1) ⊂ M ⊂ B(1+η), every element within η = 2⁻¹⁰ of the identity, no p^k Z_p fixes a neighbourhood of 0. "This reduction is valid in any dimension." | [CLASSICAL: P p.13] |
| Def 4.3–Lemma 4.7 | Z = K ∪ L, with K the filled orbit of a genus-two handlebody and L the filled orbit of a tiny arc. Coarse: a genus-two handlebody. Fine: Z_p acts nontrivially on Ȟ¹(Z). | [CLASSICAL] |
| Lemma 2.19, 4.10 | U = thin shell around Z, a genuine 3-manifold with H₂(U) = Z. Isotopy classes of incompressible surfaces generating H₂(U) form a lattice; the join of a finite orbit is a fixed class [F]. | [CLASSICAL] |
| Lemmas 4.12–4.13 | Z_p → MCG(F) kills an open subgroup and has nontrivial image, so the image contains a Z/p. | [CLASSICAL] |
| Lemma 4.14 | Coarse loops α₁, α₂ inside and β₁, β₂ outside are fixed, lk(α_i, β_j) = δ_ij, and the intersection form of F is the linking pairing. So H₁(F)^{Z_p} contains a rank-4 lattice with form H ⊕ H. | [CLASSICAL] |
| Lemma 5.1 | For Z/p ⊂ MCG(F): form on H₁(F)^{Z/p} is (pH)^{g−1} ⊕ H if free, (pH)^g otherwise. Mod p the rank is ≤ 2. | [CLASSICAL]; free case [COMPUTED] for p = 2, 3, 5 (`checks/cup.py`: invariant lattice pH ⊕ H, Smith form 1,1,p,p) |

Verdict. Candidate (3). Seed claim S9 (χ, Lefschetz) is [KILLED]: P never uses χ; the genus of F is unknown
(P Rem. 4.15). The clash is "coarse invariants carry a unimodular block of rank 4" against "invariants of a
cyclic cover carry p times the quotient's form, except one hyperbolic plane".

Sharper question. What exactly is the fine class, and is there more than one?

## Loop 2 — Pardon's fine class is a colour, and there is one for every scale

Reflect. (1) A loop around a handle. (2) A locally constant function on an orbit. (3) A Čech 1-cocycle from
Mayer–Vietoris. (4) An eigenclass of a character. (5) A single class. (6) An infinite family.

Distill. Write the class down; ask what its stabiliser is.

Investigate. P Lemma 4.7; `pardon_digest.md` Loop 2 and Round 2.

Analysis. K ∩ L = Z_p x₁ ∪ Z_p x₂ is a Cantor-type set. For every k ≥ 1 put

    q_k = indicator of p^k Z_p · x₁   (one colour of the p^k-colouring of the orbit),
    c_k = δ(q_k) ∈ Ȟ¹(Z)              (δ = Mayer–Vietoris connecting map).

| Fact | Status |
|---|---|
| P uses only q₁; α q₁ − q₁ is not in the image of Ȟ⁰(K) ⊕ Ȟ⁰(L), so the action on Ȟ¹(Z) is nontrivial. | [CLASSICAL: P Lemma 4.7] |
| The stabiliser of c_k is exactly p^k Z_p; the translates of c_k span a full copy of the regular representation of C_{p^k} (indicators on the first endpoint orbit are extended by zero on the second), so there is one eigenclass for each character of order dividing p^k. This is for a free endpoint orbit; an orbit with stabiliser p^j Z_p stops at depth j. | [DERIVED: `pardon_digest.md`] |
| Picture: Z is a handlebody with a Cantor set of tiny 1-handles attached; c_k says "this handle belongs to colour 0 at depth k". By Alexander duality the dual objects are small cycles in the complement linking one colour's handles. | [DERIVED] |
| Self-similarity: restricting to p^k Z_p ≅ Z_p reproduces the same picture one level down. | [DERIVED] |
| The construction of Z, U and the family c_k uses nothing three-dimensional (in R^n the duals are (n−2)-cycles). | [DERIVED: line-by-line check in `pardon_digest.md` §3.1] |

Verdict. This is the infinite, scale-free family of geometric classes the request asked to be gleaned from P.
P needs only the first of them.

Sharper question. If Z, U and c_k exist in every dimension, what stops Pardon's ending from running there?

## Loop 3 — What lifts to high dimensions and what does not

Reflect. (1) The lattice of surfaces. (2) Homotopic implies isotopic. (3) Nielsen realisation. (4) The surface
lemma itself. (5) The pairing H₁ × H_{n−2}. (6) Freeness. (7) Nothing: it all lifts.

Distill. Look for honest finite-group actions on closed manifolds of dimension ≥ 4 that fix a unimodular block
and still act nontrivially.

Investigate. `pardon_digest.md` Loop 3; `skeptic_report.md` Loops 2 and 5; `checks/models.py`.

Analysis.

| Item | Lifts? | Evidence |
|---|---|---|
| Local reduction, invariant metric, plus-operation, Z, U, c_k | yes | [DERIVED] |
| Lattice of incompressible hypersurfaces; homotopic ⇒ isotopic; trivial self-homotopy ⇒ trivial mapping class; Nielsen realisation | no | [HEURISTIC/recalled]; no analogue known |
| "Order-p action fixing a rank-4 unimodular block is impossible" in dimension ≥ 4 | no | [DERIVED: skeptic] Σ_g × S² × T² translated freely on a circle factor, with p copies of S³ × S³ summed along a free orbit, has exact order p in the mapping class group, acts nontrivially on H³, and fixes a unimodular skew block of rank 4g. |
| Homology-level data alone | no | [DERIVED] I₄ ⊕ A with A of order p in Sp(2g−4, Z) fixes H ⊕ H; in dimension 2 the bound comes from finite order in MCG, i.e. from realisation. |
| "Invariant class of square 1 forces p ∤ σ" | no | [COMPUTED: `checks/gsign_examples.py`] T² × S² with a free C_q translation plus q copies of CP² along a free orbit: an invariant class of square exactly 1, yet σ = q and the character is regular. Invariance is not integral descent. |

Verdict. Lead reading R4 is corrected: P's fixed class is not canonical, and Nielsen is essential to P. In
dimension ≥ 4 no pairing argument on H₁ × H_{n−2}, and no single invariant vector, can produce the clash. What
survives is the whole middle-dimensional symmetric form, read through its signature character. Rationally
"form × p" is invisible (scaling does not change a signature), so the high-dimensional clash has to be
"regular character against total 1", not "p times a form against a unimodular form".

Sharper question. Where does a signature equal to 1 come from, as something one can picture?

## Loop 4 — The unit: where the projective plane lives

Reflect. (1) A level set of the averaged map. (2) MS §20 slice signature. (3) A class on the orbit space.
(4) The line CP¹ ⊂ CP². (5) A Maslov index of three lines. (6) A cobordism class.

Distill. Separate "signature of an actual submanifold" from "a number computed after forgetting the action".

Investigate. `milnor_stasheff_digest.md` Loops 1, 2, 5; `endgame_digest.md` Loops 1, 9.

Analysis.

| Fact | Status |
|---|---|
| Thom: a boundary has signature 0 because L = im(H^{2k}(W) → H^{2k}(∂W)) is a Lagrangian. | [CLASSICAL: MS Lemma 19.3, p. 224] |
| Hirzebruch: σ is a cobordism invariant realised by products of CP^{2k}; in CP² the visible generator is a line CP¹ with self-intersection +1. | [CLASSICAL: MS Cor. 18.9, Thm 19.4] |
| MS §20: for f: W → S^N the signature of a generic fibre is ⟨l(W) ∪ f*u, [W]⟩; the classes l_i are a "signature density", a system of classes each recording the signature of a slice; the germ on B_r × CP² does not depend on r. | [CLASSICAL: MS Lemmas 20.1–20.5, Thm 20.6] |
| Wall: CP² minus a ball is two copies of D² × D² (each of signature 0) glued along S¹ × D² with corner T². The whole +1 is the Maslov index of three lines in H₁(T²; R): the meridian, the longitude and the diagonal. | [CLASSICAL: W69 p. 269, Thm p. 271] |
| A continuous invariant map need not have a manifold fibre (collapse an inner ball; the zero set then has interior). | [KILLED as literal slicing: skeptic Loop 1] |
| In D the projective plane appears only after forgetting the action and moving the map, through a finely divided cylinder, to a homeomorphism with a fixed flag of equators; one endpoint keeps CP² and gives +1. D yields +1, not +2. | [DERIVED from D pp. 39–43] |
| In O there is no projective plane: the unit is a degree-one map to S^d (d odd) and a class u_d measured on a ruler with step 1/L_d. | [DERIVED from O pp. 25–30] |

Verdict. Seed S2 is refined: the unit is homotopy-theoretic and scale-free, but it is a statement about the
honest manifold S^n × CP² (or S^d), never about a wild quotient. The smallest thing to picture is three circles
on a torus.

Sharper question. Can the tower of quotients X_{i+1} → X_i turn this unit into "1 = p · 1" directly?

## Loop 5 — The tower paradox is false as stated

Reflect. (1) Degree of X_{i+1} → X_i. (2) Transfer on Thom classes. (3) Signature multiplicativity for covers.
(4) Yang's top class. (5) Rational cohomology manifolds. (6) Quinn's index.

Distill. Compute what the pulled-back orientation class does; look for a Poincaré complex where a cover does
not multiply the signature.

Investigate. `skeptic_report.md` Loop 1; `endgame_digest.md` Loop 2; `controlled_lit_digest.md` Loops 1–2;
`milnor_stasheff_digest.md` Loop 3.

Analysis.

| Claim | Status |
|---|---|
| The classes τ_i = F̄_i*u satisfy a_i*τ_i = τ_{i+1} and evaluate to 1; each spans a split copy of Z. | [DERIVED] |
| "So τ is infinitely p-divisible" (seed S3). | [KILLED: a split unit is never divisible; pullback persistence carries no division relation] |
| D compares neighbouring stages by a transfer. | [KILLED: D refines S^n × CP², not the quotients; the extracted forms obey no i → i+1 law. Counter-model: regular rank-one forms in even stages, zero in odd stages] |
| A p-fold cover of a Poincaré complex multiplies the signature by p. | [KILLED: W67 Cor. 5.4.1 gives a Poincaré 4-complex with π₁ = Z/p and σ = 8 for both the complex and its cover (E₈ on the trivial character, four hyperbolic planes on the others)] |
| For closed topological manifolds σ(cover) = d · σ(base). The proof uses exactly: a local L-class, its naturality under the covering, and π_*[M~] = d[M]. | [CLASSICAL: MS §20 route; Schafer 1970; LS Thm 0.2] |
| The quotients M/K_i are rational cohomology n-manifolds, so every rational degree argument survives the hypothetical action; p is a unit in Q. They fail to be manifolds exactly at p (integral dimension n + 2). | [CLASSICAL as reported: Biller 2003, Yang 1960; opened by `controlled_lit_scout`] |
| Quinn's local index distinguishes 1 from a multiple of p. | [KILLED: the index is local, hence unchanged in covers, and the quotients are not ANRs] |

Verdict. Degree arguments and global Poincaré duality cannot produce the contradiction. The dividing line
between Wall's complex and a manifold is local Poincaré duality.

Sharper question. What exactly is "local duality at small scale", and is small mesh enough?

## Loop 6 — Small mesh is not enough; what is

Reflect. (1) Displacement ≫ bandwidth of the form. (2) Bandwidth of form and inverse. (3) All duality data
controlled. (4) A threshold depending only on displacement. (5) A non-effective threshold. (6) Spectral gap.

Distill. Build exact matrices; reverse the quantifiers by contradiction.

Investigate. `checks/models.py`, `checks/fixed.py`; `skeptic_report.md` Loop 3; `endgame_digest.md` Loop 3.

Analysis.

| Statement | Status |
|---|---|
| Local form, global nonsingularity, large displacement ⇒ trace of g vanishes. | [KILLED: n = qL points on a circle, form (2 − 1/n²)I + S + S⁻¹; every nonidentity element has signature trace ±2] |
| Banded form and banded inverse with displacement merely larger than both bands ⇒ vanishing. | [KILLED, COMPUTED: rational Walsh-conjugate example, bands ≤ 7, shift 8, displaced trace 4] |
| For a fixed compact free detector T, fixed quotient C_m, and strict 4-dimensional rational free-sheet Poincaré packages (differential, duality, inverse and both homotopies controlled): there is one radius r_*(T, m) below which the signature character vanishes off the kernel, independent of the group size and ranks. | [DERIVED, conditional on D's support and extraction interface, non-effective: stack a sequence of bad examples into one sequence object] |
| A computable threshold from displacement alone. | [OPEN] |

Verdict. Seed S10 ("G-signature theorem for approximate manifolds") survives only in the conditional,
non-effective form above. `controlled_lit_scout` found no published theorem of this kind; the nearest
frameworks are Ranicki–Yamasaki controlled L-theory and Carlsson–Pedersen descent.

Sharper question. Granting control, what is the mechanism of divisibility, in pictures?

## Loop 7 — Sheets, the detector sphere, and equal shares

Reflect. (1) Literal disjoint sheets of a manifold. (2) A rotating label on a sphere. (3) Transfer of an
integral class. (4) Nilpotence of a sheet defect. (5) Equidistribution over characters. (6) A measure on the
detector.

Distill. Follow D's labels; test "measure on the detector" against Wall's Hopf example.

Investigate. `endgame_digest.md` Loops 1, 3, 5, 6, 7; `skeptic_report.md` Loop 4; `checks/gsign_examples.py`.

Analysis.

| Fact | Status |
|---|---|
| Detector: on the buffered free patch, local sheet coordinates c_j and a partition of unity λ_j give a unit vector (√λ_j · c_j)_j in T = S^{2b−1}; changing sheet rotates it. T is the unit sphere of C^b with C_p rotating, i.e. the universal cover of a lens space; the detector is upstairs. | [DERIVED from D pp. 23–24] |
| Over each of s compact trivialising patches of T → T/C_p the p sheets have a positive gap; small propagation makes "tensor with the p cosets" the same as "p copies". Mayer–Vietoris over the patches gives (p − τ)^s = 0 on the class. | [DERIVED, conditional: D Lemmas 7.1–7.2, Thm 7.3] |
| Consequence: the signature character vanishes off the kernel, so signed multiplicities m(χ) are constant on cosets of the inflated characters, so p divides σ. The same argument with m = p^k sheets gives p^k ∣ σ. | [DERIVED, conditional; the p^k form is a deduction, not D's wording] |
| "Signature is a measure on patches of the detector." | [KILLED: W69 p. 269, two pieces of signature 0 glue to signature 1. D's local operation is an isometry of categories, not a number per patch] |
| "The corner normalised by 1/q is a Haar-normalised (von Neumann) signature." | [KILLED: D rescales the form by a positive rational, which leaves the signature unchanged, and takes the unnormalised integer signature] |
| "A unit invariant line suffices." | [KILLED, COMPUTED: the regular form I/m has invariant diagonal of square 1 and σ = m; the projection onto it has propagation diam(T)] |
| Equidistribution over characters ⇔ the character vanishes off the identity. It is implied by freeness on a manifold but not equivalent to it. | [COMPUTED: a non-free rotation example with the same regular character] |
| What would certify an integral unit: an integral norm witness B(Nx, y) = m·B(x, y), or integral descent of the class with π_*[X] = m[B], plus a metabolic complement for the whole form. None is supplied by the rational corner. | [DERIVED; the last sentence is OPEN] |

Verdict. The honest picture of divisibility is on the character side: an integer weight on each character,
forced to be constant on cosets of μ_m. Seed S7 is refined accordingly.

Sharper question. What, literally, persists from scale to scale?

## Loop 8 — The scale-free object: one charge on the Prüfer circle

Reflect. (1) A restriction-compatible list of multiplicities. (2) A tower of detector classes. (3) A charge on
subsets of Λ. (4) Haar measure on Z_p. (5) Nested angular sectors. (6) The compatible classes τ_k.

Distill. Name the domain and the value group first.

Investigate. `endgame_digest.md` Loops 2, 7, 8; `checks/TOY_MODELS.md` Round 2; `fig_haar_vs_integer.png`.

Analysis.

| Fact | Status |
|---|---|
| O: A ↦ z_A(a) is finitely additive on all subsets of Λ (integrally), invariant under rotation by every p-power root of unity (rationally), total 4·u_d, values on a fixed ruler L_d⁻¹Z. | [DERIVED from O Def. 6.3, Props 6.4–6.7, Thm 6.8; conditional on O's inputs] |
| D as written: stagewise integer multiplicities m_i on μ_{p^i}, μ_p-invariant for late i, total the constant tail 1; no restriction law between stages. | [DERIVED from D §§6–7, 15–16] |
| Conditional extension of D with nested detectors T_k = Z₊/K_k: one charge 𝔡 on subsets of Λ with values in Z^N / Z^(N), invariant under all of Λ, total the constant tail 1. | [DERIVED, not in D; assumes the realisation interface at each fixed k] |
| Sectors A_{k,j} = {angle in [j/p^k, (j+1)/p^k)} ∩ Λ: each is a transversal of μ_{p^k}, each splits into its p children. The branch w_k = charge(A_{k,0}) must satisfy w_0 = total, p · w_{k+1} = w_k. | [DERIVED] |
| Digit reversal sends sectors to balls of Z_p, so a rotation-invariant charge pushes forward to (total) × Haar on clopen sets. This is a bijection of partitions, not a group map. | [COMPUTED: levels 0–4, p = 2, 3, 5] |
| The tail (p^i)_i is divisible by every p^k and is realised by regular characters. Only the constancy of the total, supplied by the degree-one normalisation, makes divisibility impossible. | [DERIVED] |
| One partition already suffices: m ∤ L·c for one m = p^k (D: k = 1; O: any p^k > 4L_d). | [DERIVED] |

Verdict. This answers the central question. The infinite sequence is the branch w_0, w_1, w_2, … with
w_0 = 1 (or 4u_d) and p · w_{k+1} = w_k. It is scale-free because the sector A_{k,0}, rescaled by p^k, is the
whole circle again, mirroring p^k Z_p ≅ Z_p. It is a sequence of incompatible requirements on a hypothetical
action, not a sequence of existing nonzero classes. Seed S8 is refined; the Haar picture is exact on the
character side and false as a spatial measure.

Sharper question. Which honest manifolds with circle or cyclic actions show the two behaviours side by side?

## Loop 9 — Circle actions and lens spaces: the two behaviours side by side

Reflect. (1) CP² with a circle or torus action. (2) A fixed-point-free circle action. (3) A free cyclic
action. (4) Lens spaces as boundaries of disc bundles. (5) The solenoid suspension. (6) Circle bundles over
the orbit space. (7) ρ-invariants of lens spaces.

Distill. Compute the signature character on the Prüfer circle for each model; find an object on which Z_p
literally becomes a circle.

Investigate. `circle_lens_digest.md` Loops 1–3 and Round 2; `checks/circle_lens_{gsig,spectrum,tower,maslov}.py`;
`controlled_lit_digest.md` Loops 5–6; `skeptic_report.md` Loop 6. Sources opened by the peers:
Atiyah–Singer III, Gordon, Orlik–Raymond, Bredon–Raymond–Williams (BRW), Lück–Schick.

Analysis.

| Model | Signature character on Λ | Status |
|---|---|---|
| Connected group: Sign(g) is constant on components, so for C_{p^a} ⊂ S¹ acting on CP² all the mass sits on the trivial character: m(1) = 1, m(χ) = 0 otherwise. | one spike | [CLASSICAL: Atiyah–Singer III p. 578; COMPUTED for five weight vectors] |
| Fixed-point-free circle action on a closed manifold: σ = 0. | zero | [CLASSICAL: Atiyah–Singer III Thm 8.11, (7.9)] |
| Free C_n on a closed manifold X: m(χ) = σ(X/C_n) for every χ, so σ(X) = n · σ(X/C_n). Cobordism proof: Ω_{4k}(BG) ⊗ Q = Ω_{4k} ⊗ Q, so a free G-manifold is, rationally and up to bordism, |G| sheets permuted by G. | uniform | [CLASSICAL: Gordon Lemma 3, Thm 5; Atiyah–Singer III Thm 6.12; Conner–Floyd as reported] |
| "A free Z[G]-module with invariant form has uniform spectrum." | anything | [KILLED, COMPUTED: a random invariant form on Q[C₄] has m = (−1, 1, 1, 1)] |
| Lens space L(p^k, 1) = ∂ D(O(−p^k) → CP¹); form ⟨−p^k⟩, |σ| = 1, linking form −1/p^k. The tower D_j → D_{j−1} has degree p but is branched, so |σ| = 1 at every level is allowed. | — | [CLASSICAL: Orlik–Raymond §3.9; COMPUTED] |
| ρ-invariants of lens spaces are nonzero cotangent sums; they illustrate why boundary signatures need care. Neither manuscript mentions them (see Loop 13). | — | [APS II recalled, not opened] |

Z_p as a circle [CLASSICAL: BRW Prop. 2.1, Lemma 2.2; DERIVED for the rest]. Let Σ_p be the p-adic solenoid.
M′ = M ×_{Z_p} Σ_p is the mapping torus of a generator: a genuine (n+1)-manifold on which the compact
connected group Σ_p acts, freely when Z_p acts freely, with M′/Σ_p = Y = M/Z_p. Its finite stages
E_i = X_i ×_{G_i} S¹ are principal circle bundles over Y with Euler class z_i ↦ 1/p^i ∈ Z[1/p]/Z = H²(BZ_p; Z),
and M′ = lim E_i. The classes satisfy p·z_{i+1} = z_i and z_k² = 0. So the Prüfer class is the Euler class of
"a free circle action whose circle gets p times longer at every stage".

| Slogan | True version | False version |
|---|---|---|
| "Z_p acts like a fixed-point-free circle, so the signature vanishes" | After one suspension Z_p is a free action of a compact connected group on a genuine manifold. A single quotient C_m forces m ∣ (total), not zero. | Coarse normalisation fixes only the value at the identity; "the signature is 0" does not follow, and the regular representation has a fixed positive line. |
| "The E_i bound disc bundles, so signatures vanish at every scale" | [HEURISTIC] if X_i had rational duality the defect would be a pairing with z_i, which is rationally zero. | The X_i are wild; no signature of E_i is defined without the controlled duality input. |

Gate test [DERIVED: `circle_lens_digest.md`]: the Prüfer class alone fails the Menger gate (it exists on
Menger-type orbit spaces too). It is a detector, not a duality input.

Verdict. Seed S4 refined (sign ⟨−p^k⟩; "free" is needed for the disc-bundle argument). Seed S8 refined
(z² = 0 replaces the cup-length statement). The trichotomy in the main document is the picture to keep:
C_m gives m sheets, S¹ gives a fibre that bounds, Z_p would need p^∞ equal integer shares of 1.

Sharper question. Can the divisibility side be done by actual cobordisms instead of chain algebra?

## Loop 10 — The cobordism route and where it stops

Reflect. (1) Thom: bounding kills the signature. (2) Conner–Floyd: free bordism to sheets. (3) Cut and paste
into sheeted pieces. (4) A relative bordism for one two-patch overlap. (5) Manifold realisation of the
equivariant corner. (6) Bordism classes of hypersurfaces in Pardon's U.

Distill. Identify which bordisms are already present in D, and which obstruction blocks the rest.

Investigate. `endgame_digest.md` Loops 4–6; `controlled_lit_digest.md` Loop 3 (candidates A–D) and Loop 6;
`milnor_stasheff_digest.md` Loop 5; `pardon_digest.md` Loop 3 and Round 2.

Analysis.

| Route | Status |
|---|---|
| Actual manifolds already in D: S^n × CP², its finely divided cylinders, the disc pieces and equatorial interfaces of the flag. The cylinder is a genuine cobordism that changes labels in small steps. | [DERIVED from D Lemma 15.1] |
| Closed case: a free G-manifold is rationally G-bordant to G × (X/G); the signature is a bordism invariant; hence equal shares. This is the s = 1, global-colouring picture. | [CLASSICAL] |
| Cut and paste the wild slice into sheeted pieces. | [KILLED as stated: W69. Gluing along corners adds Maslov triple indices whose Lagrangians stop being sheeted once a loop with nontrivial holonomy closes up; this is where Wall's non-multiplicative examples live] |
| Manifold realisation of the 1/q-normalised corner. | [OPEN; blocked at the prime p, where the quotients are not homology manifolds] |
| Pardon-style: bordism classes of hypersurfaces in the genuine manifold U with the action of a finite quotient. | [HEURISTIC; the equivariant object gives a virtual character, not an action on a number; no realisation theorem] |
| Smallest open problem: realise the compensated transition on ONE two-patch overlap of the detector by a relative geometric bordism whose forgotten flag has exactly the prescribed scalar boundary, or realise ONE angular sector A_{k,j} by a geometric representative. | [OPEN: `endgame_digest.md` Loops 5, 9] |

Verdict. Open Frontier O1 of the earlier audit is unchanged, but it is now localised: one overlap, or one
sector. The cobordism language is exact for closed free manifolds and for the scalar half of D; the
equivariant half is algebraic only.

Sharper question. Which of the seed claims survive all six gates?

## Loop 11 — Adversarial pass

Reflect. Gates from the earlier paper: (1) Menger compacta, (2) Walsh, (3) S³ × R^{N−3} with a finite cyclic
group, (4) a smooth 4-manifold with fixed points, (5) cut-first transversality, (6) p = 2.

Distill. Run every seed claim and every lead reading through the gates; keep only what passes.

Investigate. `skeptic_report.md` (60 gate cells in round 1, 48 in round 2, plus the refereeing round on the
integrated document); peers' cross-checks.

Analysis.

| Seed claim | Outcome | Reason |
|---|---|---|
| S1 one fine scale suffices | refined | one late common coordinate; evaluation at a prescribed stage is not a function on the tail |
| S2 slice signature as the unit | refined | homotopy-theoretic, on S^n × CP² only; no literal invariant slice |
| S3 tower paradox "1 = p · 1" | killed | split unit; no stage-to-stage transfer; Wall's complex |
| S4 circle model | refined | sign; freeness needed for the disc bundle |
| S5 degree toy with a global colouring | confirmed | exact only for one orbit or a global colouring |
| S6 why duality, not homology | confirmed | Wall; rational cohomology manifolds |
| S7 divisibility as colouring | refined | character side only; not a spatial measure |
| S8 Fourier dual on the Prüfer circle | refined | a finitely additive charge; z² = 0 |
| S9 Pardon parallel via χ | killed, replaced | lattice form on invariants; Tate defect |
| S10 G-signature for approximate manifolds | killed in naive form, kept conditionally | needs full controlled duality; threshold non-effective |
| R2 "both proofs carry one unit of slack" | corrected | P: the unit hyperbolic plane is a Tate defect (hence genus two). D has +1 and needs only p ∣ σ. The doubling at p = 2 belongs to the reflected free draft (σ = 2), not to D |
| R4 Pardon's surface ↔ bordism class | weakened | a heuristic parallel only |
| R6 invariant classes are pullbacks | restricted | true on closed manifolds with the stated vanishing; says nothing about the rational corner |

Verdict. Two seed claims and one lead reading were wrong; six were sharpened. None of the surviving statements
is a new theorem about Z_p actions.

Sharper question. What is the shortest honest statement of the geometric core, and what should the restarted
project aim at?

## Loop 12 — Synthesis

Reflect. (1) Keep the tower picture. (2) Keep the sheet picture on the detector. (3) Move everything to the
Prüfer circle. (4) Pardon's Z and U in all dimensions. (5) The solenoid suspension. (6) One-sector realisation.

Distill. (3) as the statement, (4) and (5) as the geometry that carries it, (6) as the target.

Analysis. The core, in three sentences (as corrected by the refereeing round, Loop 13).

1. Unit. Small motion gives an invariant degree-one test. P: two symplectic pairs of loops fixed in homology.
   D: a forgotten, orientation-corrected scalar class of signature +1. O: total coefficient 4 on a lattice of
   step 1/L_d.
2. Equal parts. P: a finite action on a closed surface has mod-p rank at most two on invariants (one
   exceptional plane). D, conditionally: the signature character vanishes off the kernel, hence equal
   multiplicities within each orbit of inflated characters. O: equal rational sector classes. On closed free
   smooth manifolds the uniform-weight statement is classical.
3. Scale-freeness. On nested sectors of the Prüfer circle, p^k · w_k = total. O: total 4, contradiction at
   p^k ∤ 4L_d (the first step need not fail). D as written: one late μ_p test, p ∣ 1. Only a compatible
   free-detector extension, not stated in D, gives a recurrence, with tail-valued w_0 = [1].

Everything in sentence 2 beyond closed manifolds is conditional on the manuscripts' algebraic interfaces.

Cleanup. Seed file left as written, with corrections recorded here. Scripts: `checks/run_all.sh`.
The main document is `ENDGAME_GEOMETRY.md`.

---

## Loop 13 — Refereeing round on the integrated document

Question. Does the integrated document say anything false, stronger than its sources, or readable as a proof
claim?

Method. The adversarial referee read `ENDGAME_GEOMETRY.md` and this ledger against the digests
(`review/skeptic_report.md`, Round 3, sixteen items); the endgame auditor checked every statement about D and
O against the manuscripts (eight items). Where this loop and Loops 1–12 differ, this loop wins.

| # | Earlier wording | Verdict | Corrected wording |
|---|---|---|---|
| 1 | "w_0 = 1, p·w_{k+1} = w_k; the first step already fails" for both D and O | [KILLED] | O: w_0 = 4 on (1/L_d)Z, choose p^k ∤ 4L_d. D: one late μ_p test; recurrence only in an unstated extension, tail-valued. Keep p^k·w_k = total rather than dividing. |
| 2 | One common theorem "character regular off the kernel" for P, D, O | [KILLED] | P compares mod-p rank; D gets vanishing off the kernel (conditional); O gets equal rational sector classes and has no CP² slice. |
| 3 | Trichotomy with "Cantor × CP² of total signature 1" | [KILLED] | Single-orbit cartoons. Cantor × CP² has no manifold signature; S¹ × CP² is five-dimensional and bounds; the exact statement is the clopen-colouring degree count. |
| 4 | "D and O must remove lens ρ-defects; factor 2 lost at p = 2" (Loop 9) | [KILLED] | Lens corrections are an illustration; neither manuscript mentions ρ; the factor 2 is about the displayed lens computations; APS recalled, not opened. |
| 5 | "Nielsen cannot be avoided"; "cokernel exactly p" | weakened | P uses Nielsen; a matrix alone does not give the bound; integral cokernel Z/p, invariants mod norms (Z/p)² in the free model. |
| 6 | "c_k exist in every dimension" | weakened | Persist under the same endpoint and connectedness hypotheses; free endpoint needed for the infinite family; handles are a cartoon. |
| 7 | "no pairing argument can work in high dimensions" | weakened | The breakers kill the unrestricted rank and invariant-unit shortcuts only (q odd in the CP² example). |
| 8 | MS slice signature for "a map from a manifold" | sharpened | Closed oriented PL rational homology manifold, simplicial map, fibre over a top simplex. |
| 9 | "Wall p. 269: meridian, longitude, diagonal" | sharpened | Wall gives the Hopf-disc corner example; the three-slope identification and sign are a separate computation. Wall 1967 defeats signature multiplicativity for odd p, not the degree formula. |
| 10 | "free module: anything"; Conner–Floyd as CLASSICAL | sharpened | Conjugate weights still agree; Conner–Floyd recalled, not opened; Gordon pp. 166–167 opened. |
| 11 | "free circle action whose circle becomes p times longer" | [KILLED] | Free solenoid action; circle maps of degree p; Euler classes may vanish. |
| 12 | "one finite quotient forces m ∣ total" unconditional | sharpened | Classical for closed free manifolds; for D conditional on the support, duality and extraction interface. |
| 13 | "every degree argument survives"; "fail exactly at p"; Yang opened (Loop 5) | [KILLED] | Rational structure gives no integer divisibility; Biller Thm 4.4 hypotheses stated; Yang recalled, not opened. |
| 14 | "1/q", CP² "appears after forgetting" | sharpened | q_i = number of compensated sheets; CP² is an ambient factor throughout, isolated after forgetting. |
| 15 | Loop 6 alternating-line example; "invariance" versus norms | sharpened | n = qL even and ≥ 6; B(Nx, y) = m·B(x, y), so a unit pairing contradicts norm membership, not invariance. |
| 16 | "digit reversal pushes the charge to Haar" as a computed fact | sharpened | The script checks the partition combinatorics; equal masses follow from assumed invariance and additivity. |

Auditor's additions: Z₊ excludes only fixed points of the subgroup; D's nilpotent defect lives on controlled
L-groups; blur ≪ mesh is optional; the control threshold is for strict rational 4-dimensional free-sheet
packages in degrees 0–4 with a common propagation bound on all witnesses; O frame order is collapse to W⁺,
through Y, back to S^d, with L_d fixed before m.

Verdict. The document survives as an exposition with a research plan. The unifying slogan was too strong and
is replaced by three separate statements.

## Loop 14 — The one-sector bordism problem as a standalone note

Question. Can restart item 3 (realise one sector, or one two-patch transition, by a bordism) be stated as a
problem someone could work on?

Outcome. `open-problems/ONE_SECTOR_BORDISM.md`. Four things changed in the writing.

| Item | Status | Content |
|---|---|---|
| Closed model | [DERIVED] | Sector = quotient with flat line bundle; in dimension four Ω_4(BC_m) = Z by signature, so the quotient with its covering is bordant to σ copies of CP² with trivial covering; two sectors are compared by gluing two copies of that bordism at the trivial end. |
| First formulation of the problem (cycle V over the quotient, rotate by bordism, total = unit) | [KILLED] | For closed manifolds over BG the rotation is automatic and the total alone forces the contradiction; a cylinder cannot change holonomy; a full Prüfer sector is not a finite bundle; O's classes live in odd degree over a sphere; D's reduction gives a free residual C_p only. |
| Problem B (control side) | [OPEN] | On Ranicki–Yamasaki's controlled group of the lens quotient with coefficients Q: every class rationally a multiple of CP² over a point (expected from stability); the comparison with D's sequences and eventual relation is the open part. |
| Problem B′ (corners with holonomy) | [COMPUTED] + [DERIVED] + [OPEN] | Algebraic graph triples are not regular (two tori, Dehn twist, m = 3: regular minus trivial). The χ-dependent part of the graph cocycle is a coboundary on C_m × Sp(2g, Z) by a splitting argument found in refereeing, conditional on the cocycle identity. Open: reduce an actual closed sheeted decomposition to a closed chain of graph triples. |
| Problem A (hypothetical side) | [OPEN] | A schema: cycles, comparison map to a torsion-free group with a lattice fixed in advance, a common multiplier, bordisms between neighbours. The definitions are part of the problem. |
| Routes "average the slices over Haar measure" and "fill Pardon's surface inside U" | [KILLED] | Haar weights do not normalise a signature; the surface generates H_2(U). |

Scripts: `checks/sector_comb.py`, `checks/corner_holonomy_maslov.py`, `checks/make_figure_one_sector.py`.
Refereeing: `review/skeptic_report.md` Rounds 4, 4b, 4c (19 + 7 items applied; final verdict: fit to circulate as an open-problem note).

## Loop 15 — A learning path keyed to the sharper questions

`LEARNING_PATH.md`: ten stages, one per sharper question of Loops 1–14, each with a picture, opened pages,
hand exercises, a script to compare with, and the area it opens. Refereed for factual errors (Round 5, ten
replacements applied; one more to Stage 10 in Round 6). A study guide, not an argument.

## Loop 16 — The eight areas, worked

`areas/README.md` and `areas/01`–`08`. One module per area of the learning path's last table, each with a
figure and a script `checks/areaNN_*.py`. Refereed module by module (Round 6).

| Item | Status | Content |
|---|---|---|
| The unit as a corner term | [CLASSICAL] | Slopes (1,0), (0,1), (1,1) on one torus give Wall's correction +1; the triangle of CP² shows the same (01, 02). |
| Equal weights for closed free actions | [CLASSICAL] | Ω_4(BC_m) ≅ Z by the quotient signature; Conner–Floyd (19.1) p. 51 now opened, upgrading earlier RECALLED citations (04). |
| Boundary deviations are −ρ | [CLASSICAL] | APS II (2-4), (2-5), (2-12) with signs pinned to the printed formulas; ρ-invariants are not multiplicities (03). |
| Per-sheet averages lose the comparison | [DERIVED] | Totals 1 and 0 both tend to 0 after division by the sheet count; a band model tends to −1/3 (07). |
| Small mesh is not control | [COMPUTED] | Banded form with long-range inverse and positive projection decaying like 1/(πd) (05). |
| Identification of controlled groups with homology over Q | [OPEN] | The opened statements are for R = Z; Problem B(a) still needs the rational case written out (05). |
| Equal twisted signatures on normal Witt spaces | [DERIVED] | On closed oriented Whitney-stratified normal Witt spaces of dimension 4k, finite-holonomy unitary lines defined on the whole space give the ordinary signature via Banagl–Cappell–Shaneson Thm 1 applied to the underlying real system. This bypasses, does not prove, corner cancellation (06). |
| Stage 10 wording on the Haar average | [DERIVED] | For a free action M/K_i → M/H is a regular p^i-sheeted cover; the non-cover is M → M/K_i (08). |
| "Dimension n + 2 means no integral fundamental class" | [KILLED] | Does not follow from dimension alone (08, referee). |
| Direct cancellation of corner terms from sheeted gluing data | [OPEN] | Unchanged; now the single place the modules point to (README, last paragraph). |

