# A unit against equal parts, at every scale

A geometric reading of the last third of the high-dimensional Hilbert–Smith arguments, built from Pardon's
three-dimensional proof, Milnor–Stasheff, and manifolds with circle and cyclic actions.

Date: 2026-12-25. Companion files: `LOOP_LEDGER.md` (thirteen refining loops), `sources/` (five source digests),
`checks/` (scripts, `run_all.sh`), `review/skeptic_report.md` (adversarial referee), `figures/`.

## What this document is

It is an exposition and a research plan. It does not prove the Hilbert–Smith conjecture and does not certify
either preprint. Statements about the two manuscripts are conditional on their stated algebraic inputs; for
Dabrowski's that is the controlled-algebra package the earlier audit called Interface 7.1.

Status labels: [CLASSICAL] published and opened by a reader in this group; [COMPUTED] checked by a script in
`checks/`; [DERIVED] a short deduction written out in the cited file; [HEURISTIC] a picture; [OPEN]; [KILLED].

Readings adopted for the dictated request: "add-on sleeve" = a slightly different angle; "Milner and Stashev" =
Milnor–Stasheff, Characteristic Classes; "Herzog-Brooks signatures" = the Hirzebruch signature theorem.

Short names: P = [Pardon](https://arxiv.org/abs/1112.2324); D = [Dabrowski, expanded manuscript](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf);
O = [OpenAI preprint](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf);
MS = [Milnor–Stasheff](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnstas.pdf).

---

## 1. The answer on one page

Suppose H ≅ Z_p acted effectively on a connected n-manifold. The three arguments (P in dimension 3, D and O
in every dimension) can be laid side by side in three steps.

1. A coarse unit. Because the group moves points very little, something of unit size is invariant.
   In P it is a pair of unit linking pairings (two core loops, two dual loops), fixed in homology; it is not
   a degree-one map. In D it is a degree-one map whose forgotten, orientation-corrected scalar class has signature +1 (the auxiliary CP²
   factor). In O it is a degree-one map to an odd sphere, giving total coefficient 4 on a fixed lattice of
   step 1/L_d.
2. Equal parts. Seen through a finite quotient C_m, m = p^k, the action permutes m sheets. In P a finite
   group acts on a closed surface, and the invariant form consists of p-scaled symplectic planes, with one
   plane left unscaled in the free case and none in the branched case; the comparison is of ranks mod p. In D the equivariant signature character vanishes off the kernel,
   so the integer is a sum of equal integral p-tuples. In O the rationalised classes of the m character
   sectors coincide, so each carries 4/m of the unit.
3. The clash. P: rank 4 against rank ≤ 2 mod p. D: p would divide 1. O: 4L_d/m would be an integer strictly
   between 0 and 1 once p^k > 4L_d.

The scale-free object the request asked for lives on the character side. The characters of Z_p are the
p-power roots of unity, the Prüfer group Λ, drawn as points on a circle. Cut the circle into p^k equal
half-open sectors. Each sector splits into its p children at the next level, and the sector at angle zero,
magnified p^k times, is the whole circle again. That is the mirror of p^k Z_p ≅ Z_p. Let w_k be the part
carried by the zero sector at depth k. The requirement is

    w_0 = total,        p · w_{k+1} = w_k.

- In O this is literal after rationalisation: w_0 = 4 in units of ū_d, every w_k lies in (1/L_d) Z, so
  w_k = 4/p^k and the contradiction arrives at the first k with p^k > 4L_d. It need not be k = 1.
- In D as written there is one test at one late stage: total 1 and p ∣ total. The first division by p
  already fails. The full recursion is conditional on a compatible family of free detectors that D does not
  state; in that extension w_0 is the tail class of (1, 1, 1, …) in Z^N/⊕Z, not an integer.

So "p^k not dividing 1 or 2 or something" has three instances: p ∤ 1 (D), p^k ∤ 2 (the reflected free draft
in `free-hs/`, where k = 2 is needed at p = 2), and p^k ∤ 4L_d (O). The sequence is a list of incompatible
requirements, not a list of nonzero classes that exist. [DERIVED: `sources/endgame_digest.md` Loop 8;
COMPUTED for the push-forward of a rotation-invariant sector charge to Haar measure: `checks/TOY_MODELS.md`
Round 2]

![Haar mass against integer weight](figures/fig_haar_vs_integer.png)

What makes the difference between dimension 3 and high dimensions is where "equal parts" comes from. Pardon
gets an honest finite group acting on an honest closed surface (Nielsen realisation), and the rest is
elementary. Neither high-dimensional argument constructs such a carrier. D uses shrinking propagation on a
fixed free detector; O concentrates a positive-degree multiple of the test on one patch and uses an isometry
of coefficient sheaves. That is the part of D and O that is algebra.

---

## 2. What Pardon's paper gives

Verified against the TeX source of P by two readers. Details: `sources/pardon_digest.md`,
`loops/LEAD_NOTES_pardon.md`.

### 2.1 The ending is a lattice argument

- Reduction (P §4.1, "valid in any dimension"): the group acts on an open set between two concentric balls,
  every element within η = 2⁻¹⁰ of the identity. [CLASSICAL]
- Z = K ∪ L: K is the filled orbit of a genus-two handlebody (the handlebody plus wild fuzz of width η),
  L the filled orbit of a tiny arc. [CLASSICAL]
- U = a thin shell around Z is a genuine 3-manifold with H₂(U) = Z. Isotopy classes of incompressible surfaces
  generating H₂(U) form a lattice (least-area surfaces), so a finite orbit has a join, a fixed class [F]:
  an "approximate boundary" of Z. [CLASSICAL: P Lemmas 2.19, 4.10]
- The group maps to the mapping class group of F with finite, nontrivial image. [CLASSICAL: P Lemmas 4.12–4.13]
- Coarse side: two core loops inside and two dual loops outside are fixed in homology; the intersection form
  of F is the linking pairing in R³; so the invariants contain a rank-4 block H ⊕ H. [CLASSICAL: P Lemma 4.14]
- Fine side: for Z/p in the mapping class group, the form on invariants is (pH)^{g−1} ⊕ H in the free case
  and (pH)^g otherwise. Mod p its rank is at most 2. [CLASSICAL: P Lemma 5.1]

Pardon proves the free case by cutting the quotient surface along a curve and gluing p copies in a circle:
the invariants are one torus block plus the diagonal copy of everything else "with its intersection form
multiplied by p".

![Pardon's cut and glue](figures/fig_pardon_cut_glue.png)

Two refinements from this project:

- The free case needs no classification of surface actions. Cartan–Leray gives H¹(F/C_p) → H¹(F)^{C_p}
  injective with integral cokernel Z/p (invariants modulo norms are (Z/p)² in the free model), pulled-back
  classes pair to p times the quotient pairing, and a form vanishing mod p on a hyperplane has rank ≤ 2.
  The one exceptional hyperbolic plane is why Pardon uses genus two: rank 4 beats 2.
  [DERIVED: `pardon_digest.md` Prop. A; COMPUTED for p = 2, 3, 5: `checks/fixed.py`, Smith form 1, 1, p, p]
- P uses Nielsen realisation to get an honest finite action. A symplectic matrix of order p alone does not
  give the bound (I₄ ⊕ A fixes H ⊕ H). Whether some other route avoids realisation is not settled here.
  [DERIVED]

### 2.2 The infinite family of classes in Pardon

K ∩ L is two Cantor-type orbits. For each k ≥ 1 let q_k be the indicator function of p^k Z_p · x₁, one colour
of the p^k-colouring of the orbit, and let c_k ∈ Ȟ¹(Z) be its image under the Mayer–Vietoris connecting map.
The family is infinite for a free endpoint and truncates at depth j otherwise.

- Pardon uses only c₁, to show the action on Ȟ¹(Z) is nontrivial. [CLASSICAL: P Lemma 4.7]
- At a free endpoint orbit the colour indicators give a regular module of C_{p^k} at each finite depth, with
  one eigenclass per character after complexification; the stabiliser of c_k is p^k Z_p. An endpoint orbit
  with stabiliser p^j Z_p truncates the construction at depth j, and P's Lemma 4.5 alone guarantees only a
  non-fixed endpoint. [DERIVED]
- Picture [HEURISTIC]: Z is a handlebody carrying a Cantor set of tiny 1-handles; c_k says "this handle has
  colour 0 at depth k"; its Alexander dual is a small cycle in the complement linking exactly the handles of
  that colour. Restricting to p^k Z_p reproduces the picture one level down. Separate tiny handles are a
  cartoon: the translated arcs need not be disjoint.
- In higher-dimensional charts, under the same endpoint and connectedness hypotheses, the Mayer–Vietoris
  argument and the Alexander dual classes persist, with (n−2)-cycles as duals. [DERIVED: line-by-line check]

![Cantor handles](figures/fig_cantor_handles.png)

So, for a free endpoint, Pardon's construction does contain an infinite, self-similar family of classes attached to a set in Euclidean space. The
family is an induced module (every colour appears equally), which is the first hint that the unit has to
come from somewhere else: from the coarse body.

### 2.3 What does not lift

| Pardon's tool | In dimension ≥ 4 |
|---|---|
| lattice of incompressible surfaces, least-area representatives | no analogue known [OPEN] |
| homotopic ⇒ isotopic; trivial self-homotopy ⇒ trivial mapping class | false in general [HEURISTIC, recalled] |
| Nielsen realisation | unavailable |
| "an order-p action cannot fix a rank-4 unimodular block" | [KILLED] Σ_g × S² × T², translated freely, with p copies of S³ × S³ summed along a free orbit: exact order p, unimodular fixed skew block of rank 4g |
| "an invariant class of square 1 forbids a free action" | [KILLED, COMPUTED] T² × S² translated, plus q copies of CP² along a free orbit, q odd: an invariant integral class of square 1, σ = q, regular character (`checks/gsign_examples.py`) |

Conclusion [DERIVED]. These examples rule out the unrestricted rank shortcut and the invariant-unit
shortcut. They do not rule out every pairing argument or every higher-dimensional realisation. What is left
standing on closed manifolds is the signature character, which is what D uses (D crosses with CP² for that
purpose; O does not cross with CP² and works with a degree on an odd sphere). An integral statement of
Pardon's type survives under a connectivity hypothesis (`pardon_digest.md` Prop. B).

The three-way dictionary P ↔ D ↔ O, row by row with citations, is in `sources/pardon_digest.md` Loop 8.

---

## 3. Signatures you can see

From MS §§17–20 and Wall. Details and page references: `sources/milnor_stasheff_digest.md` Loops 1, 2, 5.

- Thom. If X = ∂W then σ(X) = 0, and the reason is a visible Lagrangian: the classes on X that extend over W.
  [CLASSICAL: MS Lemma 19.3]
- Hirzebruch. σ is a cobordism invariant and the cobordism ring is rationally generated by the CP^{2k}; any
  signature is realised by projective spaces. In CP² the generator one can see is a line CP¹ meeting a
  second line in one point. [CLASSICAL: MS Cor. 18.9, Thm 19.4]
- Slices. For an oriented closed PL rational homology manifold W and a simplicial map f to a sphere with
  dimension difference 4i, MS take the fibre over the interior of a top simplex; its signature is
  ⟨l_i(W) ∪ f*u, [W]⟩, and this is how they define the classes l_i combinatorially. Read this way the l_i
  are a signature density. For the chart product B^n × CP² one uses relative degree; the slice is {y} × CP²
  and the answer does not depend on the radius of the ball. [CLASSICAL: MS Lemmas 20.1–20.5, Thm 20.6;
  HEURISTIC for "density"]
- Covers. σ(cover) = d · σ(base) for closed manifolds, and the proof uses exactly three things: a local
  L-class, its naturality under the covering, and π_*[cover] = d [base]. [CLASSICAL]
- Without a local L-class, multiplicativity of the signature fails (the covering degree formula does not):
  for odd p, Wall's Poincaré 4-complex with π₁ = Z/p has σ = 8 for the complex and for its p-fold cover.
  [CLASSICAL: [Wall 1967](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf), Cor. 5.4.1]

The smallest picture of the unit. [Wall 1969](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf)
(p. 269, theorem p. 271) [CLASSICAL]: the Hopf disc bundle, CP² minus a ball, is two copies of D² × D², each
of signature 0, glued along S¹ × D² with a corner torus T²; the missing ±1 is the Maslov index of the three
kernel lines in the plane H₁(T²; R). Identifying those three lines as meridian, longitude and diagonal (the
three isotropy circles of the toric moment triangle) and fixing the sign is a separate calculation
[COMPUTED: `checks/circle_lens_maslov.py`].

![CP² as three lines](figures/fig_cp2_three_lines.png)

Two warnings that come with these pictures:

- A continuous invariant map need not have a manifold as its prescribed zero fibre (collapse an inner ball:
  the zero set acquires interior). The slice signature is a cohomological number on the honest manifold, not the signature of an
  invariant 4-manifold in the chart. [KILLED as literal slicing: `review/skeptic_report.md` Loop 1]
- The signature is not a measure on pieces with corners. Wall's example is two pieces of signature 0 making
  signature 1. Any "signature per patch" picture is false. [CLASSICAL]

---

## 4. Circle actions, cyclic actions, lens spaces

Details: `sources/circle_lens_digest.md`; scripts `checks/circle_lens_*.py` (figures from
`checks/circle_lens_figures.py`).

Setting: smooth orientation-preserving actions of a cyclic group on closed oriented 4r-manifolds. Write the
signature character as integer weights m(χ) on roots of unity; the signature is their sum. (Characters of a
general C_n lie on the Prüfer circle only when n is a power of p.)

| Action | Weights on the Prüfer circle | Source |
|---|---|---|
| C_{p^a} inside a circle acting on CP² | all mass on the trivial character: m(1) = 1, others 0 (a connected group acts trivially on cohomology) | [CLASSICAL: Atiyah–Singer III; COMPUTED for odd orders] |
| fixed-point-free circle action on a closed manifold | σ = 0 | [CLASSICAL: Atiyah–Singer III Thm 8.11] |
| free C_n on a closed manifold X | uniform: m(χ) = σ(X/C_n) for all χ, so σ(X) = n σ(X/C_n) | [CLASSICAL: Gordon pp. 166–167; Atiyah–Singer III Thm 6.12] |
| free module with an arbitrary invariant rational form | need not be uniform (conjugate characters still agree), e.g. (−1, 1, 1, 1) on Q[C₄] | [COMPUTED] |

![Weights on the circle](figures/fig_spectrum_on_circle.png)

The cobordism reason for the third row: rationally, a closed free G-manifold is G-bordant to |G| disjoint
sheets permuted by G (it need not itself be globally coloured), and the signature character is a bordism
invariant. [Conner–Floyd, recalled, not opened; see `sources/controlled_lit_digest.md` Loop 6]

The trichotomy [HEURISTIC: single-orbit cartoons only]. An invariant map from a free G-space (times CP²)
to R^n has fibres that are unions of orbits.

- G = C_m: one orbit × CP² is m points × CP². Signature m, regular character.
- G = S¹: one orbit × CP² is S¹ × CP², which bounds D² × CP² with the rotation extended over the disc. It is
  five-dimensional and has no signature of its own; the content is that it bounds. In the orbit count a circle orbit has weight χ(S¹) = 0, against
  χ(C_m) = m.
- G = Z_p: one orbit × CP² is a Cantor set × CP², which has no ordinary manifold signature. What is exact:
  a zero set consisting of one free p-adic orbit would already contradict local degree one, because every
  level-k colouring cuts it into p^k congruent clopen parts. More generally [DERIVED:
  `circle_lens_digest.md` Loop 4; checked by the referee]: let K be an isolated fibre of an
  equal-dimensional, orientation-preserving invariant test, with free action. If the orbit space K/Z_p is
  totally disconnected, K has global colourings at every level and p^k divides its local degree for all k.
  Thus for a fibre of degree prime to p some connected component of the orbit space is a nondegenerate
  continuum. No particular continuum is singled out; this is a reformulation, not progress.

![Trichotomy](figures/fig_trichotomy.png)

Z_p inside a connected group [CLASSICAL: Bredon–Raymond–Williams Prop. 2.1; DERIVED for the rest]. Suspend
once. The mapping torus M′ of a generator is a genuine (n+1)-manifold with an action of the p-adic solenoid
Σ_p, a compact connected group; for a free action it is a free solenoid action (not a circle action), with
M′/Σ_p = M/Z_p = Y. Its finite stages E_i are principal circle bundles over Y; the successive maps
E_{i+1} → E_i have degree p on the circle fibres. Their Euler classes z_i ∈ H²(Y; Z) are pulled back from the
universal classes 1/p^i ∈ Z[1/p]/Z = H²(BZ_p; Z), so p · z_{i+1} = z_i; a pullback need not have exact order
p^i and may vanish. This Prüfer class is a detector only: it exists on Menger-type orbit spaces too, so by
itself it cannot give a contradiction. Two cautions: the finite stages are circle bundles over a wild base, and
the construction does not furnish them with manifold duality; and even a bounding argument for E_i would not
be a bounding argument for X_i, because only the finite subgroup preserves that fibre.

The precise true and false versions of the slogan [DERIVED: `review/skeptic_report.md` Loop 6]:

- True for closed free manifolds; conditional for D: under the controlled support, duality and extraction
  interface, a fixed residual detector with group C_m forces m to divide the total. The coarse normalisation
  fixes the value of the character at the identity only.
- False: "the group acts like a fixed-point-free circle, so the signature is 0". The regular representation
  has a fixed positive line; nothing forces zero.

Lens spaces [COMPUTED models]. L(p^k, 1) bounds the disc bundle of Euler number −p^k over CP¹, with form ⟨−p^k⟩ and |σ| = 1.
The tower of these disc bundles has |σ| = 1 at every level because its maps are branched, not coverings.
Lens-space boundary corrections illustrate why signatures of pieces with boundary need care. Neither
manuscript identifies its localisation with removing a ρ-invariant, and the factor of two at p = 2 concerns
only the displayed lens computations. [CLASSICAL: Orlik–Raymond §3.9; Atiyah–Patodi–Singer recalled, not
opened; COMPUTED: `checks/circle_lens_tower.py`]

---

## 5. What one can draw in Euclidean n-space

- The zero set. Choose the subgroup small enough that the averaged chart coordinates F are closer to the
  identity on an isolating boundary than that boundary's distance from zero (orientation preserved). Then F
  is invariant and has local degree one at zero. Z = F⁻¹(0) is a compact invariant
  set, and local degree is an integer-valued, finitely additive, invariant measure on its clopen subsets with
  total 1. If Z had a global p^k-colouring (an equivariant map to C_{p^k}), the colours would be congruent
  clopen sets of equal degree and 1 = p^k · (integer). This is exact for a single orbit.
  [DERIVED; COMPUTED toy: `fig_colouring_s1.png`]
- Why that is not the proof. On a free compact patch the finite-quotient colourings exist locally, but the
  equivariant colourings differ on overlaps by locally constant cyclic translations (`fig_colouring_s2.png`).
  Rational cohomology-manifold structure of the quotient does not supply integer divisibility, since p is
  invertible over Q. [DERIVED; [Biller 2003](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf)
  Thm 4.4 applies on a connected orientable domain with trivial action on top compactly supported cohomology]
- What the signature adds [HEURISTIC]. A point count needs a global colouring. D crosses with CP² to get an
  (n+4)-dimensional class and cuts it n times, down to T × S⁰, leaving a 4-dimensional form for which local
  freeness of the sheets is enough. With s local patches the defect (p·id − τ⊗−)^s vanishes on the
  controlled L-groups, not in the representation ring.
- Scales on one detector patch: kernel blur and mesh each tend to zero, both far below the gap between
  sheets. (The figure draws blur ≪ mesh; that ordering is optional.)

![Three scales](figures/fig_three_scales.png)

- Small mesh alone is not enough. A banded form with banded inverse, displaced by more than both bands, can
  still have a nonzero displaced trace (`fig_locality_trace.png`). What suffices conditionally: for a
  fixed compact free isometric C_m-detector and genuine strict rational 4-dimensional free-sheet packages in
  degrees 0–4, a common non-effective bound on the propagation of all witnesses (differential, duality map,
  inverse, both homotopies). A comparison with displacement alone does not suffice.
  [COMPUTED counterexamples; DERIVED threshold: `endgame_digest.md` Loop 3]

---

## 6. How the two manuscripts realise the picture

Condensed from `sources/endgame_digest.md` Loop 9. Tags: G = an actual operation on spaces; F = possible only
after forgetting the action; A = algebra only.

Dabrowski.

| # | Frame | Integer | Tag |
|---|---|---|---|
| 1 | Average the chart coordinates, pinch the ball to a sphere | degree 1 | G |
| 2 | On the compact buffered free region Z₊, the residual free C_p-space Z₊/pH and its rotating sphere label: a unit vector in T = S^{2b−1}, a covering space of the lens quotient | residual order p | G |
| 3 | Triangulate S^n × CP² with a flag; keep chains near the test ball; compensate each of the q_i sheets by the inverse translation (q_i is the number of compensated sheets, distinct from the residual order p); split the averaged projector | none yet | A |
| 4 | Cut the control sphere n times down to T × S⁰; keep one end | none yet | A |
| 5 | In parallel with the cuts, forget both T and the action; the 1/q_i in the corner cancels the q_i from summing sheets; finely divided cylinders move the scalar labels to a homeomorphism | none yet | F |
| 6 | The flag now cuts actual sphere products; one endpoint keeps CP², sign corrected | +1 | F |
| 7 | Back on the detector: s patches, sheet defect nilpotent, characters in equal p-tuples | p divides the same integer | A |

![Storyboard D](figures/fig_storyboard_D.png)

OpenAI.

| # | Frame | Integer | Tag |
|---|---|---|---|
| 1 | Thicken the chart to odd dimension d, collapse S^d to W⁺, average a pinch, pass through the orbit space Y back to S^d | degree 1 | G |
| 2 | Fix a ruler before choosing m: the test classes on S^d lie in steps of 1/L_d; then m = p^k > 4L_d | L_d | A |
| 3 | Over one open patch, name the m = p^k sheets by roots of unity; each name rotates a coefficient plane | m | G |
| 4 | Slide the pinch ball upstairs into the preimage of the patch V; the test becomes h ≃ D_s∘a, constant off V downstairs, s > 0 | — | G |
| 5 | m angular sectors on the Prüfer circle; projectors and reflections; real plane and reflection each double | total 4 u_d | A |
| 6 | Rotation conjugates neighbouring sectors; cancel s rationally | each part (4/m) ū_d | A |
| 7 | Read on the unchanged ruler: 4L_d/m must be an integer | 0 < 4L_d/m < 1 | A |

![Storyboard O](figures/fig_storyboard_O.png)

Points that correct earlier pictures:

- The projective plane in D is not an invariant level set. The auxiliary CP² factor is present throughout;
  its realisation as the surviving interface comes only after forgetting and moving the labels. [DERIVED]
- D compares no two neighbouring stages. There is one sequence object and one late collision. The "tower
  paradox" (a p-fold cover that is also an ε-equivalence, so 1 = p · 1) is [KILLED]: the compatible
  orientation classes form a split unit and carry no division relation.
- D yields +1 and needs only p ∣ σ. The doubling at p = 2 belongs to the reflected free draft in
  `free-hs/`, where σ = 2 and k = 2 is needed.
- D's 1/q_i rescales a form by a positive rational; it is not a von Neumann-normalised signature. For
  comparison, the L² statement for honest closed covers is in [Lück–Schick](https://arxiv.org/abs/math/0209161).
- O's subset classes add integrally and are rotation-invariant after rationalisation. D has eventual
  μ_p-invariance at each late stage; a charge invariant under all of Λ needs a compatible family of
  detectors T_k = Z₊/p^k H, a conditional extension not stated in D, and that charge is tail-valued, not
  integer-valued. [DERIVED: Loop 8]

---

## 7. Honest status

| Statement | Status |
|---|---|
| Pardon's ending: two fixed symplectic pairs (rank 4) against mod-p rank ≤ 2 on invariants of a finite surface action | [CLASSICAL] |
| Free case of Pardon's surface lemma by Cartan–Leray; pullback cokernel Z/p, Tate norm quotient (Z/p)² | [DERIVED], [COMPUTED] p = 2, 3, 5 |
| Pardon's Z, U and the family c_k persist in higher-dimensional charts under the same endpoint and connectedness hypotheses | [DERIVED]; handle picture [HEURISTIC] |
| Unrestricted rank bound or invariant-unit shortcut in dimension ≥ 4 | [KILLED] by explicit actions |
| Unit of signature = line in CP²; Wall's corner term for the Hopf disc bundle | [CLASSICAL]; three-slope identification and sign [COMPUTED] |
| Free closed smooth manifolds: uniform weights | [CLASSICAL]; bordism to permuted sheets recalled, not opened |
| Sector identity p^k · w_k = total. O: total 4 on (1/L_d) Z, contradiction at p^k ∤ 4L_d. D as written: one test, p ∣ 1. D extended: tail-valued total | [DERIVED], conditional on O's inputs; for D's recursion on an extension D does not state |
| Digit reversal matches finite sector partitions with ball partitions of Z_p (not the groups); an additive rotation-invariant scalar charge then has equal sector masses, total × Haar | [COMPUTED] combinatorics, levels 0–4; equal masses are assumed inputs |
| Detector lemma with m = p^k: character vanishes off the kernel, so m ∣ σ | [DERIVED], conditional on D's support and extraction interface |
| One non-effective control radius r_*(T, m) for strict free-sheet duality packages | [DERIVED], conditional |
| A computable threshold from displacement and mesh | [OPEN] |
| Geometric (bordism) realisation of the equivariant corner, of one two-patch transition, or of one sector | [OPEN] |
| The same, written out as a standalone problem with its closed model, no-go observations and test cases: `open-problems/ONE_SECTOR_BORDISM.md` | [OPEN] |
| Study material for all of the above: `LEARNING_PATH.md` and the eight worked modules in `areas/` | study guide, not an argument |
| Any new theorem about Z_p actions on manifolds | none claimed |

---

## 8. A slightly different angle for the restart

Recommendation: rebuild the last third around the Prüfer circle instead of the tower.

1. Rewrite target (expository, within reach). State the ending as three steps, unit, equal parts, refinement,
   with the charge on sectors as the single object. Replace "sheet-peeling along the tower" by the detector
   lemma for m = p^k and the sector identity p^k · w_k = total, each stated as a conditional theorem with its
   inputs named. Open with Pardon's lattice clash and the trichotomy as motivation.
2. Honest theorem pack (provable now, closed manifolds only). Prop. A and Prop. B of the Pardon digest, the
   explicit breakers, the uniform-weight theorem (cobordism proof to be checked against Conner–Floyd), and the Maslov picture of CP²,
   with the scripts as checks. This gives the paper a fully rigorous geometric section.
3. Research target, small. Realise one angular sector, or the compensated transition on one two-patch
   overlap of the detector, by a relative geometric bordism whose forgotten flag is the prescribed scalar
   boundary. This is the earlier Open Frontier O1 cut down to its smallest instance.
4. Research target, exploratory. Pardon's carrier in high dimensions: the genuine manifold U around
   "coarse body plus Cantor handles", and the suspended manifold M′ with its solenoid action. The question is
   whether some canonical finite-quotient carrier with local duality exists there, replacing Nielsen.

What to stop doing: comparing consecutive quotients by transfer; treating the signature as a measure on
patches; looking for an invariant 4-dimensional slice in the chart; looking for a single invariant class of
square 1; hoping that small mesh alone forces vanishing.

---

## 9. Files and reproduction

- `LOOP_LEDGER.md`: thirteen sequential loops with verdicts on every seed claim; Loop 13 is the refereeing round.
- `sources/pardon_digest.md`, `endgame_digest.md`, `milnor_stasheff_digest.md`, `circle_lens_digest.md`,
  `controlled_lit_digest.md`: source digests with page-level citations and URLs, each with its own loops.
- `review/skeptic_report.md`: adversarial referee, six gates, plus Round 3 on this document.
- `checks/run_all.sh`: runs every script; `checks/TOY_MODELS.md` records outputs.
- `00_SEED_THESIS.md`: the starting claims S1–S10, kept unedited; corrections are in the ledger, Loop 11.

Further sources opened by the group, with URLs, are listed in each digest; the main ones are
[Wall 1967](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallpoincare.pdf),
[Wall 1969](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf),
[Lück–Schick 2001](https://arxiv.org/abs/math/0110328) and [2002](https://arxiv.org/abs/math/0209161),
[Ranicki–Yamasaki, Controlled L-theory](https://arxiv.org/abs/math/0402217),
[Carlsson–Pedersen](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/carlped.pdf),
[Ranicki–Weiss](https://arxiv.org/abs/0901.0819),
[Biller 2003](https://www.ams.org/journals/tran/2003-355-01/S0002-9947-02-03123-9/S0002-9947-02-03123-9.pdf).
