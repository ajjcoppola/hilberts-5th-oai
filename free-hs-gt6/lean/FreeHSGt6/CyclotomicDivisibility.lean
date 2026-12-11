import Mathlib.RingTheory.Polynomial.Cyclotomic.Roots
import Mathlib.RingTheory.Polynomial.Cyclotomic.Eval
import Mathlib.Data.Nat.Prime.Basic

/-!
# Cyclotomic divisibility of signatures (`p^k ∣ F(1)`)

## Pedagogical goal

After the union filtration kills characters, the ordinary signature of a
class extracted from the abutment appears as the constant evaluation
`F(1)` of a polynomial `F(t) ∈ ℤ[t]` that vanishes at every primitive
`p^{a+1-i}`-th root of unity for `0 ≤ i < k`. By the cyclotomic
minimal-polynomial property, the product
```
  ∏_{i < k} Φ_{p^{a+1-i}}(t)
```
divides `F(t)`. Evaluating at `t = 1` and using
`Φ_{p^{m}}(1) = p` yields `p^k ∣ F(1)`.

## How to read this file

* `eval_one_cyclotomic_tower_factor` — one factor evaluates to `p` at `1`.
* `eval_one_cyclotomic_prime_pow_tower` — the product of `k` factors is `p^k`.
* `pow_prime_dvd_eval_one_of_cyclotomic_tower` — divisibility descends to `F(1)`.
* `abs_lt_pow_of_dvd_eq_zero` — if `|σ| < p^k` and `p^k ∣ σ` then `σ = 0`
  (used later to kill signature `+2`).

Same arithmetic as `CoppolaHS.CyclotomicTower`, with seminar comments.
**Zero `sorry`.** Identical Mathlib pin `1a547d8`.

Authors: ajjax.coppola (AI agent directed by Alan Coppola) and Alan J. Coppola.
-/

noncomputable section

namespace FreeHSGt6

open Polynomial

/-- Each cyclotomic factor in the `p`-power tower evaluates to `p` at `1`. -/
theorem eval_one_cyclotomic_tower_factor
    (p a i : ℕ) (hp : p.Prime) (hi : i ≤ a) :
    (cyclotomic (p ^ (a + 1 - i)) ℤ).eval 1 = (p : ℤ) := by
  -- Mathlib needs `Fact p.Prime` for the prime-power evaluation lemma.
  let : Fact p.Prime := ⟨hp⟩
  -- Rewrite the exponent `a+1-i` as `(a-i)+1` so the library lemma applies.
  have heq : a + 1 - i = (a - i) + 1 := by
    rw [Nat.add_comm a 1, Nat.add_sub_assoc hi, Nat.add_comm]
  rw [heq]
  exact eval_one_cyclotomic_prime_pow (a - i)

/-- Product of `k` prime-power cyclotomics evaluates to `p^k` at `1`. -/
theorem eval_one_cyclotomic_prime_pow_tower
    (p a k : ℕ) (hp : p.Prime) (hak : k ≤ a + 1) :
    (∏ i ∈ Finset.range k, cyclotomic (p ^ (a + 1 - i)) ℤ).eval 1 =
      (p : ℤ) ^ k := by
  let : Fact p.Prime := ⟨hp⟩
  rw [eval_prod]
  -- Every factor contributes a factor of `p`.
  have hconst : ∀ i ∈ Finset.range k,
      (cyclotomic (p ^ (a + 1 - i)) ℤ).eval 1 = (p : ℤ) := by
    intro i hi
    have hi' : i < k := Finset.mem_range.mp hi
    have hi_le_a : i ≤ a := Nat.lt_succ_iff.mp (lt_of_lt_of_le hi' hak)
    exact eval_one_cyclotomic_tower_factor p a i hp hi_le_a
  convert Finset.prod_const (s := Finset.range k) (b := (p : ℤ)) using 1
  · exact Finset.prod_congr rfl hconst
  · simp [Finset.card_range]

/--
**Cyclotomic divisibility theorem.**

If the product of `k` tower cyclotomics divides `F`, then `p^k ∣ F(1)`.
-/
theorem pow_prime_dvd_eval_one_of_cyclotomic_tower
    (p a k : ℕ) (hp : p.Prime) (hak : k ≤ a + 1)
    (F : ℤ[X])
    (hprod : (∏ i ∈ Finset.range k, cyclotomic (p ^ (a + 1 - i)) ℤ) ∣ F) :
    ((p : ℤ) ^ k) ∣ F.eval 1 := by
  obtain ⟨Q, hQ⟩ := hprod
  rw [hQ, eval_mul, eval_one_cyclotomic_prime_pow_tower p a k hp hak]
  exact dvd_mul_right _ _

/-- If `p^k ∣ σ` and `|σ| < p^k` then `σ = 0`. -/
theorem abs_lt_pow_of_dvd_eq_zero
    (p k : ℕ) (σ : ℤ)
    (hdvd : ((p : ℤ) ^ k) ∣ σ) (hlt : |σ| < (p : ℤ) ^ k) : σ = 0 := by
  obtain ⟨m, hm⟩ := hdvd
  subst hm
  by_cases hm0 : m = 0
  · simp [hm0]
  · have hp0 : 0 ≤ (p : ℤ) := Nat.cast_nonneg _
    have hle : (p : ℤ) ^ k ≤ |(p : ℤ) ^ k * m| := by
      rw [abs_mul, abs_pow, abs_of_nonneg hp0]
      exact le_mul_of_one_le_right (pow_nonneg hp0 _) (Int.one_le_abs hm0)
    exact (not_le_of_gt hlt hle).elim

end FreeHSGt6
