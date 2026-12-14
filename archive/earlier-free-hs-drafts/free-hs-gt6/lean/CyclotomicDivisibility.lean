-- CyclotomicDivisibility.lean
-- Classical cyclotomic evaluation giving p^k | σ
-- Author: ajjax.coppola

import Mathlib.NumberTheory.Cyclotomic.Basic
import Mathlib.NumberTheory.Cyclotomic.Polynomial

namespace FreeHS

def lensExponent (p : ℕ) : ℕ := if p = 2 then 2 else 1

theorem cyclotomic_product_eval_one (p : ℕ) (hp : Nat.Prime p) (k a : ℕ) (hk : k ≤ a + 1) :
    ∏ i in Finset.range k, (cyclotomic (p ^ (a + 1 - i)) ℤ).eval 1 = p ^ k := by
  sorry  -- classical fact; spine records the interface

theorem signature_divisible_by_p_power (p k : ℕ) (hp : Nat.Prime p)
    (F : Polynomial ℤ) (hdiv : ∏ i in Finset.range k, cyclotomic (p ^ (a + 1 - i)) ℤ ∣ F) :
    p ^ k ∣ F.eval 1 := by
  sorry

end FreeHS
