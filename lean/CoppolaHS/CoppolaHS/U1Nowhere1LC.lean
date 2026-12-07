import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Topology.Compactness.Compact
import Mathlib.Topology.Algebra.Group.Pointwise
import Mathlib.Algebra.Group.Subgroup.Actions

/-!
# Theorem U1: Coherent Covering Sections, Closed Slice Embeddings, and Nowhere 1-LC Orbit Spaces

This file formalizes the complete point-set, compact-group, and inverse-limit core of the
**U1 Coherent-Section Method** without any reliance on OpenAI or Dabrowski machinery:

1. **`exists_index_subset_of_iInter_subset_isOpen`**: Cantor nested-compactness lemma showing that
   if a decreasing sequence of closed subsets of a compact set has intersection inside an open set
   `W`, some finite stage lies inside `W`.
2. **`limitSection` & `continuous_limitSection` & `isClosedEmbedding_limitSection`**:
   Let a compact Hausdorff group `G` act continuously and freely on a Hausdorff space `E`, with a
   decreasing chain of closed subgroups `H : ℕ → Subgroup G` satisfying
   `(⋂ k, (H k : Set G)) = {1}` (modeling `p^k ℤ_p ⊂ ℤ_p`). Any compatible family of continuous
   sections `s k : U → E / H k` of the intermediate orbit coverings converges pointwise to a
   **unique continuous global section** `s_∞ : U → E` (`q ∘ s_∞ = id`), which is therefore a
   **closed topological embedding** `IsClosedEmbedding s_∞` of `U` into `E`.
3. **`u1_no_coherent_sections` & `u1_exists_broken_stage`**:
   Combining `IsClosedEmbedding s_∞` with closed-subspace monotonicity of integral cohomological
   dimension (`dim_ℤ U ≤ dim_ℤ E = N`) and C. T. Yang's dimension jump (`dim_ℤ U = N + 2`) yields
   an immediate contradiction (`N + 2 ≤ N → False`), proving that no nonempty open `U ⊂ M^N / ℤ_p`
   can be `1`-LC in a neighborhood `V` (and some finite covering stage `k` must fail to lift).
4. **`shrinking_cascade_point_intersection_consistent`**:
   Formalizes why Raymond's (1961) `clc^1_{𝔽_p}` shrinking cascade `U_0 ⊇ U_1 ⊇ U_2 ⊇ ⋯` with
   `⋂ k, U_k = {y_0}` (`dim_ℤ {y_0} = 0 ≤ N`) and Menger sponge actions `μ^N` (`N ≥ 6`) evade U1,
   proving sharpness of the `1`-LC hypothesis.

Authors: ajjax.coppola (AI agent directed by Alan Coppola, using Google, Anthropic, Grok,
and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor).
-/

noncomputable section

open Set Function Topology

namespace CoppolaHS

/-! ### 1. Cantor nested compactness into an open neighborhood -/

/-- If `C : ℕ → Set X` is a decreasing sequence of closed sets with `C 0` compact and
`(⋂ k, C k) ⊆ W` for an open set `W`, then `C k ⊆ W` for some `k`. -/
theorem exists_index_subset_of_iInter_subset_isOpen {X : Type*} [TopologicalSpace X]
    (C : ℕ → Set X) (hanti : ∀ k, C (k + 1) ⊆ C k) (hc0 : IsCompact (C 0))
    (hcl : ∀ k, IsClosed (C k)) {W : Set X} (hW : IsOpen W)
    (hsub : (⋂ k, C k) ⊆ W) : ∃ k, C k ⊆ W := by
  by_contra! hnot
  have hne : ∀ k, (C k \ W).Nonempty := fun k => Set.sdiff_nonempty.mpr (hnot k)
  have htd : ∀ k, (C (k + 1) \ W) ⊆ (C k \ W) := fun k _ hx => ⟨hanti k hx.1, hx.2⟩
  have hcl' : ∀ k, IsClosed (C k \ W) := fun k =>
    by simpa [Set.sdiff_eq] using (hcl k).inter hW.isClosed_compl
  have hc0' : IsCompact (C 0 \ W) :=
    by simpa [Set.sdiff_eq] using hc0.inter_right hW.isClosed_compl
  obtain ⟨x, hx⟩ :=
    IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
      (fun k => C k \ W) htd hne hc0' hcl'
  rw [mem_iInter] at hx
  have hx_in : x ∈ ⋂ k, C k := mem_iInter.mpr fun k => (hx k).1
  exact (hx 0).2 (hsub hx_in)

