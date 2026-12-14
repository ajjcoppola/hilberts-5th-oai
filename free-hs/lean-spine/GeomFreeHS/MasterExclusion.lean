import GeomFreeHS.CoveringTower
import GeomFreeHS.SheetPeeling
import GeomFreeHS.ThreeCylinderLagrangian
import GeomFreeHS.QiSubcoverFourier
import GeomFreeHS.ScaleZeroGerm

/-!
# GeomFreeHS.MasterExclusion

Assembles the arithmetic and algebraic verification skeleton corresponding to
**Theorem 1.1**, **Interface 7.1**, and **Theorem 7.2** of `arxiv/main.tex`.

**Honest scope:** This module does **not** formalize topological manifolds,
Edwards--Kirby isotopies, or controlled surgery. Instead, it isolates those
classical geometric inputs cleanly into the interface record
`GeomPoincareTailSpec p` and machine-checks the downstream arithmetic and
Fourier-periodicity contradiction (`GeomPoincareTailSpec p → False`).

1. `IsPrime`: elementary primality predicate (`p ≥ 2` and no nontrivial divisors).
2. `lensExponent p`: chooses `k = 1` for odd primes `p ≥ 3` and `k = 2` for `p = 2`
   (clearing the `p = 2` parity gate via `L^{2M-1}(4)` so `4 ∤ 2`).
3. `two_lt_pow_lensExponent` & `not_pow_lensExponent_dvd_two`: proves
   `¬ ((p ^ lensExponent p : Int) ∣ 2)` for every prime `p`.
4. `GeomPoincareTailSpec p`: explicit classical controlled-surgery interface
   packaging the shrinking-mesh stage forms `(V_i, b_i)` extracted over
   `L^{2M-1}(p^k)` for `i ≥ i₀`:
   * Macroscopic persistent signature germ `σ_i = +2` (degree-`1` `F_0` +
     three-cylinder reflection `ι` of `ThreeCylinderLagrangian.lean`);
   * Microscopic character-eigenspace signatures `m_i : Nat → Int` factoring
     through `Q_i` (`p^(a_i - k)`-periodic from `SheetPeeling.lean` +
     additivity of `Sign_{G_i}` + Fourier inversion).
5. `no_free_padic_manifold_action`: conditional exclusion — combines
   `QiSubcoverFourier.pow_prime_dvd_signature_of_Qi_restriction`,
   `ScaleZeroGerm.finite_stage_collision`, and `not_pow_lensExponent_dvd_two`
   to prove `GeomPoincareTailSpec p → False` for every prime `p`.

**Zero external dependencies. Zero `sorry`. Verified with `#print axioms`.**

Author: Alan J. Coppola (with AI assistance via Grok Build).
-/

namespace GeomFreeHS

/-- Elementary primality predicate (zero external imports). -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

/-- Minimal lens-space exponent `k(p)`:
* `k = 1` for odd primes `p ≥ 3` (`p > 2`, so `p ∤ 2`);
* `k = 2` for `p = 2` (`2² = 4 > 2`, so `4 ∤ 2`, clearing the even-prime parity gate). -/
def lensExponent (p : Nat) : Nat :=
  if p = 2 then 2 else 1

/-- For every prime `p` (indeed every `p ≥ 2`), `p ^ (lensExponent p) > 2`. -/
theorem two_lt_pow_lensExponent {p : Nat} (hp : 2 ≤ p) :
    2 < p ^ (lensExponent p) := by
  unfold lensExponent
  by_cases h2 : p = 2
  · subst h2; decide
  · simp [h2]
    omega

/-- **Parity-safe divisibility contradiction:** for every `p ≥ 2` (in particular
every prime `p`), `p^(lensExponent p)` never divides `2` in `ℤ`. -/
theorem not_pow_lensExponent_dvd_two {p : Nat} (hp : 2 ≤ p) :
    ¬ (((p ^ (lensExponent p) : Nat) : Int) ∣ (2 : Int)) := by
  intro hdvd
  rcases hdvd with ⟨q, hq⟩
  have hgt : 2 < p ^ (lensExponent p) := two_lt_pow_lensExponent hp
  have hpos : (2 : Int) < ((p ^ (lensExponent p) : Nat) : Int) := by omega
  -- Case split on `q ≤ 0` vs `q ≥ 1`
  by_cases hq1 : 1 ≤ q
  · have hmul : ((p ^ (lensExponent p) : Nat) : Int) * 1 ≤
                ((p ^ (lensExponent p) : Nat) : Int) * q :=
      Int.mul_le_mul_of_nonneg_left hq1 (by omega)
    omega
  · have hq0 : q ≤ 0 := by omega
    have hmul : ((p ^ (lensExponent p) : Nat) : Int) * q ≤
                ((p ^ (lensExponent p) : Nat) : Int) * 0 :=
      Int.mul_le_mul_of_nonneg_left hq0 (by omega)
    omega

