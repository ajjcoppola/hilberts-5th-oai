/-
LeanStudy/Exercises.lean — Rung 1 Practice Workbook for Geometric Topologists

Author: Alan J. Coppola (with AI assistance via Grok Build).
Instructions: Replace each `sorry` below with a complete Lean 4 proof.
Check your answers against `LeanStudy/Solutions.lean` (which compiles with 0 sorry).
-/

namespace LeanStudy.Exercises

/-- Finite integer sum `∑_{t=0}^{len-1} f (start + t)`. -/
def intSum (f : Nat → Int) (start : Nat) : Nat → Int
  | 0 => 0
  | n + 1 => intSum f start n + f (start + n)

/-- Helper lemma (proved for you): splitting a finite sum. -/
theorem intSum_add (f : Nat → Int) (start len₁ len₂ : Nat) :
    intSum f start (len₁ + len₂) =
      intSum f start len₁ + intSum f (start + len₁) len₂ := by
  induction len₂ with
  | zero => simp [intSum]
  | succ n ih =>
    rw [← Nat.add_assoc, intSum, ih, intSum, Int.add_assoc, Nat.add_assoc]

/--
Exercise A (Qi-Subcover Fourier Divisibility):
If `m : Nat → Int` is periodic with period `q = p^(a - k)` (the size of `Q_i`),
then `p^k` divides the full character-wheel sum `∑_{j=0}^{p^a - 1} m j`.

Hint: First prove by induction on `d` that `intSum m 0 (d * q) = d * intSum m 0 q`,
then write `p^a = p^k * p^(a - k)` using `Nat.pow_add`.
-/
theorem exerciseA_qi_divisibility (p a k : Nat) (hk : k ≤ a)
    (m : Nat → Int) (hper : ∀ j, m (j + p ^ (a - k)) = m j) :
    ((p ^ k : Nat) : Int) ∣ intSum m 0 (p ^ a) := by
  sorry

/--
Exercise B (Non-Free CP^2 Atiyah–Singer Defect Obstruction):
On `CP^2` with the linear `C_p`-rotation `[z0 : ζ_p z1 : ζ_p^2 z2]`,
three isolated fixed points add a defect `+1`, giving `σ = p * q + 1`.
Prove that for every `p ≥ 2`, `p` does NOT divide `p * q + 1`.

Hint: `rcases hdvd with ⟨c, hc⟩` and finish with `omega`!
-/
theorem exerciseB_fixed_point_defect (p : Nat) (hp : 2 ≤ p) (q : Int) :
    ¬ ((p : Int) ∣ (p : Int) * q + 1) := by
  sorry

/--
Exercise C (General Parity / Quinn-Index Escape):
Generalize `4 ∤ 2` to any nonzero integer `n` (such as `2 * I(X)`):
if `p^k > n.natAbs` and `n ≠ 0`, then `p^k` does not divide `n`.

Hint: Use `Int.natAbs_dvd_natAbs` (or case-split on `c = 0`, `c > 0`, `c < 0`)
and `Nat.le_of_dvd`.
-/
theorem exerciseC_not_pow_dvd_of_gt_natAbs (p k : Nat) (n : Int)
    (hn : n ≠ 0) (hgt : n.natAbs < p ^ k) :
    ¬ (((p ^ k : Nat) : Int) ∣ n) := by
  sorry

/--
Exercise D (Non-Vacuity Auditing):
A specification record should always come with an explicit inhabitation witness
so you know its hypotheses are NOT vacuously inconsistent (like `YangPatchData`).
Fill in the witness showing `SafePatchSpec N False` is inhabited for every `N`.
-/
structure SafePatchSpec (N : Nat) (HasSections : Prop) where
  dimZ : Nat
  hYang : dimZ = N + 2
  hEmbed : HasSections → dimZ ≤ N

def exerciseD_witness (N : Nat) : SafePatchSpec N False := by
  sorry

theorem exerciseD_no_sections {N : Nat} {P : Prop} (S : SafePatchSpec N P) : ¬ P := by
  sorry

end LeanStudy.Exercises
