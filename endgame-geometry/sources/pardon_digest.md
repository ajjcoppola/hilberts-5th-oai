# Pardon digest — "The Hilbert–Smith conjecture for three-manifolds"

Peer: /root/pardon_reader. Date 2026-12-25. Nothing here claims a proof of Hilbert–Smith.

Source actually opened and read in full:
- TeX source of arXiv:1112.2324 (latest version v3, dated "9 April 2012; Revised 22 January 2013"),
  https://arxiv.org/e-print/1112.2324 (file hilbertsmith.tex, 686 lines, plus .bbl).
- arXiv PDF, 24 pages, https://arxiv.org/pdf/1112.2324 , used ONLY for numbering and page numbers.
  "p. N" below = page N of that arXiv PDF (not JAMS pagination; JAMS pages not checked).
- Abstract page https://arxiv.org/abs/1112.2324 (shows versions v1, v2, v3).
Classical results Pardon cites (Waldhausen, Freedman–Hass–Scott, Nielsen, Symonds, Newman, ...) were NOT
opened by me; they are quoted as "Pardon cites X [page/thm as Pardon gives it]".

Numbering (one shared counter per section): Conj 1.1–1.4, Thm 1.5; Thm 2.1, Lemmas 2.2–2.19
(Def 2.4 quasicylinder, Defs 2.6/2.7/2.9/2.10, Rem 2.8), Rem 2.20–2.21; Lemmas 3.1–3.9 (Def 3.4 plus,
Def 3.7, Rem 3.8); §4 Steps 1–5 = §§4.1–4.5, Def 4.1, Lemma 4.2, Def 4.3, Lemmas 4.4–4.5, Def 4.6,
Lemma 4.7, Def 4.8, Lemmas 4.9, 4.10, Def 4.11, Lemmas 4.12–4.14, Rem 4.15; Lemma 5.1.

---------------------------------------------------------------------------------------------------

## Loop 1 — What exactly does Pardon prove, step by step, and is seed S9 right?

Step 1 Reflect (candidate sources/answers):
1. arXiv TeX source (exact statements, labels). 2. arXiv PDF (page numbers). 3. JAMS version.
4. Agol's MathOverflow answer (origin of the lattice). 5. Seed S9 from memory. 6. Secondary accounts
(OpenAI manuscript intro, Tao/Lee) — second-hand only.

Step 2 Distill: (1)+(2) primary; (5) is the object under test.

Step 3 Investigate: read hilbertsmith.tex lines 1–686 in full; extracted lemma numbers and pages from
the PDF with pypdf.

Step 4 Analysis — faithful digest.

### §1 Introduction (pp. 1–3)
- Conj 1.1 (Hilbert–Smith), Conj 1.2 (no faithful Z_p action), Conj 1.3 (no small compact subgroups
  of Homeo near a set U), Conj 1.4 (almost periodic homeos lie on flows after a power).
  [CLASSICAL: Pardon p.1–2, URL above] Gleason–Montgomery–Zippin–Yamabe reduce 1.1 to 1.2.
- Thm 1.5: no faithful Z_p action on any connected 3-manifold.
- §1.1 outline (p.2–3): reduce to M ⊂ R^3 open with action very close to identity; build compact
  connected invariant Z with (1) coarse: looks like a genus-2 handlebody, (2) fine: Z_p acts
  nontrivially on H^1(Z); U ≈ N_ε(Z) \ Z; incompressible surfaces in U generating H_2(U) form a lattice;
  get F fixed up to isotopy; Z_p → MCG(F) with finite image; (1) gives a fixed rank-4 submodule of
  H_1(F) with form H ⊕ H, (2) gives nontriviality; Nielsen classification of cyclic subgroups of MCG
  forbids this. Footnote: the idea is dimension reduction ("F is an approximate boundary of Z").
  [CLASSICAL: Pardon §1.1 p.2–3]
- Pardon's own remarks (p.3): the proof is LOCAL; works verbatim for any pro-finite group; assuming
  the action FREE gives no significant simplification. [CLASSICAL: Pardon p.3]

### §2 The lattice of incompressible surfaces (pp. 4–9)
"Surface" = closed connected orientable; isotopy = ambient.
- Thm 2.1 (Bing, p62 Thm 8, as cited): homeomorphisms of PL 3-manifolds are approximable by PL ones.
- Lemma 2.2 (straightening): a bicollared surface is isotopic, by a small isotopy, to a PL surface.
  Idea: apply Thm 2.1 to the open collar with a control function decaying at the ends, splice.
- Lemma 2.3 (homotopic ⇒ isotopic): in an irreducible orientable 3-manifold, homotopic
  π_1-injective (bicollared/PL) surfaces are isotopic by a compactly supported isotopy.
  Idea: Waldhausen (Ann. Math. 87, p76 Cor 5.5, as cited) in the PL compact case + Lemma 2.2.
- Def 2.4: QUASICYLINDER = irreducible orientable 3-manifold with exactly two ends and H_2 ≅ Z.
- Lemma 2.5: for embedded F in a quasicylinder: [F] ≠ 0 ⇔ F separates the ends ⇔ F generates H_2.
  Idea: Poincaré duality with locally finite H_1 (an end-to-end arc).
- Defs 2.6/2.7: S_TOP(M), S_PL(M) = bicollared (resp. PL) π_1-injective embedded surfaces
  generating H_2(M), MODULO HOMOTOPY (= isotopy by Lemma 2.3).
- Rem 2.8: S(M) ≠ ∅: maximally compress any generator (loop theorem).
- Def 2.9: directed quasicylinder = ends labelled ±; (M\F)_± the two sides.
- Def 2.10: F_1 ≤ F_2 iff F_1 ⊂ (M\F_2)_- ; on classes: some representatives satisfy it.
- Lemma 2.11: S_PL → S_TOP is an order isomorphism (Lemma 2.2).
- Lemma 2.12: an end-to-end arc γ meeting F once gives canonical π_1(G) → π_1(M,γ) for every G ≃ F
  (mod-2 count of equivalence classes of intersection points is homotopy invariant).
- Lemma 2.13 (KEY for MCG): a homotopy of a π_1-injective end-separating F to itself induces the
  TRIVIAL element of MCG(F). Idea: π_1(F) ⊂ π_1(M,γ) is pinned down up to inner automorphism.
- Lemma 2.14: ≤ is a partial order. Antisymmetry via van Kampen amalgam
  π_1(M) = π_1(M_-) *_{π_1 F_2} π_1(M_+): π_1(F_1) lies in both factors, hence in π_1(F_2); then
  obstruction theory with π_2(M) = 0 (sphere theorem).
- Lemmas 2.15/2.16: the lattice below [F] (between [F_1],[F_2]) is S of the corresponding side
  (slab) — order-isomorphic.
- Lemma 2.17 (maximal compression): any PL end-separating G (not nec. incompressible) yields a class
  𝔊 with: every 𝔉 having a representative ≤ G (resp. ≥ G) satisfies 𝔉 ≤ 𝔊 (resp. ≥).
  Idea: compress, keep a homologically nonzero component, genus drops.
- Lemma 2.18: every finite A ⊂ S(M) has lower and upper bounds: boundary of the unbounded component of
  the intersection of the ± sides of transverse representatives, then Lemma 2.17.
- Lemma 2.19 (Agol; p.8–9): (S(M), ≤) IS A LATTICE. Proof, tame ends: convex-boundary metric;
  least-area representatives exist (Schoen–Yau, Sacks–Uhlenbeck), are immersions (Osserman, Gulliver),
  embedded and with minimal intersections (Freedman–Hass–Scott, Invent. 71, p626 Thm 5.1 and p630
  Thm 6.2, as cited). JOIN of 𝔉_1, 𝔉_2: take least-area F_1, F_2; F = ∂(unbounded component of
  (M\F_1)_+ ∩ (M\F_2)_+); maximally compress F (Lemma 2.17). Any upper bound G is least-area-disjoint
  from F_1, F_2 (FHS Thm 6.2), hence ≥ F, hence ≥ the compression. General ends: truncate to slabs
  M_0 = (M\F_0)_+ ∩ (M\G)_- (tame ends), joins in the truncations agree, direct-limit argument.
- Rem 2.20/2.21: least-area theory could be replaced by normal surfaces (Jaco–Rubinstein).

### §3 Tools for arbitrary open/closed subsets (pp. 10–12)
- Lemma 3.1: Ȟ^*(X) = lim_{U ⊃ X open} H^*(U) for compact X (continuity, Steenrod/Spanier).
- Lemma 3.2: Čech Mayer–Vietoris for compact X, Y (direct limit of exact = exact).
- Lemma 3.3: Alexander duality H̃Ȟ^*(X) = H̃_{n-1-*}(S^n \ X), any compact X.
- Def 3.4 PLUS OPERATION: X^+ = ∩ {U ⊃ X open bounded, H_2(U) = 0} = "X plus its holes".
- Lemma 3.5: monotone, idempotent; for compact X, R^3 \ X^+ = unbounded component of R^3 \ X;
  X = X^+ ⇔ Ȟ^2(X) = 0 ⇔ R^3 \ X connected.