/-- **Explicit Classical Controlled-Surgery Interface (`GeomPoincareTailSpec p`).**

This structure makes the formalization boundary completely transparent:
given a hypothetical continuous free `ℤ_p`-action on a connected Hausdorff
`N`-manifold (`N ≥ 6`), classical controlled surgery over the smooth lens space
`L^{2M-1}(p^k)` (`k = lensExponent p`) along shrinking triangulations `η_i ↓ 0`
extracts at each stage `i` a finite-dimensional rational symmetric `G_i`-form
`(V_i, b_i)` (`G_i = C_{p^{a_i}}`) with:
1. Integer character-eigenspace signatures `eigSig i : Nat → Int` summing to
   the ordinary signature `ordSig i`;
2. Beyond a finite resolution gate `i₀`, `ordSig i = +2` (macroscopic degree-`1`
   class + 3-cylinder reflection `ι`);
3. Beyond a finite stage `i₁`, `a_i ≥ k` and `eigSig i` is `p^(a_i - k)`-periodic
   (microscopic sheet-peeling `ν_k^s = 0` + discrete Fourier inversion on `G_i`). -/
structure GeomPoincareTailSpec (p : Nat) where
  /-- Stage exponent `a_i` of `G_i = H / K_i ≅ C_{p^{a_i}}`. -/
  stageExp : Nat → Nat
  /-- Integer signature `m_j ∈ ℤ` of the `j`-th character eigenspace at stage `i`. -/
  eigSig : Nat → Nat → Int
  /-- Ordinary signature `σ_i = ∑_{j=0}^{p^{a_i}-1} m_j`. -/
  ordSig : Nat → Int
  ordSig_eq_sum : ∀ i : Nat, ordSig i = intSum (eigSig i) 0 (p ^ (stageExp i))
  /-- Macroscopic persistent germ: `σ_i = +2` for all `i ≥ i₀` (degree-`1` `F_0` + `ι`). -/
  germ_sig_eq_two : GermEq ordSig (fun _ => (2 : Int))
  /-- Microscopic `Q_i`-subcover resolution tail: for all `i ≥ i₁`, `a_i ≥ k` and
  `eigSig i` depends only on `χ_j|_{Q_i}` (`p^(a_i - k)`-periodic). -/
  resolved_Qi_tail :
    ∃ i₁ : Nat, ∀ i : Nat, i₁ ≤ i →
      lensExponent p ≤ stageExp i ∧
      ∀ j : Nat, eigSig i (j + p ^ (stageExp i - lensExponent p)) = eigSig i j

/-- **Theorem 7.1 (Master Exclusion Theorem — Depth-5 Geometric Spine).**
For every prime `p` (indeed any `p ≥ 2`), `GeomPoincareTailSpec p` is
inconsistent: the persistent signature germ `+2` and the 3-line `Q_i`-subcover
Fourier divisibility `p^k ∣ σ_i` collide head-on at the finite integer stage
`i* = max i₀ i₁`, forcing `p^k ∣ 2` — impossible for all primes `p`. -/
theorem no_free_padic_manifold_action
    {p : Nat} (hp : IsPrime p) (spec : GeomPoincareTailSpec p) : False := by
  have htail_dvd : ∃ i₁ : Nat, ∀ i : Nat, i₁ ≤ i →
      ((p ^ (lensExponent p) : Nat) : Int) ∣ spec.ordSig i := by
    rcases spec.resolved_Qi_tail with ⟨i₁, hi₁⟩
    refine ⟨i₁, fun i hi => ?_⟩
    rcases hi₁ i hi with ⟨hka, hper⟩
    rw [spec.ordSig_eq_sum i]
    exact pow_prime_dvd_signature_of_Qi_restriction
      p (spec.stageExp i) (lensExponent p) hka (spec.eigSig i) hper
  have hdvd2 : ((p ^ (lensExponent p) : Nat) : Int) ∣ (2 : Int) :=
    finite_stage_collision spec.ordSig ((p ^ (lensExponent p) : Nat) : Int)
      spec.germ_sig_eq_two htail_dvd
  exact not_pow_lensExponent_dvd_two hp.1 hdvd2

end GeomFreeHS
