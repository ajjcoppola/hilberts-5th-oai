import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Prod
import Mathlib.Tactic.Abel

/-!
# Karoubi-Free Reflection and the Explicit 4×2 Free-Module Lagrangian `ι`

This module formalizes Theorem U5 (`papers/fourier-haar-geometric-crux/`, Theorem 5.1) over an
arbitrary commutative ring `R` and arbitrary `R`-modules `M` (representing `C_free = C ⊗ R[G]`)
and `C` (representing the scalar base module), completely eliminating Karoubi idempotent
completion and Balmer–Schlichting splitting:

Given `u : M →ₗ[R] C`, `v : C →ₗ[R] M` with `u ∘ₗ v = id`, a symmetric bilinear pairing
`B : M → M → R` self-adjoint with respect to `E = v ∘ₗ u`, and `b₀ : C → C → R` satisfying
`∀ x w, B x (v w) = b₀ (u x) w` and nonsingularity of `B` and `b₀`, we define on the
four-block direct sum `M × M × C × C` the total symmetric pairing
`B_tot ((x₁, x₂, c₃, c₄), (y₁, y₂, d₃, d₄)) = B x₁ y₁ + B x₂ ((2 E - id) y₂) - b₀ c₃ d₃ - b₀ c₄ d₄`
and the explicit `4 × 2` free-module linear map
`iota (z, w) = (z, z - v (u z) + v w, u z, w)`.

We prove three kernel-checked theorems:
1. **`piLeft_comp_iota`**: `piLeft ∘ₗ iota = id` (strict direct-summand splitness on free modules).
2. **`B_tot_iota_zero`**: `B_tot (iota p) (iota q) = 0` for all `p, q` (exact isotropy).
3. **`mem_orthogonal_iff_mem_range_iota`**: `(∀ q, B_tot X (iota q) = 0) ↔ X ∈ LinearMap.range iota`
   (exact metabolic Lagrangian: `(im ι)^⊥ = im ι`).

Authors: ajjax.coppola (AI agent directed by Alan Coppola, using Google, Anthropic, Grok,
and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor).
-/

namespace CoppolaHS

section KaroubiFree

variable {R : Type*} [CommRing R]
variable {M C : Type*} [AddCommGroup M] [Module R M] [AddCommGroup C] [Module R C]

/-- Algebraic package of a split averaging projection `E = v ∘ u` compatible with symmetric
pairings `B` on `M` and `b₀` on `C`. -/
structure SplitReflectionData (R M C : Type*) [CommRing R]
    [AddCommGroup M] [Module R M] [AddCommGroup C] [Module R C] where
  u : M →ₗ[R] C
  v : C →ₗ[R] M
  huv : ∀ w : C, u (v w) = w
  B : M →ₗ[R] M →ₗ[R] R
  b₀ : C →ₗ[R] C →ₗ[R] R
  hB_symm : ∀ x y : M, B x y = B y x
  hb₀_symm : ∀ c d : C, b₀ c d = b₀ d c
  hBv : ∀ (x : M) (w : C), B x (v w) = b₀ (u x) w
  hB_nondeg : ∀ x : M, (∀ z : M, B x z = 0) → x = 0
  hb₀_nondeg : ∀ c : C, (∀ w : C, b₀ c w = 0) → c = 0

namespace SplitReflectionData

variable (D : SplitReflectionData R M C)

/-- The averaging projection `E = v ∘ₗ u : M →ₗ[R] M`. -/
def E : M →ₗ[R] M := D.v.comp D.u

/-- The self-adjoint reflection involution `J = 2 E - id : M →ₗ[R] M`. -/
def reflOp : M →ₗ[R] M := (2 : R) • D.E - LinearMap.id

lemma E_idempotent (z : M) : D.E (D.E z) = D.E z := by
  simp [E, D.huv]

lemma E_v (w : C) : D.E (D.v w) = D.v w := by
  simp [E, D.huv]

lemma u_sub_E (z : M) : D.u (z - D.E z) = 0 := by
  simp [E, D.huv]

lemma reflOp_v (w : C) : D.reflOp (D.v w) = D.v w := by
  change (2 : R) • D.E (D.v w) - D.v w = D.v w
  rw [D.E_v, two_smul, add_sub_cancel_right]

lemma reflOp_one_sub_E (z : M) : D.reflOp (z - D.E z) = -(z - D.E z) := by
  change (2 : R) • D.E (z - D.E z) - (z - D.E z) = -(z - D.E z)
  have hEz : D.E (z - D.E z) = 0 := by
    rw [map_sub, D.E_idempotent, sub_self]
  rw [hEz, smul_zero, zero_sub]

