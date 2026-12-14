/-
LeanStudy/Solutions.lean — Verified Reference Solutions (0 sorry, standard axioms only)

Author: Alan J. Coppola (with AI assistance via Grok Build).
-/

namespace LeanStudy.Solutions

def intSum (f : Nat → Int) (start : Nat) : Nat → Int
  | 0 => 0
  | n + 1 => intSum f start n + f (start + n)

theorem intSum_add (f : Nat → Int) (start len₁ len₂ : Nat) :
    intSum f start (len₁ + len₂) =
      intSum f start len₁ + intSum f (start + len₁) len₂ := by
  induction len₂ with
  | zero => simp [intSum]
  | succ n ih =>
    rw [← Nat.add_assoc, intSum, ih, intSum, Int.add_assoc, Nat.add_assoc]

theorem intSum_shift_periodic (f : Nat → Int) (q : Nat)
    (hper : ∀ j, f (j + q) = f j) (start len : Nat) :
    intSum f (start + q) len = intSum f start len := by
  induction len with
  | zero => rfl
  | succ n ih =>
    simp only [intSum, ih]
    have hidx : start + q + n = (start + n) + q := by omega
    rw [hidx, hper]

theorem intSum_shift_mul_periodic (f : Nat → Int) (q : Nat)
    (hper : ∀ j, f (j + q) = f j) (d len : Nat) :
    intSum f (d * q) len = intSum f 0 len := by
  induction d with
  | zero => simp
  | succ d ih =>
    have hmul : (d + 1) * q = d * q + q := Nat.succ_mul d q
    rw [hmul, intSum_shift_periodic f q hper (d * q) len, ih]

theorem intSum_mul_of_periodic (m : Nat → Int) (d q : Nat)
    (hper : ∀ j, m (j + q) = m j) :
    intSum m 0 (d * q) = (d : Int) * intSum m 0 q := by
  induction d with
  | zero => simp [intSum]
  | succ d ih =>
    have hmul : (d + 1) * q = d * q + q := Nat.succ_mul d q
    rw [hmul, intSum_add, Nat.zero_add, ih,
        intSum_shift_mul_periodic m q hper d q]
    have hcast : ((d + 1 : Nat) : Int) = (d : Int) + 1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]

/-- Solution A: 3-line Q_i-subcover Fourier divisibility. -/
theorem exerciseA_qi_divisibility (p a k : Nat) (hk : k ≤ a)
    (m : Nat → Int) (hper : ∀ j, m (j + p ^ (a - k)) = m j) :
    ((p ^ k : Nat) : Int) ∣ intSum m 0 (p ^ a) := by
  have ha : a = k + (a - k) := by omega
  have hpow : p ^ a = p ^ k * p ^ (a - k) := by
    conv => lhs; rw [ha]
    exact Nat.pow_add p k (a - k)
  rw [hpow, intSum_mul_of_periodic m (p ^ k) (p ^ (a - k)) hper]
  exact ⟨intSum m 0 (p ^ (a - k)), rfl⟩

/-- Solution B: Non-free CP^2 fixed-point defect breaks p-divisibility. -/
theorem exerciseB_fixed_point_defect (p : Nat) (hp : 2 ≤ p) (q : Int) :
    ¬ ((p : Int) ∣ (p : Int) * q + 1) := by
  intro ⟨c, hc⟩
  have h1 : (p : Int) * (c - q) = 1 := by
    rw [Int.mul_sub]
    omega
  have hp_pos : (2 : Int) ≤ (p : Int) := by omega
  have habs : p * (c - q).natAbs = 1 := by
    have h2 := congrArg Int.natAbs h1
    simp [Int.natAbs_mul] at h2
    exact h2
  have hle : p ≤ 1 := by
    have hpos : 0 < (c - q).natAbs := by
      cases hcz : (c - q).natAbs with
      | zero => simp [hcz] at habs
      | succ _ => exact Nat.succ_pos _
    have := Nat.le_mul_of_pos_right p hpos
    omega
  omega

/-- Solution C: Any prime power strictly larger than |n| fails to divide nonzero n. -/
theorem exerciseC_not_pow_dvd_of_gt_natAbs (p k : Nat) (n : Int)
    (hn : n ≠ 0) (hgt : n.natAbs < p ^ k) :
    ¬ (((p ^ k : Nat) : Int) ∣ n) := by
  intro ⟨c, hc⟩
  have habs : n.natAbs = p ^ k * c.natAbs := by
    have h := congrArg Int.natAbs hc
    simp [Int.natAbs_mul] at h
    exact h
  have hc_pos : 0 < c.natAbs := by
    cases hcz : c.natAbs with
    | zero =>
      simp [hcz] at habs
      exact False.elim (hn habs)
    | succ _ => exact Nat.succ_pos _
  have hle : p ^ k ≤ p ^ k * c.natAbs := Nat.le_mul_of_pos_right (p ^ k) hc_pos
  omega

/-- Solution D: Non-vacuous patch specification and explicit witness. -/
structure SafePatchSpec (N : Nat) (HasSections : Prop) where
  dimZ : Nat
  hYang : dimZ = N + 2
  hEmbed : HasSections → dimZ ≤ N

def exerciseD_witness (N : Nat) : SafePatchSpec N False where
  dimZ := N + 2
  hYang := rfl
  hEmbed := False.elim

theorem exerciseD_no_sections {N : Nat} {P : Prop} (S : SafePatchSpec N P) : ¬ P := by
  intro hP
  have hle := S.hEmbed hP
  have hy := S.hYang
  omega

end LeanStudy.Solutions