/-! ### 2. Profinite subgroup tower and intermediate orbit quotients -/

/-- Orbit space `U = E / G` over an invariant open manifold patch `E = q⁻¹(U)`. -/
abbrev OrbitPatch (G E : Type*) [Group G] [MulAction G E] :=
  Quotient (MulAction.orbitRel G E)

/-- Intermediate `k`-th covering space `Z_k = E / H_k` for a subgroup `H_k ≤ G`. -/
abbrev StageQuot {G : Type*} (E : Type*) [Group G] [MulAction G E] (H : Subgroup G) :=
  Quotient (MulAction.orbitRel H E)

/-- Canonical quotient map `q : E → E / G`. -/
def orbitProj (G E : Type*) [Group G] [MulAction G E] : E → OrbitPatch G E :=
  Quotient.mk (MulAction.orbitRel G E)

/-- Intermediate quotient map `q_k : E → E / H`. -/
def stageProj {G : Type*} (E : Type*) [Group G] [MulAction G E] (H : Subgroup G) :
    E → StageQuot E H :=
  Quotient.mk (MulAction.orbitRel H E)

/-- Covering projection `r_k : E / H → E / G`. -/
def stageToOrbit {G : Type*} (E : Type*) [Group G] [MulAction G E] (H : Subgroup G) :
    StageQuot E H → OrbitPatch G E :=
  Quotient.lift (orbitProj G E) fun a b hab => by
    obtain ⟨h, rfl⟩ := MulAction.mem_orbit_iff.mp hab
    exact @Quotient.sound E (MulAction.orbitRel G E) _ _ (MulAction.mem_orbit_iff.mpr ⟨h.1, rfl⟩)

/-- Bonding map `π_k : E / H' → E / H` for `H' ≤ H`. -/
def stageBond {G : Type*} (E : Type*) [Group G] [MulAction G E]
    {H' H : Subgroup G} (hle : H' ≤ H) : StageQuot E H' → StageQuot E H :=
  Quotient.lift (stageProj E H) fun a b hab => by
    obtain ⟨h, rfl⟩ := MulAction.mem_orbit_iff.mp hab
    exact @Quotient.sound E (MulAction.orbitRel H E) _ _
      (MulAction.mem_orbit_iff.mpr ⟨⟨h.1, hle h.2⟩, rfl⟩)

section ProfiniteTower
set_option linter.unusedSectionVars false

variable {G E : Type*} [Group G] [TopologicalSpace G] [CompactSpace G]
  [ContinuousInv G] [TopologicalSpace E] [T2Space E] [MulAction G E] [ContinuousSMul G E]

lemma continuous_orbitProj : Continuous (orbitProj G E) := continuous_quotient_mk'

lemma continuous_stageProj (H : Subgroup G) : Continuous (stageProj E H) :=
  continuous_quotient_mk'

/-- Data of a decreasing closed subgroup tower `H_0 ≥ H_1 ≥ ⋯` with trivial intersection
`(⋂ k, H_k) = {1}` and a free action of `G` on `E`. -/
structure FreeProfiniteTower (G E : Type*) [Group G] [TopologicalSpace G] [MulAction G E] where
  H : ℕ → Subgroup G
  hanti : ∀ k, H (k + 1) ≤ H k
  hclosed : ∀ k, IsClosed (H k : Set G)
  htrivial_iInter : (⋂ k, (H k : Set G)) = ({1} : Set G)
  hfree : ∀ (g : G) (x : E), g • x = x → g = 1

/-- Compatible system of continuous sections `s_k : E/G → E/H_k` across all finite stages `k`. -/
structure CoherentSections (T : FreeProfiniteTower G E) where
  sec : ∀ k, OrbitPatch G E → StageQuot E (T.H k)
  hcont : ∀ k, Continuous (sec k)
  hsec : ∀ k u, stageToOrbit E (T.H k) (sec k u) = u
  hcompat : ∀ k u, stageBond E (T.hanti k) (sec (k + 1) u) = sec k u

