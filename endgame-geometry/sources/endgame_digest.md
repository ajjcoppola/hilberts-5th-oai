# Where does the last copy of the projective plane live?

[DERIVED] This is a conditional audit, not a verification of either claimed proof. In this note [DERIVED] attached to a source report means a deduction from the displayed premises at the cited location, not independent certification of those premises. References D, C and O below identify the exact PDFs opened locally and matched by Git blob hash to the linked upstream GitHub Contents API records. Page numbers are printed pages. External theorem names are reported as dependencies, not recertified as [CLASSICAL].

- D: [Expanded Dabrowski, 49 pp.](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf), blob 893f215e748fd157f4a16cd7b272012f0b7d6839, accessed via the GitHub CLI.
- C: [Short Dabrowski, 17 pp.](https://api.github.com/repos/adbrw/HS_proof/contents/HSproof.pdf?ref=abb0c44d58d711235f20b666ef422a4ea87b9add), blob 9eec588ffba5a343ea9e8775fddf1fceeb503a6b.
- O: [OpenAI, 45 pp.](https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a), blob 802f4b7a20c0a94ab9ea3157be39188c018a661e. Also checked the local TeX, especially sections 04–06.

## Loop 1 — Where does the last copy of the projective plane live?

### Step 1 Reflect: six candidates

[HEURISTIC] A literal level of the averaged map? A level of a replacement map? An intersection form on the orbit space? A normalized summand on free sheets? A class remaining after repeated boundary maps? A character summand of a sheaf on a test sphere?

### Step 2 Distill: three tests

[HEURISTIC] Track the control labels before and after forgetting, locate the first legal integer evaluation, and identify the operation making equal parts. The distinction to watch is between a class and its representative.

### Step 3 Investigate: the source chain

- [DERIVED] D §§4–7, pp. 10–21, especially Prop. 4.3, Foundational Thms. 5.1–2, Prop. 6.2 and Thm. 7.3, give the category and the obstruction. Compare C Lemmas 2.2, 3.1, Prop. 3.2 and §4, pp. 2–4. D §§8–12, pp. 21–36, supply a candidate input, not yet the argument to Thm. 7.3; compare C §§5, 7–11, pp. 5–6, 7–13.
- [DERIVED] D Prop. 13.1 and Lemma 13.2, pp. 36–37, Lemmas 14.1–2, pp. 37–39, Lemma 15.1 and Prop. 15.2, pp. 39–42, and §16.1, pp. 42–43, give the remaining conversion; compare C Prop. 6.1, Lemma 6.2, p. 6, Lemmas 12.1–3, Prop. 12.4 and Prop. 13.1, pp. 14–16.
- [DERIVED] O Thms. 3.3–4, 3.6, pp. 17–20, §§4–6, pp. 21–40, and Appendix A, pp. 42–43, place the obstruction in a different group. The operative comparison is between O Thm. 4.7 and Thm. 6.8, not between signatures of successive finite covers.

### Step 4 Analysis: follow the labels, not just the integers

#### D: the two exits from the same class

1. [DERIVED] D §§8.1–2, pp. 21–22, (8.1)–(8.8): write \(n\) for chart dimension, \(N=n+4\). After choosing a small fixed \(H\), Haar averaging on \(\Omega=HB(0,2)\) gives \(|F_0(x)-x|\le2D\), \(D<1/64\). Pinch the ball of radius \(\rho\) to the compactified sphere and extend by infinity: \(f=s_\rho F_0:S^n\to S^n\). The straight-line interpolation before pinching has nonconstant locus inside \(|x|<\rho+2D\) throughout, hence extends continuously; its endpoint is the positive pinch. This is where degree one enters. No regular fiber has been produced.
2. [DERIVED] D §§8.3–5, pp. 23–24: on the larger compact \(Z_+=F_0^{-1}(\overline B(0,\rho_+))\) there are no \(H\)-fixed points. Every proper closed stabilizer lies in \(H'=pH\), so \(Z_+/H'\) has free residual \(C_p\)-action. The local sheet coordinates \(c_j\) and partition of unity \(\lambda_j\) give \(\widetilde\rho=(\sqrt{\lambda_j}c_j)_j:Z_+\to T=S^{2b-1}\) for \(b\) patches, by (8.9)–(8.10). Each squared norm is \(\lambda_j\), and multiplication by a root rotates every entry. Neither surjectivity nor injectivity is needed. **The detector is upstairs**, not the quotient lens space. The cover count \(b\) here need not be the later nilpotence exponent \(s\).
3. [DERIVED] D Def. 4.1, pp. 10–11, (4.4), p. 12, §§9.4–11.4, pp. 27–33: start on the auxiliary closed \(W=S^n\times\mathbb{CP}^2\), not on the action manifold. Refine one compatible flag, take rational simplicial chains \(D_i\), their cap equivalences and controlled inverses. Quotient out simplices missing the prescribed closed \(t\)-ball preimage times \(\mathbb{CP}^2\), getting \(C_i\). The based section is not generally a chain map. Lemma 11.1 and the compression identities factor the relevant defects through the exterior \(Z=T\times\{d(y,-)\ge R\}\) where \(y=s_\rho(0)\). In the exterior category equality can mean factorization at every index, not eventual equality of the matrices.
4. [DERIVED] D §§10–12, pp. 27–36, (12.1)–(12.12): representatives on \(D_i\) obey multiplication and adjoint identities up to controlled homotopy where needed. On \(C_i\otimes\mathbb Q[G_i]\) the strict left action is on sheets; the label of \(c\otimes s\) is \((\chi(s)\widetilde\rho(x_c),f(x_c))\). Right translation by \(g^{-1}\) cancels the rotation of the compressed approximation \(A_g\). Thus \(E_i=q_i^{-1}\sum_g A_g\otimes R_{g^{-1}}\), \(q_i=|G_i|\), is controlled and defines one duality-compatible homotopy idempotent in the sequence exterior category. D Lemma 12.1 splits it there, with inclusion \(\iota\), retraction \(r_D\), and form \(q^{-1}r_D\Phi r_D^*\). This gives \(d\in L_{n+4}(\mathcal B_{G,Z}(T\times S^n))\). Forgetting sheets' action and \(T\), the comparison \(u=q\pi_1 E\) has \(u\Phi u^*\simeq q\widehat\phi\). The two \(q\)'s cancel, so \(U_*d=m_f\), the compressed scalar manifold class. Skipping the normalization would not establish this identity.
5. [DERIVED] D §§13–15.2, pp. 36–41: take a first exterior localization boundary across the radius-\(r\) sphere, separated from the exterior by \(R-r>0\). Then take \(n-1\) ordinary hemisphere boundaries. The \(n\) cuts reduce \(n+4\) to \(4\), leaving control on \(T\times S^0\). Project to one fixed component, possible since entries between components eventually disappear. This is \(\Delta_T\); the scalar version is \(\Delta_1\). Naturality gives \(U_*\Delta_T=\Delta_1U_*\). **No signature is extracted from the exterior quotient.**
6. [DERIVED] D §§13.2–15.4, pp. 37–42: only on the scalar side replace \(f\) by the pinch, then by an orientation-preserving homeomorphism \(g\) with a predetermined source flag. D invokes degree classification for the second homotopy. A subdivided cylinder over the whole target before passing to the exterior quotient implements each change of labels; it need not respect the exterior. The relative cap equivalence and the union tensor with interface correction (14.4) identify the boundary of each union with its actual common boundary. On \(g\) the interfaces are \(\partial D^n\times\mathbb{CP}^2,\ldots,S^0\times\mathbb{CP}^2\); the endpoints have opposite orientations. Keeping one gives sign \(\epsilon=\pm1\), fixed once, including \(n=1\). The half quadratic tensor symmetrizes to the full form \(\langle1\rangle\). Thus \(\alpha=\epsilon\Delta_T d\in L_4(\mathcal A_G(T))\) has scalar tail \(+1\) by (16.1)–(16.2), p. 43. The actual projective plane appears **after forgetting and changing labels**, not as an equivariant level of \(f\).
7. [DERIVED] D §5.4 and §§6.1–3, pp. 16–19: forget spatial labels from \(\alpha\), giving a class over \(\mathcal V_G=\mathcal P/\mathcal S\), product of free module categories modulo finite support. Prop. 6.2 uses injectivity of \(L_3(\mathcal S)\to L_3(\mathcal P)\) by coordinate projections, so exactness lifts the class to \(L_4(\mathcal P)\). Different lifts change finitely many entries. Coordinate projection and the semisimple comparison produce **Witt classes** represented by nonsingular invariant rational forms \((V_i,b_i)\) on finite projective \(\mathbb Q[G_i]\)-modules. These need not be free, canonically chosen, spatially labeled, or forms on the homology of \(M/K_i\). For an actual 4-dimensional Poincaré representative the form is middle duality. No isomorphism between \(L\) of a product and a product of \(L\)'s is asserted.
8. [DERIVED] D §6.2, p. 17: \(\operatorname{Sign}_{G_i}=[V_{\mathbb C}^+]-[V_{\mathbb C}^-]\). An invariant Lagrangian admits an equivariant complement by averaging a projection; subtracting half its self-pairing through the perfect cross pairing makes the complement isotropic. The resulting hyperbolic summands have isomorphic positive and negative representations, so this is a Witt invariant. At identity it gives ordinary signature via the coefficient of \(1\), not division by \(q_i\). Tensoring by a positive representation tensors both summands.
9. [DERIVED] D §§7.1–3, pp. 19–21: \(P_i=H'/K_i\), \(\tau_i=\mathbb Q[G_i/P_i]\) with positive orthonormal form, \(\nu=p\,\mathrm{id}-\tau\otimes(-)\). On each compact patch inside a trivialization of \(T\to T/C_p\), copy index \(c(\ell_i(b))^{-1}a\) identifies \(e_a\otimes e_b\) with \(e_b\) in one of \(p\) copies. On a slightly larger compact patch the sheets have a positive gap; propagation tending to zero makes the identification natural in the sequence category. Take \(s\) such compact patches covering the base. If \(A\) is the union upstairs of the first \(s-1\), \(B\) the last, then \(\partial(\nu x)=\nu\partial x=0\) since the intersection sits in \(B\). Exactness lifts \(\nu x\) from the two sides. Applying \(\nu^{s-1}\) kills both by induction and local triviality. This proves the conditional nilpotence calculation given the support exact sequence. It does not give literal disjoint pieces of a manifold.
10. [DERIVED] D (7.4), Thm. 7.3, p. 21 and Lemma 6.1, p. 18: natural extraction implies eventual vanishing of the entire coordinate Witt expression \((p-\tau_i)^s[V_i,b_i]\). At a generator the permutation trace is zero; cancel \(p^s\) over \(\mathbb C\). The integral multiplicity polynomial vanishes at a primitive root, so is divisible by the monic cyclotomic polynomial whose value at \(1\) is \(p\). D needs only \(p\mid\sigma_i\), even for \(p=2\). The stronger off-kernel reading and the \(p^k\) variant are derived in Loop 3.

#### O: first move the test, then rotate its coefficient plane

1. [DERIVED] O Lemmas 5.2–3, pp. 29–30, §6 opening, p. 34: choose odd \(d>n\), \(d\ge3\); set \(W=O\times\mathbb R^{d-n}\), collapse \(c:S^d\to W^+\), quotient \(q:W^+\to Y\). Average a **sphere-valued pinch in the ambient vector space**, then normalize; closeness \(<1/2\) permits straight interpolation followed by normalization. This yields \(a:Y\to S^d\) with \(\deg(aqc)=1\). O does not insert a projective plane.
2. [DERIVED] O Thms. 3.6, 4.3, Props. 4.5–6 and Thm. 4.7, pp. 20–26: dense doubling and bounded comparison with semialgebraic forms, the rational sphere calculation, and an integral signature test on finite relations give, as stated inputs, \(E_d(S^d)_{\mathbb Q}=\mathbb Q\bar u_d\) and image in \(L_d^{-1}\mathbb Z\bar u_d\) for one power of two \(L_d\). O Props. 4.8–9, pp. 26–27, give rational degree action and an integral isomorphism upon localizing away a contractible open neighborhood. Fix this bound **before** choosing \(m=p^k>4L_d\).
3. [DERIVED] O Lemmas 5.4–7 and Prop. 5.8, pp. 30–34: take one nonempty open \(V\) admitting finite quotient sheets and a locally constant multiplier \(\beta(gx)=\zeta^{\bar g}\beta(x)\), \(\zeta=e^{2\pi i/m}\). Move the pinch upstairs along a path into a ball over \(V\). Rational orbit pullback injectivity makes the degree class zero on \(Y\setminus V\). Odd-sphere nullification after some positive degree \(s_O\) and homotopy extension give \(h\simeq D_{s_O}a\) constant outside \(V\). This \(s_O\) can depend on the patch and is **not** D's cover count.
4. [DERIVED] O Thm. 3.3, pp. 17–18, Lemmas 6.1–2, Def. 6.3, pp. 35–37: the proper orbit image splits in the ambient sheaf setting by \(\Lambda=\bigcup_j\mu_{p^j}\). With the positive real plane \(\mathbb C\), disjoint character subsets are orthogonal. For a test \(t\), a finite partition supplies self-adjoint projectors \(e_D\) as germs off the base value on the existing test \(A_t=R(tqc)_*\underline{\mathbb C}_{S^d}\) with form \(\alpha_t\). In the localized Witt group define the image of \(z_D(t)\) by \([A_t,\alpha_t]+[A_t,\alpha_t(2e_D-1)]\), without splitting quotient idempotents. Prop. 6.4, pp. 37–38, permutes copies separately on each projector and gives \(\sum z_D=2[A_t,\alpha_t]\).
5. [DERIVED] O Props. 6.5–7 and Thm. 6.8, pp. 38–40: partition into \(D_j=\zeta^jD_0\) using a transversal for \(\mu_m\). Over the nonconstant part of \(h\), multiplication by \(\beta\) conjugates \(e_j\) to \(e_{j-1}\) isometrically. Thus the \(z_j(h)\) agree integrally. Covariance and homotopy equate \(D_{s_O*}z_j(a)\); cancel the nonzero \(s_O\) **rationally only**. The original integral classes still obey the original bound. The real plane contributes \(2\), reflection another \(2\); degree one gives total \(4\bar u_d\). Each part is \(4\bar u_d/m\), impossible since \(0<4L_d/m<1\). This is neither D's \(+1\) nor the free draft's reflected \(+2\).

### Step 5 Suggestions: the sharper question

Which choices are fixed before taking a tail, and does any equality compare neighboring stages?

## Loop 2 — Which choices are fixed before taking a tail, and does any equality compare neighboring stages?

### Step 1 Reflect: six candidates

[HEURISTIC] An inverse-limit class? A transfer relation? A scalar subdivision invariant? A constant integer germ? A single character multiplicity function? A common rule assigning weights to character subsets?

### Step 2 Distill: two tests

[HEURISTIC] Inspect exactly what is allowed to vary in D §17.1 and what is fixed under changing a partition in O §6.2. Ask what equalities would persist if the sequence were thinned.

### Step 3 Investigate: quantifier ledger

| Status and source | Order and dependency |
|---|---|
| [DERIVED] D §§8.1–5, pp. 21–24; §17.1, pp. 45–46 | Fix chart, \(H,D,H'\), pinch, \(Z_+\), detector and quotient trivializations, \(0<r<R<t<u<d(y,\infty)\), flag, conventions and bounded degrees. \(D\) never has to tend to zero. |
| [DERIVED] D (8.12), p. 24; §9.4, p. 27 | Only then take \(K_i=H_{\ell_i}\subset H'\), \(\ell_i\to\infty\); no requirement \(\ell_{i+1}=\ell_i+1\). Choose compatible refinements with \(\eta_i\to0\). Group size, ranks and coefficient denominators may grow. |
| [DERIVED] D (9.5), p. 27; Lemma 10.1, p. 29; §10.4, p. 30 | Graph error \(\mu_i=O(\eta_i+\omega(C\eta_i))\). Kernel error enters via track width \(\beta_i\to0\). The recurrence uses \(\delta_i=\eta_i+\mu_i+\omega(C\eta_i)+\omega(C\mu_i)+\beta_i\), \(w_{-1}=0,\ w_j\le C(w_{j-1}+\delta_i)\). Only \(N+1\) steps occur. D's \(\varepsilon_i\) bounds all primitive errors; it is not the seed's orbit diameter. |
| [DERIVED] D Lemma 11.1, p. 31, §§12.3, 17.1, pp. 34–35, 45–46 | Only bounded-length words are controlled in the exterior argument. One splitting in the category of sequences retains uniform bounds. Integer extraction follows removal of the exterior. |
| [DERIVED] D Lemma 7.1, p. 20; (7.4), p. 21 | The relevant gap is separation of **compact sheet pieces in the detector**. Each morphism eventually respects these pieces; there is no common index for every possible controlled morphism. For each class and choice of extracted representative the Witt identity holds for all sufficiently large \(i\) at once for all \(g\). |

### Step 4 Analysis: verdicts

- [DERIVED] **S1 REFINED.** If the two tails for the same extracted representative have thresholds \(i_0,i_1\), choose any \(i\ge\max(i_0,i_1)\). This single integer would be both \(1\) and a multiple of \(p\). But evaluation at a prescribed \(i\) is not a function on the tail: changing only that coordinate leaves the class unchanged. The sequence first carries the controlled algebra, then permits a finite collision. D Prop. 6.2, pp. 18–19; §17.1, pp. 45–46.
- [DERIVED] **Three-scale window REFINED.** On a fixed invariant compact free patch the minimum of \(d(x,hx)\) on the compact product with \(H\setminus p^kH\) is positive by continuity and absence of zeros. Kernel displacement tends uniformly to zero by continuity on the compact product near \(\{1\}\). After choosing meshes one can thin the kernels to make orbit diameter \(<\eta_i^2\). This optional arrangement yields the seed hierarchy; D's displayed width bound needs only separate convergence to zero. Passing to fixed detector labels uses continuity moduli, not comparison of distances in different metrics. Compare D pp. 23–24, 27–30, 45.
- [KILLED: no transfer identity for the extracted forms] **S3 as a description of the argument.** A covering of orbit spaces is not a covering of the complexes carrying the eventual Witt classes. D §9.4 refines \(W\), not the wild quotients. D §6.3 projects a lift, not a system linked by transfer. Even a two-sheeted covering of a circle of diameter \(<\epsilon\) by another such circle has small fibers but no homotopy inverse: on the fundamental group it multiplies by \(2\), not an isomorphism. Small fibers alone cannot supply the claimed equivalence. No conclusion about a different specially constructed transfer theory follows.
- [DERIVED] **S3 arithmetic substitute.** At one fixed detector quotient of order \(m\), the scalar signature equals \(m\) times the sum of one integer per orbit of characters; see Loop 3. This compares different character sectors of **one** object, not the whole signatures at two scales. Even when the same scalar normalizes all choices of \(k\), the construction for each \(k\) may be different.
- [DERIVED] **S8 REFINED for D.** For each late \(i\) there is a function \(m_i:\widehat G_i\to\mathbb Z\). D's tail machinery supplies no equality \(m_{i+1}|_{\widehat G_i}=m_i\). For example in the fixed free detector \(T=C_p\), take rank-one positive regular forms on \(\mathbb Q[G_i]\) in even indices, zero in odd, concentrated in chain degree 2 and labeled by the quotient. Their standard duality and inverse have zero propagation. The trivial-character weights alternate \(1,0\). This is an admissible controlled object, not the degree-one object, and disproves automatic compatibility even after deleting finitely many terms. The stages share uniform witnesses, not an asserted transfer law.
- [DERIVED] **S8 REFINED for O, a different persistence.** Conditional on O Def. 6.3 and Prop. 6.4, p. 37, one test \(a\) gives a finitely additive class \(D\mapsto z_D(a)\) on **all subsets** of \(\Lambda\). The germ of the projector depends only on \(D\). Compare the sums for \((D,E,F)\) and \((D\cup E,F)\) for disjoint \(D,E\) and complementary \(F\), and subtract \(z_F\). Empty and full sets give \(0\) and \(2[A_a,\alpha_a]\) directly from the reflection. For each fixed \(\zeta\) of \(p\)-power order, O's concentration and conjugation argument works for any \(D\) and its rotate, using their two-set partitions separately; covariance and rational cancellation thus give \(\bar z_{\zeta D}(a)=\bar z_D(a)\). No countable extension by summing singleton weights is used. Indeed a countably additive real weight with finite total and equal singleton values on this countably infinite set would have all singleton weights zero, hence total zero. This is a concrete distinction between a charge on subsets and an integer multiplicity list.

### Step 5 Suggestions: the sharper question

Can one state a finite small-control vanishing theorem without mistaking a chosen mesh for controlled Poincaré duality?

## Loop 3 — Can one state a finite small-control vanishing theorem without mistaking a chosen mesh for controlled Poincaré duality?

### Step 1 Reflect: six candidates

[HEURISTIC] A lower displacement bound alone? A bound on the differential? A bound on the form alone? A bound on all witnesses? A free fixed quotient detector? A corner realized as an actual manifold?

### Step 2 Distill: two tests

[HEURISTIC] Separate an arbitrary controlled class over a detector from the existence of a specifically normalized class. Reverse the order of quantifiers for finite packages by assembling a hypothetical bad sequence.

### Step 3 Investigate: inputs and scope

[DERIVED] The following are the inputs **reported by D**, not independent claims about the external originals. D §5.4, p. 16 and bibliography p. 49, cite Carlsson–Pedersen [CP95] Thm. 4.2 and proof of Thm. 4.1 for Karoubi localization and the pair boundary; Ranicki [Ran92] §17 for completion and decoration comparisons; [Ran89] Thm. 5.2 for the form calculation; Weibel [Wei13] III §4 for negative \(K\)-vanishing; Balmer–Schlichting [BS01] Thm. 2.8 in the split exact setting for the homotopy idempotent. D also needs functorial additivity and the filtered finite-support calculation. D pp. 37–41 reference [Ran80I] §3 for unions, [Ran80II] Props. 6.1–3 for relative structures and [Hat02] Cor. 4.25 for degree classification. These original works were not opened here: **recalled-not-verified** as to exact hypotheses and applicability. The source checked for this inventory is [D, §§5.4, 13–15](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf).

### Step 4 Analysis: separate the two implications

#### Detector lemma, conditional on the support and extraction interface

[DERIVED] **S10 REFINED.** Fix \(m=p^k\), \(k\ge1\), a nonempty compact metric free isometric \(C_m\)-space \(T\), and surjections \(G_i=C_{p^{a_i}}\to C_m\) with kernel \(Q_i\). Write \(\mathcal A_G(T)\) for D Def. 4.1 with these quotient actions. Assume duality-compatible support Mayer–Vietoris natural for the positive coset tensor, and natural extraction to coordinate Witt tails compatible with this tensor and forgetting. For **every** \(\alpha\in L_4(\mathcal A_G(T))\) and **each** representative of its extracted tail, there is \(I\) such that

\[
 i\ge I\quad\Longrightarrow\quad
 \operatorname{Sign}_{G_i}(V_i,b_i)(g)=0\quad(g\notin Q_i),
 \qquad m\mid\sigma(V_i,b_i).
\]

[DERIVED] Proof under those assumptions. The compact cover, local sheet permutation and exact-sequence induction in Loop 1, item 9, use only finitely many sheets and their positive separation, so replace \(p\) throughout by \(m\). D Prop. 4.3, pp. 12–13, uses compactness, invariant supports and free basis orbits; primality does not enter the support splits. Extraction gives \((m-\tau_i)^s[V_i,b_i]=0\) for every sufficiently large \(i\). At every \(g\notin Q_i\), left translation on \(G_i/Q_i\) has no fixed coset, so \(m^s\operatorname{Sign}_{G_i}(g)=0\). For any character \(\lambda\) inflated from \(C_m\), multiplication by \(\lambda\) thus fixes the signature character, since \(\lambda=1\) on \(Q_i\). Distinct cyclic characters are orthogonal by summing a geometric series. Therefore their signed multiplicities are constant on each orbit under multiplication by \(\widehat C_m\); cancellation in the character group makes every orbit have size \(m\). Evaluation at identity is the sum of these integers, proving divisibility. This extension is a deduction, not the wording of D Thm. 7.3. In the free case, \(Z_+/p^kH\) has the requisite free residual action: if \(hx=h'x\) for \(h'\in p^kH\), freeness gives \(h=h'\). The partition construction of D (8.9) now uses \(m\)-th roots.

#### Finite-radius corollary, conditional and non-effective

[DERIVED] Fix \(T,m\) as above and restrict to genuine finite rational based **4-dimensional** strict symmetric Poincaré chain packages in degrees \(0,\ldots,4\), with free \(G=C_{p^a}\)-bases, equivariant labels via a specified surjection to \(C_m\), and equivariant differential, duality, chosen chain inverse and both inverse homotopies. Assume the detector lemma's interface for every sequence of such groups, and agreement of coordinate extraction with the Witt class of a literal product lift. There exists **one** \(r_*(T,m)>0\) such that if all of those matrices have propagation \(<r_*\), the signature character vanishes outside the kernel. The threshold is independent of \(a\), ranks and denominators.

[DERIVED] Proof. If no threshold worked, for every \(j\) take a failing package with every propagation \(<1/j\). Its degree range and list of required maps are fixed. Stacking them gives an object with the required equivalences in D's asymptotic category. Over \(\mathbb Q\) its symmetric tensor gives the quadratic representative \(\phi/2\) by D §5.2, (5.4), p. 14. Once labels are forgotten, the actual sequence of packages before quotienting is a lift to the product category; coordinate extraction therefore gives the very same bad forms up to finitely many indices. The detector lemma contradicts failure at every index. No coordinate evaluation on a germ or numerical estimate was assumed.

[OPEN] This does not produce a computable threshold from displacement, a single-stage realization of the exterior boundary class, or an arbitrary approximate-manifold theorem. Applying this corollary directly to the action would require finite controlled representatives of the stated kind. The tail argument itself does not require them.

#### Normalization lemma, conditional on the realization interface

[DERIVED] Suppose \(d\in L_{n+4}(\mathcal B_{G,Z}(T\times S^n))\) forgets to \(b\,m_f\), where \(b\) is an integer and \(m_f\) is the scalar fundamental class of \(S^n\times\mathbb{CP}^2\) labeled through a degree-one sphere map. Suppose there are natural iterated boundaries commuting with forgetting, a scalar controlled cylinder comparison to the fixed flag model, and a relative union-to-interface rule as in D §§13–15. Then \(\epsilon\Delta_Td\) has signature tail constantly \(b\). Indeed, forgetting gives \(\epsilon b\Delta_1m_f\); the scalar calculation of Loop 1, items 5–6, leaves one projective plane of sign \(\epsilon\), and \(\epsilon^2=1\). The unnormalized trace and natural extraction carry that integer to the tail. D takes \(b=1\); the local free draft's reflected alternative needs its own \(b=2\) comparison and hence \(m=4\) at \(p=2\), not merely \(m=2\).

| Hypothesis | What geometry supplies, and what it does not |
|---|---|
| [DERIVED] Fixed detector and local sheets | Freeness on the chosen compact patch gives the residual finite cover; compactness gives finitely many patches. D §§8.3–5, pp. 23–24. |
| [DERIVED] Scalar normalization target | A small subgroup, a buffered chart and Haar averaging supply the pinch homotopy. The product with the auxiliary oriented projective plane supplies the unit signature. D §§8.1–2, 15.4, pp. 21–22, 42. |
| [DERIVED] Controlled geometric witnesses | Uniformly small kernel tracks and equicontinuity enter the finite carrier induction; the auxiliary combinatorial manifold gives dual blocks and cap inverses. Neither a triangulation of \(M\) nor smoothness of \(f\) is a hypothesis. D §§9–10, pp. 24–30. |
| [DERIVED] Equivariant realization with prescribed scalar image | Compression, compensated sheets, normalized corner and homotopies must actually be constructed. This is the controlled-chain part of the interface, not an implication of small displacement by itself. D §§11–12, pp. 30–36. |
| [DERIVED] Localization, excision, extraction and naturality | These are algebraic inputs or constructions, not facts supplied by the action. D Prop. 4.3, Thm. 5.1, Prop. 6.2, Prop. 13.1 and (15.4), pp. 12–13, 16, 18–19, 36, 41. |

### Step 5 Suggestions: the sharper question

What geometric replacement would have to preserve the detector and scalar normalization simultaneously?

## Loop 4 — What geometric replacement would have to preserve the detector and scalar normalization simultaneously?

### Step 1 Reflect: six candidates

[HEURISTIC] A transverse scalar slice, a flag of smooth interfaces, a cylinder, a free sheeted manifold, a manifold summand of the idempotent, or a change of coefficients on a concentrated test?

### Step 2 Distill: three tests

[HEURISTIC] Distinguish actual manifold operations, operations available only after forgetting, and operations still requiring a controlled realization.

### Step 3 Investigate: geometric locations

- [DERIVED] D pp. 19–20, 23, 28–29, 33–35: the local sheet index, rotating unit vector, tracks, inverse rotation on the right and normalized corner give the geometric content of the equivariant half. The cutoff sphere maps need not be homeomorphisms (p. 28).
- [DERIVED] D pp. 36–42: the boundary orientation, chain model of a union, cylinder changing labels and fixed disk/equator flag describe the scalar half. O pp. 29–34, 39–40: moving a ball upstairs and rotating the coefficient plane replace a global family of compatible local colorings.

### Step 4 Analysis: where a cobordism is already present

- [DERIVED] **Actual geometry.** The auxiliary \(W\), its scalar cylinders, disk pieces and equatorial interfaces are manifolds. The cylinder supplies small local steps along a potentially large change of labels; a direct identity between the two labeled ends would not have that control. D Lemma 15.1, pp. 39–40.
- [KILLED: forgetting is used before the change of labels] **Taking a nice fiber first.** The replacement homeomorphism has single-point fibers in the sphere variable. If it were invariant on a nontrivial free orbit there, injectivity would force two distinct points to coincide. The homotopy cannot be presumed to carry the original invariance to that endpoint. D §15.3, p. 41.
- [HEURISTIC] **A geometric target.** Keep two coordinates on each local piece: the scalar flag coordinate and a rotating detector label. Crossing a patch changes the sheet name, not the underlying scalar orientation. Seek a relative geometric cycle with transitions preserving both labels up to shrinking controlled bordisms, and with a scalar bordism to exactly one flagged product after forgetting the rotation. The compensated sheet in D (12.1)–(12.2) is the model for a transition, not a manifold realization of the corner.
- [OPEN] **Missing bridge.** A replacement needs control of interfaces and their homotopies as well as a scalar normalization; gluing scalar slices without this data does not supply a detector class. No conversion of a general Witt equivalence to an oriented manifold cobordism is asserted here.

### Step 5 Suggestions: the sharper question

Can the compensated transition on a two-patch overlap be realized by a relative geometric bordism whose forgotten flag has exactly the prescribed scalar boundary, without constructing an invariant regular fiber?

## Loop 5 — Can the compensated transition on a two-patch overlap be realized by a relative geometric bordism whose forgotten flag has exactly the prescribed scalar boundary, without constructing an invariant regular fiber?

### Step 1 Reflect: six candidates

[HEURISTIC] Try an invariant vector, an invariant lattice, a transfer pairing, a rationally rescaled sheet form, a degree-two-only chain model, or the full signature character as a necessary test before attempting the bordism.

### Step 2 Distill: two tests

[HEURISTIC] Does a unit square in the fixed subspace violate the detector lemma? Does a thin symmetric matrix with a thin inverse fit the finite-radius statement?

### Step 3 Investigate: what survives a change of coefficients?

[DERIVED] D §6.1, p. 17 uses unnormalized trace, Remark 7.4, p. 21 explicitly distinguishes rational rescaling from division of a signature, and (12.5), p. 34 permits normalization by a central rational unit. These rules permit the following direct test.

### Step 4 Analysis: the invariant square test

- [KILLED: rational sheet normalization] **A unit invariant square alone obstructs free detector control.** Fix \(G=C_m\), \(m>1\), \(T=G\) with translation, label \(e_g\) by \(g\) and use the rational form \(b(e_g,e_h)=\delta_{gh}/m\). Then \(v=\sum_g e_g\) is invariant, \(b(v,v)=1\), and the invariant subspace is exactly \(\mathbb Qv\) because invariant coefficients are constant. Both form and inverse are diagonal. The positive representation is regular, hence signature \(m\), not \(1\), and trace zero off identity. Even the lattice \(\mathbb Zv\) has unit square, while the whole integral sheet span is not integral for \(b\). This refutes an inference about the rational detector category, not an integral descent theorem for manifolds.
- [DERIVED] **The projection is the issue.** Orthogonal projection onto \(\mathbb Qv\) has every entry \(1/m\); its propagation in this example is the diameter of \(T\). The fixed line by itself does not inherit the sheet-local splitting. D's scalar image being a unit class after forgetting is a requirement on the **whole** forgotten class, not just one summand. The example has the right invariant square but fails precisely this total condition.
- [DERIVED] **A thin form with thin inverse can already be a full package.** Put a nonsingular rational symmetric equivariant form on a free equivariantly labeled basis entirely in degree 2. Use its inverse for the cap map, the form for the inverse, zero differential and zero homotopies. This satisfies the 4-dimensional symmetry convention since the middle transposition sign is \((-1)^{2\cdot2}=1\). Thus for one fixed free quotient detector the non-effective bound of Loop 3 applies to such matrices as well. An example with a small ratio of bandwidth to displacement on varying spaces would not refute that statement. A conjectured threshold depending only on displacement is stronger.
- [OPEN] The two-patch bordism question remains unanswered. To use a transfer-of-squares argument one additionally needs a specified integral class descending through a specific quotient with compatible evaluation on fundamental classes, not supplied by D's rational corner or O's reflection classes.

### Step 5 Suggestions: the sharper question

What extra geometric datum could distinguish an integral descending unit from the rationally normalized diagonal vector, while retaining control of the whole signature?

## Round 2

### Loop 6 — What extra geometric datum could distinguish an integral descending unit from the rationally normalized diagonal vector, while retaining control of the whole signature?

#### Step 1 Reflect: six possibilities

[HEURISTIC] A primitive vector, an integral sheet lattice, a norm witness, descent of an integral cochain, a geometric middle cycle with transverse translates, or an orthogonal Witt complement?

#### Step 2 Distill: two independent tests

[HEURISTIC] Check integrality of the cross pairings **before** summing translates. Then account for the complement; a unit on invariants need not be the total signature.

#### Step 3 Investigate: where to ask for more

[DERIVED] [D §6.1, p. 17; Remark 7.4, p. 21; (12.5), p. 34; (12.11)–(12.12), p. 36](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf) uses an unnormalized trace but permits rational matrices and the scalar factor \(1/q\). None of these formulas identifies a descended integral class. The transfer analogy in the lead's R6 has to be tested separately from this rational normalization. The doubling in R2 belongs to the reflected free draft, not D.

#### Step 4 Analysis: two sufficient certificates

- [DERIVED] **Integral norm witness.** Let \(C_m\) preserve a lattice \(L\) and an integral bilinear pairing \(B\). Write \(N x=\sum_{g\in C_m}gx\). For \(x\in L\) and \(y\in L^{C_m}\), \(B(Nx,y)=\sum_g B(x,g^{-1}y)=mB(x,y)\). Thus a unit pairing is impossible if even one of the two invariant entries is an integral norm. Geometrically \(x\) could be a single sheet's closed middle cycle, with the other sheets its translates. The one-sheet fragment must be a cycle, not a chain leaking across patch boundaries. In Loop 5, \(v=N e_1\) but \(B(e_1,v)=1/m\): the missing integer is exhibited, not conjectured.
- [DERIVED] **Integral descent witness.** Alternatively suppose an oriented covering \(\pi:X\to B\) has \(\pi_*[X]=m[B]\), and \(h=\pi^*a\) for an integral middle cohomology class \(a\) with integral evaluation of its square. Then \(\langle h^2,[X]\rangle=\langle a^2,\pi_*[X]\rangle=m\langle a^2,[B]\rangle\), by the defining pullback pairing and naturality of the cup product. This does not require that \(h\) itself be an integral norm. Descent, not mere invariance, is the datum here.
- [DERIVED] **Whole-signature check.** A certificate for total signature \(+1\) is a positive unit line and a metabolic orthogonal complement after forgetting, since an isotropic half-dimensional subspace forces equal positive and negative dimensions. To use this within the detector proof, require a controlled scalar cobordism after forgetting to that complete form; do not project to the line before forgetting. The regular example's complementary dimension is \(m-1\) and positive definite, hence fails. For \(+2\) use a positive plane and a metabolic complement. These are sufficient tests, not asserted necessities for numerical signature.
- [OPEN] In the actual rational corner there is no construction here of an integral lattice with a controlled norm witness, or a marked lift of the scalar projective line through the equivariant splitting. Even a scalar Witt identification does not specify such a vector. The available route controls the entire Witt class and never requires that missing lift.

#### Step 5 Suggestions: the sharper question

On which set is there literally a finitely additive invariant charge, and what are its values?

### Loop 7 — On which set is there literally a finitely additive invariant charge, and what are its values?

#### Step 1 Reflect: six possible domains

[HEURISTIC] The action chart, the zero set, the detector, the finite dual \(\widehat G_i\), the Prüfer group \(\Lambda\), or the clopen balls of \(H\)?

#### Step 2 Distill: two tests

[HEURISTIC] Write the value group and the domain first. Distinguish addition of disjoint subsets from additivity of a functor on orthogonal sums.

#### Step 3 Investigate: four properties, two papers

| Property | [D, §§6–7, 15–16](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf) | [O, §§4–6](https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a) |
|---|---|---|
| Integrality | [DERIVED] §6.2, p. 17 and Prop. 6.2, pp. 18–19: virtual complex representations give integer multiplicities, well defined as a sequence modulo finite alteration. | [DERIVED] Def. 6.3, p. 37 and Prop. 4.9, p. 27: integral Witt classes; Thm. 4.7, pp. 25–26: on rationalization coefficients lie in \(L_d^{-1}\mathbb Z\), i.e. denominators **divide** one fixed \(L_d\). |
| Finite additivity | [DERIVED] §6.2 and Lemma 6.1, pp. 17–18: sum multiplicities on disjoint character sets. Lemmas 7.1–2, p. 20, give no charge on arbitrary spatial subsets of \(T\). | [DERIVED] Lemmas 6.1–2 and Def. 6.3, pp. 35–37, give a projector determined by a subset; Prop. 6.4, pp. 37–38, gives the partition sum. Subtract a coarsened partition sum as in Loop 2. This is integral. |
| Invariance | [DERIVED] (7.4), p. 21: after extraction the off-kernel character vanishes, hence multiplicities are constant under the inflated quotient dual, eventually. D states the generator test for \(m=p\); Loop 3 gives the stronger conditional formulation. | [DERIVED] Lemma 5.6 and Prop. 5.8, pp. 32–34; Props. 6.5–7, pp. 38–39: integral conjugacy for the **moved** test. Back at \(a\), Thm. 6.8, p. 40, cancels the degree on the rational line only. For any subset, conjugate its projector to that for the rotated subset and apply the same argument. |
| Total | [DERIVED] Prop. 15.2, p. 42 and (16.1)–(16.2), p. 43: the orientation-corrected constant tail \(1\). A separately justified reflected comparison would yield \(2\). | [DERIVED] Prop. 6.4 and Thm. 6.8, pp. 37–40: total \(2[A_a,\alpha_a]\), with rational image \(4\bar u_d\). The numerical charge obtained by multiplying rational coefficients by \(L_d\) has total \(4L_d\). |

#### Step 4 Analysis: verdict on CORE

- [KILLED: no spatial restriction operation on arbitrary subsets] **D as a measure on the detector.** D's local operation is a natural isometry on a support category, not an assignment of numbers to patches. A straddling differential can leave a chosen subset. The Mayer–Vietoris boundary records the resulting interface, and nilpotence deals with the obstruction to local identification. Nilpotence is not a substitute axiom for finite additivity: it produces the rotation symmetry of an already additive character sum.
- [DERIVED] **D as a finite character charge, confirmed conditionally.** For one late coordinate and fixed \(k\), \(\mathfrak c_i(A)=\sum_{\chi\in A}m_i(\chi)\) on \(\mathcal P(\widehat G_i)\) is signed, integer-valued and finitely additive. Support off \(Q_i\) vanishes for the signature character, so for every \(\lambda\in\widehat{G_i/Q_i}\), \(\mathfrak c_i(\lambda A)=\mathfrak c_i(A)\) by Loop 3. No symmetry under the whole \(\widehat G_i\) is required.
- [DERIVED] **O as a character charge, confirmed conditionally.** The assignment \(\mathfrak o(A)\bar u_d=z_A(a)\otimes1\) is a finitely additive, rotation-invariant signed charge on \(\mathcal P(\Lambda)\) under O's inputs. The classes prior to rationalization need not enjoy the asserted equality by this argument; it loses torsion information. Neither nonnegativity nor countable additivity is part of the assertion.
- [DERIVED] **Haar analogy, refined.** Cosets of \(p^kH\) partition \(H\) into \(p^k\) translates; a translation-invariant probability gives each \(p^{-k}\). On the discrete dual \(\Lambda\), a transversal for \(\mu_{p^k}\) and its rotates also partition into \(p^k\) congruent parts. These two partitions have the same arithmetic but are not the same object: \(p^kH\) is a subgroup of finite index, whereas \(\mu_{p^k}\) is a finite subgroup whose orbits are finite. A countably additive probability on the countable dual cannot be translation invariant, by the singleton argument in Loop 2. Self-similarity alone gives neither paper's normalized charge.

#### Step 5 Suggestions: the sharper question

Can the detector level \(k\) vary while a single character charge persists, without inventing an \(i\)-to-\(i+1\) transfer?

### Loop 8 — Can the detector level \(k\) vary while a single character charge persists, without inventing an \(i\)-to-\(i+1\) transfer?

#### Step 1 Reflect: six candidates

[HEURISTIC] A restriction-compatible multiplicity list, a single scalar class, a compatible tower of detector classes, a tail-valued charge, a sequence of nested angular sectors, or a normalized Haar distribution?

#### Step 2 Distill: three tests

[HEURISTIC] Keep the chart fixed, use the actual quotient detectors where possible, and separate the index of a chain approximation from the size of the residual quotient.

#### Step 3 Investigate: checking naturality

[DERIVED] The following free-patch extension is **not stated by D**. It uses [D Def. 4.1, pp. 10–11; §8.3, p. 23; §§10–12, pp. 27–36; Prop. 13.1, p. 36; (15.2)–(15.4), p. 41; Prop. 6.2, pp. 18–19](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf). D takes \(k=1\). The argument below assumes the controlled realization and localization interface for the fixed quotient versions, including naturality for support-preserving relabeling. In [O §6.4, pp. 39–40](https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a) only one sufficiently large \(k\) is needed, but the same fixed test and lattice precede this choice.

#### Step 4 Analysis: a pro-detector and a nested family one can draw

1. [DERIVED] **Fix actual detector spaces.** On the same free compact \(Z_+\), fix \(K_i=p^iH\) and take \(T_k=Z_+/K_k\), \(k\ge1\), with quotient label \(\rho_k\). Use the maximum over \(H\) of the translated metric, then minimum over \(K_k\) for the orbit distance as in D §8.3. The compact action makes the former metric compatible, and distinct compact orbits have positive distance. The residual \(C_{p^k}\)-action is free by freeness on \(Z_+\). The bonding map \(r_k:T_{k+1}\to T_k\) is 1-Lipschitz because the minimum is over a larger subgroup downstairs. It intertwines the actions via reduction and \(r_k\rho_{k+1}=\rho_k\). No sphere embedding is needed for Lemmas 7.1–2.
2. [DERIVED] **Compare levels at the same stage.** At level \(k\) ignore the finite prefix \(i<k\), or pad it with zero modules. Fix once the quotient representatives, triangulations, scalar cap maps, compressed chain data and homotopies of D §§9–11. None of their matrix formulas needs changing with \(k\). For each fixed \(k\), the graph estimates follow from the original chart-track estimates by uniform continuity of \(\rho_k\) and its equivariance on the compact buffers. In particular this uses the chart estimates of D Lemma 10.1, not a reverse deduction from the old sphere detector. The right translation on sheets cancels the action on \(\rho_k\) exactly. Thus the same free-sheet matrices and idempotent carry labels \((s\rho_k(x_c),f(x_c))\); composing the level \(k+1\) labels with \(r_k\times1\) gives these very labels for \(i\ge k+1\).
3. [DERIVED] **What follows conditionally.** Relabeling leaves the exterior and cutting flag in the scalar coordinate unchanged. It preserves transpose, support and control, hence takes the higher splitting to a splitting of the lower idempotent. By independence in D Lemma 12.1, pp. 34–35, their normalized corner classes agree. Natural boundaries give \((r_k)_*\alpha_{k+1}=\alpha_k\) in the lower controlled sequence group. Forgetting all spatial labels commutes with \(r_k\), so all \(\alpha_k\) have one common extracted equivariant Witt tail. This is compatibility in **detector depth** \(k\), not a restriction law between finite-group stages \(i\). It is not necessary to choose a simultaneous splitting or a uniform trivializing-cover count over all \(k\).
4. [DERIVED] **A single charge with tail values.** Identify the duals by evaluating on \(1\in H\simeq\mathbb Z_p\), so \(\widehat G_i=\mu_{p^i}\). For any extracted tail choose representatives \(m_i\). Define

   \[
   \mathfrak d(A)=\left[\left(\sum_{\chi\in A\cap\mu_{p^i}}m_i(\chi)\right)_i\right]
       \in \mathbb Z^{\mathbb N}/\mathbb Z^{(\mathbb N)},\qquad A\subseteq\Lambda .
   \]

   [DERIVED] Changing the Witt lift changes finitely many coordinates only. Disjoint additivity holds at each coordinate. A fixed \(\lambda\in\mu_{p^k}\) permutes \(\mu_{p^i}\) for \(i\ge k\); applying the detector result at that fixed \(k\) yields \(\mathfrak d(\lambda A)=\mathfrak d(A)\) for every \(A\). For D as written only \(\mu_p\)-invariance follows; the full rotation statement uses the preceding compatible free-detector extension. It requires \(\forall k\,\exists I(k)\,\forall i\ge I(k)\), never one \(I\) for all \(k\). No assertion that individual coordinate multiplicities stabilize is made.
5. [DERIVED] **Why the constant tail matters.** The nonzero tail \([(p^i)_i]\) is divisible by every \(p^k\): use the sequence \(p^{i-k}\) for \(i\ge k\) with arbitrary integral prefix. In fact the regular characters on \(G_i\) yield exactly this total and full rotation invariance in the tail. A constant tail \(b\) is divisible by \(p^k\) if and only if the integer \(b\) is, by inspecting any sufficiently late coordinate. Thus it is wrong to rely on the intersection of the \(p^k\)-multiples being zero in the **tail group**. The scalar comparison identifies a constant, not just a nonzero tail.
6. [DERIVED] **Nested classes that one can draw.** On the circle take the half-open sectors

   \[
   A_{k,j}=\{e^{2\pi i t}\in\Lambda:j/p^k\le t<(j+1)/p^k\},\qquad 0\le j<p^k.
   \]

   [DERIVED] There is exactly one point of each \(\mu_{p^k}\)-orbit in each sector since its angles are equally spaced modulo one. Each sector is the disjoint union of its \(p\) children \(A_{k+1,pj+a}\), \(0\le a<p\). In O the classes \(z_{A_{k,j}}(a_{\rm test})\) add **integrally** under this refinement by Loop 2, and all coefficients at depth \(k\) agree **rationally**. Thus the zero-angle branch \(w_k\) would satisfy \(\bar w_0=4\bar u_d,\ p\bar w_{k+1}=\bar w_k\). In D's compatible free extension the corresponding branch of \(\mathfrak d\) would obey \(w_0=[(1)_i]\) and \(p w_{k+1}=w_k\) in the integer tail group. For the original \(k=1\) argument only the first step is needed. These are conditional incompatible requirements, not an existing infinite sequence of nonzero classes. They describe precisely the refinement the hypothetical action would have to supply.
7. [DERIVED] **A geometric class independent of both character constructions.** On the invariant chart let \(F=\bar F_k r_k'\) through \(r_k':U\to U/K_k\), and let \(u\) be the local orientation class at zero in the target. Put \(\tau_k=\bar F_k^*u\) in relative cohomology of the quotient and complement of its zero fiber. If \(b_k:U/K_{k+1}\to U/K_k\) is the projection, then \(b_k^*\tau_k=\tau_{k+1}\) and \((r_k')^*\tau_k=F^*u\) by composition. With compact zero support and the degree-one chart evaluation, the latter has evaluation \(1\). This genuine pullback persistence alone has **no** division relation. Do not identify \(\tau_k\) with a sector weight.

#### Step 5 Suggestions: the sharper question

Which pictures show an actual space and which only record a controlled or sheaf-theoretic operation?

### Loop 9 — Which pictures show an actual space and which only record a controlled or sheaf-theoretic operation?

#### Step 1 Reflect: six possible pictures

[HEURISTIC] A pinched ball, a rotating vector, a stack of sheets, a flag of equators, a moving ball, or a circle cut into equal sectors?

#### Step 2 Distill: two storyboards

[HEURISTIC] Separate actual maps on geometric spaces from an algebraic representative and from a computation possible only after forgetting. A dash-free “no integer yet” prevents a premature signature.

#### Step 3 Investigate: frame references

[DERIVED] Frame numbers below follow the logical order of dependence rather than publication order. Page references use [D, pp. 17–43](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf) and [O, pp. 25–40](https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a).

#### Step 4 Analysis: one-page geometric storyboard

**D | Where the last projective plane comes from**

1. [DERIVED] **GEOMETRIC** | Chart ball. Average coordinates, then pinch: \(f=s_\rho F_0:S^n\to S^n\). Straighten before pinching. Degree \(1\), not yet signature (pp. 21–22).
2. [DERIVED] **GEOMETRIC** | Over the buffered patch put a unit vector \((\sqrt{\lambda_j}c_j)_j\) in \(T=S^{2b-1}\). A change of sheet rotates it. Residual order \(p\); no signature (pp. 23–24).
3. [DERIVED] **ALGEBRAIC-ONLY** | Triangulate \(S^n\times\mathbb{CP}^2\) with a fixed flag. Keep chains near the test ball and compensate each representative by inverse sheet translation. Split the averaged projector in the exterior category. No integer yet (pp. 27–35).
4. [DERIVED] **ALGEBRAIC-ONLY** | Cut the control sphere \(n\) times, down to \(T\times S^0\). Keep one end. The result is a degree-four controlled class over \(T\), not a transverse manifold fiber (pp. 36–41).
5. [DERIVED] **AFTER-FORGETTING** | The \(q^{-1}\) in the corner cancels the \(q\) from summing sheets. On the scalar branch a finely divided cylinder changes \(f\) to a homeomorphism. Same scalar class, no signature extracted from the exterior (pp. 35–36, 39–41).
6. [DERIVED] **AFTER-FORGETTING** | Now the flag cuts actual sphere products. One endpoint retains \(\mathbb{CP}^2\); its line has square \(1\). Fix orientation once. Scalar signature tail \(+1\) (pp. 42–43).
7. [DERIVED] **ALGEBRAIC-ONLY** | Return to the **same** detector class. Over \(s\) compact trivializing patches the sheet defect has zero \(s\)-th power. Extract characters, then group equal weights into \(p\)-tuples. The same late integer must be in \(p\mathbb Z\) (pp. 17–21, 43).

**O | Where the equal sectors come from**

1. [DERIVED] **GEOMETRIC** | Thicken the chart to \(W\subset\mathbb R^d\), \(d\) odd. Collapse \(S^d\to W^+\), average a pinch, normalize and descend to \(a:Y\to S^d\). Composite degree \(1\) (pp. 28–30).
2. [DERIVED] **ALGEBRAIC-ONLY** | Mark the line \(\mathbb Q\bar u_d\) in steps \(1/L_d\). Fix that ruler once; choose \(m=p^k>4L_d\) (pp. 25–26, 40).
3. [DERIVED] **GEOMETRIC** | Over one open patch \(V\) name the \(m\) finite sheets with roots of unity \(\beta\). Multiplication by each name is a rotation of the real coefficient plane. Sheet count \(m\) (pp. 32–33).
4. [DERIVED] **GEOMETRIC** | Slide the pinch ball upstairs into the patch. Downstairs the nullification and extension lemmas supply a test \(h\simeq D_s a\) constant off \(V\), some positive degree \(s\), not necessarily \(1\) (pp. 30–34).
5. [DERIVED] **ALGEBRAIC-ONLY** | Draw the \(m\) half-open angular sectors on \(\Lambda\). On the punctured target use their sheaf projectors and reflections \(2e_j-1\). The real plane counts twice and the reflection doubles again: total \(4\bar u_d\) at \(a\) (pp. 35–38, 40).
6. [DERIVED] **ALGEBRAIC-ONLY** | At \(h\), \(\beta\) conjugates neighboring projectors. Transport by homotopy and covariance; cancel \(s\) on the rational line. Each original part must have coefficient \(4/m\) (pp. 38–40).
7. [DERIVED] **ALGEBRAIC-ONLY** | Read with the unchanged ruler. The part would give an integer \(4L_d/m\) strictly between \(0\) and \(1\). No global coloring or literal spatial decomposition has been used (p. 40).

#### Step 5 Suggestions: the sharper question

Can one construct a geometric representative of even one angular sector whose controlled scalar class realizes the sector charge without using a global sheet choice? The normalized **total** is not yet such a representative.

## Round 4

Source key: [D, expanded manuscript](https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf) and [O, vendored manuscript](https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a). Each answer inherits its opening status. “Interface” identifies a dependency, not a claim that either manuscript invokes the free draft's Interface 7.1 by name.

Q1. [DERIVED] D (1.3), p. 4; (12.1)–(12.3), p. 33: G_i acts strictly by left translation on C_i ⊗ ℚ[G_i], not on the chart; C_p acts on detector labels.
The signature belongs to the extracted nonsingular G_i-form (V_i,b_i) on a finite projective ℚ[G_i]-module, not to this entire sheet complex (Prop. 6.2, pp. 18–19).
With q_i=|G_i|, 1/q_i enters both the average E_i (12.2) and the split corner q⁻¹rΦr* (12.5), p. 34.
After forgetting, uΦu* ≃ q φ̂, so the second factor cancels q, leaving the single scalar model m_f ((12.10)–(12.12), pp. 35–36).
One endpoint after n cuts, orientation corrected, yields total +1 eventually ((15.7)–(15.8), p. 42; (16.1)–(16.2), p. 43).
By contrast δ_gh/m on m sheets tensored with V has signature m σ(V), hence m for a positive line: scaling alone removes no summands (Remark 7.4, p. 21).
Interface: normalized splitting, natural localization and Witt extraction, not a point-set action on the surviving projective plane.

Q2. [DERIVED] Yes, for i≥k when G_i=C_{p^i}; more generally replace i by the exponent a_i in |G_i|=p^{a_i}.
Each half-open arc of width 1/p^k turns contains one point of every μ_{p^k}-orbit in μ_{p^i}, by equal spacing.
Inflation identifies the quotient dual μ_{p^k} with the characters trivial on Q_i. Their common kernel is Q_i.
Thus χSign vanishes off Q_i iff λχSign=χSign for every such λ, iff m_i(λχ)=m_i(χ) by uniqueness of the character expansion.
Every sector therefore sums to σ_i/p^k. D §6.2–Lemma 6.1, pp. 17–18; (7.4), p. 21 uses only k=1 and tests a generator.
General k needs the free C_{p^k}-detector and compatible support/extraction interface; O (6.12), p. 39 permits any transversal.

Q3. [DERIVED] Neither paper computes a list of individual signed multiplicities from the scalar unit. D (6.2)–(6.3), p. 17; (7.4), p. 21; (16.2), p. 43.
D defines m_i via the chosen Witt tail; orbit equality and total suffice. If the quotient dual acts transitively, equality fixes every weight; otherwise these equations alone fix only orbit equality and the sum.
O Lemmas 6.1–2, pp. 35–36 and Def. 6.3, p. 37 define subset classes, not a summable singleton expansion. Thm. 6.8, p. 40 computes the equal rational sector shares 4/m.
In neither argument does forgetting put the entire mass on the trivial character: forgetting sums all signed weights in D; O uses the partition sum (Prop. 6.4, p. 37).

Q4. [DERIVED] O §2.3, p. 11; §6.1, p. 36: z_A(a) ∈ E_d(S^d)=W_d(𝒯(S^d)), the degree-d triangular Witt group of the real test-sheaf category with shifted Verdier duality.
A_a=R(aqc)_*ℂ_{S^d} has the sphere orientation pairing α_a with positive real coefficient plane. Localize away a contractible neighborhood of a(y∞).
Def. 6.3, (6.6)–(6.7), p. 37: z_A lifts [A_a,α_a]+[A_a,α_a(2e_A−1)] in that quotient. No split image or manifold/pseudomanifold sector cycle is supplied.
Lemma 5.6, p. 32 and Prop. 6.7, p. 39: multiplication by β is a sheaf isometry sending λ to ζ⁻¹λ and e_j to e_{j−1} at h, not a sector bordism.
Prop. 5.8, pp. 33–34 slides the pinch upstairs and obtains a genuine homotopy h≃D_s a downstairs. Prop. 6.6, pp. 38–39 also uses homotopic projections.
Props. 6.5–6 and 4.8 transfer equality and cancel s rationally (Thm. 6.8, p. 40). Interface: germ identification Thm. 3.3, integral localization Prop. 4.9, lattice Thm. 4.7.

Q5. [DERIVED] D (1.3), p. 4 and (3.1), p. 8 explicitly choose CP² for its oriented middle form ⟨1⟩, not just its dimension; all control maps ignore that factor.
Prop. 15.2, p. 42 uses the actual product flag, retaining one CP² after n boundaries. Foundational Thm. 5.1(d), p. 16 and Prop. 6.2, p. 18 use projective L₄ and its Witt comparison.
At the scalar Witt-group level a finite signed set gives ⊕⟨±1⟩: each opposite pair is metabolic via its diagonal, so signed count +1 gives the same Witt unit (D §3.4, p. 10).
[OPEN] A degree-zero controlled replacement, an L₀ version of the extraction, or a transverse point model of the actual averaged map is not stated in D. No claim of necessity or equivalence follows.

Q6. [DERIVED] D has two different operations, not a defined “compensated overlap bordism.” Lemma 7.1, pp. 19–20 uses compact patches in T/C_p inside trivializing opens of T→T/C_p.
Locally c_α(tx)=t c_α(x); on overlaps c_β=d_{βα}c_α for a locally constant base function d_{βα}, since their ratio is invariant.
The copy index c_α(ℓ_i(b))⁻¹a of (7.2) changes by d_{βα}⁻¹. D (12.1)–(12.2), p. 33 instead pairs A_g globally with right translation R_{g⁻¹} to undo detector rotation.
The positive permutation tensor τ_i=ℚ[G_i/P_i] defines ν=p id−τ⊗(−) on L_*(𝒜_G(T)), not on an unrestricted representation ring ((7.1), p. 19).
One global sheet choice would give ν=0. A fixed finite cover of s compact patches gives ν^s=0 by support Mayer–Vietoris (Lemma 7.2, (7.3), p. 20); s is sufficient, not necessarily minimal.
Interface: Prop. 4.3, pp. 12–13 and Foundational Thm. 5.1, p. 16. The patches used to construct T in §8.4, p. 23 need not be these s patches.