lemma B_E_self_adj (x y : M) : D.B x (D.E y) = D.B (D.E x) y := by
  calc D.B x (D.v (D.u y))
      = D.b₀ (D.u x) (D.u y) := D.hBv x (D.u y)
    _ = D.b₀ (D.u y) (D.u x) := D.hb₀_symm _ _
    _ = D.B y (D.v (D.u x)) := (D.hBv y (D.u x)).symm
    _ = D.B (D.v (D.u x)) y := D.hB_symm _ _

lemma b₀_eq_v_B_v (w₁ w₂ : C) : D.b₀ w₁ w₂ = D.B (D.v w₁) (D.v w₂) := by
  have := D.hBv (D.v w₁) w₂
  rw [D.huv] at this
  exact this.symm

lemma B_orthog_split (z₁ : M) (w₂ : C) : D.B (z₁ - D.E z₁) (D.v w₂) = 0 := by
  rw [D.hBv, D.u_sub_E, map_zero, LinearMap.zero_apply]

/-- Total bilinear form `diag(B, B ∘ (2E - 1), -b₀, -b₀)` on `M × M × C × C`. -/
def B_tot (X Y : M × M × C × C) : R :=
  D.B X.1 Y.1 + D.B X.2.1 (D.reflOp Y.2.1) - D.b₀ X.2.2.1 Y.2.2.1 - D.b₀ X.2.2.2 Y.2.2.2

/-- The explicit `4 × 2` free-module Lagrangian inclusion `ι : (M × C) →ₗ[R] (M × M × C × C)`. -/
def iota : (M × C) →ₗ[R] (M × M × C × C) where
  toFun p := (p.1, p.1 - D.E p.1 + D.v p.2, D.u p.1, p.2)
  map_add' p q := by
    refine Prod.ext rfl (Prod.ext ?_ (Prod.ext (map_add D.u p.1 q.1) rfl))
    simp [E]
    abel
  map_smul' r p := by
    refine Prod.ext rfl (Prod.ext ?_ (Prod.ext (map_smul D.u r p.1) rfl))
    simp [E, smul_sub, smul_add]

/-- Strict free-module left inverse `π_left : (M × M × C × C) →ₗ[R] (M × C)`. -/
def piLeft : (M × M × C × C) →ₗ[R] (M × C) where
  toFun X := (X.1, X.2.2.2)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- **Theorem 1 (Strict Splitness Without Karoubi Completion):** `π_left ∘ₗ ι = id`. -/
theorem piLeft_comp_iota : (piLeft (R := R) (M := M) (C := C)).comp D.iota = LinearMap.id := by
  apply LinearMap.ext
  rintro ⟨z, w⟩
  rfl

/-- **Theorem 2 (Exact Isotropy):** `ι(M × C)` is strictly isotropic under `B_tot`. -/
theorem B_tot_iota_zero (p q : M × C) : D.B_tot (D.iota p) (D.iota q) = 0 := by
  rcases p with ⟨z₁, w₁⟩
  rcases q with ⟨z₂, w₂⟩
  dsimp [B_tot, iota]
  have hrefl : D.reflOp (z₂ - D.E z₂ + D.v w₂) = -(z₂ - D.E z₂) + D.v w₂ := by
    rw [map_add, D.reflOp_one_sub_E, D.reflOp_v]
  rw [hrefl]
  -- Decompose `z₁ = (z₁ - E z₁) + E z₁` and `z₂ = (z₂ - E z₂) + E z₂` in the first term:
  have hz₁ : z₁ = (z₁ - D.E z₁) + D.v (D.u z₁) := by simp [E]
  have hz₂ : z₂ = (z₂ - D.E z₂) + D.v (D.u z₂) := by simp [E]
  have h1 : D.B z₁ z₂ =
      D.B (z₁ - D.E z₁) (z₂ - D.E z₂) + D.b₀ (D.u z₁) (D.u z₂) := by
    conv_lhs => rw [hz₁, hz₂]
    simp only [map_add, LinearMap.add_apply]
    have o1 : D.B (z₁ - D.E z₁) (D.v (D.u z₂)) = 0 := D.B_orthog_split z₁ (D.u z₂)
    have o2 : D.B (D.v (D.u z₁)) (z₂ - D.E z₂) = 0 := by
      rw [D.hB_symm]; exact D.B_orthog_split z₂ (D.u z₁)
    have e1 : D.B (D.v (D.u z₁)) (D.v (D.u z₂)) = D.b₀ (D.u z₁) (D.u z₂) :=
      (D.b₀_eq_v_B_v _ _).symm
    rw [o1, o2, e1]
    abel
  have h2 : D.B (z₁ - D.E z₁ + D.v w₁) (-(z₂ - D.E z₂) + D.v w₂) =
      -D.B (z₁ - D.E z₁) (z₂ - D.E z₂) + D.b₀ w₁ w₂ := by
    simp only [map_add, map_neg, LinearMap.add_apply]
    have o1 : D.B (z₁ - D.E z₁) (D.v w₂) = 0 := D.B_orthog_split z₁ w₂
    have o2 : D.B (D.v w₁) (z₂ - D.E z₂) = 0 := by
      rw [D.hB_symm]; exact D.B_orthog_split z₂ w₁
    have e2 : D.B (D.v w₁) (D.v w₂) = D.b₀ w₁ w₂ := (D.b₀_eq_v_B_v _ _).symm
    rw [o1, o2, e2]
    abel
  rw [h1, h2]
  abel

