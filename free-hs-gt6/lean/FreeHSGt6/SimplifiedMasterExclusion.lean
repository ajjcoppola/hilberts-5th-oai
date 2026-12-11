import FreeHSGt6.CyclotomicDivisibility
import FreeHSGt6.FiniteFiltrationNilpotence
import FreeHSGt6.FreeLagrangianSignature2
import Mathlib.Data.Nat.Prime.Basic

/-!
# Simplified master exclusion: free `ℤ_p`-actions on manifolds (`N ≥ 6`)

## Pedagogical goal

Assemble the three elementary pieces into the contradiction
```
  p^k ∣ F(1) = 2
```
at the minimal lens exponent `k = lensExponent p` (`k = 1` for odd primes,
`k = 2` for `p = 2`).

## Architecture (what is proved vs. what is an interface)

**Proved here (0 sorry):**
* `lensExponent` choice and `¬ (p^k ∣ 2)`.
* Cyclotomic product divisibility ⇒ `p^k ∣ F(1)` (from `CyclotomicDivisibility`).
* Collision `no_free_padic_manifold_action_of_tail`.

**Interface kept explicit (classical / geometric input):**
* `SimplifiedPoincareTailSpec` — records `F(1) = 2` and cyclotomic divisibility
  of `F`. This is the pedagogical twin of
  `CoppolaHS.SingleLensPoincareTailSpec`, and the exact bridge point to
  Alex Dabrowski’s `HSFormal` / `tail_signatures_expanded.pdf`.
  Shrinking meshes `ηᵢ ↓ 0` and the scale-`0⁺` germ live *inside* this
  interface; they are not deleted by the free-case simplification.

**Also available (not re-proved here):**
* Union-filtration nilpotence `ν^s = 0` (`FiniteFiltrationNilpotence`).
* Free `4 × 2` Lagrangian algebra (`FreeLagrangianSignature2`).

Authors: ajjax.coppola (AI agent directed by Alan Coppola) and Alan J. Coppola.
-/

noncomputable section

namespace FreeHSGt6

open Polynomial

/-- Choose `k = 2` when `p = 2` and `k = 1` when `p ≥ 3`. -/
def lensExponent (p : ℕ) : ℕ := if p = 2 then 2 else 1

theorem two_lt_prime_pow_lensExponent {p : ℕ} (hp : p.Prime) :
    (2 : ℤ) < (p : ℤ) ^ (lensExponent p) := by
  unfold lensExponent
  split_ifs with hp2
  · subst hp2; norm_num
  · have hge2 : 2 ≤ p := hp.two_le
    have hgt2 : 2 < p := lt_of_le_of_ne hge2 (Ne.symm hp2)
    simpa using (Int.ofNat_lt.mpr hgt2)

/-- No prime power `p^(lensExponent p)` can divide the free-Lagrangian signature `+2`. -/
theorem not_prime_pow_lensExponent_dvd_two {p : ℕ} (hp : p.Prime) :
    ¬ (((p : ℤ) ^ (lensExponent p)) ∣ (2 : ℤ)) := by
  intro hdvd
  have hlt : |(2 : ℤ)| < (p : ℤ) ^ (lensExponent p) := by
    have h2 : |(2 : ℤ)| = 2 := by norm_num
    rw [h2]
    exact two_lt_prime_pow_lensExponent hp
  have hzero : (2 : ℤ) = 0 :=
    abs_lt_pow_of_dvd_eq_zero p (lensExponent p) 2 hdvd hlt
  norm_num at hzero

/--
**Scale-`0⁺` germ / Poincaré-tail interface.**

Records the classical geometric inputs that the free-case simplification
does *not* erase: shrinking-mesh signature polynomials and cyclotomic
vanishing extracted from the union filtration.
-/
structure SimplifiedPoincareTailSpec (p : ℕ) where
  a : ℕ
  ha : lensExponent p ≤ a + 1
  /-- Equivariant signature multiplicity polynomial `F(t) ∈ ℤ[X]`. -/
  sigPoly : Polynomial ℤ
  /-- Ordinary signature `F(1) = +2` from free Lagrangian + `ℂP²` excision. -/
  eval_one_eq_two : sigPoly.eval 1 = 2
  /-- Vanishing at the `k` primitive roots yields cyclotomic product divisibility. -/
  cyclotomic_prod_dvd :
    (∏ i ∈ Finset.range (lensExponent p),
      Polynomial.cyclotomic (p ^ (a + 1 - i)) ℤ) ∣ sigPoly

/--
**Master exclusion theorem (simplified free spine).**

For every prime `p`, `SimplifiedPoincareTailSpec p` yields `False`.
-/
theorem no_free_padic_manifold_action_of_tail
    {p : ℕ} (hp : p.Prime) (spec : SimplifiedPoincareTailSpec p) : False := by
  have hdvd : ((p : ℤ) ^ (lensExponent p)) ∣ spec.sigPoly.eval 1 :=
    pow_prime_dvd_eval_one_of_cyclotomic_tower p spec.a (lensExponent p) hp spec.ha
      spec.sigPoly spec.cyclotomic_prod_dvd
  rw [spec.eval_one_eq_two] at hdvd
  exact not_prime_pow_lensExponent_dvd_two hp hdvd

end FreeHSGt6
