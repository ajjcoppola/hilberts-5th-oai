import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Logic.Function.Iterate

/-!
# Čech–Mayer–Vietoris Spectral Sequence Filtration Nilpotence (`ν^s = 0`)

Formalizes Theorem 5.2 of `papers/free-rn-geometric-hs/main.tex`:
Given an abelian group `L` (modeling `L_4(A_G(T_k))`), a finite `s`-step abutment filtration
`L = F 0 ≥ F 1 ≥ ⋯ ≥ F s = ⊥`, and an additive endomorphism `ν : L →+ L` (modeling
`p^k id - τ_k ⊗ (-)`) that vanishes on every associated graded quotient `E_∞^a = F a / F (a + 1)`
(equivalently `∀ a < s, ∀ x ∈ F a, ν x ∈ F (a + 1)`), the `s`-th iterate `ν^[s]` is identically
zero on `L`.

Authors: ajjax.coppola (AI agent directed by Alan Coppola, using Google, Anthropic, Grok,
and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor).
-/

namespace CoppolaHS

/-- Auxiliary induction: if `ν` maps `F a` into `F (a + 1)` for all `a < s`, then for every
`m ≤ s` and `x ∈ F 0`, the `m`-th iterate `(ν^[m]) x` lies in `F m`. -/
lemma iterate_mem_filtration {L : Type*} [AddCommGroup L]
    (F : ℕ → AddSubgroup L) (ν : L →+ L) (s : ℕ)
    (hstep : ∀ a < s, ∀ x ∈ F a, ν x ∈ F (a + 1)) :
    ∀ m ≤ s, ∀ x ∈ F 0, (ν^[m]) x ∈ F m := by
  intro m hm
  induction m with
  | zero =>
    intro x hx
    simpa using hx
  | succ m ih =>
    intro x hx
    have hm_lt : m < s := Nat.lt_of_succ_le hm
    have hm_le : m ≤ s := Nat.le_of_lt hm_lt
    rw [Function.iterate_succ_apply']
    exact hstep m hm_lt ((ν^[m]) x) (ih hm_le x hx)

/-- **Spectral Sequence Filtration Nilpotence Theorem (`ν^s = 0`):**
If `F 0 = ⊤`, `F s = ⊥`, and `ν` vanishes on `F a / F (a + 1)` for `0 ≤ a < s`, then
`(ν^[s]) x = 0` for every `x : L`. -/
theorem spectral_filtration_nilpotent {L : Type*} [AddCommGroup L]
    (F : ℕ → AddSubgroup L) (ν : L →+ L) (s : ℕ)
    (htop : F 0 = ⊤) (hbot : F s = ⊥)
    (hstep : ∀ a < s, ∀ x ∈ F a, ν x ∈ F (a + 1))
    (x : L) : (ν^[s]) x = 0 := by
  have hx0 : x ∈ F 0 := by rw [htop]; trivial
  have hxs : (ν^[s]) x ∈ F s := iterate_mem_filtration F ν s hstep s (le_refl s) x hx0
  rwa [hbot, AddSubgroup.mem_bot] at hxs

end CoppolaHS