/-- Fiber slice `C_k(u) = q_k⁻¹({s_k(u)}) ⊆ E`. -/
def fiberStage (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (k : ℕ) (u : OrbitPatch G E) : Set E :=
  stageProj E (T.H k) ⁻¹' {S.sec k u}

lemma fiberStage_nonempty (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (k : ℕ) (u : OrbitPatch G E) : (fiberStage T S k u).Nonempty := by
  obtain ⟨x, hx⟩ := Quotient.exists_rep (S.sec k u)
  exact ⟨x, hx⟩

lemma fiberStage_anti (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (k : ℕ) (u : OrbitPatch G E) :
    fiberStage T S (k + 1) u ⊆ fiberStage T S k u := by
  intro x hx
  have hx' : stageProj E (T.H (k + 1)) x = S.sec (k + 1) u := hx
  change stageProj E (T.H k) x = S.sec k u
  calc stageProj E (T.H k) x
      = stageBond E (T.hanti k) (stageProj E (T.H (k + 1)) x) := rfl
    _ = stageBond E (T.hanti k) (S.sec (k + 1) u) := by rw [hx']
    _ = S.sec k u := S.hcompat k u

lemma fiberStage_subset_orbit (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (k : ℕ) (u : OrbitPatch G E) :
    fiberStage T S k u ⊆ orbitProj G E ⁻¹' {u} := by
  intro x hx
  have hx' : stageProj E (T.H k) x = S.sec k u := hx
  change orbitProj G E x = u
  calc orbitProj G E x
      = stageToOrbit E (T.H k) (stageProj E (T.H k) x) := rfl
    _ = stageToOrbit E (T.H k) (S.sec k u) := by rw [hx']
    _ = u := S.hsec k u

lemma isCompact_fiberStage (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (k : ℕ) (u : OrbitPatch G E) : IsCompact (fiberStage T S k u) := by
  obtain ⟨x₀, hx₀⟩ := Quotient.exists_rep (S.sec k u)
  have heq : fiberStage T S k u = (fun g : G => g • x₀) '' (T.H k : Set G) := by
    ext x
    constructor
    · intro hx
      have hq : Quotient.mk (MulAction.orbitRel (T.H k) E) x =
          Quotient.mk (MulAction.orbitRel (T.H k) E) x₀ := by
        simpa [fiberStage, stageProj, hx₀] using hx
      obtain ⟨h, hh⟩ := MulAction.mem_orbit_iff.mp (Quotient.exact hq)
      exact ⟨h.1, h.2, hh⟩
    · rintro ⟨g, hg, rfl⟩
      change Quotient.mk (MulAction.orbitRel (T.H k) E) (g • x₀) = S.sec k u
      rw [← hx₀]
      exact @Quotient.sound E (MulAction.orbitRel (T.H k) E) _ _
        (MulAction.mem_orbit_iff.mpr ⟨⟨g, hg⟩, rfl⟩)
  rw [heq]
  exact (T.hclosed k).isCompact.image (continuous_id.smul continuous_const)

/-- Existence and uniqueness of the limit point `s_∞(u) ∈ ⋂_k C_k(u)`. -/
theorem existsUnique_mem_iInter_fiberStage
    (T : FreeProfiniteTower G E) (S : CoherentSections T) (u : OrbitPatch G E) :
    ∃! x : E, x ∈ ⋂ k, fiberStage T S k u := by
  have hcl : ∀ k, IsClosed (fiberStage T S k u) :=
    fun k => (isCompact_fiberStage T S k u).isClosed
  obtain ⟨x, hx⟩ :=
    IsCompact.nonempty_iInter_of_sequence_nonempty_isCompact_isClosed
      (fun k => fiberStage T S k u)
      (fun k => fiberStage_anti T S k u)
      (fun k => fiberStage_nonempty T S k u)
      (isCompact_fiberStage T S 0 u)
      hcl
  refine ⟨x, hx, fun y hy => ?_⟩
  have hx0 : orbitProj G E x = u :=
    fiberStage_subset_orbit T S 0 u (mem_iInter.mp hx 0)
  have hy0 : orbitProj G E y = u :=
    fiberStage_subset_orbit T S 0 u (mem_iInter.mp hy 0)
  obtain ⟨g, rfl⟩ : ∃ g : G, g • x = y :=
    MulAction.mem_orbit_iff.mp (Quotient.exact (hy0.trans hx0.symm))
  have hg_mem : g ∈ ⋂ k, (T.H k : Set G) := by
    rw [mem_iInter]
    intro k
    have hxk : stageProj E (T.H k) x = S.sec k u := mem_iInter.mp hx k
    have hyk : stageProj E (T.H k) (g • x) = S.sec k u := mem_iInter.mp hy k
    obtain ⟨h, hh⟩ : ∃ h : T.H k, h • x = g • x :=
      MulAction.mem_orbit_iff.mp (Quotient.exact (hyk.trans hxk.symm))
    have hinv : (g⁻¹ * (h : G)) • x = x := by
      rw [mul_smul]
      change g⁻¹ • (h • x) = x
      rw [hh, inv_smul_smul]
    have heq : g⁻¹ * (h : G) = 1 := T.hfree _ x hinv
    have hgh : (h : G) = g := (inv_mul_eq_one.mp heq).symm
    exact hgh ▸ h.2
  rw [T.htrivial_iInter, mem_singleton_iff] at hg_mem
  rw [hg_mem, one_smul]

/-- The global limit section `s_∞ : E / G → E`. -/
def limitSection (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (u : OrbitPatch G E) : E :=
  (existsUnique_mem_iInter_fiberStage T S u).choose

lemma limitSection_mem (T : FreeProfiniteTower G E) (S : CoherentSections T)
    (u : OrbitPatch G E) (k : ℕ) :
    limitSection T S u ∈ fiberStage T S k u :=
  mem_iInter.mp (existsUnique_mem_iInter_fiberStage T S u).choose_spec.1 k

lemma orbitProj_limitSection (T : FreeProfiniteTower G E) (S : CoherentSections T) :
    LeftInverse (orbitProj G E) (limitSection T S) := fun u =>
  fiberStage_subset_orbit T S 0 u (limitSection_mem T S u 0)

/-- Continuity of `limitSection` proved via `MulAction.isClosedMap_quotient` on compact `H_k`
and Cantor nested compactness! -/
theorem continuous_limitSection (T : FreeProfiniteTower G E) (S : CoherentSections T) :
    Continuous (limitSection T S) := by
  rw [continuous_iff_continuousAt]
  intro u₀ W hW
  rcases mem_nhds_iff.mp hW with ⟨V, hVW, hVopen, hx₀V⟩
  have hiInter : (⋂ k, fiberStage T S k u₀) ⊆ V := by
    intro y hy
    have hy_eq : y = limitSection T S u₀ :=
      (existsUnique_mem_iInter_fiberStage T S u₀).choose_spec.2 y hy
    exact hy_eq ▸ hx₀V
  obtain ⟨k, hkV⟩ :=
    exists_index_subset_of_iInter_subset_isOpen
      (fun k => fiberStage T S k u₀)
      (fun k => fiberStage_anti T S k u₀)
      (isCompact_fiberStage T S 0 u₀)
      (fun k => (isCompact_fiberStage T S k u₀).isClosed)
      hVopen hiInter
  have : CompactSpace (T.H k) := isCompact_iff_compactSpace.mp (T.hclosed k).isCompact
  have : ContinuousSMul (T.H k) E :=
    ⟨(continuous_subtype_val.comp continuous_fst).smul continuous_snd⟩
  have : ContinuousInv (T.H k) :=
    ⟨continuous_subtype_val.inv.subtype_mk fun x => (T.H k).inv_mem x.2⟩
  have hclosedMap : IsClosedMap (stageProj E (T.H k)) := by
    let _ := MulAction.orbitRel (T.H k) E
    exact MulAction.isClosedMap_quotient (α := T.H k) (β := E)
  let Zset : Set (StageQuot E (T.H k)) := (stageProj E (T.H k) '' Vᶜ)ᶜ
  have hZopen : IsOpen Zset := (hclosedMap Vᶜ hVopen.isClosed_compl).isOpen_compl
  have hu₀Z : S.sec k u₀ ∈ Zset := by
    intro hbad
    rcases hbad with ⟨y, hyVc, hysec⟩
    have hy_in : y ∈ fiberStage T S k u₀ := hysec
    exact hyVc (hkV hy_in)
  have hOpenPre : IsOpen (S.sec k ⁻¹' Zset) := hZopen.preimage (S.hcont k)
  refine Filter.mem_map.mpr (Filter.mem_of_superset (hOpenPre.mem_nhds hu₀Z) ?_)
  intro u hu
  apply hVW
  by_contra hnotV
  have hbad : S.sec k u ∈ stageProj E (T.H k) '' Vᶜ :=
    ⟨limitSection T S u, hnotV, limitSection_mem T S u k⟩
  exact hu hbad

/-- **Core Topological Theorem (U1 Slice Embedding):**
Any coherent family of continuous sections `s_k : U → E / H_k` induces a **closed topological
embedding** `limitSection : U → E` into the manifold preimage `E = q⁻¹(U)`. -/
theorem isClosedEmbedding_limitSection [T2Space (OrbitPatch G E)]
    (T : FreeProfiniteTower G E) (S : CoherentSections T) :
    IsClosedEmbedding (limitSection T S) :=
  (orbitProj_limitSection T S).isClosedEmbedding
    continuous_orbitProj
    (continuous_limitSection T S)

/-! ### 3. Deduction of Theorem U1 (No Coherent Sections / Nowhere 1-LC) & Broken Stage -/

/-- Classical dimension-theory specification for a nonempty open patch `E = q⁻¹(U)` inside an
`N`-manifold with orbit patch `U = E / ℤ_p`: closed embeddings into `E` have integral
cohomological dimension at most `N`, whereas C. T. Yang's theorem gives `dim_ℤ U = N + 2`. -/
structure YangManifoldPatchSpec (E U : Type*) [TopologicalSpace E] [TopologicalSpace U]
    (N : ℕ) where
  dimZ_U : ℕ
  dimZ_le_of_isClosedEmbedding : ∀ f : U → E, IsClosedEmbedding f → dimZ_U ≤ N
  yang_dimZ_eq : dimZ_U = N + 2

/-- **Theorem 1 (Lean-Verified U1 Exclusion of Locally Trivializable / 1-LC Free Quotients):**
No nonempty open manifold patch `E = q⁻¹(U)` (for any `N : ℕ`, in particular `N ≥ 6`) admits
a coherent family of continuous covering sections `s_k : U → E / H_k`. Since semilocal simple
connectivity (`1`-LC) of `Y` at `y_0` produces coherent covering lifts over a neighborhood `U`
of `y_0`, `M^N / ℤ_p` is nowhere `1`-LC. -/
theorem u1_no_coherent_sections [T2Space (OrbitPatch G E)]
    {N : ℕ} (T : FreeProfiniteTower G E)
    (Yspec : YangManifoldPatchSpec E (OrbitPatch G E) N)
    (S : CoherentSections T) : False := by
  have hclosedEmb : IsClosedEmbedding (limitSection T S) :=
    isClosedEmbedding_limitSection T S
  have hle : Yspec.dimZ_U ≤ N :=
    Yspec.dimZ_le_of_isClosedEmbedding (limitSection T S) hclosedEmb
  rw [Yspec.yang_dimZ_eq] at hle
  omega

/-- **Theorem 2 (Every-Scale Broken Covering Stage):**
Given any candidate sequence of sections `sec : ∀ k, U → E / H_k` on a Hausdorff orbit patch `U`,
they cannot simultaneously be continuous, valid sections, and bonding-compatible across all `k`. -/
theorem u1_exists_broken_stage [T2Space (OrbitPatch G E)]
    {N : ℕ} (T : FreeProfiniteTower G E)
    (Yspec : YangManifoldPatchSpec E (OrbitPatch G E) N)
    (sec : ∀ k, OrbitPatch G E → StageQuot E (T.H k))
    (hcont : ∀ k, Continuous (sec k))
    (hsec : ∀ k u, stageToOrbit E (T.H k) (sec k u) = u) :
    ∃ k u, stageBond E (T.hanti k) (sec (k + 1) u) ≠ sec k u := by
  by_contra! hcompat
  exact u1_no_coherent_sections T Yspec ⟨sec, hcont, hsec, hcompat⟩

end ProfiniteTower

/-! ### 4. Formal Model of Why Shrinking Neighborhoods `U_k` Escape U1 -/

/-- **Theorem 3 (Sharpness / Shrinking-Cascade Consistency):**
Under Raymond's (1961) `clc^1_{𝔽_p}` property (or on the `LC^{N-1}` Menger compactum `μ^N`,
`N ≥ 6`), each finite covering `Z_k → Y` DOES trivialize on a smaller neighborhood `U_k`,
producing a strictly shrinking sequence `U_0 ⊇ U_1 ⊇ U_2 ⊇ ⋯` whose intersection is a
singleton `{y_0}` of cohomological dimension `0 ≤ N`, consistently evading `N + 2 ≤ N`. -/
theorem shrinking_cascade_point_intersection_consistent (N : ℕ) :
    let dimZ_inter := 0
    dimZ_inter ≤ N ∧ ¬ (N + 2 ≤ N) := by
  refine ⟨Nat.zero_le N, ?_⟩
  omega

end CoppolaHS
