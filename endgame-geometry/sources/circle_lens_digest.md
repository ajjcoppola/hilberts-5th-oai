# Circle-action and lens-space geometer: digest

Author: `/root/circle_lens_geometer`. Scope: seed claims S3, S4, S5, S6, S8, S9 (Pardon mirror), S10, as they touch circle actions, lens spaces and the G-signature.
Scripts: `checks/circle_lens_gsig.py`, `checks/circle_lens_spectrum.py`, `checks/circle_lens_tower.py` (all three print `ALL CHECKS PASSED`). Figure: `figures/fig_spectrum_on_circle.png`.

Nothing in this file is a proof of Hilbert–Smith. Every statement that uses controlled chain models, Interface 7.1, or "X_i is a Q-homology manifold whose G-signature behaves like a manifold's" says so and is labelled [HEURISTIC] or [OPEN].

Sources I opened (page numbers are the journal's own numbers):

- [AS-III] Atiyah–Singer, The index of elliptic operators III, Ann. Math. 87 (1968) 546–604, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/as3.pdf (journal page = pdf page + 544).
- [Gor] C. McA. Gordon, On the G-signature theorem in dimension four, in "À la recherche de la topologie perdue" (1986), https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gordon1.pdf.
- [BRW] Bredon–Raymond–Williams, p-adic groups of transformations, Trans. AMS 99 (1961) 488–498, https://www.ams.org/journals/tran/1961-099-03/S0002-9947-1961-0142682-8/S0002-9947-1961-0142682-8.pdf.
- [Ray] F. Raymond, The orbit spaces of totally disconnected groups of transformations on manifolds, Proc. AMS 12 (1961) 1–7, https://www.ams.org/journals/proc/1961-012-01/S0002-9939-1961-0141730-4/S0002-9939-1961-0141730-4.pdf. I opened the first page. The text of Theorem 2 is taken from a search excerpt of the same PDF.
- [OR] Orlik–Raymond, Actions of the torus on 4-manifolds I, Trans. AMS 152 (1970), https://webhomes.maths.ed.ac.uk/~v1ranick/papers/orlikraymond1.pdf.
- [Lev] M. Levin, On p-adic actions raising dimension by 2, https://arxiv.org/abs/1910.01476 (abstract).
- Witt sequence: search excerpts only, from https://arxiv.org/pdf/1106.3598 and https://en.wikipedia.org/wiki/Witt_group. The primary source (Milnor–Husemoller, Ch. IV) is recalled-not-verified.

Recalled, not verified (not opened): Yang 1960 (Michigan Math. J. 7, 201–218); Atiyah–Hirzebruch 1970 (σ(X)=σ(X^{S¹})); Kawakubo–Raymond 1972; Conner–Floyd, Differentiable periodic maps; APS II; Edwards–Kirby 1971; Raymond–Williams, Ann. Math. 78 (1963); Ω_3(BC_n) ≅ Z/n.

---

## Loop 1 — Which classical facts about circle actions, free cyclic actions and lens spaces does the "last third" actually use, and are they stated correctly in the seed?

Step 1 Reflect (candidate sources):
1. AS-III §6 (G-signature theorem) and Prop. 6.18 (4-dim fixed-point formula).
2. AS-III §7 (free actions, σ(g,X), lens spaces, circle actions (7.7)–(7.9)) and §8 (Thm 8.11).
3. Gordon 1986 (4-dim expository proof, Lemmas 1–3, §6 covers).
4. Atiyah–Hirzebruch 1970 and Kawakubo–Raymond for σ(X)=σ(X^{S¹}).
5. Orlik–Raymond 1970 for disk bundles over S² and lens-space boundaries.
6. BRW 1961 and Raymond 1961 for p-adic orbit spaces and H*(BZ_p).
7. Milnor–Husemoller for Witt groups.

Step 2 Distill: AS-III (§§6–8), Gordon, and BRW/Raymond. These cover (a), (b), (c), (e), and the p-adic side of S4. Orlik–Raymond is used only for the sign convention in (d).

Step 3 Investigate:
- AS-III p.578: definition (6.7) of Sign(g,X), and the remark that "Sign(g,X) depends only on the connected component of G containing g". Thm (6.12) p.582; Prop. 6.18 p.585, with the explicit CP² check. §7 starts p.586: Prop. 7.1 p.588 (Novikov additivity); Thm 7.4 pp.589–590; Remark 1 p.590 (the Hirzebruch–Wall route through Conner–Floyd); lens spaces pp.590–591; Prop. 7.6 p.591; circle actions pp.593–594, (7.7)–(7.9) and the remark on p.594; Thm 8.11 p.597; p.599 (Sign(g_t,X)=Sign(X)).
- Gordon: properties (1)–(4) pp.161–162; Thm 2 p.163; Lemma 1 p.164; Lemma 3 p.166; Remarks pp.166–167; §6 pp.178–179, Thm 5 p.179.
- BRW: §1 join construction and Thm 1 p.491; §2 Prop. 2.1 and Lemma 2.2; Thm 3 p.497; Cor. 4.3; Lemma 5.1.
- OR §3.9 p.544.

Step 4 Analysis:

(a) G-signature in dimension 4.
- For g in a compact Lie group G acting smoothly on closed oriented X⁴, [CLASSICAL: AS-III Prop. 6.18 p.585] gives
  Sign(g,X) = Σ_{isolated fixed pts} −cot(α/2)cot(β/2) + Σ_{fixed surfaces F} (F·F) csc²(θ/2).
- The CP² example (x0:x1:x2) ↦ (x0:wx1:wx2) gives −cot²(α/2)+csc²(α/2) = 1 [CLASSICAL: AS-III p.585]. I recomputed this for five weight vectors [COMPUTED: checks/circle_lens_gsig.py part A, max error 3.6e−12].
- [CLASSICAL: AS-III p.578] says Sign(g,X) is constant on connected components of G. So for G = S¹, every g has Sign(g)=σ(X). Restricted to C_{p^a} ⊂ S¹, the multiplicity spectrum is m(trivial)=σ, m(χ)=0 otherwise [COMPUTED: part B, p^a = 7, 8, 9, 25].

(b) Fixed-point-free circle actions give σ = 0.
- Proof 1 (generic element / vector field): [CLASSICAL: AS-III Thm 8.11 p.597]. Pontryagin numbers are computed from the zero set of an infinitesimal isometry. An empty zero set makes all of them vanish, so Sign(X)=0.
- Proof 2 (free case, bordism): [CLASSICAL: AS-III (7.9) p.594]. X = ∂Y with Y the associated disc bundle. The invariant is the signature of (u,v) ↦ uvz[Z] on H^{n−1}(Z), with z = c_1.
- For fixed-point-free but non-free actions it is unclear whether such a Y exists; σ_f restricted to the finite subgroups may fail to be analytic [CLASSICAL: AS-III remark p.594].
- The general identity σ(X)=σ(X^{S¹}) is [CLASSICAL, recalled-not-verified: Atiyah–Hirzebruch 1970; Kawakubo–Raymond 1972].

(c) Free C_n actions.
- Free C_n on a closed oriented 4-manifold gives Sign(g)=0 for g≠1 [CLASSICAL: Gor Lemma 3 p.166]. All dimensions: [CLASSICAL: Gor Remarks pp.166–167, via Conner–Floyd: Ω_*⊗Q → Ω_*(BG)⊗Q is onto].
- Hence Sign_G = σ(X/G)·(regular representation), m(χ)=σ(X/G) for every χ, and σ(X)=nσ(X/G) [CLASSICAL: Gor §6 and Thm 5 p.179].
- Sheet-permutation principle: if g leaves no component invariant, Sign(g)=0 [CLASSICAL: Gor Lemma 1 p.164].

(d) Lens spaces and disk bundles.
- L^{2m−1}(n) is the circle bundle of O(±n) over CP^{m−1} [CLASSICAL, standard; recalled-not-verified for m>2].
- In dimension 4, D(O(·)→S²) has form ⟨±n⟩ and |σ|=1, with boundary L(n,1). The sign is fixed by [CLASSICAL: OR §3.9 p.544]: "the characteristic class of the Hopf bundle is −1. Hence, if the boundary of a D²-bundle is L(r,1) then its characteristic class is −r."
  → Seed S4 is [REFINED]: the form is ⟨−p^k⟩ in Orlik–Raymond's convention, with σ = −1. Only |σ| = 1 matters below.
- The linking form on H²(L(n,1)) = Z/n is generated by ∓1/n.
- Witt sequence: 0 → W(Z) → W(Q) → ⊕_p W(F_p) → 0, split by the signature, with W(Z) ≅ Z [search excerpt only; MH Ch. IV recalled-not-verified].

(e) ρ/eta invariants and lens spaces.
- σ(g,X) = L(g,Y) − Sign(g,Y) is independent of the G-manifold Y that X bounds [CLASSICAL: AS-III Thm 7.4 pp.589–590]. For lens spaces, take Y = the ball with a unique fixed point [CLASSICAL: AS-III pp.590–591].
- I computed the lens defect two ways, through D⁴ and through D(O(−1)), and they agree to 3e−14 [COMPUTED: gsig part C]. Also Σ_r σ(g^r,S³) = −(n−1)(n−2)/3.
- Integrality obstruction: N copies of (S³,C_n) can bound a free C_n-manifold W only if the multiplicity spectrum of W is integral. The least N passing this test [COMPUTED: gsig part D] is:

| n | 2 | 3 | 4 | 5 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| least N | 1 | 3 | 2 | 5 | 7 | 4 | 9 |

  This test sees all of Ω_3(BC_n) ≅ Z/n [recalled-not-verified] for odd n, but only n/2 for n a power of 2.
  → [HEURISTIC] At p=2, signature-type invariants lose exactly one factor of 2. This is the same factor that appears in Gate 6 (p=2), where k ≥ 2 is needed (Loop 2(iii)).

Step 5 Suggestions: The classical inputs are sound. The real question is which mechanism produces the uniform spectrum: freeness of a finite group, or something weaker. Can an invariant form on a free module, without any geometry, produce a non-uniform spectrum? What exactly is the integer obstruction to "total = 1 or 2"?

---

## Loop 2 — Is the uniform spectrum a consequence of algebra (free Z[G]-modules) or only of geometric freeness, and what integer statement kills "σ = 1 at every scale"?

Step 1 Reflect:
1. A model free action, X = #_n CP² # (S¹×S³) → CP² # (S¹×S³).
2. Random G-invariant forms on Q[G]^r.
3. The Fourier/rotation reading of "Sign vanishes off Q = p^kG".
4. An exhaustive search for periodic integer spectra with total 1 or 2.
5. The degree toy (seed S5): invariant maps S¹→S¹.
6. The ρ-invariant integrality from Loop 1(e).

Step 2 Distill: 1, 2 and 3/4 together, plus 5 for S5.

Step 3 Investigate: `checks/circle_lens_spectrum.py` (parts ii, ii′, iii, and the figure) and `checks/circle_lens_tower.py` part (iv).

Step 4 Analysis:

| test | result | status |
|---|---|---|
| Free C_n on #_nCP²#(S¹×S³), n ∈ {2,3,4,5,8,9,25,27} | Sign(1)=n, Sign(g≠1)=0, m(χ)=1 for all χ | [COMPUTED: spectrum.py ii] |
| Same with σ(X/G)=a−b (several a,b) | m(χ)=a−b uniform | [COMPUTED] |
| Pardon mirror: invariant class h=(1,…,1) | h·h = n ≡ 0 mod n | [COMPUTED] |
| Random invariant form on free Q[C_4] | m = (−1,1,1,1): not uniform | [COMPUTED: ii′] |
| Random invariant form on free Q[C_9] | m = ±1, mixed signs | [COMPUTED: ii′] |
| p^k-periodic m with total 1 or 2 | none exists for p^k>2 | [COMPUTED: iii] + [DERIVED] below |
| p=2, k=1, total 2 | exists | [COMPUTED]: this is Gate 6 |
| C_n-invariant maps S¹→S¹ | degrees ∈ nZ (200 random maps) | [COMPUTED: tower.py iv] + [DERIVED] |

[DERIVED] Fourier lemma. Let G = C_N with N = p^a, and let m: Ĝ → Z be the multiplicities, so that Sign(g^r) = Σ_j m(j) ζ^{jr} with ζ = e^{2πi/N}. Let Q = ⟨g^{p^k}⟩. Then:
- Sign vanishes off Q if and only if m is invariant under j ↦ j + N/p^k, i.e. under rotation of the character circle by 2π/p^k.
- Proof: Sign(g^r) is the Fourier transform of m. A function supported on the subgroup p^kZ/N has transform invariant under the dual annihilator, which is (N/p^k)Z/N, and conversely.
- Then Σ m = p^k · (sum over one period), so p^k divides σ.
- Since σ ∈ {1,2} and p^k ≥ 3 (or p=2 with k≥2), this is a contradiction.
- Everything therefore rests on the input "Sign(g)=0 for g ∉ Q", which is the sheet-peeling claim (S10). The arithmetic step is trivial.

[DERIVED] Degree toy (S5). Suppose C_n acts freely on S¹ and f is invariant. Then f factors as f = f̄ ∘ π with π: S¹ → S¹/C_n ≅ S¹ of degree n, so deg f = n·deg f̄ ∈ nZ. Likewise, for an invariant map out of p^k permuted disks, the local degrees add up to p^k times the local degree. Degree 1 is impossible.

Main finding of this loop. Uniformity is not algebra; it is geometric freeness (the G-signature theorem, or bordism with Ω_*(BG)⊗Q = Ω_*⊗Q). A free Z[G]-module carrying an invariant unimodular form can have a non-uniform spectrum [COMPUTED: ii′].
→ Any argument that gets "Sign(g)=0 off Q" from "the chain complex is free over Z[Q]" alone is [KILLED: counterexample in spectrum.py ii′]. It needs additional geometric input: either an actual free action on a space where the G-signature theorem or Conner–Floyd bordism applies, or the controlled Poincaré data that endgame_auditor describes. This matches the /root note that the naive "banded form with banded inverse" in S10 is false.

Figure: `figures/fig_spectrum_on_circle.png` has three panels on the 9th roots of unity: (1) all mass on the trivial character (CP² with C_9 ⊂ S¹), σ=1; (2) uniform (free C_9), σ=9; (3) rotation-invariant by 2π/3, total in 3Z. I checked the rendered image: no clipping or overlaps, and the title is split onto two lines.

Step 5 Suggestions: The contradiction is "connected-group behaviour (panel 1) versus free-finite behaviour (panel 2/3)". Z_p is neither connected nor finite. Is there a construction that makes Z_p literally act like a circle while keeping track of freeness, so that panels 1 and 2 become two views of the same geometric object?

---

## Loop 3 — Is there a geometric object on which a free Z_p action becomes a free circle action, and does it carry a persistent class that sees the contradiction?

Step 1 Reflect:
1. The mapping cylinder of M → M/Z_p.
2. The Borel construction M ×_{Z_p} S^{2m−1} (Fourier–Haar detector).
3. The Montgomery/BRW suspension M' = M ×_{Z_p} Σ_p (a solenoid bundle).
4. Finite stages E_i = X_i ×_{G_i} S¹, where X_i = M/p^iZ_p, G_i = Z/p^i acts on S¹ through the character χ_i: 1 ↦ e^{2πi/p^i}.
5. The mapping torus T_g of the generator, with Edwards–Kirby.
6. The lens-disk tower D(O(−p^j)).
7. Weighted projective spaces P(1,1,p^j).

Step 2 Distill: 4 together with 3 (candidate A), and 6 (candidate B). The others go into the construction table.

Step 3 Investigate: BRW §1 Thm 1 p.491 (H²(BA_p;Z) = Z[1/p]/Z, all higher groups 0); BRW §2 Prop. 2.1 and Lemma 2.2; Ray Thm 2; Lev abstract; AS-III (7.9) p.594; OR §3.9; `checks/circle_lens_tower.py` T1–T3.

Step 4 Analysis.

### Candidate A: the circle-bundle tower (main new idea)

Set H = Z_p, acting freely on M^N, with Y = M/H and X_i = M/p^iH. Define E_i := X_i ×_{G_i} S¹. Then:

1. E_i is the mapping torus of the deck generator of X_i → Y, and the circle acts freely on it with E_i/S¹ = Y [DERIVED: since G_i acts freely on S¹, E_i → X_i/G_i = Y has fibre S¹; equivalently, (X_i × [0,1])/((x,1) ~ (gx,0)) with S¹ = R/Z acting by translation of the second coordinate, rescaled by p^i].
2. The Euler class of this circle bundle is z_i = c_1(L_{χ_i}). It is the pullback of the generator 1/p^i ∈ Z[1/p]/Z = H²(BZ_p;Z) [CLASSICAL for the group cohomology: BRW Thm 1 p.491; DERIVED for the identification with c_1 of the associated line bundle]. In particular p^i z_i = 0, and z_i = 0 rationally.
3. E_i = ∂D_i, where D_i = X_i ×_{G_i} D² is locally X_i × D² [DERIVED].
   - [HEURISTIC, depends on X_i being a Q-homology manifold, cf. Ray Thm 2 over fields of characteristic ≠ p]: D_i is a Q-homology manifold with boundary.
   - [HEURISTIC] AS-III (7.9) would then say the circle-bundle signature defect is the signature of uvz_i[Y], which vanishes because z_i is rationally zero. This is the geometric content of "flat twisting does not change the signature".
4. The maps E_i → E_{i−1} induced by z ↦ z^p are compatible, and their inverse limit is M' = M ×_{Z_p} Σ_p. This is an honest (N+1)-dimensional manifold, a solenoid bundle over Σ_p/Z_p = S¹ with fibre M [CLASSICAL: BRW Prop. 2.1]. The compact connected group Σ_p acts on it trivially on cohomology [CLASSICAL: BRW Lemma 2.2].
   → After one dimension of suspension, Z_p literally acts like a circle. The obstruction to running the AS generic-element argument (Loop 1(b), Proof 1) on M' is that the one-parameter subgroup R ⊂ Σ_p is dense but its closure is not a torus, so there is no compact Lie group and no smooth G-signature [HEURISTIC]. That obstruction is exactly where Hilbert–Smith sits.
5. [DERIVED] z_k² = 0 in Čech H⁴(Y;Z) for every k. Proof: z_k = p^{i−k} z_i for i ≥ k. Choose i ≥ 2k. Then z_k² = p^{2i−2k} z_i² = p^{i−2k}(p^i z_i) z_i = 0. Checked in the truncated lens model [COMPUTED: tower.py T2]. This is consistent with H⁴(BZ_p) = 0 [CLASSICAL: BRW Thm 1; COMPUTED: T1, the degree-4 generator dies after 4 steps while the degree-2 generator survives].
   → [HEURISTIC] This matches Yang's "raises dimension by exactly 2": z ∪ τ ≠ 0 but z² ∪ τ = 0 (Yang recalled-not-verified; consistent with BRW Thm 3 p.497).
6. Dimension shifts [CLASSICAL: Ray Thm 2; BRW Cor. 4.3, §4 Remark]:

| action | over Q | over Z |
|---|---|---|
| free S¹ | dim − 1 | dim − 1 |
| free Σ_p | dim − 1 | dim + 1 |
| free Z_p | dim (like a finite group) | dim + 2 (Yang) |

Reading: the persistent class is the Prüfer class z ∈ Z[1/p]/Z, whose compatible system 1/p^i records "a free circle action on every E_i whose Euler class becomes more and more divisible". Panel 1 of the figure is the circle side (connected group, all mass on the trivial character). Panel 2 is the free-finite side seen on each X_i.

### Candidate B: the lens-disk tower

- D_j = D(O(−p^j) → CP¹) has form ⟨−p^j⟩ and |σ| = 1, with ∂D_j = L(p^j,1) and linking form −1/p^j on Z/p^j [CLASSICAL: OR §3.9; COMPUTED: T3].
- The bundle maps D_j → D_{j−1} covering the degree-p map of CP¹ have degree p but are not coverings. Self-intersections scale by the degree, (f_*x)² = p(x·x) [COMPUTED: T3].
- The direct limit of H²(D,∂) → H²(D) → H²(∂D) is 0 → Z → Z[1/p] → Z[1/p]/Z → 0 [DERIVED].
- This is the mirror of Pardon's transfer form ⟨π*a, π*b⟩ = p⟨a,b⟩ (S9). Signature 1 at every level is possible precisely because the maps are branched/pullback and not coverings. Compare CP² → P(1,1,p), degree p, branched, both with σ=1: the Σ⁴ gate phenomenon.
- [HEURISTIC] Multiplicativity σ(cover) = deg·σ(base) holds for unbranched covers of Q-homology manifolds with cone-like singularities, via APS with the trivial representation.
- [OPEN] Whether it holds for the wild Čech Q-homology manifolds X_i. This is the crux and is the same issue as S6/S10.

### Construction table

| construction | manifold? | invariant | status |
|---|---|---|---|
| mapping cylinder M → M/Z_p | neither (fibres are cones on a Cantor set) | none | [DERIVED] |
| mapping cylinder M' → Y | Q-homology-manifold-like; local H² = Z[1/p], Z-defect Z[1/p]/Z | Prüfer class | [HEURISTIC] |
| Borel M ×_H S^{2m−1} | neither (wild fibres) | Fourier–Haar detector of the paper | [HEURISTIC] |
| M' = M ×_{Z_p} Σ_p | genuine (N+1)-manifold | free Σ_p action, trivial on H* | [CLASSICAL: BRW 2.1, 2.2] |
| E_i = X_i ×_{G_i} S¹ | homology manifold if X_i is | free S¹, Euler class 1/p^i, z²=0 | [DERIVED] / [HEURISTIC] |
| mapping torus T_g | genuine manifold; if g^{p^i} ≃ id (Edwards–Kirby, recalled) it is p^i-covered by M×S¹ | signature invariants vanish (S¹ factor, odd dimension) | [HEURISTIC] |
| D(O(−p^j)) tower | genuine manifolds | |σ|=1, det p^j | [CLASSICAL]/[COMPUTED] |

### 6-gate test (Master 6-Gate in free-hs/paper/main.tex)

| gate | Candidate A (Prüfer / circle-bundle tower) | Candidate B (lens-disk tower) |
|---|---|---|
| 1 Menger compacta | FAILS alone: the Prüfer class exists on Menger-type orbit spaces too ([Lev]: Z[1/p]-blindness). It is a detector, not a duality input. | FAILS alone: no intersection form without duality |
| 2 Walsh | neutral | neutral |
| 3 S³×R^{N−3} with C_{p^k} | passes: H⁴(BC_{p^k}) ≠ 0, so z² = 0 is not forced there; it separates finite from Z_p | passes |
| 4 smooth Σ⁴ with fixed points | passes: the circle action on E_i is free only if the Z_p action is | passes only if branching is excluded (P(1,1,p) shows it must be) |
| 5 cut-first | passes (global construction) | passes |
| 6 p = 2 | passes: i ≥ 2k works for every p | needs k ≥ 2 (Loop 1(e), Loop 2(iii)) |

Verdict: neither candidate closes the argument alone [OPEN]. Candidate A gives the right "connected versus finite" geometry but needs a duality input to defeat Gate 1. The natural combination is "Prüfer class z with z² = 0" plus "unimodular coarse pairing" (S9 lattice) [HEURISTIC].

Step 5 Suggestions (sharper question for round 2): On Y = M/Z_p, does the controlled Poincaré duality of the X_i (Interface 7.1, unproved here) make the pairing (u,v) ↦ ⟨u ∪ v ∪ z_i, [Y]⟩ meaningful, with values in Z/p^i? And does unimodularity of the coarse H⊕H sublattice contradict z² = 0 plus p^i z_i = 0? This would be the circle-bundle version of Pardon's rank-mod-p count.

---

## Verdicts on seed claims

- S3 (G-signature and fixed-point formula as the model): CONFIRMED [CLASSICAL AS-III 6.12, 6.18; COMPUTED].
- S4 (lens/disk-bundle models, ⟨p^k⟩ with σ=1): REFINED. The sign is ⟨−p^k⟩, σ = −1 in Orlik–Raymond's convention; |σ| = 1 is what matters. "Z_p is like a circle" is made literal by E_i and M'.
- S5 (degree toy): CONFIRMED [DERIVED + COMPUTED]; it is only a toy.
- S6 (multiplicativity for covers): for manifolds, CLASSICAL [Gor Thm 5]; for wild Q-homology manifolds X_i, [OPEN] and the crux.
- S8 (c_1(L_χ) and the Yang classes): CONFIRMED/REFINED. The cup-length statement "(1−L_χ)^s = 0" should be replaced by z² = 0 in Y [DERIVED].
- S9 (Pardon mirror): CONSISTENT. h·h ≡ 0 mod n holds in the model [COMPUTED]; pullback scales pairings by the degree [COMPUTED T3].
- S10 (sheet-peeling gives Sign = 0 off Q): the arithmetic consequence is trivial [DERIVED]. "Free chain complex ⇒ uniform spectrum" is [KILLED: spectrum.py ii′]. Real geometric/Poincaré input is required.

## Possible errors in the seed

1. The S4 sign convention (see above).
2. Any wording suggesting that a free Z[G]-module structure forces a uniform spectrum. It does not.
3. The p=2 case needs k ≥ 2 for σ = 2, and signature/ρ invariants lose one factor of 2 at p = 2 (least N = n/2 for n = 4, 8).
4. The cup-length formulation in S8 is weaker than what holds: z² = 0 already in Y.

---

## Round 2

New files: `checks/circle_lens_maslov.py` and `checks/circle_lens_figures.py` (both print `ALL CHECKS PASSED`); `figures/fig_trichotomy.png` and `figures/fig_cp2_three_lines.png` (1400 × 700, automatic text-bounds and overlap check, renders inspected). `checks/run_all.sh` already runs every `checks/*.py`, so it was not edited.

New source opened: [W69] C. T. C. Wall, Non-additivity of the signature, Invent. Math. 7 (1969) 269–274, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wall6.pdf. Used: the Hopf-bundle counterexample p.269; the definition of W and ψ(a,a′) = Φ(a,b′) with a′+b′+c′ = 0, and the permutation sign, p.270; the Theorem σ(Y) = σ(Y₋) + σ(Y₊) − σ(V;A,B,C), p.271; the remark that the result extends to G-signatures for compact G, p.274.

Recalled, not verified: Hurewicz's dimension-lowering inequality for closed maps; classification of principal C_n-bundles over compact metric spaces by Čech H¹; Dold, Lectures on Algebraic Topology, VIII.4 (local degree).

## Loop 4 — What exactly is the trichotomy C_m / S¹ / Z_p, and where is the fibre picture exact rather than a model?

Step 1 Reflect: (1) count orbits by Euler characteristic; (2) count by local degree; (3) count by slice signature (Milnor–Stasheff §20); (4) bordism class of orbit × CP²; (5) AS equivariant defect of orbit × CP²; (6) Čech colouring of a fibre; (7) Haar mass.

Step 2 Distill: separate three things. (2) and (6) give an exact integer statement. (5) gives the exact meaning of "σ = 0" for the circle. (3) is the model that D and O realise only algebraically.

Step 3 Investigate: Gordon Lemma 1 p.164 and Thm 5 p.179; AS-III (7.9) p.594 and Thm 8.11 p.597; BRW Prop. 2.1; endgame_digest Loops 8–9; skeptic_report Loops 1 and 6; and the deductions below.

Step 4 Analysis.

Setting. G acts freely on P, X = P × CP² with G acting on P only, and F = f ∘ pr: X → R^n with f G-invariant. Then F^{-1}(y) = f^{-1}(y) × CP², and f^{-1}(y) is a union of orbits, since f(gx) = f(x) [DERIVED].

| G | model fibre | exact statement | status |
|---|---|---|---|
| C_m | m points × CP² (one free orbit) | σ = m·σ(CP²) = m. Sign(g) = 0 for g ≠ 1 because g permutes the components (Gordon Lemma 1), so the character is regular. For a smooth invariant map with a regular value, the fibre is a closed free C_m-manifold and σ = m·σ(fibre/C_m). | [CLASSICAL: Gor Lemma 1 p.164, Thm 5 p.179] |
| S¹ | S¹ × CP², which is ∂(D² × CP²) with the rotation extended (centre fixed) | The fibre is 5-dimensional, so it has no 4-dimensional signature. "σ = 0" must be read as: the AS defect σ(g, S¹×CP²) = 0. By AS (7.9) it equals the signature of uvz[Z] with Z = CP² and z = c₁(trivial normal bundle) = 0. In the orbit count, the orbit has weight χ(S¹) = 0. | [DERIVED from CLASSICAL AS-III (7.9) p.594] |
| Z_p | Cantor orbit × CP² | No signature is assigned. The exact integer is the local degree, see the lemma below. | [DERIVED] |

The unifying number is the weight of the orbit, σ(orbit × CP²) "=" χ(orbit)·σ(CP²): it is m for C_m and 0 for S¹ [DERIVED for these two]. For Z_p, Čech H⁰ of a Cantor set has infinite rank, so χ is undefined. Any finitely additive, translation-invariant Z-valued weight on its clopen sets has total in p^kZ for every k, hence total 0, so to an integer weight Z_p looks like the circle [DERIVED]. The degree normalisation, however, demands 1.

[DERIVED] Colouring lemma (exact).
- Setup:
  - H ≅ Z_p, or an open subgroup of it, acts on an oriented n-manifold M by orientation-preserving homeomorphisms. Elements close to the identity preserve orientation, so this can always be arranged.
  - V ⊂ M is open and H-invariant, and f: V → R^n is continuous and H-invariant.
  - K = f^{-1}(y) is compact, with local degree d = deg(f, V, y).
- Lemma: if K = K₀ ⊔ … ⊔ K_{p^k−1} is a clopen partition with K_j = g^j K₀ (a global p^k-colouring), then p^k | d.
- Proof:
  1. Choose an open set U₀ ⊃ K₀ so small that the translates U_j = g^j U₀ are disjoint and contain K_j. This is possible by compactness and continuity of the action.
  2. Local degree is additive over disjoint open sets covering the compact fibre (Dold VIII.4, recalled-not-verified), so d = Σ_j deg(f, U_j, y).
  3. Since f ∘ g^j = f and g^j preserves the local orientation, deg(f, U_j, y) = deg(f, U₀, y).
  4. Hence d = p^k · deg(f, U₀, y).
- This is the seed's S5 toy, made exact. It uses neither signature, nor slicing, nor corners. Gate T does not apply, because degree, unlike signature, is additive over disjoint open sets (contrast W69 p.269).

[DERIVED] When a colouring exists.
- A colouring of K at level k is the same as a section of the principal C_{p^k}-bundle K/p^kH → K/H. Such bundles over compact metric spaces are classified by Ȟ¹(K/H; Z/p^k) (recalled-not-verified).
- If K is totally disconnected, so is K/H. Reason: for a clopen W ⊃ O with O an orbit, the set {x : Hx ⊂ W} is an invariant clopen set, so K/H has a basis of clopen sets. Then Ȟ¹ = 0 and a colouring exists at every level.
- A single orbit is the special case K/H = point.

[DERIVED] Consequence for a hypothetical free action: every fibre of degree prime to p contains an invariant continuum.
- Averaging a chart over H gives an invariant map of local degree 1 at the centre. Orbits are small, so the averaged map is uniformly close to the chart. This is D's frame 1 (endgame_digest Loop 9).
- For any invariant clopen piece L ⊂ K with p ∤ deg(L), the C_p-bundle L/pH → L/H is nontrivial, by the lemma with k = 1.
- Nontrivial on L/H ⇒ nontrivial on some component C. Otherwise, sections over components extend to clopen neighbourhoods and patch together.
- For a nontrivial principal C_p-bundle over a continuum C, the total space is connected.
  - Argument: clopen subsets of the total space form a translation-invariant Boolean algebra of subsets of the fibre C_p, whose atoms are the cosets of a subgroup.
  - If that subgroup were trivial, a clopen set meeting each fibre once would be a section.
- The same holds at every level p^k, since a subgroup of C_{p^k} that maps onto C_p is the whole group.
- So the preimage S of C in L is an inverse limit of continua, hence a continuum. H acts freely on S, and S is non-degenerate because it contains a Cantor orbit.
- Conclusion:
  - In a hypothetical free orientation-preserving Z_p action, every fibre of every invariant map of local degree prime to p contains a non-degenerate H-invariant continuum.
  - In such a fibre the Cantor × CP² picture is never exact, and the fibre must contain a solenoid-like piece where Z_p behaves like a circle.
  - Equivalently, producing one invariant map of local degree prime to p with one fibre that contains no invariant non-degenerate continuum would contradict the action.
  - I found no reference for this reformulation. It is likely folklore. It is a reformulation, not progress toward a proof.
- Consistency with Yang: the map f/H: f^{-1}(W)/H → W ⊂ R^n is closed, and every invariant open set has dim_Z = n+2 (Yang, recalled; BRW Thm 3). By Hurewicz's inequality (recalled-not-verified), positive-dimensional fibres occur over every open W [DERIVED, conditional on the recalled inequality]. This is consistent with the conclusion above but does not prove it.

Where the picture is exact and where it is a model:
- Exact: the integer statement "1 = p^k · d is impossible" whenever the fibre has a global p^k-colouring. This covers one orbit, any totally disconnected fibre, and any invariant clopen piece over which the cover is trivial.
- Model: the "× CP²" and "σ" parts. For Z_p, the 4-dimensional signature of the fibre is not defined, because K × CP² is not a manifold. D and O reach the 4-dimensional unit only after forgetting the action (endgame_digest Loop 9, frames 5–6).
- Model also: any fibre containing an invariant continuum. There the colouring does not exist, and the count must pass through the character side (Loops 7–8 of the ledger).

Figure: `figures/fig_trichotomy.png`. Left: m points × CP², regular character. Middle: S¹ × CP² = ∂(D² × CP²), AS defect 0. Right: a Cantor orbit coloured into 3 and then 9 congruent clopen parts, with "1 = p^k · d" marked impossible. The footer states where the picture is exact.

Step 5 Suggestions: the colouring obstruction is a Čech H¹ class on the fibre's quotient. Is it the circle-bundle tower's Euler class, and can the tower carry a signature statement?

## Loop 5 — The circle-bundle tower: which statements are exactly true, and does "the E_i bound" give "signature 0 at every scale"?

Step 1 Reflect: (1) M′ is a manifold; (2) E_i are manifolds; (3) D(E_i) bounds E_i; (4) a free circle action forces σ = 0; (5) z² = 0 is an obstruction class; (6) z ∪ orientation is Yang's top class; (7) the colouring class β-maps to z.

Step 2 Distill: list the true statements; give a counterexample for each false slogan; re-run the gates now that S3-as-transfer is KILLED (endgame_digest Loop 2).

Step 3 Investigate: BRW §2 (Montgomery's M′ = M×[0,1]/(x,1)~(gx,0), Prop. 2.1, Lemma 2.2), Thm 1 p.491, Thm 3 p.497; Ray Thm 2; AS-III (7.9) p.594; `checks/circle_lens_tower.py` T1–T2.

Step 4 Analysis.

True statements:
1. [CLASSICAL: BRW §2, Prop. 2.1] M′ = M ×_{Z_p} Σ_p is the mapping torus of a generator g. It is a bundle over Σ_p/Z_p = S¹ with fibre M, hence a genuine topological (n+1)-manifold. Σ_p acts on it freely, and trivially on H*(M′) by Lemma 2.2.
2. [DERIVED] E_i := M′/p^iZ_p = X_i ×_{G_i} S¹ is the mapping torus of the deck generator of X_i. The residual circle Σ_p/p^iZ_p acts freely on it with quotient Y = M/Z_p. E_i is not a manifold: its integral dimension is n+3, from Yang applied to p^iZ_p plus one. Over Q it is an (n+1)-homology manifold, by Ray Thm 2 [CLASSICAL as reported]. Only the limit M′ is a manifold.
3. [DERIVED] The Euler class of E_i → Y is z_i, the image of 1/p^i ∈ Z[1/p]/Z = H²(BZ_p) [BRW Thm 1]. We have p z_{i+1} = z_i and p^i z_i = 0, so z_i = 0 in rational cohomology. Also z_k² = 0 [COMPUTED: tower.py T2; proof in Loop 3 above]. The maps E_{i+1} → E_i are projections, not transfers, so the tower is untouched by the KILL of S3-as-transfer.
4. [DERIVED] The disc bundles D(E_i) = X_i ×_{G_i} D² have boundary E_i and contain the zero section Y. If X_i is a Q-homology manifold, so is D(E_i): it is a free G_i-quotient of X_i × D², a rational disc bundle of rank 2 over Y. The free circle action on E_i extends with fixed set Y.
5. [DERIVED] Link with Loop 4. Restricted to a fibre quotient K/H, the colouring class c_k ∈ Ȟ¹(K/H; Z/p^k) has Bockstein β c_k = z_k|_{K/H} ∈ Ȟ²(K/H; Z). The C_{p^k}-cover is the C_{p^k}-reduction of the circle bundle E_k. So the colouring obstruction is a mod-p^k refinement of the Euler class. If K/H is 1-dimensional, the Euler class vanishes there while c_k need not.
6. [DERIVED for CW bases, HEURISTIC for Y] z_k² is the Euler class of L_k ⊕ L_k, i.e. the primary obstruction to a section of X_k ×_{G_k} S³ → Y. Such a section is the same as a G_k-equivariant map X_k → S³ with scalar action, which is a detector in D's sense (T = S^{2b−1}, endgame_digest Loop 9, frame 2). So z_k² = 0 says the primary obstruction to a 3-sphere detector vanishes. The higher obstructions lie in torsion groups H^{j+1}(Y; π_j S³).
7. [HEURISTIC] Relation to Yang's n+2. The Gysin map ∪z_i: H^n_c(Y) → H^{n+2}_c(Y) sends the rational orientation class to an element of order p^i. In the direct limit this matches H^{n+2}_c(Y)/K ≅ Z[1/p]/Z [CLASSICAL: BRW Thm 3 p.497]. Identifying Yang's top class with "z ∪ orientation" is my reading, not a cited statement.

Does "the E_i bound" give "signature 0 at every scale"?
- True version [DERIVED]: E_i = ∂D(E_i) (rationally), for every i. So every rational characteristic number of E_i vanishes, and, in the smooth model, the AS free-circle defect of E_i vanishes because z_i is rationally 0 (AS (7.9)). This is scale-free, but it concerns the (n+1)-dimensional mapping torus, not the n-dimensional X_i where the endgame's signature lives.
- False version [KILLED]: "therefore σ(X_i) = 0, or Sign(g, X_i) = 0, at every scale".
  - Counterexample 1: CP² × S¹ = ∂(CP² × D²) has a free circle action, and the fibre has σ(CP²) = 1.
  - Counterexample 2: E = (C_m × CP²) ×_{C_m} S¹ = S¹ × CP² bounds, yet its fibre X = m copies of CP² has σ = m and a regular character.
  - Reason: the circle on E_i does not preserve the fibre X_i. Only G_i ⊂ S¹ does, acting on it as the deck group. The AS rule "Sign is constant on components" (AS-III p.578) needs a connected group acting on the fibre itself.
- The only signature-type information in the tower is the flat Euler class, and it is rationally zero. The tower re-encodes the deck action as monodromy and nothing more.

Six gates, re-run (M = Menger, W = Walsh light open map, C = finite cyclic cylinder S³×R^{N−3}, F = fixed points / smooth Σ⁴, T = premature transverse cut, 2 = parity):

| claim | M | W | C | F | T | 2 |
|---|---|---|---|---|---|---|
| E_i tower and Prüfer class z (Euler classes) | exists on Menger-type orbit spaces [Lev], so it is a detector only | neutral | for finite C_{p^k} the tower stops at k and H⁴(BC_{p^k}) ≠ 0, so z² = 0 separates | free circle needs freeness; fixed points make the circle non-free | no cutting | any p |
| colouring lemma (Loop 4) | needs a manifold domain for local degree, so Menger is excluded correctly | light open maps raise dimension without a group; the lemma uses the group to colour, so neutral | no invariant map of degree prime to p^k with small orbits exists there; averaging needs small orbits | a fixed orbit cannot be coloured, so the lemma correctly does not apply | degree is additive over disjoint opens, with no corner defect | 2 ∤ 1 |
| "E_i bound ⇒ σ(X_i) = 0" | — | — | — | — | — | KILLED by CP² × S¹ |

Step 5 Suggestions: the connected-group mechanism that gives Sign ≡ σ needs a torus acting on the 4-manifold itself. Where is the +1 located in the honest torus case, and why does it sit on the trivial character?

## Loop 6 — Toric CP², the three isotropy circles, and Wall's Maslov triple

Step 1 Reflect: (1) the AS fixed-point sum over the three vertices; (2) the moment triangle; (3) the three lines as Hirzebruch's generator; (4) Wall's two-ball decomposition; (5) the equivariant Wall formula; (6) restriction to C_{p^k} in generic circles.

Step 2 Distill: (2) + (4) + (5), verified in `checks/circle_lens_maslov.py`.

Step 3 Investigate: W69 pp.269–274 (opened); AS-III Prop. 6.18 p.585; script output.

Step 4 Analysis.
- [COMPUTED] T² acts by (t₁,t₂)·[z₀:z₁:z₂] = [z₀:t₁z₁:t₂z₂].
  - The moment map μ = (|z₁|², |z₂|²)/|z|² has image the triangle (0,0),(1,0),(0,1).
  - The fixed points are the vertices, with weights (1,0),(0,1) | (−1,0),(−1,1) | (0,−1),(1,−1), each pair of determinant ±1 (Delzant corners).
  - The invariant lines z₁=0, z₂=0, z₀=0 are the edges. Their isotropy circles have slopes (1,0), (0,1), (1,1).
- [CLASSICAL: W69 p.269; DERIVED toric reading] Wall's decomposition, read in the triangle:
  - Pick an interior point q and three spokes from q to the three edges.
  - Over q lies the corner torus Z = T².
  - Over each spoke lies a solid torus whose meridian is the isotropy circle of the edge it reaches: X₋ → z₁=0 gives A = (1,0); X₀ → z₂=0 gives B = (0,1); X₊ → z₀=0 gives C = (1,1).
  - The regions at [1:0:0] and [0:1:0] are Y₋ ≅ Y₊ ≅ D² × D², both of signature 0.
  - The region at [0:0:1] is a ball, so Y = Y₋ ∪ Y₊ = CP² minus a ball, the Hopf disc bundle.
- [COMPUTED] Wall's ψ on W = A ∩ (B+C) is one-dimensional. With a + b − c = 0, ψ(a,a) = Φ(a,b) = ±1, so |σ(V;A,B,C)| = 1.
  - The script also checks: the permutation sign (W69 p.270), invariance under rescaling and SL(2,Z), and vanishing when two lines coincide.
  - It checks the closed form σ = sign(Φ(a,b)Φ(b,c)Φ(c,a)) on 500 random triples.
  - The disc bundle D(O(n)) with triple (s, f, s+nf) gives value ±sign(n), matching the form ⟨n⟩.
  - Hence σ(CP²) = 0 + 0 + 1, once the corner torus is oriented by the boundary convention. The single global sign is a convention, which I did not track through Wall's orientation rules.
- [DERIVED from W69 p.274, equivariant extension] T² preserves every piece and acts on the corner torus by translation, hence trivially on V = H₁(T²; R). The pieces Y± are balls with zero equivariant signature. So Sign(g, CP² minus ball) = −σ(V;A,B,C)·1 for every g ∈ T², and Novikov additivity along S³ gives Sign(g, CP²) = 1. The whole Maslov unit sits on the trivial character. This is the geometric reason for row 1 of the spectrum table.
- [COMPUTED] Independently, by AS Prop. 6.18, Sign(g) = 1 on 2000 random elements of T² (max error 2.3e−10). Restricting to C_N inside circles t ↦ (t^a, t^b) with a, b, a−b units mod N (N = 7, 9, 25, 27, 49), the spectrum is m(1) = 1 and m(χ ≠ 1) = 0.
  - For N = 2^k, isolated fixed points are impossible (a, b, a−b cannot all be odd). The surface term of Prop. 6.18 would be needed, so 2-powers are not covered by this check.
  - Contrast: free C_9 permuting 9 copies of CP² has m ≡ 1, the regular spectrum.
- [HEURISTIC] Reading: in the free cyclic case the corner tori of the m copies are permuted, so the Maslov units are spread over the regular representation. In the connected case one torus is translated, so one unit sits on the trivial character. A free Z_p action would have to be both at once.

Figure: `figures/fig_cp2_three_lines.png` shows the moment triangle with Y₋, Y₊, the removed ball, the spokes and the three coloured lines, next to the flat corner torus with the three circles of slopes (1,0), (0,1), (1,1), and the equation σ(CP²) = 0 + 0 + 1 with Wall's theorem in the footer.

Step 5 Suggestions (for round 3):
1. The colouring lemma reduces the endgame to excluding invariant continua in a single fibre of degree prime to p. The question is whether Pardon's handlebody-with-Cantor-handles Z (ledger Loop 2) gives such a fibre in dimension 3, where the answer is known to be "no action".
2. In higher dimensions, is there a controlled reason why fibres of the averaged chart map can be chosen without invariant continua? Yang's +2 says some fibres must be positive-dimensional downstairs, but it does not force continua upstairs.

### Round 2 verdict summary
- Trichotomy: exact as a degree statement when a colouring exists (always for one orbit or a totally disconnected fibre). The ×CP² signature picture is a model. The S¹ "σ = 0" means the AS defect vanishes, or χ(S¹) = 0, and is not a 4-dimensional signature. [DERIVED]
- Every fibre of degree prime to p of a hypothetical action contains an invariant non-degenerate continuum. [DERIVED; likely folklore, no reference found]
- Tower: M′ is a genuine manifold with a free Σ_p action. The E_i are not manifolds. Euler class z_i = 1/p^i, z² = 0 (primary obstruction to a 3-sphere detector). "E_i bound ⇒ σ = 0 at each scale" is KILLED by CP² × S¹.
- Toric CP²: the three isotropy slopes are Wall's Maslov triple, |σ| = 1, and in the torus-equivariant version the unit sits on the trivial character. [COMPUTED + DERIVED]

---

## Round 3 — corner holonomy

Script: `checks/corner_holonomy_maslov.py` (numpy only, exits 0, prints `ALL CHECKS PASSED`). Question from `open-problems/ONE_SECTOR_BORDISM.md` Problem B′.

## Loop 7 — Are the individual χ-isotypic Wall corner terms regular (independent of χ)?

Step 1 Reflect: (1) the scalar phases give the cyclic-order sign × g′; (2) the scalar phases give 0, because the χ-part of the form is skew; (3) the dependence on χ enters only through the monodromies of the fillings, as a twisted Meyer cocycle; (4) the dependence is a ρ-invariant jump; (5) closing up forces a coboundary; (6) the total is regular only via the index theorem.

Step 2 Distill: test (1) against (2); find the smallest non-regular corner; test (5).

Step 3 Investigate: [W69] p.270 (definition of W and ψ) and p.274 (equivariant version), opened in Round 2. Everything else is computed in the script.

Conventions:
- V = H₁(Σ₁;C) ⊕ H₁(Σ₂;C) with skew-Hermitian form Φ(x,y) = xᵀ(J ⊕ −J)ȳ, where Σ₂ carries the opposite orientation.
- Fillings are graphs Γ(uT) = {(x, uTx)}, with |u| = 1 and T ∈ Sp(2g,Z). Each is Lagrangian because uū = 1 and TᵀJT = J.
- Wall's form is evaluated on the null space of [A|B|C], whose radical contains A∩B + A∩C. The script checks numerically that the form is Hermitian.
- Sanity checks pass. Random real line triples in R² give |σ| = 1, flip sign under odd permutations, and agree with the closed form sign(Φ(a,b)Φ(b,c)Φ(c,a)). The CP² triple (1,0), (0,1), (1,1) gives ±1.

Step 4 Analysis.

(a) Scalar-phase cylinder model: identically 0 [COMPUTED for g = 1, 2, m = 3, 5, 7, all (g_B, g_C), all χ; DERIVED in general].
- Proof. Let A = Δ, B = Γ(u), C = Γ(v), with 1, u, v distinct (otherwise W = 0).
  1. B and C are transverse, so B + C = V and W = A.
  2. Write a′ = (y,y) = −b′ − c′. Solving gives b′ = (s, us) with s = −y(1−v)/(u−v).
  3. Hence ψ(x,y) = λ·xᵀJȳ with λ = −(1−ū)·conj((1−v)/(u−v)).
  4. λ is purely imaginary (checked on 200 samples).
  5. iJ is Hermitian with eigenvalues ±1, each of multiplicity g.
  6. So sign(ψ) = 0, i.e. g′ = 0.
- In words: the χ-part of a cylinder corner is a line triple tensored with the skew form of H₁(Σ). The line triple carries all the cyclic-order information, but the tensor product with a form of signature (g,g) kills it. The cyclic-order cocycle of the phases therefore does not appear. [DERIVED]
- A common phase on all three fillings never changes the index, because diag(1,u) is unitary and preserves Φ. [COMPUTED, 100 samples; DERIVED]

(b) The smallest non-regular corner [COMPUTED]:
- Data: g = 1, Z̄ = T² ⊔ T̄², m = 3, T_A = T_B = I, T_C = t = [[1,1],[0,1]] (Dehn twist), e_B = 1, e_C = 0.
- Then σ_χ = (0, 1, 1) for χ = (1, χ₁, χ₂), i.e. regular − trivial. The same pattern holds for m = 5 and 7.
- Other examples:

| T_B, T_C | e_B, e_C | m = 3 | m = 5 | m = 7 |
|---|---|---|---|---|
| I, t | 1, 0 | 0, 1, 1 | 0, 1, 1, 1, 1 | 0, 1, …, 1 |
| t, t² | 1, 0 | −1, 1, 1 | −1, 1, 1, 1, 1 | −1, 1, …, 1 |
| S, S² (S of order 4) | 1, 0 | 2, −2, −2 | 2, 2, −2, −2, 2 | 2, 2, −2, −2, −2, −2, 2 |
| R, R² (R of order 6) | 0, 1 | 2, 1, 1 | 2, 0, 2, 2, 0 | 2, 2, 0, 2, 2, 0, 2 |

- Every row is symmetric under χ ↔ χ̄, because T is real. The cyclic-order sign is odd under χ ↔ χ̄, so the dependence is NOT the cyclic-order (Euler) cocycle of the phases. [COMPUTED]
- It is the Meyer cocycle of the U(1,1)-valued monodromies uT, evaluated as Wall(Δ, Γ(a), Γ(ab)) [HEURISTIC identification with Meyer's cocycle; the cocycle identity itself is COMPUTED, see (c)].
- For unipotent T (Dehn twists), the dependence is a jump between χ = 1 and χ ≠ 1, independent of which χ ≠ 1. This is consistent with a ρ-invariant jump at the eigenvalue 1 [HEURISTIC].
- For elliptic T (S, R), the dependence follows the position of the phase relative to the eigenvalues of T [COMPUTED pattern; HEURISTIC reading].
- Answer: individual corner terms are NOT regular in general. They are regular in the pure-phase cylinder model, where they vanish.

(c) Closing up [COMPUTED for G′ = C_m × ⟨R⟩, m = 3, 5, 7; DERIVED in outline].
- Define c_χ(a,b) := Wall(Δ, Γ(a), Γ(ab)), with a = χ(h)R^j acting on H₁(T²;C).
- c_χ satisfies the 2-cocycle identity (300 random triples per χ).
- d_χ = c_χ − c₁ equals δφ_χ exactly, with φ_χ(a) = |G′|⁻¹ Σ_b d_χ(a,b), φ_χ(a⁻¹) = −φ_χ(a), and φ_χ ≠ 0 (e.g. φ_χ(χ₁R) = −2 for m = 3, 5). For a finite group, being a coboundary is automatic, since H²(G′;Q) = 0.
- Closing up the manifold imposes the cocycle condition on the sheet names: around each loop of the nerve, the relative names e_J multiply to the holonomy of Y → Ȳ.
- In this model, the χ-dependent part of each corner term is then a coboundary term φ_χ(a) + φ_χ(b) − φ_χ(ab). Each monodromy edge occurs twice, with opposite orientations, so these terms cancel in the total, which is therefore regular.
- The identification of φ_χ with a ρ-type invariant of the twisted mapping torus (an Atiyah η-type invariant; Atiyah 1987 recalled-not-verified) is [HEURISTIC]. For infinite-order monodromies such as Dehn twists, the existence of φ_χ is not automatic, and the script does not test it.
- So I could see why the total is regular in the finite-monodromy model, but not why in general. A direct argument would need a ρ-invariant φ_χ defined on the whole holonomy group, with δφ_χ = c_χ − c₁. This is a statement about the twisted Meyer class, not about the cyclic order of the phases.

Step 5 Suggestions: Problem B′ reduces to a sharper question. Is c_χ − c₁ a coboundary on the group of monodromies u·T, with u ∈ μ_m and T ∈ Sp(2g,Z), by a φ_χ that is well defined on the whole group? Two things are needed for this:
- For g = 1, compute φ_χ on ⟨t⟩ by telescoping and test it against the relations of SL(2,Z) (S⁴ = 1, (ST)³ = S²).
- If such a φ_χ exists, it is the direct cut-and-paste proof Problem B′ asks for.