- Lemma 3.6: if X = X^+, plus-ing a final system of neighbourhoods keeps it final.
- Def 3.7 / Rem 3.8: every Z_p-orbit is finite or a Cantor set, hence dimension zero; so is
  Z_p·(finite set).
- Lemma 3.9: a closed dimension-zero set does not disconnect a manifold of dimension n ≥ 2.

### §4 The proof of Theorem 1.5 (pp. 13–19)
Step 1 (§4.1, p.13) LOCAL REDUCTION, "valid in any dimension" (Pardon's words). η = 2^{-10}. Reduce to
M open in R^3 with (i) B(1) ⊂ M ⊂ B(1+η); (ii) d(x, αx) ≤ η for all x, all α ∈ Z_p; (iii) no p^k Z_p
fixes an open neighbourhood of 0. Via Def 4.1 (locally of finite order) and Newman's theorem
(Quart. J. Math. 1931, p6 Thm 2, as cited; also Dress, Smith): an action that is everywhere locally of
finite order on a connected manifold is globally of finite order; so some point m is not locally of
finite order; take a chart B(3) at m and k large; replace (M, Z_p) by (p^k Z_p·B(1), p^k Z_p).
[CLASSICAL: Pardon §4.1 p.13]

Step 2 (§4.2, p.13): invariant metric d_inv(x,y) = ∫_{Z_p} d(αx, αy) dHaar — HAAR AVERAGING;
N^inv_ε(X) invariant if X is. Lemma 4.2: X ⊂ B(1) ⇒ X^+ ⊂ B(1); invariant ⇒ X^+ invariant.

Step 3 (§4.3, pp.14–15) THE SET Z.
- x_0 ∈ B(η) \ Fix Z_p. Def 4.3: K_0 ⊂ B(1) a closed genus-2 handlebody with unique lowest point x_0;
  K = (Z_p K_0)^+ = "K_0 plus wild fuzz of width η" (= plus of the UNION OF ALL TRANSLATES).
- Lemma 4.4: K \ Z_p A path-connected for finite A ⊂ ∂K.
- Lemma 4.5: x_1 = a lowest point of K (not fixed); x_2 ∈ K with disjoint orbit, joined to x_1 by an
  arc L_0 leaving K downward; L = (Z_p L_0)^+, diam ≤ 4η, L = L^+, K ∩ L = Z_p x_1 ∪ Z_p x_2.
- Def 4.6: Z = K ∪ L ("the orbit of a genus-2 handlebody with the orbit of a small 1-handle attached").

Step 4 (§4.4, p.16) THE FINE CLASS. Lemma 4.7: Z = Z^+ and Z_p acts NONTRIVIALLY on Ȟ^1(Z).
Proof: Čech MV: Ȟ^0(K) ⊕ Ȟ^0(L) → Ȟ^0(K∩L) → Ȟ^1(Z). Take the locally constant
q = indicator of the coset-orbit pZ_p·x_1 (0 on (a+pZ_p)x_1, a ≠ 0, and on Z_p x_2). For α ≡ 1 mod p,
αq − q = −1 on pZ_p x_1, +1 on (1+pZ_p) x_1, 0 elsewhere; it takes different values at x_1, x_2
while every element of the image of Ȟ^0(K) ⊕ Ȟ^0(L) takes equal values there. So δ(αq − q) ≠ 0.
Def 4.8 (p.16) THE OPEN SET U: by Lemmas 3.1, 3.6 Ȟ^1(Z) = lim H^1(N^inv_ε(Z)^+); fix ONE ε ∈ (0, η)
such that Z_p acts nontrivially on the image of H^1(N^inv_ε(Z)^+) → Ȟ^1(Z); U = (component of
N^inv_ε(Z)^+ containing Z) \ Z. Invariant by Lemma 4.2.

Step 5 (§4.5, pp.17–19).
- Lemma 4.9: U is a quasicylinder. H_2(U) = Z by Alexander duality (R^3 \ U = Z ⊔ outside, both
  connected). THE DISTINGUISHED CLASS = generator of H_2(U) = a surface separating Z from the outer end.
  Irreducible: a PL sphere bounds a ball (Alexander); if the ball contained Z the nontrivial fine
  class would factor through H^1(ball) = 0.
- Lemma 4.10 (p.17) THE INVARIANT SURFACE: some 𝔉 ∈ S(U) is fixed by Z_p. Proof (verbatim idea): for
  any surface F in U and k large, αF ≃ F for all α ∈ p^k Z_p; so Z_p acts on S(U) with FINITE ORBITS;
  a group acting with finite orbits on a nonempty lattice fixes the least upper bound of any orbit.
- Def 4.11: fix a PL π_1-injective F ⊂ U with [F] fixed; int(F), ext(F) = components of R^3 \ F.
- Lemma 4.12 (p.17–18) THE HOMOMORPHISM Z_p → MCG(F): for each α choose a compactly supported
  isotopy ψ_α of U with ψ_α^1(αF) = F; ψ_α^1 ∘ T_α preserves Z, N^inv_ε(Z)^+, F; the cocycle defect
  ψ_β T_β ψ_α T_β^{-1} ψ_{βα}^{-1} is the identity off U and isotopic to id inside U, hence trivial in
  MCG(F) by Lemma 2.13. Compatible actions on H^1(N^+) → H^1(int F) → Ȟ^1(Z), H^1(int F) → H^1(F),
  H_1(Z) → H_1(int F), H_1(M \ N^+) → H_1(ext F), and H_1(F) ≅ H_1(int F) ⊕ H_1(ext F).
- Lemma 4.13 (p.18): the map ANNIHILATES AN OPEN SUBGROUP (same continuity as 4.10) and has NONTRIVIAL
  image: the fine class of Def 4.8 gives nontrivial action on H^1(int F), and H^1(int F) → H^1(F) is
  injective (MV for R^3 = int ∪_F ext, H^1(R^3) = 0).
- Lemma 4.14 (p.18): rank-4 submodule of H_1(F)^{Z_p} with form H ⊕ H. Two core loops α_1, α_2 of K_0
  and two dual loops β_1, β_2 in M \ N^+ are fixed in homology because the action is η-close to the
  identity; lk(α_i, β_j) = δ_ij; push into H_1(int F), H_1(ext F) ⊂ H_1(F); the intersection form of F
  equals the LINKING pairing between H_1(int F) and H_1(ext F).
- END (p.19): the image of Z_p in MCG(F) is a nontrivial cyclic p-group; its unique Z/p has
  H_1(F)^{Z/p} ⊇ H_1(F)^{Z_p} ⊇ ⟨α_1, α_2, β_1, β_2⟩ with unimodular form H ⊕ H; contradicts Lemma 5.1.
- Rem 4.15 (p.19): Pardon CANNOT prove F looks like a punctured genus-2 surface away from L. If one
  could fix curves (not just classes), a hyperbolic-isometry argument would finish and GENUS ONE would
  suffice.

### §5 Actions of Z/p on closed surfaces (pp. 19–20)
- Lemma 5.1: for Z/p ⊂ MCG(F), the intersection form restricted to H_1(F)^{Z/p}, taken mod p, has
  rank ≤ 2. Following Symonds (Trans. AMS 306, pp389–390 Thm B, as cited) and Chen–Glover–Jensen
  (Thm 1.1, as cited), making explicit Nielsen's classification (1937). Proof: Nielsen realization
  (Nielsen 1943; Kerckhoff 1983, as cited) makes Z/p act by isometries; quotient orbifold S of genus g
  with n cone points; class α ∈ H^1(S; Z/p) of the cover. Exact result:
    form on H_1(F)^{Z/p} ≅ (0 p; −p 0)^{g−1} ⊕ (0 1; −1 0) if n = 0;   (0 p; −p 0)^g if n > 0.
  n = 0: MCG(Σ_g) → Sp(2g, Z/p) surjective and transitive on nonzero vectors, so α = PD of a
  nonseparating curve ℓ; cut along ℓ and glue p copies: H_1 ≅ H_1(Σ_1) ⊕ H_1(Σ_{g−1})^{⊕p}.
  n > 0: n ≥ 2 (residues sum to 0); split off a disk to reduce to g = 0 (a tree argument gives
  H_1^{Z/p} = 0) or n = 2 (α = PD of an arc from p_1 to p_2; H_1 ≅ H_1(Σ_g)^{⊕p}, rotated).

### S9 line-by-line verdict
| S9 phrase | What Pardon actually does | Verdict |
|---|---|---|
| "invariant open set U" | U = (N^inv_ε(Z)^+)_0 \ Z, Def 4.8; invariant via Haar metric + plus operation; ε fixed so ONE fine class survives | CONFIRMED, refined [CLASSICAL: Pardon Def 4.8, Lemma 4.9, p.16–17] |
| "distinguished class in H_2(U)" | generator of H_2(U) ≅ Z, the class separating Z from ∞ (Alexander duality) | CONFIRMED [CLASSICAL: Lemma 4.9 p.17] |
| "set of incompressible surfaces in that class is a lattice" | S(U) = HOMOTOPY (= isotopy) classes of bicollared π_1-injective surfaces generating H_2; order = "lies on the − side"; lattice by least-area surfaces (FHS) + exhaustion | CONFIRMED, refined: classes not surfaces; either generator; needs a directed (±) structure [CLASSICAL: Lemma 2.19 p.8–9] |
| "sup/inf over a Z_p-orbit gives an invariant surface F" | orbit in S(U) is FINITE because small subgroups p^kZ_p move F within a homotopy; sup of a finite orbit is fixed; F invariant only UP TO ISOTOPY | REFINED [CLASSICAL: Lemma 4.10 p.17] |
| "Z_p → MCG(F)" | yes, a homomorphism, via Lemma 2.13; open kernel, finite cyclic p-group image, nontrivial | CONFIRMED [CLASSICAL: Lemmas 4.12–4.13 p.17–18] |
| "finite-order mapping class versus trivial action on homology" | WRONG: the action on H_1(F) is NONTRIVIAL (that is Lemma 4.13). The clash is: a Z/p ⊂ MCG(F) fixing a rank-4 unimodular (H⊕H) sublattice versus "mod-p rank of the form on invariants ≤ 2" | KILLED: wrong mechanism |
| "invariant surface F (χ = −2)" | genus of F is UNKNOWN; Rem 4.15 says Pardon cannot prove F looks like genus 2; Lemma 4.14 forces only g(F) ≥ 2 | KILLED: χ(F) never computed or used |
| "Lefschetz number vs G-signature; p must divide χ(F)" | no Lefschetz number, no Euler characteristic, no Riemann–Hurwitz in the paper; the divisibility is "invariant form ≡ 0 mod p up to rank 2" | KILLED. Replacement dictionary in Loop 3 |
| "lattice sup = max-plus averaging, versus Haar averaging in high dim" | Pardon uses BOTH: Haar averaging for the metric (Step 2) and lattice sup for the surface (Lemma 4.10); the set-level "sup over orbit" (union of translates then plus) builds K and L | REFINED: not an opposition 3D vs HD |

Corrected S9 (my wording) [CLASSICAL: Pardon §§4.4–5, pp.16–20]: Pardon builds an invariant open
quasicylinder U around a wild set Z (coarsely a genus-2 handlebody, finely carrying a Z_p-nontrivial
Čech 1-class); the lattice of isotopy classes of incompressible end-separating surfaces in U has a
Z_p-fixed element F; Z_p → MCG(F) has finite nontrivial cyclic p-group image; its Z/p fixes the
unimodular rank-4 lattice spanned by coarse linking pairs, which Nielsen realization + Nielsen/Symonds
classification forbids (mod p rank ≤ 2).

[DERIVED] Short proof of the FREE case (n = 0) of Lemma 5.1 without the classification, given an
honest free C_p-action on F (Nielsen realization supplies an action; freeness is the n = 0 case):
Cartan–Leray/Serre spectral sequence of F → F/C_p → BC_p, integral coefficients:
E_2^{1,0} = H^1(C_p; Z) = 0, so H^1(F/C_p) → H^1(F)^{C_p} is injective with cokernel ⊂ H^2(C_p; Z) = Z/p
(d_2 on E_2^{0,1}). So L' = π^* H^1(F/C_p) has index 1 or p in L = H^1(F)^{C_p}. On L',
⟨π^*a ∪ π^*b, [F]⟩ = p⟨a ∪ b, [F/C_p]⟩ ≡ 0 mod p. If B ≡ 0 on a codimension-≤1 subspace W of an
F_p-space V, then rank(B) ≤ 2 (Gram matrix vanishes off one row and one column). Hence mod-p rank ≤ 2.
(Image of L'⊗F_p in L⊗F_p has codimension ≤ 1 because L/L' is cyclic.) The "2" is exactly the d_2
transgression to H^2(C_p; Z) = Z/p.
[DERIVED, same argument] For a free C_n-action on a closed oriented 4-manifold X with H^1(X; Z) = 0 the
transgression lands in H^2(C_n; H^1) = 0 and H^3(C_n; Z) = 0, so every invariant h ∈ H^2(X) is π^*a and
h·h = n·(a·a) ≡ 0 mod n: NO DEFECT. (Agrees with /root's note.) This explains why Pardon needs genus 2
(rank 4 > defect 2) whereas a 4-dimensional slice argument can live with σ = 1.
[DERIVED, general identity] For any finite G acting on a lattice H with invariant bilinear B and norm
N = Σ g: B(x, Ny) = |G|·B(x, y) for x ∈ H^G, so N(H) ⊂ radical of (B|H^G mod |G|); thus
rank_{F_p}(B|H^G mod p) ≤ dim_{F_p} Ĥ^0(G; H) ⊗ F_p for G = C_p. Pardon's defect is Tate cohomology.

Step 5 Suggestions: Pardon's contradiction is "coarse unimodular invariant pairing" vs "transfer
divisibility up to a Tate defect". Which INFINITE families of classes does the paper actually produce or
discard, and where exactly is smallness of p^kZ_p used?

---------------------------------------------------------------------------------------------------

## Loop 2 — Which infinite families of classes carry geometric information in Pardon, and where is scale used?

Step 1 Reflect: candidates (a) the Čech module Ȟ^1(Z) and the Cantor family of 1-handles; (b) the
lattice S(U); (c) the nested neighbourhoods N^inv_ε(Z)^+, ε → 0; (d) the subgroup chain p^kZ_p;
(e) the exhaustion/direct-limit in Lemma 2.19; (f) the Herbrand/Tate count in the cover;
(g) Cantor orbits (Rem 3.8).
Step 2 Distill: (a), (c)+(d), (b).
Step 3 Investigate: re-read proofs of Lemmas 4.4–4.14 for every use of k, η, ε, "sufficiently large",
"continuity".

Step 4 Analysis.

### 2.1 The Cantor family of 1-handles — the real infinite family [DERIVED from Lemma 4.7's proof]
K and L are connected (Lemma 4.4 with A = ∅; Lemma 4.5), so Ȟ^0(K) ⊕ Ȟ^0(L) → Ȟ^0(K∩L) has image the
CONSTANTS, and the MV sequence gives an injection
    C(Z_p x_1 ⊔ Z_p x_2, Z) / Z  ↪  Ȟ^1(Z)        (C = locally constant functions).
If Stab(x_1) = p^jZ_p (j ≥ 1, since x_1 ∉ Fix) or trivial (Cantor orbit), Z_p x_1 ≅ Z_p/Stab.
- Object: c_k = δ(1_{p^kZ_p x_1}) ∈ Ȟ^1(Z), k = 1, 2, ... (k ≤ j in the finite-orbit case).
- Geometric meaning: Z = handlebody with a Cantor set of tiny 1-handles (the arcs αL_0, α ∈ Z_p, joining
  αx_1 to αx_2). A loop entering through handle α and leaving through handle β has c_k-value
  1_{p^kZ_p}(α) − 1_{p^kZ_p}(β). c_k "counts passages through the handles of colour class p^kZ_p".
- Invariance: stabilizer of c_k is exactly p^kZ_p (α c_k − c_k = δ(1_{α+p^k} − 1_{p^k}) ≠ 0 for
  α ∉ p^kZ_p, by the same "different values at x_1, x_2" test).
- Fourier form: C(Z_p/Stab, C) = ⊕ C·χ over characters χ (p-power roots of unity), so
  Ȟ^1(Z; C) ⊇ ⊕_{χ ≠ 1} C·[δχ]: an eigenclass for EVERY nontrivial character in the Prüfer dual
  (S8's circle of roots of unity, realised concretely). Pardon uses only k = 1 (α ≡ 1 mod p).
- Mapped to: H^1(N^inv_ε(Z)^+) for ε < ε_k (Čech continuity, Lemma 3.1 — the depth k needs a finer
  ε), then H^1(int F) ↪ H^1(F) (Lemma 4.13). So for each k there is a quasicylinder U_k and a surface F_k
  on which the order-p^k character class is visible. Pardon never needs k > 1. [DERIVED]
- The colouring of S5/S7 appears here verbatim: q = 1_{pZ_p x_1} is an equivariant Z/p-colouring of
  a 0-dimensional orbit. Colourings of orbit sets ALWAYS exist (Rem 3.8) [DERIVED]; Pardon's use is
  cohomological (a coboundary), not a measure.

### 2.2 The lattice S(U) [CLASSICAL: Lemmas 2.19, 4.10]
- Object: discrete set of isotopy classes; Z_p acts through a finite quotient (open kernel).
- What it does geometrically: it is a QUOTIENT-BY-SMALL-SUBGROUPS device. Any homotopy-invariant
  discrete set of compact objects in U carries a Z_p-action with open kernel (small elements move a
  compact object less than its homotopy radius). The lattice structure is what turns "finite orbit"
  into "fixed point" (sup of the orbit). No infinite family of surfaces is used.
- Not used: no tower S(U_ε) over ε; no compatibility of F's across scales. Whether a π_1-injective
  surface in U_ε' stays π_1-injective in U_ε ⊃ U_ε' is not addressed. [OPEN]

### 2.3 Where scale/smallness enters (complete list) [CLASSICAL: Pardon pp.13–19, verified by re-reading]
| place | quantity | role |
|---|---|---|
| Step 1 (§4.1) | pass to p^kZ_p so displacement ≤ η = 2^{-10} on B(1) | coarse rigidity of everything at scale 1 |
| Lemma 4.5 | diam L ≤ 4η | handles are tiny, do not disturb K's coarse topology |
| Def 4.8 | ε ∈ (0, η) chosen AFTER the fine class, so it survives in H^1(N_ε^+) | fine scale; ONE scale suffices |
| Lemma 4.10 / 4.13 | p^mZ_p moves F within a homotopy | open kernel ⇒ finite orbit ⇒ fixed point; finite image |
| Lemma 4.14 | loops α_i, β_j of size ~1 fixed since action is η-close | the coarse unimodular "1" (linking number) |
| End | unique Z/p in image = image of p^{m−1}Z_p | the coarsest subgroup acting nontrivially in MCG(F) |
Three Pardon scales: ε < η ≪ 1 (neighbourhood thickness < displacement < handlebody size). There is
NO minimum-displacement scale δ_k: Pardon allows fixed points, and says freeness does not help (p.3).
The fine input is nontrivial action on a Čech class, not a displacement lower bound.
Compare seed window ε_i ≪ η_i ≪ δ_k: Pardon's "1" lives at the coarse scale 1 (like the slice degree),
his "divisibility" lives in the group image p^{m−1}Z_p/p^mZ_p (like Q_i), and S1 is CONFIRMED for
Pardon: one fine-enough scale (one ε, one m) suffices; no inverse limit or tail. [CLASSICAL + DERIVED]

### 2.4 Other limits
- Lemma 2.19 general case: direct system of truncated lattices X(𝔉_1, 𝔉_2; 𝔊) whose least elements
  stabilise — an end-exhaustion, scale-free. Lemmas 3.1/3.6: Čech direct limits, used only to pick ε.
- Newman's theorem (Step 1): the only global rigidity input; used once.

Step 5 Suggestions: every 3-dimensional ingredient is in the passage "wild invariant set Z ↦ tame
surface F with an honest finite-group action up to isotopy". Which parts survive in R^n, what is the
best analogue of lattice / invariant representative / endgame, and does the corrected dictionary
(unimodular coarse pairing vs transfer divisibility up to Tate defect) match the slice-signature
endgame (S5, S9)?

---------------------------------------------------------------------------------------------------

## Loop 3 — Dimension audit: what survives in R^n, best high-dimensional analogues, test of S5 and S9

Step 1 Reflect: (a) go ingredient by ingredient through §§2–5; (b) separating regions under ∪/∩ as the
HD lattice; (c) Haar-averaged coordinate function and its level sets; (d) homotopy classes of maps
U → S^{n−1} instead of surfaces; (e) bordism classes of hypersurfaces; (f) Tate/transfer bound for a
middle-dimensional form instead of Nielsen; (g) the 4-manifold Cartan–Leray computation.
Step 2 Distill: (a), (b)+(c), (f)+(g).
Step 3 Investigate: re-checked each proof for uses of n = 3; no new literature opened in this loop, so
HD statements are DERIVED or HEURISTIC, never CLASSICAL.

Step 4 Analysis.

### 3.1 Ingredient table
| ingredient (Pardon ref) | n = 3 only? | high-dimensional status |
|---|---|---|
| local reduction, Newman (§4.1) | no — Pardon says "valid in any dimension" | survives [CLASSICAL: p.13]; imported by OpenAI (Loop 4) |
| Haar-invariant metric (§4.2) | no | survives verbatim [DERIVED] |
| Čech continuity, MV, Alexander duality (Lemmas 3.1–3.3) | no | survives (Lemma 3.3 is stated for S^n) [CLASSICAL: p.10–11] |
| plus operation (Def 3.4, Lemmas 3.5–3.6, 4.2) | stated in R^3 | survives with H_{n−1} in place of H_2 [DERIVED: proofs use only Alexander duality and connectedness] |
| dimension-zero orbits don't disconnect (Rem 3.8, Lemma 3.9) | no (n ≥ 2) | survives [CLASSICAL: p.12] |
| construction of Z = K ∪ L, nontrivial Ȟ^1(Z) (Lemmas 4.4–4.7) | no | survives with K_0 any compact PL domain and Ȟ^{n−1} in "Z = Z^+" [DERIVED: line-by-line, no use of n = 3] — so the Cantor family c_k of Loop 2 exists in every dimension |
| U open with H_{n−1}(U) = Z | no | survives; U is a GENUINE open n-manifold [DERIVED] |
| irreducibility of U (Alexander's theorem) | yes in meaning | no HD role [—] |
| Moise/Bing triangulation and approximation, Lemma 2.2 | yes | TOP manifolds of dim ≥ 5 need not be triangulable; smoothing/PL approximation of codim-1 bicollared submanifolds holds only with KS obstructions [recalled-not-verified] |
| homotopy ⇒ isotopy for π_1-injective surfaces (Lemma 2.3, Waldhausen) | yes | FAILS in general for hypersurfaces [HEURISTIC; no source opened] |
| Lemma 2.13 (self-homotopy ⇒ trivial mapping class) | yes (uses asphericity of surfaces) | FAILS: π_0 Homeo of high-dim manifolds is far from π_0 hAut [HEURISTIC] |
| lattice of incompressible surfaces (Lemma 2.19, least area / normal surfaces) | yes | no analogue known to me [OPEN] |
| Nielsen realization (Lemma 5.1 proof) | yes (surfaces) | fails for high-dim manifolds in general [recalled-not-verified] |
| Lemma 5.1 bound (mod p rank ≤ 2) | stated for surfaces | the FREE-action form survives as transfer divisibility (Loop 1 DERIVED; 4-dim version with defect 0) |

### 3.2 Best HD analogues
(a) Lattice. Candidate: R = {compact codim-0 domains D, Z ⊂ int D ⊂ D ⊂ N^inv_ε(Z)^+} under ∪, ∩ — a
distributive lattice with a Z_p-action, and sup over an orbit = closure of ∪_α αD. [DERIVED] But Pardon
already does exactly this at set level (K = (Z_pK_0)^+, L = (Z_pL_0)^+) and it produces WILD sets; orbits
in R are Cantor-sized, not finite. Pardon's lattice works because it is a lattice of ISOTOPY CLASSES:
small subgroups act trivially on it, so orbits are finite and sup is tame. [DERIVED] Functional
versions: Haar mean F̄ = ∫ f∘α dα (L^1-average; Pardon Step 2 and seed's F) and max-plus mean
f^∨ = sup_α f∘α (L^∞; sub-level sets = intersections of translates, super-level sets = unions). Both are
continuous and exactly invariant; neither has tame level sets. [DERIVED] The honest HD analogue of
S(U) is a DISCRETE homotopy-invariant set with a finite-quotient action: homotopy classes
[U, S^{n−1}] of degree-one maps, or bordism classes of framed hypersurfaces in U representing the
generator of H_{n−1}(U); sup is not available, but averaging over the finite quotient is (S1: one
scale). [HEURISTIC]

(b) Invariant representative. Pardon: representative TAME, invariant only UP TO ISOTOPY → finite group
in MCG(F). HD proofs (seed/OpenAI/main.tex): representative INVARIANT ON THE NOSE (F̄^{-1}(0), or the
slice F̄^{-1}(pt) × CP^2) but WILD, so duality must be supplied by controlled chains / Verdier sheaves.
These are dual strategies: "tame up to isotopy" vs "invariant up to controlled homology". [HEURISTIC]
The thing Nielsen realization buys Pardon (an honest finite action on a closed Poincaré-duality
manifold) is exactly what the controlled/sheaf machinery must buy in HD (local Poincaré duality of the
quotient at stage i). This is the precise point where 3D does not lift. [HEURISTIC]

(c) Endgame — corrected dictionary [DERIVED where marked in Loop 1, else HEURISTIC]
| Pardon (n = 3) | slice-signature endgame (seed §1) |
|---|---|
| coarse unimodular invariant: lk(α_i, β_j) = δ_ij, rank-4 H ⊕ H in H_1(F)^{Z_p} | coarse invariant: slice signature σ = 1 (CP^2) or 2 |
| why coarse class is fixed: action η-close to id, loops of size ~1 | why: degree of Haar-averaged chart map is 1, homotopy invariance |
| fine input: Z_p nontrivial on Ȟ^1(Z) (Cantor 1-handles) | fine input: freeness, displacement ≥ δ_k off K_k |
| finite group: image p-group in MCG(F), use its Z/p | G_i = C_{p^i}, subgroup Q_i of index p^k |
| divisibility: on π^*-classes B(π^*a, π^*b) = p·B(a, b); norm image in radical mod p | p^k | σ_i (Sign_{G_i} induced from Q_i) |
| defect: Tate/transgression d_2 → H^2(C_p; Z) = Z/p gives mod-p rank ≤ 2 (free); fixed-point data otherwise | defect 0 for free action with H^1 = 0 (H^3(C_n; Z) = 0); fixed points would contribute G-signature defects |
| "coarse rank 4 > defect 2", hence genus TWO handlebody | "σ not ≡ 0 mod p^k", hence k = 1 (odd p), k = 2 (p = 2) |
| honest action supplied by Nielsen realization | honest duality supplied by controlled Poincaré data (Interface 7.1, NOT proved here) |

Test of S9's old dictionary: "Lefschetz/Euler characteristic of the invariant surface" ↔ "G-signature
of the invariant slice" — KILLED (Pardon uses neither χ nor Lefschetz numbers; genus of F unknown).
Correct pairing: "mod-p rank of the intersection form on H_1(F)^{Z/p}" ↔ "σ_i mod p^k / Sign_{G_i}". Both
are 'middle-dimensional form restricted to invariants'; skew in dim 2, symmetric in the 4-dim slice.
Lemma 5.1's case split n = 0 / n > 0 is the 2-dimensional shadow of the fixed-point terms of a
G-signature formula. [HEURISTIC]

Test of S5: REFINED. Pardon's q = 1_{pZ_p x_1} is S5's colour class, and on a 0-dimensional invariant set
such colourings always exist (Rem 3.8). [DERIVED] Moreover if Z were a single free orbit Z_p·x,
an integer-valued finitely additive invariant measure of total mass 1 on its clopen sets cannot exist:
μ(Z) = p^k μ(p^kZ_p x) ⇒ p^k | 1. [DERIVED] So S5 is correct and in Pardon's setting the hypothesis is
automatic for orbits; the real issue (as S6 says) is that F̄^{-1}(0) is not 0-dimensional, and Pardon
sidesteps it by never working on Z itself but on the genuine manifold U = N^+ \ Z.

### 3.3 What breaks, stated sharply [HEURISTIC]
1. Pardon converts a profinite action into a finite one by passing to a discrete homotopy-invariant set
   (S(U), MCG(F)). This step is dimension-free in principle.
2. He then needs an HONEST finite action on a closed manifold with Poincaré duality to bound the
   invariant form (Nielsen). For n ≥ 4 neither the tame representative (no lattice, no
   homotopy ⇒ isotopy) nor the realization exists. Homology-level data alone give NO bound: an
   order-p element I_4 ⊕ A of Sp(2g, Z) (A of order p in Sp(2g−4, Z), exists when p − 1 ≤ 2g − 4)
   fixes H ⊕ H; it lifts to MCG(Σ_g) (surjective) but not to a FINITE-order class. In dimension 2 the
   bound comes from finite order in MCG, i.e. from realization. [DERIVED]
3. New idea worth testing: use U (a genuine manifold) rather than Z. The fine Cantor classes c_k live in
   H^1(N_ε^+) and hence in H^{n−2}_c-type classes of U by duality, and the finite quotient
   Z_p/p^mZ_p acts on H_*(U) honestly up to homotopy. A "transfer + Tate defect" bound for a free
   C_{p^k}-action that is only defined up to homotopy on an open manifold would be the HD Lemma 5.1.

Step 5 Suggestions: (sharper question) Can one replace Nielsen realization by the existence of an
honest action on the nose on the wild set plus local duality, i.e. is there a "Tate-defect bound for
invariant middle forms" for Z_p acting on the genuine manifold U = N^inv_ε(Z)^+ \ Z, with the defect
controlled by the fine Cantor family c_k? This is the HD version of Lemma 5.1 and is [OPEN].

---------------------------------------------------------------------------------------------------

## Loop 4 — Exactly which statement of Pardon does the OpenAI manuscript import?

Step 1 Reflect: candidates: (a) the Gleason–Yamabe reduction to Z_p (Pardon Intro p.1); (b) the local
reduction §4.1; (c) Newman via Pardon; (d) the 2-dim case (Pardon 2019, a different paper);
(e) anything from §§2–5. Step 2 Distill: (a), (b).
Step 3 Investigate: read audits/openai-2026-09/vendored-paper/sections/01-introduction.tex (lines
20–140, 225–314), 03-localization.tex (grep), 05-local-tests.tex (lines 1–110), 06-character-classes.tex
(lines 510–530). Note: 03-localization.tex does NOT cite Pardon at all (it is Balmer–Walter Witt-group
localization); the import sits in 05-local-tests.tex.

Step 4 Analysis.
- Intro: cites [Pardon2013, Thm 1.5] (the 3-dim theorem, context only), [Pardon2013, Conj 1.4]
  (almost periodic corollary), [Pardon2013, Introduction, p.1] for the reduction "non-Lie ⇒ contains
  Z_p", and [Pardon2013, §4.1] for the local reduction. [CLASSICAL: vendored 01-introduction.tex]
- 06-character-classes.tex, proof of Cor (Lie): imports Pardon p.1: a locally compact group acting
  faithfully on a connected manifold, not Lie, contains an embedded Z_p. This matches Pardon p.1
  (Gleason, Montgomery–Zippin, Yamabe; Lee; Tao). [CLASSICAL: Pardon p.1]
- 05-local-tests.tex, Prop "An invariant chart subset": open G ≅ Z_p and a connected G-invariant open
  O ⊂ chart with G faithful and orientation-preserving on O. The proof REPROVES (does not merely cite)
  the content of Pardon §4.1: existence of a point with no open subgroup fixing a neighbourhood, via
  Newman (finite-order homeo fixing an open set is the identity; cited to Newman 1931 and Pardon 2019
  pp.2–3), with its own closedness argument for F_j = int Fix(p^jZ_p); then O = H·B.
- Comparison with Pardon §4.1 (p.13):
  | Pardon §4.1 | OpenAI Prop (05) |
  |---|---|
  | (i) B(1) ⊂ M ⊂ B(1+η) | O = H·B, no size control |
  | (ii) displacement ≤ η = 2^{-10} | NOT imposed or used |
  | (iii) no p^kZ_p fixes a nbhd of 0 | faithfulness of G on O (equivalent use) |
  | Newman as "locally of finite order everywhere ⇒ globally" (p6 Thm 2) | Newman as "periodic homeo fixing an open set is id"; closedness argument written out |
  | orientation not discussed | passes to G = 2H for orientation (index 2 only if p = 2) |
  So the imported statement is Pardon §4.1 minus (ii), plus orientation. The OpenAI proof does NOT
  use Pardon's coarse-rigidity condition (ii) — consistent with their remark "We use that reduction
  without imposing regularity …". [CLASSICAL: both texts read]
- Nothing from Pardon §§2–5 (lattice, MCG, Nielsen) is used by OpenAI. [CLASSICAL: grep over
  sections/*.tex shows Pardon cited only in 01, 05, 06]

Observation [HEURISTIC]: the OpenAI argument's "p^k labeled sheets over an open region V" plus
"cyclic permutation of p^k character parts" is the HD counterpart of Pardon's Cantor-handle colouring
q_k (Loop 2.1): both are clopen colourings of fibres by Z_p/p^kZ_p, used to show a coarse class is
equidistributed among colours.

Step 5 Suggestions: for round 2 — (1) formalise the "transfer + Tate defect" dictionary for
symmetric forms on a homotopy-honest finite quotient action (HD Lemma 5.1); (2) check whether
condition (ii) (η-closeness) could replace any controlled-topology input in the HD proofs, as it
replaces "fixed coarse classes" in Pardon's Lemma 4.14.

===================================================================================================

## Round 2

Inputs read this round: loops/LEAD_NOTES_pardon.md (R1–R6); sources/endgame_digest.md Loop 1 §4 and
Loop 9 (authoritative on D = Dąbrowski, O = OpenAI); review/skeptic_report.md Loop 5 (R1–R6 verdicts,
the six-manifold breaker); checks/TOY_MODELS.md and a fresh run of checks/fixed.py; vendored O sources
audits/openai-2026-09/vendored-paper/sections/01-introduction.tex and 05-local-tests.tex.
D and O PDFs were NOT re-opened by me; cells citing them quote endgame_digest with its URLs:
D = https://api.github.com/repos/adbrw/HS_proof/contents/tail_signatures_expanded.pdf ,
O = https://api.github.com/repos/openai/math/contents/preprints/The-Hilbert-Smith-conjecture-in-every-finite-dimension-September-23-2026/paper.pdf?ref=adc7f1241b42e322a6451854ab7e4b4c146bf78a .
Pardon = https://arxiv.org/pdf/1112.2324 (v3), page numbers of that PDF.

## Loop 5 — The Cantor family c_k written out completely

Step 1 Reflect: (a) MV connecting map on clopen indicators; (b) Bruschlinsky picture Ȟ^1 = [Z, S^1];
(c) Alexander duality to cycles in the complement; (d) Fourier/character decomposition; (e) the
self-similarity p^kZ_p ≅ Z_p; (f) pairing with handle loops d_α (why coarse 1 vs fine p^k does not
contradict here); (g) n-dimensional version.
Step 2 Distill: (a)+(d)+(e) for the algebra, (b)+(c) for the picture, (f) for the lesson.
Step 3 Investigate: Pardon Lemmas 3.3, 4.4, 4.5, 4.7 and the proof of 4.7 (pp. 11, 14–16); I corrected
my Round-1 statement "C(orbits)/Z ↪ Ȟ^1(Z)" to the sharper one below.

Step 4 Analysis.

5.1 Setting [CLASSICAL: Pardon Lemmas 4.4, 4.5, Def 4.6, pp. 14–15]. Z = K ∪ L, K and L compact
connected, K ∩ L = O_1 ⊔ O_2 with O_i = Z_p x_i, disjoint orbits, x_1 not fixed. Write
S = Stab(x_1) = p^jZ_p with 1 ≤ j ≤ ∞ (j = ∞: trivial stabiliser, O_1 a Cantor set), so O_1 ≅ Z_p/S.

5.2 The injection [DERIVED]. Čech MV (Pardon Lemma 3.2) and connectedness of K, L give
  0 → Z --diag--> Z ⊕ Z → C(O_1 ⊔ O_2, Z) --δ--> Ȟ^1(Z) → Ȟ^1(K) ⊕ Ȟ^1(L),
where the image of Z ⊕ Z is the CONSTANT functions. The subgroup C(O_1, Z) (functions on O_1, extended
by 0 on O_2) meets the constants only in 0, so
  δ : C(O_1, Z) = C^∞(Z_p/S; Z) ↪ Ȟ^1(Z), Z_p-equivariantly.
So Ȟ^1(Z) contains the full smooth permutation module of the orbit, not just a quotient of it.

5.3 The family [DERIVED]. For 0 ≤ k ≤ j (k < ∞), c_k := δ(1_{p^kZ_p · x_1}) ∈ Ȟ^1(Z).
- c_0 = δ(1_{O_1}): Z_p-INVARIANT; it is the COARSE class of the one extra fuzzy 1-handle L
  (Z is coarsely a genus-3 handlebody: K_0's genus 2 plus L).
- Translates: α·c_k = δ(1_{(α + p^kZ_p)x_1}) depends only on α mod p^k; the p^k translates are
  Z-linearly independent (disjoint supports in C(O_1, Z)) and sum to c_0:
      Σ_{a ∈ Z/p^k} a·c_k = c_0 = N_k(c_k)     (N_k = norm of Z_p/p^kZ_p).
- Stabiliser of c_k is EXACTLY p^kZ_p (for α ∉ p^kZ_p the supports differ).
- Tower: c_k = Σ_{b ∈ Z/p} (p^k b)·c_{k+1}. So {c_k} is a compatible tree: each class splits into p
  children one level down — the clopen tree of Z_p drawn in Ȟ^1(Z).
- Eigenclasses: for a character χ: Z_p → μ_{p^k} ⊂ C^×, e_χ := Σ_{a ∈ Z/p^k} χ(a)^{-1} a·c_k ∈ Ȟ^1(Z; C)
  satisfies α·e_χ = χ(α) e_χ, and e_χ ≠ 0 (independence). e_1 = c_0. So EVERY character of exact order
  p^k, k ≤ j, occurs, with multiplicity ≥ 1; the trivial character is the coarse class, the nontrivial
  ones are the fine classes. This is the seed's S8 circle of p-power roots of unity, concretely.
- Self-similarity (the scale-free statement): let φ_k: Z_p → p^kZ_p, α ↦ p^kα. The data
  (Z, p^kZ_p acting via φ_k, x_1, {c_{k+i}}_{i ≥ 0}) satisfy every statement above with k replaced by i:
  c_{k+i} = δ(1_{p^i·(p^kZ_p)x_1}), its stabiliser in p^kZ_p is p^{k+i}Z_p = φ_k(p^iZ_p), and
  c_k is the coarse (invariant) class for the subgroup. "Zooming in by p^k" turns the level-k class
  into the new coarse class and the family below it into an identical copy of the whole family.
  The only change is the geometric scale at which c_{k+i} is visible (5.5).

5.4 Pictures in R^3 [DERIVED from Pardon Lemma 3.3 (Alexander duality, p.11) + Lemma 3.1].
(i) Circle-valued map: Ȟ^1(Z) = [Z, S^1]. c_k is the map that is constant 1 on K and, on L, runs once
around S^1 between the colour-class endpoints p^kZ_p x_1 and all other endpoints (Tietze on L).
(ii) Cut: extend to a PL map on a neighbourhood N = N^inv_ε(Z)^+; the preimage of a regular value is a
compact surface Σ_k ⊂ N, ∂Σ_k ⊂ ∂N, that separates (inside L's neighbourhood) the colour-k handle ends
from the rest. In the tame cartoon where the handles αL_0 are disjoint arcs, Σ_k is a small disk
pierced once by each handle with α ∈ p^kZ_p and by no other handle.
(iii) Alexander-dual cycle: H̃Ȟ^1(Z) ≅ H̃_1(R^3 \ Z). The dual of c_k is γ_k = ∂Σ_k, a small LASSO in
R^3 \ Z encircling the colour-k bundle of tiny handles; lk(γ_k, ℓ) = c_k(ℓ) for loops ℓ near Z.
diam γ_k ≲ 4η + ε (all of L lies in B(x_1, 2η), Pardon Lemma 4.5), and γ_k can be taken in U.
The translate αγ_k lassos colour class α + p^kZ_p; Σ_a aγ_k = γ_0 = the lasso around the whole fuzzy
handle L (coarse). In the wild case the lassos exist by duality even though the handles may be tangled.

5.5 Scale [DERIVED from Lemma 3.1 + Def 4.8]. c_k ∈ Ȟ^1(Z) = lim_ε H^1(N^inv_ε(Z)^+); there is ε_k > 0
with c_k (and all its p^k translates, independently) present in H^1(N^inv_ε(Z)^+) for ε < ε_k. Depth k
needs a finer neighbourhood; ε_k → 0 in general. Pardon picks ONE ε for k = 1 (Def 4.8, p.16).

5.6 Why "coarse 1 versus fine p^k" does NOT contradict inside Z [DERIVED]. For α ∈ Z_p let d_α be a loop
in N = N^inv_ε(Z)^+ running from x_2 through K to αx_1... precisely: along αL_0 from αx_1 to αx_2, then
back through K (Lemma 4.4) to αx_1. Then ⟨c_k, d_α⟩ = 1_{p^kZ_p}(α) and ⟨c_0, d_α⟩ = 1 for every α.
So the coarse class c_0 pairs to 1 with a single-handle loop, and c_0 = N_k(c_k) is a norm from EVERY
level. If some d were Z_p-invariant in H_1(N) we would get 1 = ⟨N_k c_k, d⟩ = ⟨c_k, N_k d⟩ = p^k⟨c_k, d⟩.
There is no contradiction because no single-handle loop is invariant at fine scale: d_α − d_β pairs
nontrivially with c_k when α ≢ β mod p^k. The invariant 1-cycles at level k are the norms N_k d,
and ⟨c_0, N_k d⟩ = p^k. LESSON: a coarse "1" is useful only if it is carried by an object that is
invariant AT THE FINE SCALE. Pardon's α_i, β_j (Lemma 4.14) qualify because they lie at distance ~1 from
the η-small handles; the HD slice degree qualifies because the Haar-averaged chart map is exactly
invariant. The coarse handle class c_0 does not qualify.

5.7 Dimension-free [DERIVED: Pardon's proofs of Lemmas 4.4, 4.5, 4.7 use only Lemma 3.9 (n ≥ 2), Rem
3.8, connectedness, and Lemma 3.5(iv), which holds in R^n with Ȟ^{n−1} by Lemma 3.3]. In R^n (n ≥ 2):
take K_0 any compact PL domain with a lowest point x_0 not fixed; K, L, Z as in Pardon; 5.2–5.3 hold
verbatim (they are pure MV + connectedness). Alexander duality (Lemma 3.3, stated for S^n) gives
H̃Ȟ^1(Z) ≅ H̃_{n−2}(R^n \ Z): the dual of c_k is an (n−2)-cycle γ_k = ∂Σ_k, Σ_k a small hypersurface
piece cutting the colour-k handles, i.e. an (n−2)-sphere lassoing the colour-k bundle of tiny arcs.
Linking number is between 1-cycles in Z (handle loops) and (n−2)-cycles in the complement.

5.8 What Pardon uses and what the whole family would give.
- Pardon uses only c_1 (via q = 1_{pZ_p x_1}), and only to make the image in MCG(F) NONTRIVIAL
  (Lemma 4.13, p.18). The contradiction itself uses the order-p subgroup of the image and the COARSE
  invariant block α_i, β_j. [CLASSICAL: Pardon pp.16–19]
- The whole family gives Ȟ^1(Z) ⊇ C^∞(Z_p/S; Z) = lim_k Z[Z/p^k] (when j = ∞): the smooth regular
  representation, every p-power character with multiplicity ≥ 1, coarse class = norm from every level.
  [DERIVED] In Tate terms, at level k with free orbit: Ĥ^*(Z/p^k; Z[Z/p^k]) = 0 — the fine family is
  cohomologically INDUCED ("equidistributed"), exactly the algebraic shape of D's "Sign_{G_i} induced
  from Q_i" and O's "p^k equal sectors". [HEURISTIC: shape only, the HD proofs do not use Ȟ^1(Z)]
- It gives no contradiction by itself (5.6): Pardon's Z is an honest space with this module.

Step 5 Suggestions: the family is induced and its invariant is a norm; the contradiction needs a
coarse unit carried by a fine-invariant object. Write Pardon's surface bound so that this is explicit,
and check it against the toy computation.

## Loop 6 — Lemma 5.1 (free case) without Nielsen's classification, checked against the toy model

Step 1 Reflect: (a) Cartan–Leray/Serre spectral sequence; (b) Tate norm bound; (c) transfer index;
(d) the cut-and-glue model (5.1) of Pardon; (e) toy_model_builder fixed.py; (f) skeptic R2.
Step 2 Distill: (a)+(c) proof, (b) as the general bound, (d)+(e) check.
Step 3 Investigate: Pardon §5 free case (p.19–20); re-ran `python3 checks/fixed.py` (written by
toy_model_builder, not by me): output "PASS C2/C3/C5 invariant lattice [[0,p,0,0],[−p,0,0,0],[0,0,0,−1],
[0,0,1,0]], Smith [1,1,p,p]" for p = 2, 3, 5 (cover of genus p+1 over quotient genus 2).

Step 4 Analysis.
Proposition A [DERIVED]. Let C = C_p act freely, orientation-preservingly, on a closed oriented
surface F (honest action). Let L = H^1(F; Z)^C, B the cup pairing. Then
 (1) π^*: H^1(F/C) → L is injective with cokernel of order exactly p;
 (2) B(π^*a, π^*b) = p·B_{F/C}(a, b);
 (3) rank_{F_p}(B|_L mod p) ≤ 2.
Proof. (1) Cartan–Leray spectral sequence E_2^{s,t} = H^s(C; H^t(F)) ⇒ H^{s+t}(F/C) (free action).
E_2^{1,0} = H^1(C; Z) = 0, so H^1(F/C) = E_∞^{0,1} = ker(d_2: L → E_2^{2,0} = H^2(C; Z) = Z/p).
E_∞^{2,0} = coker d_2 injects into H^2(F/C) = Z, torsion-free, so d_2 is onto: index exactly p.
(2) degree of π is p. (3) L' = π^*H^1(F/C) has index p, so W = image(L' ⊗ F_p → L ⊗ F_p) has
codimension ≤ 1; B ≡ 0 on W × W by (2); a bilinear form vanishing on a codim-≤1 subspace has
rank ≤ 2. ∎
General bound [DERIVED]. For any finite G acting on a lattice H with invariant B and x ∈ H^G:
B(x, Ny) = Σ_g B(g^{-1}x, y) = |G|·B(x, y). So N(H) lies in the radical of B|_{H^G} mod |G|, and for
G = C_p: rank_{F_p}(B|_{H^G} mod p) ≤ dim_{F_p} Ĥ^0(C_p; H).
Check against the toy (genus p+1 → genus 2) [COMPUTED: checks/fixed.py, toy_model_builder's script]:
invariant lattice = (pH) ⊕ (−H), Smith (1,1,p,p) ⇒ mod-p rank 2 = the bound in (3).
Transfer image (skeptic R2 / Pardon cut model): ℓ ↦ pℓ̃, m ↦ m̃, diagonal ↦ diagonal, so
L' = ⟨pℓ̃, m̃, a, b⟩, index p ✓ (1); its Gram entries pℓ̃·m̃ = p, a·b = p ✓ (2).
Norm image: N ℓ̃ = pℓ̃, N m̃ = p m̃ on the fixed torus block, diagonal on the rest, so
Ĥ^0 = (Z/p)^2 ✓ (skeptic R2), bound 2 ✓. Transfer image ≠ norm image (m̃ is a transfer, not a norm),
both bounds give 2. [DERIVED]
What still needs Nielsen: Proposition A needs an HONEST free action; Pardon has only a finite subgroup
of MCG(F). Nielsen realization (Pardon p.19, citing Nielsen 1943, Kerckhoff 1983) supplies it; the
branched case n > 0 needs the orbifold version (form (pH)^g, rank 0). So the classification is avoided,
realization is not. [DERIVED]

Proposition B (generalisation of the free case) [DERIVED, same proof]. C_p acting freely on a closed
oriented (m−1)-connected 2m-manifold X, L = H^m(X)^C. Since H^t(X) = 0 for 0 < t < m, the only
differential leaving E_2^{0,m} is d_{m+1}: L → H^{m+1}(C_p; Z), which is Z/p for m odd, 0 for m even;
E_2^{s,m−s} = 0 for 0 < s < m. Hence π^*H^m(X/C) has index ≤ p in L (m odd) or equals L (m even),
and B|_L mod p has rank ≤ 2 (m odd, skew) or B|_L ≡ 0 mod p (m even, symmetric). Pardon's surface
(m = 1) is the first case; the 4-dimensional slice with H^1 = 0 (m = 2) is the second — this is
/root's Cartan–Leray remark, and the DEFECT GROUP H^{m+1}(C_p; Z) is where Pardon's "2" lives.

Step 5 Suggestions: Proposition B needs (m−1)-connectedness. Does any integral invariant-lattice
statement survive without it, in view of the skeptic's breakers?

## Loop 7 — The honest high-dimensional mirror, tested against the breakers

Step 1 Reflect: (a) skew pairings H^1 × H^{n−2} on a hypersurface; (b) skew middle forms (skeptic's
six-manifold); (c) integral symmetric middle form, "invariant class of square 1"; (d) Proposition B
with connectivity; (e) rational signature character (Atiyah–Singer type); (f) my Round-1 proposal
"Tate-defect bound for invariant middle forms on U = N^+ \ Z".
Step 2 Distill: test (a)–(c) and (f) for honest counterexamples; keep what survives.
Step 3 Investigate: skeptic_report Loop 5 R5 (six-manifold Σ_g × B × S^2, B = T^2 translated, p copies
of CP^3 or S^3×S^3 summed along a free orbit: free, exact order p, unimodular skew H^3 block of rank 4g
fixed); new 4-dimensional example below; checks/fixed.py line "free connected C2, H^1 = 0, invariant
lattice [[2]]" [COMPUTED: checks/fixed.py].

Step 4 Analysis.
(a) KILLED for n − 1 ≥ 3 [DERIVED]. Translation by 1/p on the S^1 factor of F = S^1 × S^{n−2} (free,
trivial on cohomology) fixes x ∈ H^1, y ∈ H^{n−2} with x·y = 1; Proposition A's mechanism survives
(x is not a pullback: π^*(generator) = p x) but the defect is absorbed by y, which pairs unimodularly
with x. Products with Σ_g and the skeptic's equivariant sums give unbounded rank and order p in π_0.
So H^1 × H^{n−2} pairings cannot produce the clash; this confirms /root.
(b) KILLED [CLASSICAL-in-group: skeptic_report Loop 5 R5]. Skew middle blocks of unbounded rank are
fixed by honest free order-p actions; Ĥ^0(C_p; H^3) = (Z/p)^{4g} there, so the Tate bound is vacuous.
(c) KILLED without connectivity [DERIVED, new example]. p odd. Y = T^2 × S^2, C_p translating T^2
by 1/p (free, homotopic to id). Sum equivariantly at a free orbit with p copies of CP^2, permuted
cyclically: X is closed, oriented, the action free, H^2(X) ⊇ ⟨T, S⟩ ⊕ ⟨e_1..e_p⟩ with T·S = 1,
T² = S² = 0, e_i² = 1. The class h = T + ((1−p)/2)S + Σ e_i is invariant and h·h = (1−p) + p = 1.
Here H^1(X) ≠ 0, so Proposition B does not apply. σ(X) = p = p·σ(X/C) (X/C = T^2×S^2 # CP^2), as the
character statement (e) predicts. So "invariant integral class of square 1" is NOT contradictory;
only the signature is constrained.
(d) SURVIVES [DERIVED, Prop B]: with (m−1)-connectedness, invariant middle classes are pullbacks and
the symmetric form is ≡ 0 mod p (m even); mod-p rank ≤ 2 (m odd). The HD slice is not a manifold and
not simply connected, so this cannot be the operative statement there.
(e) SURVIVES [recalled-not-verified: G-signature theorem (Atiyah–Singer III) for smooth actions; for
topological free actions, multiplicativity of σ under finite covers — sources not opened by me]: for a
free C_n action on a closed oriented 4k-manifold, Sign(g, X) = 0 for g ≠ 1, so Sign_C = (σ(X)/n)·reg and
n | σ(X). No honest example can break it (it is a theorem). Rational rescaling "form × p" is
invisible to signature; divisibility comes from MULTIPLICITY (equal signature on every character),
not from scaling. This is what D's "Sign_{G_i}(g) = 0 off Q_i ⇒ p | σ_i" and O's "p^k equal sectors"
encode (endgame_digest Loop 1, D items 8–10; O items 4–5).
(f) My Round-1 proposal KILLED as a contradiction mechanism [DERIVED]: (1) the norm/Tate bound
rank ≤ dim Ĥ^0 is true but Ĥ^0 is unbounded under honest free actions (b), (c); (2) U = N^+ \ Z is
open, so H^*(U) carries no nondegenerate middle form (only H^*_c × H^* duality); (3) the one fine
module Pardon actually produces is induced, Ĥ^* = 0 (Loop 5.8), so it bounds nothing. What survives of
it is the requirement of Loop 5.6: the coarse unit must be carried by a FINE-INVARIANT compactly
supported object, and the constraint read on its signature CHARACTER.

VERDICT on /root's view: CONFIRMED and REFINED. In dimension ≥ 4 (hypersurface dimension ≥ 3), no
integral pairing statement on invariants survives honest free actions without connectivity; the form
must be the middle symmetric one and the invariant the signature character; the clash is
"equidistributed (multiple of the regular character) versus total 1". Refinements: (i) under
(m−1)-connectedness an integral Pardon-type statement does survive (Prop B), with defect group
H^{m+1}(C_p; Z) — this is the exact bridge from Pardon's "2" to "no slack"; (ii) the coarse 1 must be
carried by an object invariant at the fine scale (Loop 5.6), which in D/O is the Haar-averaged degree-one
map, not any handle-type class.

Step 5 Suggestions: lay the three proofs side by side step by step, so that each row names the object
that plays the role of Pardon's fine-invariant coarse block and of his Nielsen input.

## Loop 8 — Dictionary Pardon ↔ D ↔ O, one row per proof step

Step 1 Reflect: row sets: (a) the ten rows /root asked for; (b) add "where the coarse unit is
fine-invariant"; (c) add "role of freeness".
Step 2 Distill: (a) plus two extra rows from (b), (c).
Step 3 Investigate: Pardon TeX/PDF (my Loops 1–6); D and O via endgame_digest Loop 1 §4 items D1–D10,
O1–O5 and Loop 7 table (URLs in the Round 2 header); O §5.1 Prop "invariant chart subset" read directly in
vendored 05-local-tests.tex. Every D/O cell is [DERIVED via endgame_digest] unless marked.

Step 4 Analysis.
| step | Pardon (n = 3) | D (Dąbrowski) | O (OpenAI) |
|---|---|---|---|
| local reduction | §4.1 p.13: Newman ⇒ point not locally of finite order; pass to p^kZ_p with displacement ≤ η on B(1) [CLASSICAL] | small fixed H, Haar average on Ω = HB(0,2), |F_0(x) − x| ≤ 2D, D < 1/64 (D §§8.1–2, pp.21–22) | Prop "invariant chart subset" (vendored 05-local-tests.tex): open G ≅ Z_p faithful, orientation-preserving on connected invariant O; no displacement bound [CLASSICAL: read]; cites Pardon §4.1 |
| coarse object | genus-2 handlebody K_0, K = (Z_pK_0)^+ (Def 4.3, p.14) | degree-one pinch f = s_ρF_0 : S^n → S^n, times auxiliary CP^2 (D §8, pp.21–22; §15.4, p.42) | W = O × R^{d−n}, d odd; averaged pinch a: Y → S^d with deg(aqc) = 1 (O Lemmas 5.2–3, pp.29–30) |
| fine object | Cantor orbit Z_px_1 with colouring q = 1_{pZ_px_1}; fuzzy 1-handle L; class c_1 ∈ Ȟ^1(Z) (Lemmas 4.5, 4.7, pp.15–16) | residual free C_p on Z_+/H'; sheet coordinates c_j, detector ρ̃ = (√λ_j c_j): Z_+ → T = S^{2b−1} (D §§8.3–5, pp.23–24) | open V with m = p^k labelled sheets, multiplier β(gx) = ζ^ḡ β(x) (O Lemmas 5.4–7, Prop 5.8, pp.30–34) |
| approximate boundary / carrier | incompressible F ⊂ U = (N^inv_ε(Z)^+)_0 \ Z, lattice fixed point (Lemmas 2.19, 4.10, pp.8–9, 17) | controlled rational chain complexes on S^n × CP^2, exterior category, split projector E_i (D §§9–12, pp.24–36) | sheaf A_t = R(tqc)_* C on the test, Verdier duality only on S^d (O §6, pp.35–37) |
| how the finite quotient acts | Z_p → MCG(F), open kernel, image nontrivial cyclic p-group (Lemmas 4.12–4.13, pp.17–18) | G_i = H/K_i on sheets, strictly; compensated by right translation (D (12.1)–(12.12), pp.33–36) | characters Λ = ∪μ_{p^j} split the orbit image; projectors e_D (O Thm 3.3, Lemmas 6.1–2, pp.17–18, 35–37) |
| what replaces Nielsen | Nielsen realization itself (Lemma 5.1 proof, p.19) | controlled Poincaré duality / Witt classes in L_4 of a sequence category (D §§4–7, Prop 6.2, pp.10–21); conditional on interface | Verdier duality on the sphere source + integral localization (Balmer–Walter) (O §§3–4, pp.17–27) |
| coarse integer | lk(α_i, β_j) = δ_ij: unimodular H ⊕ H in H_1(F)^{Z_p} (Lemma 4.14, p.18) | scalar slice tail +1 (CP^2 line, square 1) (D Prop 15.2, (16.1)–(16.2), pp.42–43) | total 2[A_a, α_a], rational image 4ū_d (O Prop 6.4, Thm 6.8, pp.37–40) |
| fine divisibility | invariant form ≅ H ⊕ (pH)^{g−1} or (pH)^g: mod-p rank ≤ 2 (Lemma 5.1, pp.19–20) | (p − τ_i)^s[V_i, b_i] = 0 ⇒ p | σ_i via cyclotomic divisibility (D Thm 7.3, (7.4), p.21) | the m sector classes z_j agree, each = 4ū_d/m (O Props 6.5–7, Thm 6.8, pp.38–40) |
| unit of slack | one hyperbolic plane = Ĥ^0 defect = H^2(C_p; Z) (Loop 6, Prop A) | none needed: p | 1 already false (endgame_digest D10) | fixed denominator L_d (power of 2): need m = p^k > 4L_d (O Thm 4.7, pp.25–26) |
| how the slack is beaten | genus TWO: rank 4 > 2 | — | choose k large AFTER fixing L_d |
| final clash | rank-4 unimodular ⊂ mod-p rank ≤ 2 (p.19) | p | +1 | 0 < 4L_d/m < 1 integer (O p.40) |
| coarse unit is fine-invariant because | α_i, β_j at distance ~1 from η-small handles, action η-close (Lemma 4.14) | Haar-averaged map is exactly H-invariant (D §8.1) | averaged pinch descends to Y (O Lemma 5.3) |
| role of freeness | not needed (p.3); fixed points allowed (branched case of 5.1) | essential: no H-fixed points on Z_+ (D §8.3) | essential via faithfulness ⇒ sheets over V (O Prop 5.8) |

Reading [HEURISTIC]: all three proofs share the skeleton "coarse unit carried by a fine-invariant
object" + "finite quotient acting through an honest duality object" + "divisibility by the sheet count
up to a fixed slack". Pardon's honest-duality object is a closed surface with a realized action;
D and O must manufacture duality on wild quotients, which is why they replace the integral lattice by
the signature character (Loop 7).

Step 5 Suggestions (for /root): is there a Pardon-style CANONICAL carrier in HD — a fixed point of a
finite-orbit action on a discrete set of bordism classes of compact codim-0 domains around Z — whose
signature character could be read directly, replacing D's sequence category by one fine scale
(S1)? [OPEN]