/-- **Theorem 3 (True Metabolic Lagrangian):** `(im ι)^⊥ = im ι`. -/
theorem mem_orthogonal_iff_mem_range_iota (X : M × M × C × C) :
    (∀ q : M × C, D.B_tot X (D.iota q) = 0) ↔ X ∈ Set.range D.iota := by
  constructor
  · intro horth
    rcases X with ⟨x₁, x₂, c₃, c₄⟩
    -- Step A: test against `(0, w)` to prove `c₄ = u x₂`.
    have hc₄ : D.u x₂ = c₄ := by
      apply sub_eq_zero.mp
      apply D.hb₀_nondeg (D.u x₂ - c₄)
      intro w
      have hw := horth (0, w)
      dsimp [B_tot, iota] at hw
      simp only [sub_zero, map_zero, zero_add, D.reflOp_v, D.hBv] at hw
      rw [map_sub, LinearMap.sub_apply]
      simpa using hw
    -- Step B: test against `(z, 0)` to prove `x₁ = (x₂ - E x₂) + v c₃`.
    have hx₁ : x₁ = (x₂ - D.E x₂) + D.v c₃ := by
      apply sub_eq_zero.mp
      apply D.hB_nondeg
      intro z
      have hz := horth (z, 0)
      dsimp [B_tot, iota] at hz
      simp only [map_zero, add_zero, D.reflOp_one_sub_E] at hz
      have term2 : D.B x₂ (-(z - D.E z)) = -D.B (x₂ - D.E x₂) z := by
        rw [map_neg, map_sub, D.B_E_self_adj, ← LinearMap.sub_apply, ← map_sub]
      have term3 : D.b₀ c₃ (D.u z) = D.B (D.v c₃) z := by
        rw [D.hb₀_symm, ← D.hBv, D.hB_symm]
      rw [term2, term3] at hz
      simp only [map_sub, map_add, LinearMap.sub_apply, LinearMap.add_apply] at hz ⊢
      have hlin : D.B x₁ z - (D.B x₂ z - D.B (D.E x₂) z + D.B (D.v c₃) z) =
          D.B x₁ z + -(D.B x₂ z - D.B (D.E x₂) z) - D.B (D.v c₃) z - 0 := by
        abel
      rw [hlin]
      exact hz
    -- Step C: verify `(x₁, x₂, c₃, c₄) = iota (x₁, c₄)`!
    refine ⟨(x₁, c₄), ?_⟩
    dsimp [iota]
    have hux₁ : D.u x₁ = c₃ := by
      rw [hx₁, map_add, D.u_sub_E, zero_add, D.huv]
    have hrow2 : x₁ - D.E x₁ + D.v c₄ = x₂ := by
      have hEx₁ : D.E x₁ = D.v c₃ := by
        change D.v (D.u x₁) = D.v c₃
        rw [hux₁]
      rw [hEx₁, hx₁]
      have hvc₄ : D.v c₄ = D.E x₂ := by
        change D.v c₄ = D.v (D.u x₂)
        rw [hc₄]
      rw [hvc₄]
      abel
    ext1
    · rfl
    · ext1
      · exact hrow2
      · ext1
        · exact hux₁
        · rfl
  · rintro ⟨p, rfl⟩ q
    exact D.B_tot_iota_zero p q

end SplitReflectionData

end KaroubiFree

end CoppolaHS
