# Referee report: what does the small mesh buy?

Round 1. Internal audit only, not a proof of Hilbert–Smith. Status labels govern the whole paragraph or row in which they occur. A citation to a preprint identifies what the author states, not an independent certification of the machinery. Gate numbering follows free-hs/paper/main.tex, lines 375–380.

## Loop 1 — What integer does a continuous chart map actually give?

Step 1 Reflect: regular value; relative degree; orientation character; local cohomology; finite transfer; compact supports.

Step 2 Distill: isolate the degree on the chart, test the clopen restriction, then compare the two maps out of the covering tower.

Step 3 Investigate:

- [CLASSICAL: Sullivan–Teleman, Theorem 1, p. 79, https://www.numdam.org/article/PMIHES_1983__58__79_0.pdf] The stated Novikov theorem concerns rational Pontrjagin classes of compact oriented smooth manifolds under homeomorphisms.
- [CLASSICAL: Hatcher, Thm. 3.2, Thm. 3.43, §3.G, https://pi.math.cornell.edu/~hatcher/AT/AT.pdf; Pardon, Lemma 3.3, p. 11, https://arxiv.org/pdf/1112.2324] Use universal coefficients, relative duality, transfer, and Alexander duality with Čech cohomology of the compact set. Hatcher Cor. 3.45 alone imposes local contractibility.
- [CLASSICAL: Levin, §1, https://arxiv.org/html/1910.01476] The statement attributed there to Yang concerns covering dimension (infinite or a rise by two), not an identification of a particular compactly supported cohomology group.

Step 4 Analysis:

**S2, REFINED.** [KILLED: continuous preimage need not be a slice] Collapse a closed concentric subball of radius 1/2 to zero, sending radius r to max(0,2r−1). Linear interpolation of radii gives degree one rel boundary. Its zero set times CP² has interior in the ambient product. Even on a smooth chart there is no automatic four-manifold at zero.

[DERIVED] Take an oriented ball B, no zeros on its boundary, and degree +1 as hypothesis. For the compact pair B × CP², the relative class pulled from B evaluates against the generator squared on CP² as 1: the cross product evaluation factors into 1 times 1 (two generic complex lines intersect positively in a point). Equivalently the projection model slice has form ⟨1⟩. For any smooth replacement of the **chart factor** with 0 regular and the same relative degree, the fiber is a finite signed set; excision adds the local signs, so the product slice has that signature. This uses neither equivariant smoothing nor an invariant regular value. If one wants a characteristic number, use the second factor's degree-four class normalized by this evaluation. 

[HEURISTIC] The broader Thom formula for a suitably transverse map is motivation here, not invoked for arbitrary rational homology manifolds (Milnor–Stasheff §20 in the seed: recalled-not-verified). Novikov gives neither transversality nor an equivariant duality structure on the inverse image. A small chart need not itself be an invariant closed ball. Localize on an invariant open neighborhood of the compact zero set where the degree was computed by excision; do not assert a global action on B or on its double.

**S5, CONFIRMED after repair.** [DERIVED] For compact Z in the interior of an oriented N-ball, N≥3, write A=B∖Z. Relative singular homology gives H_N(B,A)=H_{N−1}(A) and H_{N−1}(B,A)=H_{N−2}(A). Replace A by the homotopy equivalent complement in the sphere of Z plus infinity (push the outer collar inward). By the duality above these are respectively Čech H⁰(Z) and Čech H¹(Z); infinity supplies the extra component, so the first is **unreduced**. Thus

\[
0\to\operatorname{Ext}^1_{\mathbb Z}(\check H^1(Z),\mathbb Z)
\to H^N_{\rm sing}(B,A;\mathbb Z)
\to\operatorname{Hom}(\check H^0(Z),\mathbb Z)\to0 .
\]

[DERIVED] This is a canonical surjection, not a canonical inclusion. The universal coefficient splitting is not specified by the chart. The right term acts on locally constant integer functions, not arbitrary functions on path components. Such functions have finite image by compactness, so evaluation on indicators is equivalent to finite additivity. No countable additivity or positivity follows.

[DERIVED] For clopen C⊂Z separate C and Z∖C by disjoint neighborhoods, take an isolating open set O with compact closure and no boundary zeros, and put μ(C)=deg(F,O,0). Excision makes this independent of O; disjoint neighborhoods give additivity. This is the same evaluation: the boundary of a neighborhood representing the separating indicator under Alexander duality pairs with the pulled orientation class by the relative degree definition. Alternatively the degree argument needs no identification of groups. On a connected oriented invariant domain μ(hC)=sgn(h)μ(C) by change of orientation and Fh=F. Applying this to Z gives 1=sgn(h), even at p=2. If the domain is disconnected, instead require coherent local orientations, obtainable for sufficiently small homeomorphisms on a compact inner chart: on balls of a fixed radius around its points a displacement smaller than the radius gives a straight-line homotopy avoiding the center on each boundary. This forces positive local degree everywhere used. No automatic orientation claim for arbitrary 2-adic actions.

[DERIVED] A continuous equivariant map Z→C_q, q=p^k, partitions Z into q translates of one clopen fiber. Conversely it descends to Z/K_k and the zero color selects a section of the finite cover (continuous since locally it chooses a single sheet); translating a section gives a coloring. Thus 1=qμ(C) is impossible. Connectedness is sufficient to preclude a coloring, not necessary.

**S3, KILLED as a degree comparison.** [DERIVED] Write r_i:U→U/K_i and a_i:U/K_{i+1}→U/K_i on the invariant domain. Compact group quotient maps are proper here: saturations of closed sets are closed by compactness of the group, and a closed map with compact fibers pulls compact sets back to compact sets by the finite subcover criterion. Pull the class of zero back first with supports in Z/K_i, then forget to compact supports. With compatible Čech cohomology throughout, a_i^*τ_i=τ_{i+1} and r_i^*τ_i=F^*u. Evaluation upstairs by chart degree gives a homomorphism λ_i with λ_i(τ_i)=1 and λ_{i+1}a_i^*=λ_i. Hence each τ_i spans a split copy of Z (retraction λ_i), and is **not divisible by p even once**. This is identity on a chosen summand, not degree one on the whole group. The same argument uses relative classes before forgetting supports. 

[DERIVED] The finite deck action is free: fixing a K_{i+1}-orbit would mean a representative differs from a stabilizer by K_{i+1}. Disjoint neighborhoods of finitely many translates give a p-sheeted cover. Summing the p lifts of each singular simplex gives transfer with tr∘a_i^*=p, not a_i^*=p. For the Čech version on an evenly covered open cover refine so lift labels are consistent on each intersection component and sum over sheets there; permutation on overlaps leaves the sum unchanged. Thus tr τ_{i+1}=pτ_i, consistent with both unit evaluations. There is no comparison of manifold fundamental classes downstairs. Small fibers are not homotopy inverses: projections B×Cantor→B with the second metric rescaled have arbitrarily small fibers but fail on path components.

[HEURISTIC] Yang's purported compact-support isomorphism in the seed is recalled-not-verified; do not quote it here. Even if H_c^{N+2}(Y;Z) were Z[1/p]/Z under extra hypotheses, this would describe an integral group, **not** coefficients Z[1/p]/Z, nor degree N. [DERIVED] On the displayed abstract quotient one divides a representative by p; in Z a nonzero integer cannot be divisible by every p-power since these eventually exceed its absolute value. A fixed q obstruction does not require all powers. For the circle solenoid tower z↦z^p the winding generator really pulls back by p (lift an angle to the real line); no compatible integer evaluations sending every generator to 1 exist.

Step 5 Suggestions: If the unit does not divide, what must supply the missing factor q?

## Loop 2 — If the unit does not divide, what must supply the missing factor q?

Step 1 Reflect: disk bundles; circle fixed sets; Euler classes; global duality; twisted signatures; finite detectors; surface lattices.

Step 2 Distill: separate manifold multiplicativity, representation theory and patching.

Step 3 Investigate:

- [CLASSICAL: Banagl, §1 pp. 1–2 and ref. 50, https://arxiv.org/pdf/1706.03578] Schafer's topological manifold multiplicativity and Wall's 1967 counterexample are reported explicitly: Poincaré four-complex and universal cover both have signature 8, with prime cyclic fundamental group.
- [CLASSICAL: Gilmer, §1 properties (3′),(3″), pp. 105–107, https://msp.org/pjm/1981/97-1/pjm-v97-n1-p10-s.pdf; Lück–Schick, §0 after Thm. 0.2, https://arxiv.org/html/math/0209161v3] The former gives fixed-point-free vanishing for a generator in the smooth cyclic setting and rational smooth oriented bordism over BC_q from a point; the latter records rational comparison of smooth and topological oriented bordism over BΓ.
- [CLASSICAL: Dranishnikov, Thms. 1 and 5 as reported in M. Megrelishvili's review, https://zbmath.org/0648.57016; Garity–Henderson–Wright, §1 characterization, https://msp.org/pjm/1988/131-2/pjm-v131-n2-p04-s.pdf] Compact Menger manifolds admit free p-adic actions; the universal μⁿ has dimension n, connectivity and local connectivity through n−1 and disjoint n-cells. The review's n+2 theorem assumes an ANR with nonzero top cohomology rank.
- [CLASSICAL: Maissen, §5 after Thm. 5.4 and Cor. 5.7, http://topology.nipissingu.ca/tp/reprints/v43/tp43001.pdf; Chirvasitu–Dąbrowski–Tobolski, Introduction before Conj. 0.4, https://arxiv.org/pdf/1612.09567] The Menger curve example has one-dimensional quotient; the latter discussion includes dimension-preserving actions. The requested Mayer–Stark attribution was not verified. Do not misattribute Maissen.
- [CLASSICAL: Weibel, III §4 immediately after Def. 4.1, p. 29, https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf] Negative Bass K-groups vanish for regular noetherian rings.
- [CLASSICAL: Pardon, §§4.4–5, Lemmas 4.7–4.14 and 5.1, pp. 16–19, https://arxiv.org/pdf/1112.2324] The invariant lattice element and the rank obstruction are distinct steps.

Step 4 Analysis:

**S4, REFINED.** [DERIVED] For a smooth circle action without common fixed points on a closed oriented 4d-manifold there is a finite-order element with no fixed points: otherwise rotations through 1/m of a turn have fixed points x_m; a convergent subsequence and approximation of each angle by multiples of 1/m would give a common fixed point. Every rotation acts trivially on homology by the angular path. Apply Gilmer (3′) to this element, not necessarily to a free cyclic action. Thus σ=0. 

[KILLED: disk bundle requires freeness] The weighted action (t z₁,t² z₂) on S³ has a stabilizer of order two but no global fixed point. Take its product with a trivial circle for dimension four. The given action is not a principal circle bundle. For an actual principal circle bundle the associated complex disk bundle does have it as boundary via the unit vectors. [DERIVED] A complex line bundle of Euler number +q over S² has disk bundle retracting onto the zero section, of self-intersection +q by pushing it off using a section with signed zero count q. Its boundary is the circle bundle obtained by taking the qth tensor power of the Hopf line or its dual (transition degrees ±q), hence the quotient of S³ by qth roots, up to orientation. This is a **relative** signature +1, not a closed free example. On CP² rotating the last coordinate fixes a line and a point for nonidentity elements and preserves the positive line class, so the character is 1. The trigonometric split requires the fixed-set formula and half-angle conventions; recalled-not-verified beyond the identity csc²x−cot²x=1.

**S6, REFINED.** [DERIVED] Ordinary transfer on pullbacks is scalar even for bad bases. The nilpotence operation is instead q minus tensor by the permutation form; there is no inference from ordinary transfer that this operation vanishes on a Witt group. Wall's comparison above invalidates a global Poincaré-only argument, not the stronger controlled one. The Menger witness defeats a proof using just dimension, LC through n−1 and free covers. It does not defeat all cohomological approaches. The specific higher-dimensional μⁿ quotient of integral cohomological dimension n+2 remains recalled-not-verified; do not import the ANR theorem. Local manifold homology also cannot simply be assumed: inside an n-cube in μⁿ take arbitrarily small embedded n-cubes, or use the disjoint n-cells property to rule out a Euclidean patch (two sufficiently close approximations to the same inner coordinate disk both cover its center by degree). The latter argument only excludes a Euclidean patch.

[DERIVED] For finite G every rational submodule splits by averaging a projection; hence Q[G] is semisimple, regular and noetherian (finite dimensional), so K_{−N}=0 for N>0 by Weibel. [HEURISTIC] A controlled K₀ identification with that group requires the category, supports, decoration and N suspension steps. It is not a theorem about arbitrary controlled Euler invariants. [DERIVED] A finite CW cover has q copies of each cell, so Euler characteristic actually multiplies. The missing ingredient is a finite free Euler model with a forced nondivisible value. CP² changes Euler characteristic by a factor 3 for finite CW products, but contributes signature 1; the latter supplies a positive four-dimensional test, not a logical necessity from K-vanishing.

**S7, REFINED.** [DERIVED] For a finite trivializing cover of a compact metric quotient use a subordinate partition (normalize distances to complements, shrinking first) and the sheet labels. The join map is continuous since zero weights erase labels. Conversely the positive coordinates of a join map give the charts. Orbit displacement is not separation of arbitrary points in different sheets. For the antipodal double circle cover with circumference 1 remove one base point: two open semicircles meet in the closure, although orbit displacement is 1/2. Shrink to compact cores, then disjoint compact lifted cores have their own positive minimum distance. Or choose one sheet of diameter <δ_k/2 and use the triangle inequality against a translate. This uses a fixed compact detector or fixed patch geometry.

[DERIVED] For a complex virtual character A of G_i, vanishing off Q_i is equivalent to constant Fourier coefficients on fibers of restriction: Fourier inversion uses only values on Q_i, and conversely summing a character over the annihilator of Q_i cancels outside Q_i by the geometric sum. Each fiber has q members, so A(1)∈qZ. Each fiber sum is induced from its common restriction (the q eigencharacters of the coset shift with prescribed qth power). This is induction in the **virtual complex representation ring**, not a decomposition into actual cut submanifolds. [HEURISTIC] Ordinary additivity does not justify cutting patches with corners or splitting controlled chain equivalences.

**S8, REFINED.** [DERIVED] For trivial discrete coefficients, continuous cochains on H=Z_p factor through finite quotients: a finite clopen cylinder refinement of the compact domain H^r gives a common depth. For Q coefficients positive degree cohomology vanishes by averaging the first variable of homogeneous cochains over that finite quotient (alternating differential gives dh+hd=1). Lifting finite-valued cochains gives the exact sequence for Z→Q→Q/Z, so H²_cont(H;Z)=Hom_cont(H,Q/Z)=Z[1/p]/Z by evaluation at 1. A circle character kills an open subgroup because a sufficiently short arc contains no nontrivial subgroup; this gives the same dual. Specify continuous cohomology, not unspecified singular cohomology of BH.

[KILLED: universal characters need not inject into a base] For the p-solenoid over the circle the action by translation of the kernel is free; the kernel consists of compatible roots, hence Z_p. Its finite covers are degree p^i circles. Every associated complex line is trivial since the gluing scalar on an interval can be joined to 1 by a path. Nontrivial monodromy does not force nonzero c₁. There is no demonstrated identification with a degree N+2 group.

[DERIVED] For a closed oriented topological 4d-manifold with map to BC_q, a finite-character twisted signature **does** equal the ordinary signature. Indeed Gilmer plus Lück–Schick above imply that some positive multiple is oriented bordant over BC_q to a sum with constant maps. Pull the cover over the bordism. Its boundary middle-dimensional kernel into the bordism is invariant and self-annihilating: by relative duality the boundary map corresponds to restriction in cohomology, whose image over a field annihilates exactly the kernel by duality of linear maps. Projecting to each character by averaging preserves exactness and orthogonality for the Hermitian extension, so each character signature is bordism invariant. On a trivial cover each appears once with the base form. Cancel the integer multiple. Twisted cochains identify with the corresponding eigencochains by lifting simplices (inverse character by convention); summing evaluations over the lifts scales the form by positive q. This is not a statement for arbitrary flat nonunitary systems, boundaries or approximate objects.

[DERIVED] In complex K-theory if a line L is trivial on s opens covering a compact metric base, extend local frames by multiplying by subordinate weights and zero outside. The resulting section of L^{⊕s} is nowhere zero and splits off a trivial summand by a metric. Its alternating exterior class is therefore 0 and equals (1−L)^s by multiplying exterior classes. For the lens model use coordinate opens and equivariant coordinates (or conjugates). This says nothing directly about tensoring a controlled symmetric form. In the representation ring if T is the permutation character of G_i/Q_i then T²=qT pointwise; (q−T)^s=q^{s−1}(q−T) is **not** zero there. Nilpotence must occur on a particular module, not by a universal identity.

**S9, KILLED as stated.** [CLASSICAL: Pardon, Lemmas 4.9–4.10, 4.12–4.14 and 5.1, https://arxiv.org/pdf/1112.2324] A finite orbit gives a fixed **class** in the surface lattice, not a setwise invariant embedded representative. The image in MCG is a nontrivial finite cyclic p-group, acting nontrivially on first homology. A rank-four invariant block with two unimodular symplectic pairs contradicts rank at most two modulo p on the order-p subgroup's integral invariants. [DERIVED] Genus two would already exhaust rational H₁ with the fixed block, contradicting nontrivial homology action. Do not assign χ=−2. [HEURISTIC] The good analogy is a small nondegenerate integral block surviving reduction, not a free-action Euler count.

### Stress test of the proposed transfer mirror

[DERIVED] On a connected closed oriented four-manifold with orientation-preserving free C_q action and quotient map π, two integral pullbacks pair in qZ: pushing the fundamental class down gives q copies of the oriented local class at a point, so evaluate the cup product downstairs. **Invariance alone fails even for self-intersection one.** Translate by 1/q on the first circle of T²×S². The two factor classes a,b in degree two are invariant, square to zero, and pair to 1. The quotient is again the product and the pullback sends the two generators to qa,b. For odd q form the equivariant connected sum at a free orbit with q copies of positively oriented CP² permuted cyclically. This action stays free: choose disjoint balls in one orbit and transport the gluing maps along it. The new line classes e_j are orthogonal unit vectors perpendicular to a,b by disjoint support, and their sum is invariant. Thus

\[
h=a+\tfrac{1-q}{2}b+\sum_j e_j,\qquad h^2[X]=1-q+q=1.
\]

[DERIVED] For q=4 the product alone has (a+b)²[X]=2, already defeating the doubled invariant-pairing test. These are not counterexamples to signature multiplicativity: the product block has signature zero and the added q lines contribute q. The surviving H¹ matters. The proposed H¹=0 repair is consistent with this test; even granting descent on genuine manifolds, the localized model needs an integral class, descent and a fundamental cycle compatible with that pairing. None comes from the integer character alone.

Step 5 Suggestions: Can a local matrix on separated orbits already force the needed character support?

## Loop 3 — Can a local matrix on separated orbits already force the needed character support?

Step 1 Reflect: diagonal trace; circulant matrix; radical; inverse propagation; localization; tail extraction.

Step 2 Distill: test a nearest-neighbor form and identify the extra quantifier in the tail theorem.

Step 3 Investigate:

- [CLASSICAL: Rosenberg, §1 pp. 251–252, https://www.math.umd.edu/~jmr/Gsign.pdf] The smooth operator uses an invariant metric, a signature grading and an elliptic operator.
- [HEURISTIC] Source of the conditional package: [Dąbrowski's expanded preprint, foundational Thm. 5.1, Prop. 6.2, Lemma 7.2 and Thm. 7.3, pp. 16–21](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf). The cited divisibility statement is eventual divisibility by p. Using q=4 or a reflection class requires the corresponding inputs, not a literal quotation of Thm. 7.3.

Step 4 Analysis:

**S10, KILLED for local symmetry alone.** [DERIVED] Fix q=p^k>1 and n=qL even, n≥6. Mark n equally spaced points on a circle of circumference 1. Put one rational generator at each point in chain degree two, zero differential, S the cyclic one-step shift, and let the generator g of C_q act by S^L. This is a finite free based group chain complex. All nonidentity displacements are at least 1/q. Give the middle group the invariant symmetric form

\[
B_n=(2-n^{-2})I+S+S^{-1}.
\]

[DERIVED] Its propagation is 1/n. Fourier vectors diagonalize it with eigenvalues 4cos²(πj/n)−n^{−2}; only j=n/2 is negative since sin(π/n)≥2/n by concavity. The full permutation trace at g^a is zero for 0<a<q. Changing the alternating line's sign gives

\[
\operatorname{Sign}(g^a)=-2(-1)^{aL}\ne0,\qquad \sigma=n-2 .
\]

[DERIVED] For q=2 the total still divides by 2, but the character-support claim fails. For odd q or q=4 even total divisibility fails. Taking L arbitrarily large leaves the detector fixed. For a literally degenerate example omit −n^{−2}I and take the form on its radical quotient; the alternating line is deleted, so the trace becomes −(−1)^{aL} and σ=n−1. The latter is a reduced signature, not the Witt class of the singular form.

[DERIVED] The nonsingular example is globally algebraically Poincaré if B_n is the duality map, but **not controlled Poincaré** with small inverse. Any inverse commutes with S and hence is circulant. Were its propagation <1/4 for large n, write it as a Laurent polynomial with extreme nonzero terms of degrees a≤b between −n/4 and n/4. Multiplication by B_n leaves nonzero extremes a−1 and b+1 without wraparound, impossible for 1. Concentration in one degree prevents homotopies relaxing this equation. The local operator is not its nonlocal sign projection. A middle-only chain model is not asserted to be the full cellular chains of a connected manifold.

[DERIVED] To use growing groups as in the seed take n=p^i L even, let G_i act by S^L and label the jth generator by j/(qL) modulo 1 in the **fixed detector**. The residual action has kernel Q_i and outside displacement ≥1/q; propagation ≤1/(qL). With L→∞ the same sign computation survives. Thus the example tests the precise off-Q_i geometry.

[HEURISTIC] The heat expression needs a signature grading, an equivariant differential, cancellation of positive eigenspaces and small-time off-diagonal decay. With a finite matrix e^{−tΔ}→I, so the supertrace recovers only the chosen grading trace. In the example the positive-minus-negative grading itself is I−2P_alt, where P_alt has all entries ±1/n. Moving the points does not eliminate that trace. No heat proof is supplied for approximate duality.

**S1, REFINED; S10, conditional replacement.** [DERIVED] Assume a controlled class with tensor-compatible extraction into the product modulo finite support of Witt groups, a Witt-invariant signature character, and (q−T)^s annihilating that class for a fixed detector cover. Then at all sufficiently large i, (q−T_i)^s A_i=0. Evaluating off Q_i gives q^s A_i(g)=0 in C, hence A_i(g)=0; S7 gives q∣A_i(1). If a second tail identity says A_i(1)=c eventually, take the larger threshold. A single common coordinate contradicts q∤c. This uses Interface 7.1 or equivalent hypotheses, not a theorem deduced from one mesh inequality. No prescribed index or uniform numerical threshold follows. 

[DERIVED] Conversely a uniform qualitative threshold follows **if** every sequence of admissible objects with control tending to zero on one fixed detector is admitted by the package above: otherwise choose a failing object below 1/j for every j and assemble a forbidden sequence. Verify closure under this assembly, including uniform chain bounds, inverse and homotopy control, before making a one-stage assertion.

### Six-gate audit

[DERIVED] Entries identify the exact stop in each argument, not six additional theorems. “Neutral” means that claim alone does not assert an exclusion. Columns: M = Menger, W = Walsh-type light/open Cantor map, C = finite cyclic cylinder, F = fixed points, T = premature transverse cut, 2 = parity. For W only the stated map properties are tested, not the historical attribution.

|Claim|M|W|C|F|T|2|
|---|---|---|---|---|---|---|
|[DERIVED] S1|no supplied duality tail|no tower given|no supplied unit tail|no free detector|must synchronize|q=4 for 2|
|[DERIVED] S2|no Euclidean degree chart|map alone no oriented unit|no invariant unit inferred|unit possible|model only|unit 1 works|
|[DERIVED] S3|tower alone harmless|no deck transfer given|sheet count only|cover fails at isotropy|no slicing|no division|
|[DERIVED] S4|no smooth hypothesis|no action given|noncompact|fixed contributions|no slice claim|vanishing stronger|
|[DERIVED] S5|no chart degree|no equivariance given|requires unit plus coloring|fixed zero cannot be colored|uses clopens only|2∤1|
|[DERIVED] S6|transfer survives|no transfer inferred|free cells insufficient|not free|no duality from cuts|Euler not unit|
|[DERIVED] S7|labels insufficient|no colors given|induction compatible|labels fail|keep detector|four labels|
|[DERIVED] S8|no manifold bordism|no character tower given|noncompact|no flat cover there|no slice twist inferred|four rotations|
|[DERIVED] S9|no 3-manifold lattice|no action given|not faithful p-adic|does not require free|class not cut|rank bound mod 2|
|[DERIVED] S10|controlled inverse missing|no package|no forced signature|displacement zero|retain control|counterexample at 4|

[DERIVED] Cylinder check independent of dimension: scalar qth roots on S³⊂C² act freely, also after product with Euclidean space. The group has no nontrivial elements below its minimum displacement in the product metric. Contractibility of a coordinate ball alone supplies neither an invariant ball nor an invariant degree-one map on a saturated chart. Solenoid check: compatible finite circle covers and free translation do not give a Euclidean domain; over a small arc the inverse limit is the arc times a Cantor fiber by coherent lifts, hence not locally connected.

Step 5 Suggestions: Which actual controlled inverse, contraction and boundary homotopies exclude the alternating line after localization and reflection? Require a citation or construction for each before converting the conditional assertion into a geometric theorem.

## Round 2

## Loop 4 — Which actual controlled inverse, contraction and boundary homotopies exclude the alternating line after localization and reflection?

Step 1 Reflect: a geometric charge; spatial excision; orthogonal sums; reflected projectors; Fourier blocks; Haar normalization.

Step 2 Distill: test spatial additivity against corners, then identify the minimal scalar information that must survive forgetting control.

Step 3 Investigate:

- [CLASSICAL: Wall, Non-Additivity of the Signature, p. 269 and final paragraph p. 274, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf] The oriented Hopf disk bundle over S² has signature ±1 but both hemispherical disk bundles have signature zero. The theorem extends to equivariant signatures. This is the 1969 corners problem, distinct from the 1967 Poincaré-cover problem.
- [HEURISTIC] Inputs checked as statements, not certified: [Dąbrowski, §§6–7, Prop. 6.2, Lemma 7.2, Thm. 7.3, pp. 18–21](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf) and [OpenAI, Thm. 4.7, Def. 6.3, Props. 6.4–6.7, Thm. 6.8, pp. 25–26, 37–40](https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf). Compared endgame_digest, controlled_lit_digest, milnor_stasheff_digest, pardon_digest and checks/TOY_MODELS with the lead's Pardon notes.

Step 4 Analysis:

**CORE: keep the arithmetic, move the charge.** [KILLED: a detector patch is not a summand] Wall's Hopf example already loses one unit on cutting into two disks with a corner. On chains, a projection P onto the generators in a patch is not even a chain map when a differential crosses its boundary: the crossing entry occurs in dP−Pd. A self-adjoint projector commuting with d and splitting a nonsingular pairing is a much stronger input. Invoking a spatial measure to replace the needed controlled inverse, contractions and boundary homotopies would assume exactly what is missing. The alternating-line example has been excluded only under the controlled interface of Loop 3, not by constructing such maps on a slice.

[DERIVED] Weakest useful one-partition test: fix m and an additive lattice A. In a containing group it suffices to know that c−Σ_j b_j∈mA and the m entries b_j∈A are congruent modulo mA. Then c∈mA by subtraction. Exact sums and equality imply this. No positivity, total variation, limiting measure, compatibility between successive scales, or even values for other subsets are needed. If A=L⁻¹Z and c is an integer, the obstruction is m∤Lc. With c=4 and L=2^r, already m=p for odd p or m=2^{r+3} for p=2 suffices; m>4L is convenient, not sharp for odd primes.

[DERIVED] Dąbrowski conditional on the stated inputs: after extraction there is a **signed charge on the finite dual** at each sufficiently large coordinate, D↦Σ_{χ∈D}m_i(χ). The residual character subgroup Q_i^⊥ acts by multiplication; invariance under this subgroup follows from nilpotence as in Loop 3. It is not invariance under every character of G_i. Pick one extension of every character of Q_i; its q translates partition the dual into equal-charge pieces. This is elementary additivity of orthogonal blocks after forgetting space. In particular no statement about compatible measures on the union of the finite duals follows. Nilpotence supplies **equality**, not the additivity of those scalar sums.

[DERIVED] OpenAI conditional on the cited inputs: the integral identity for every finite partition and the dependence of a projector only on its subset give additivity by comparing (D,E,F) with (D∪E,F) and subtracting the common complement. For the actual contradiction use only the partition (6.12). Equality on the concentrated test h is integral; returning to a cancels a positive scalar on the rational line, not torsion in the integral group. Thus the charge relevant to equality is the rational coordinate of the original integral class, in **one fixed lattice** L_d⁻¹Z, not arbitrary rationals with a numerical denominator cutoff. Uniform rotational equality on arbitrary subsets is stronger than the stated concentrated-partition proposition and unnecessary. The total 4 comes from two positive real lines and one reflection, not the signature of a literal fiber.

[KILLED: duality is not equivalence of partitions] On H=Z_p the q cosets of qH have equal normalized Haar mass 1/q by translation and additivity. On Λ=Z[1/p]/Z translate a transversal by the **subgroup** of order q, for example take representatives in [0,1/q) modulo 1. These are not cosets of an index-q subgroup: multiplication by q is surjective on Λ, so every homomorphism to a group of order q is zero. The dual of H/qH sits **inside** Λ. On infinite discrete Λ translation-invariant countably additive probability is impossible since all singletons would have the same weight. The prime-power splitting is analogous, not the Fourier transform of Haar mass: the integral of a nontrivial character is zero since translating multiplies it by a scalar ≠1. The Haar Fourier coefficients therefore give one atom at the identity, not uniform rotation weights.

[DERIVED] Self-similarity qH≅H by multiplication is useful for renaming a subgroup, not the source of a lattice obstruction. Even a single finite cyclic torsor forces its invariant integer total into qZ. Conversely every nonzero integer c supports an invariant finite charge on a q-point torsor with values in q⁻¹Z by assigning c/q to each point. The obstruction needs a fixed target lattice and forbidden total.

Step 5 Suggestions: If the charge only appears after passage to characters, which of the six Pardon parallels actually survives?

## Loop 5 — If the charge only appears after passage to characters, which of the six Pardon parallels actually survives?

Step 1 Reflect: transfer pairing; Tate defect; orbit indicator; lattice join; realization; integral descent.

Step 2 Distill: compare transfer with norm, then ask whether a genuine finite mapping class and a large invariant block can coexist.

Step 3 Investigate:

- [CLASSICAL: Pardon, Lemmas 4.5, 4.7, 4.10, 4.12–4.14; Lemma 5.1 and (5.1), pp. 15–20, https://arxiv.org/pdf/1112.2324] Nielsen realization explicitly enters the proof of the bound. In the unbranched case the torus summand has trivial action and the other p copies rotate.
- [CLASSICAL: Hatcher, §3.G, https://pi.math.cornell.edu/~hatcher/AT/AT.pdf] The chain transfer lifts and sums simplices; on the covering side transfer composed with projection is the deck norm.

Step 4 Analysis:

**R1 REFINED.** [DERIVED] In the free surface case the invariant matrix is the orthogonal sum J⊕pJ^{⊕(g−1)} for the integral skew plane J by (5.1), not p times the quotient form on the whole invariant lattice. Pardon detects rank after restricting the integral form then reducing mod p, not the rank of invariants formed after reduction. In the signature argument a rational positive rescaling preserves inertia, so divisibility comes from q repetitions of a virtual multiplicity, not rescaling its form. Similar obstruction pattern, different algebra.

**R2 REFINED.** [DERIVED] In the cut model a lift of ℓ and the single connected preimage of the dual curve meet once. The transfers of the two curves are p times the first lift and once the second, respectively, since the p copies of the cut are homologous and the dual monodromy is transitive. The image on the remaining rotated blocks is the full diagonal by lifting a basis off the cut. Thus the transfer image has index p in invariants. In contrast the norm has image pZ² on the fixed torus block and all the diagonal elsewhere, so Tate Ĥ⁰ (invariants modulo norm) is (Z/p)². The second vector is a transfer but **not** a norm. One surviving plane is not one surviving Tate generator. Genus two puts two unit pairs against at most one. The k=2 parity analogy belongs to the reflected draft's +2, **not** Dąbrowski's +1.

**R3 REFINED.** [DERIVED] Two points with disjoint orbits give disjoint endpoints within each translated arc. Pairwise disjointness of all translates of the endpoint set additionally requires trivial stabilizers of both points: any nonidentity stabilizer makes two endpoint sets meet. Pardon requires the first point nonfixed by the whole group, not that both stabilizers be trivial. The clopen orbit color and its connecting class are the reliable picture. Nor must every higher attaching sphere intersect translates: take S^j×S¹ with rotations on the second factor and an equator S^{j−1} at one angle. [HEURISTIC] Keeping an entire family of attachments separated at shrinking scales is a control question, not a general dimension theorem.

**R4 REFINED, not a realization theorem.** [DERIVED] A join is determined by a chosen orbit, not necessarily independent of it: a trivial action on a two-element chain gives two possible joins. Pardon's proof supplies a fixed isotopy class, not a uniquely specified surface; it **does** need realization for the separate surface bound. A formal symmetric Poincaré complex need not come from a geometric bordism: Wall's nonmultiplicative cover in Loop 2 already blocks identifying all geometric models with arbitrary global Poincaré spaces. Even an ordinary bordism class cannot recover a homology action: a disjoint union of q oriented spheres bounds a disjoint union of balls, whether the components are fixed or cyclically permuted, but the H₀ representations differ. An orientation-preserving action preserves an ordinary signature number automatically. In contrast the equivariant signature is a virtual representation extracted from an equivariant object, **not** an action on that number. The G_i are supplied quotient groups, not images proved nontrivial in a mapping class group. 

[HEURISTIC] Fair parallel: choose a representative only up to the equivalence under which the required obstruction is defined. The controlled argument works with equivariant duality before passing to a Witt invariant and does not ask for a manifold realization of each class. Neither a universal impossibility of higher-dimensional Nielsen realization nor uniqueness of a bordism substitute is justified.

**R5 KILLED as a literal example, repaired much more strongly.** [DERIVED] Rotating a sphere factor is isotopic to the identity, so this example does not produce a subgroup of order p in the mapping class group. Its displayed pairing is between different degrees, not a large skew middle form. Instead take the closed six-manifold

\[
X_0=\Sigma_g\times S^2\times B,\qquad
B=S^2\ \text{with rotation, or}\ B=T^2\ \text{with translation by }1/p.
\]

[DERIVED] Act only on B. The first action has fixed points and the second is free. Both act trivially on cohomology by a path of rotations or translations. For area classes u,v on the last two factors, the middle classes xu,xv with x in an integral symplectic basis of H¹(Σ_g) have same-type pairings zero, mixed pairings the surface intersection matrix since ∫uv=1. This is a unimodular skew block of rank 4g. Now sum equivariantly at a free orbit with p copies of CP³ transported cyclically. Removing balls and gluing along S⁵ leaves H² and H³ direct sums by Mayer–Vietoris (the adjacent sphere groups vanish); the old pairing persists by collapsing the added punctured copies back to balls with degree one. The action permutes p independent new H² generators, so its mapping class has exact prime order. The free example remains free. Even demanding nontriviality on H³ causes no problem: use p copies of S³×S³ instead, and the moved H³ summands witness order p. Thus the surface bound fails **even with freeness**, an honest periodic action, nontrivial middle action and an arbitrarily large fixed unimodular skew middle block. Freeness is not itself a replacement for the surface lemma.

**R6 CONFIRMED with explicit descent hypothesis.** [DERIVED] For a free orientation-preserving cyclic action on a closed oriented 4k-manifold, Loop 2's finite-character bordism argument gives the same integer signature on each eigenspace. The trivial eigenspace is rationally pulled back by the two transfer identities (divide the norm by q). Its form is q times the quotient pairing, with unchanged signature. Summing gives q times that integer. Integral pairing divisibility follows for pullbacks by degree; rational descent is insufficient, as in the four-dimensional example in Loop 2.

[DERIVED] Conditional on the stated Cartan–Leray edge sequence, equality of its invariant term E₂^{0,2k} with E_∞^{0,2k} is exactly what suffices for surjectivity of pullback. No incoming arrows occur; even-r outgoing arrows have odd lower fiber degree, but odd-r targets have even fiber degree and potentially nontrivial coefficient action. Do not infer vanishing from the odd fiber hypothesis alone. For instance a sign action of C₂ on Z has nonzero H¹: a crossed homomorphism can send the generator to any integer while coboundaries give even integers. This is a warning about targets, not an assertion of a realized differential.

Step 5 Suggestions: Does coarse triviality act like a fixed-point-free circle, and where do the six gates stop that inference?

## Loop 6 — Does coarse triviality act like a fixed-point-free circle, and where do the six gates stop that inference?

Step 1 Reflect: path to identity; homology triviality; character at the identity; coarse orbit labels; fixed points; scale of the metric.

Step 2 Distill: separate equality of character values from equality of their Fourier coefficients, then test both on the gates.

Step 3 Investigate:

- [CLASSICAL: Gilmer, §1 (3′),(3″), https://msp.org/pjm/1981/97-1/pjm-v97-n1-p10-s.pdf] Use the smooth fixed-point-free finite-order vanishing statement only in its actual setting.
- [HEURISTIC] The coordinate comparison is conditional on the [expanded preprint, §7, pp. 19–21](https://raw.githubusercontent.com/adbrw/HS_proof/main/tail_signatures_expanded.pdf) or its q-sheet analogue. No circle action is constructed there.

Step 4 Analysis:

**True circle sentence.** [DERIVED] A smooth fixed-point-free circle action on a closed oriented 4k-manifold has zero signature by Loop 2. More generally for one fixed-point-free finite-order diffeomorphism preserving orientation and acting trivially on all middle cohomology, its equivariant signature is both zero by Gilmer and the ordinary signature by the trivial action. Abstractly the needed equality is A(g)=A(1) at just one vanishing element, where 1 denotes the identity. 

**False substitute.** [KILLED: a fixed summand is not a trivial representation] The regular representation with positive standard form has character q at the identity and zero elsewhere, yet a one-dimensional invariant subspace with positive form. It is realized on q permuted copies of CP², or on the connected free example of Loop 2 after ignoring its signature-zero product block. Any finite orbit can be made small in absolute units by scaling the metric; this supplies no equality A(g)=A(1). Even actual triviality on the base before lifting does not imply triviality upstairs. A normalization after forgetting labels fixes only the **sum** of the Fourier coefficients. Equal coefficients imply character vanishing on nonidentity elements for a full regular pattern, not equality there with the identity. 

[DERIVED] Thus zero signature is not the conclusion of a single residual quotient test; divisibility by q is. A fixed integer divisible by every p-power would be zero, but that uses a family of tests with the same total, not triviality of a group action on the localized form. The circle comparison is safe only as a contrast.

### Six gates revisited

[DERIVED] M, W, C, F, T and 2 have the meanings in Loop 3. The entries state what each example or missing hypothesis prevents; they do not assert the geometric interface.

|Claim|M|W|C|F|T|2|
|---|---|---|---|---|---|---|
|[DERIVED] CORE|no normalized duality|no character projectors|no forced total|rotation covariance missing|Hopf corner defect|test m∤Lc|
|[DERIVED] R1|no surface rank bound|no transfer action|cover only|branch case separate|no invariant cut|rank 4 exceeds 2|
|[DERIVED] R2|no torus decomposition|no norm data|norm ≠ transfer|branched case no slack|cut model only|Tate dimension two|
|[DERIVED] R3|color not unit|no translates given|colors insufficient|stabilizers overlap|no general position claim|indicator still moves|
|[DERIVED] R4|no controlled representative|no finite image given|deck group not MCG|realization may branch|class not representative|reflection not free of cost|
|[DERIVED] R5|no bound inferred|no action assumed|free not enough|rotation alone isotopic|genuine six-manifold|free example works at 2|
|[DERIVED] R6|no closed manifold|no cyclic cover given|noncompact|no free cover|closed object required|2 divides 2|
|[DERIVED] Circle|no smooth closed model|no group action|noncompact|fixed-set terms|no invariant fiber|zero stronger than even|

Step 5 Suggestions: In the integrated text, can every occurrence of “equal pieces” name the set partitioned, the target lattice, the operation making the sum, and the independent reason for equality?

## Round 3

1. [KILLED: incompatible targets] ENDGAME_GEOMETRY.md 46–54, 300–302, 316; LOOP_LEDGER.md 235, 241–245, 371–374. Replace: “D needs one late μ_p test; only a compatible free-detector extension gives a recurrence with tail-valued w₀=[1]. O gives w₀=4 on L_d⁻¹Z, so choose k with p^k∤4L_d; the first step need not fail.” See endgame_digest Loops 7–8, especially relabeling naturality.
2. [KILLED: false common theorem] ENDGAME_GEOMETRY.md 29–40, 58–61, 310; LOOP_LEDGER.md 365–370. Replace: “For connected manifolds, P compares two fixed symplectic pairs with mod-p rank at most two, allowing one exceptional plane. D conditionally obtains character vanishing off the kernel, hence equal multiplicities within each orbit of inflated characters; O obtains equal rational sector classes, not a regular character or a CP² slice.” See pardon_digest Loop 8 and endgame_digest Loop 7.
3. [KILLED: most misleading picture] ENDGAME_GEOMETRY.md 198–206; LOOP_LEDGER.md 289–290. Replace: “These are single-orbit cartoons only. A circle times CP² bounds but is five-dimensional; a Cantor orbit times CP² has no ordinary manifold signature. An entire zero set consisting of one free p-adic orbit would already contradict local degree one by clopen coloring.” See this report Loop 1.
4. [KILLED: no lens defect in supplied interfaces] ENDGAME_GEOMETRY.md 223–227; LOOP_LEDGER.md 271. Replace: “Lens-space boundary corrections illustrate why boundary signatures require care; neither manuscript identifies its localization with removing an APS ρ-invariant. The factor-of-two pattern concerns only the displayed lens computations.” APS II itself recalled-not-verified per controlled_lit_digest 417; circle_lens_digest 67–79 calls the generalization heuristic. Trivial twists have zero defect.
5. [DERIVED] ENDGAME_GEOMETRY.md 80–81, 93–99, 311; LOOP_LEDGER.md 49, 105, 346. Replace: “The loop classes are fixed in homology. The integral pullback cokernel is Z/p, whereas invariants modulo the norm give (Z/p)² in the free model. P uses Nielsen realization; a symplectic matrix alone does not give the bound.” See pardon_digest 547–568. No impossibility of other proofs follows.
6. [HEURISTIC] ENDGAME_GEOMETRY.md 103–120, 312; LOOP_LEDGER.md 67–83, 99. Replace: “At a free endpoint the color indicators yield a regular module at each finite depth, with eigenvectors after complexification; a finite orbit truncates this construction. In higher-dimensional charts with the same endpoint and connectedness hypotheses the Mayer–Vietoris argument and Alexander dual classes persist. Separate tiny handles are a cartoon.” See pardon_digest 456–480, 486–519. P's Lemma 4.5 alone guarantees only a nonfixed endpoint.
7. [KILLED: overgeneralized breaker] ENDGAME_GEOMETRY.md 128–136, 313; LOOP_LEDGER.md 103–109. Replace: “For odd q the indicated orbit sum has an invariant integral unit of square one. These examples rule out the unrestricted rank and invariant-unit shortcuts, not every possible pairing argument or higher-dimensional realization. D uses a signature character; O does not cross with CP².” See gsign_examples.py, examples(q), and this report Loop 5.
8. [DERIVED] ENDGAME_GEOMETRY.md 151–154, 170–172; LOOP_LEDGER.md 128–130. Replace: “For an oriented closed PL rational homology manifold and a simplicial map to a sphere with dimension difference 4i, MS use fibers over top-simplex interiors. For the chart product use relative degree; collapsing a subball spoils the prescribed zero fiber, not every fiber.” See milnor_stasheff_digest 68.
9. [DERIVED] ENDGAME_GEOMETRY.md 157–164, 314; LOOP_LEDGER.md 129, 158, 311. Replace: “For odd p Wall's 1967 example defeats signature multiplicativity, not the covering degree formula. His 1969 Hopf disk example concerns corner nonadditivity; identifying the three kernel slopes and fixing the Maslov sign is a separate calculation.” The toric identification is not on Wall p. 269; distinguish the two obstructions.
10. [DERIVED] ENDGAME_GEOMETRY.md 185–196, 315; LOOP_LEDGER.md 266–269, 310, 369. Replace: “Use smooth orientation-preserving actions on closed oriented 4r-manifolds. Free finite actions are rationally bordant to permuted sheets, not necessarily globally colored. Arbitrary invariant rational forms need not give uniform multiplicities.” Not “anything”: conjugate weights agree. Use Gordon pp. 166–167 as opened in circle_lens_digest; Conner–Floyd itself recalled-not-verified per controlled_lit_digest 409–412. General C_n characters need not belong to Λ.
11. [DERIVED] ENDGAME_GEOMETRY.md 208–214; LOOP_LEDGER.md 273–286. Replace: “For a free action, the suspension has a free solenoid action, not a circle action. Euler classes on Y are associated to the universal characters and may vanish; successive circle maps have degree p.” A pullback need not have exact order p^i; no length normalization is implicit. See circle_lens_digest 145–157 and this report Loop 2.
12. [DERIVED] ENDGAME_GEOMETRY.md 218–219, 233–245, 249–252; LOOP_LEDGER.md 282. Replace: “On a sufficiently small orientation-preserving chart with an isolating boundary, degree gives the clopen test. In D, only under the controlled support, duality and extraction interface does a fixed residual detector force divisibility; use the diameter of kernel orbits, not whole group orbits.” Chart mesh and detector propagation are distinct. See endgame_digest Loops 2–3.
13. [KILLED: excessive cohomological inference] ENDGAME_GEOMETRY.md 238–240; LOOP_LEDGER.md 160–164, 312, 341. Replace: “Biller Thm. 4.4 applies on a connected orientable domain with trivial top compact-support action. Rational cohomology-manifold structure does not supply integer divisibility, since p is invertible over Q.” Remove “every degree argument,” “exactly at p,” and the blanket ANR assertion unless separately justified. Yang primary recalled-not-verified per controlled_lit_digest 387, not opened as ledger 160 says.
14. [DERIVED] ENDGAME_GEOMETRY.md 265–270, 291–292; LOOP_LEDGER.md 131, 206. Replace: “CP² is already an ambient factor; its isolated contribution is computed after forgetting equivariance. Write q_i for the number of compensated sheets, distinct from the fixed residual order p. The detector sphere is a covering space of the lens quotient, universal when b≥2.” See endgame_digest Loop 1.
15. [DERIVED] LOOP_LEDGER.md 181, 211–213. Replace: “Take n=qL even and at least six in the alternating-line example; on a single orbit the averaging projector spans that orbit's diameter. For invariant y, B(Nx,y)=mB(x,y), so a unit pairing contradicts integral norm membership, not invariance alone.” See this report Loops 3 and 5.
16. [DERIVED] ENDGAME_GEOMETRY.md 54, 317; LOOP_LEDGER.md 237–238. Replace: “Digit reversal identifies finite sector partitions with ball partitions, not the underlying groups. The script checks that combinatorics at finite levels; equal scalar sector masses follow from assumed rotation invariance and additivity.” See checks/gsign_examples.py, digit_test. For a tail-valued charge keep the equation m·w_k=total rather than assuming division.
