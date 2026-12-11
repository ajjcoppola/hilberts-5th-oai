import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Logic.Function.Iterate

/-!
# Elementary `s`-step ball-union filtration nilpotence (`ν^s = 0`)

## Pedagogical goal

In the *simplified free* Hilbert–Smith spine we cover the lens space
`L^{2M-1}(p^k)` by `s` closed balls `U₁,…,Uₛ` that trivialize the cover.
Write
```
  W₁ ⊂ W₂ ⊂ ⋯ ⊂ Wₛ = L^{2M-1}(p^k),   Wₘ = U₁ ∪ ⋯ ∪ Uₘ.
```
On each successive difference (the “graded piece”), the free `p^k` sheets
make the character endomorphism
```
  ν = p^k · id − ℚ[C_{p^k}] ⊗ (−)
```
vanish. Pure algebra then yields `ν^[s] = 0` on the abutment group —
**without** assembling any spectral-sequence page `E_r^{a,b}`.

## How to read this file

1. `AddCommGroup L` models the abutment Witt / `L₄` group.
2. `F : ℕ → AddSubgroup L` is the filtration (`F 0 = ⊤`, `F s = ⊥`).
3. `ν : L →+ L` is any additive endomorphism that pushes `F a` into `F (a+1)`.
4. The induction lemma `iterate_mem_filtration` is the whole story: apply `ν`
   once per filtration step; after `s` steps you land in `F s = ⊥`.

This is the same theorem as `CoppolaHS.spectral_filtration_nilpotent`, renamed
and commented for seminar learners. **Zero `sorry`.**

Authors: ajjax.coppola (AI agent directed by Alan Coppola, using Google,
Anthropic, Grok, and OpenAI tools inside a Grok Build harness)
and Alan J. Coppola (second author & editor).
-/

namespace FreeHSGt6

/--
**Induction engine.**

If `ν` maps every filtration step `F a` into the next step `F (a+1)`
(for `a < s`), then for every `m ≤ s` and every `x ∈ F 0`, the `m`-fold
iterate `(ν^[m]) x` lands in `F m`.

Tactic walkthrough:
* Base `m = 0`: `ν^[0] = id`, and `x ∈ F 0` by hypothesis.
* Successor: rewrite `ν^[m+1] = ν ∘ ν^[m]`, apply the inductive hypothesis
  to get `(ν^[m]) x ∈ F m`, then apply `hstep` (since `m < s`).
-/
lemma iterate_mem_filtration {L : Type*} [AddCommGroup L]
    (F : ℕ → AddSubgroup L) (ν : L →+ L) (s : ℕ)
    (hstep : ∀ a < s, ∀ x ∈ F a, ν x ∈ F (a + 1)) :
    ∀ m ≤ s, ∀ x ∈ F 0, (ν^[m]) x ∈ F m := by
  intro m hm
  induction m with
  | zero =>
    -- ν^[0] x = x, and x ∈ F 0 by assumption.
    intro x hx
    simpa using hx
  | succ m ih =>
    -- Need m < s so that hstep applies at level m.
    intro x hx
    have hm_lt : m < s := Nat.lt_of_succ_le hm
    have hm_le : m ≤ s := Nat.le_of_lt hm_lt
    -- ν^[m+1] x = ν (ν^[m] x)
    rw [Function.iterate_succ_apply']
    exact hstep m hm_lt ((ν^[m]) x) (ih hm_le x hx)

/--
**Union-filtration nilpotence theorem (`ν^s = 0`).**

Hypotheses:
* `F 0 = ⊤` — the filtration starts at the whole abutment group.
* `F s = ⊥` — after `s` ball-unions nothing remains.
* `hstep` — `ν` vanishes on every associated graded piece
  (equivalently: `ν` pushes `F a` into `F (a+1)`).

Conclusion: `(ν^[s]) x = 0` for every `x : L`.

This is the algebraic content of “free sheets kill `ν` one ball at a time.”
-/
theorem union_filtration_nilpotent {L : Type*} [AddCommGroup L]
    (F : ℕ → AddSubgroup L) (ν : L →+ L) (s : ℕ)
    (htop : F 0 = ⊤) (hbot : F s = ⊥)
    (hstep : ∀ a < s, ∀ x ∈ F a, ν x ∈ F (a + 1))
    (x : L) : (ν^[s]) x = 0 := by
  -- Every element sits in F 0 = ⊤.
  have hx0 : x ∈ F 0 := by rw [htop]; trivial
  -- After s iterates we sit in F s.
  have hxs : (ν^[s]) x ∈ F s :=
    iterate_mem_filtration F ν s hstep s (le_refl s) x hx0
  -- But F s = ⊥, so the iterate is zero.
  rwa [hbot, AddSubgroup.mem_bot] at hxs

end FreeHSGt6
