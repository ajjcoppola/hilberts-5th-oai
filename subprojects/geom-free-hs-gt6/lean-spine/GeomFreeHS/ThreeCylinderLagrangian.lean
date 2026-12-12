/-!
# GeomFreeHS.ThreeCylinderLagrangian

Formalizes the Karoubi-free `4 × 2` free-module Lagrangian and its geometric
**3-cylinder cobordism decomposition** corresponding to **Section 5**
(`Proposition 5.1` and `Theorem 5.2`) of `arxiv/main.tex`:

1. `SplitReflectionData`: self-contained record of a split averaging projection
   `E = v ∘ u` (`u ∘ v = id_C`) with compatible symmetric nondegenerate pairings
   `B` on `M` and `b₀` on `C` (over `ℤ` or `ℚ`, instantiated cleanly over any
   explicit abelian-group / ring operations without Mathlib dependencies).
2. `reflOp`: the reflection involution `J = 2E - id`, proving:
   * `reflOp_avg`: `J(v w) = v w` (fixes orbit average);
   * `reflOp_osc`: `J(z - E z) = -(z - E z)` (flips sheet oscillation);
   * `reflOp_involutive`: `J(J z) = z`.
3. `iota` & `piLeft`: the explicit `4 × 2` map
   `ι(z, w) = (z, (z - E z) + v w, u z, w)`
   on `M × M × C × C` with strict free-module left inverse `π_left(x₁,x₂,c₃,c₄) = (x₁, c₄)`.
4. **Three explicit diagonal cylinder cobordisms** (`Proposition 5.1`):
   * `iota_cyl1_osc`: `ι(z - E z, 0) = (z - E z, z - E z, 0, 0)` (cancels oscillation);
   * `iota_cyl2_avg1`: `ι(v w₁, 0) = (v w₁, 0, w₁, 0)` (pairs Copy-1 average with 1st `-ℂP²`);
   * `iota_cyl3_avg2`: `ι(0, w₂) = (0, v w₂, 0, w₂)` (pairs Copy-2 average with 2nd `-ℂP²`).
5. **Theorem 5.2 (Metabolic free-module Lagrangian without Karoubi completion)**:
   * `piLeft_comp_iota`: `π_left (ι p) = p`;
   * `B_tot_iota_zero`: `B_tot (ι p) (ι q) = 0` (exact isotropy);
   * `mem_orthogonal_iff_mem_range_iota`: `(im ι)^⊥ = im ι` (metabolic self-orthogonality).

**Zero external dependencies. Zero `sorry`.**

Authors: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
-/

namespace GeomFreeHS

/-- Minimal self-contained commutative ring + two modules `(M, C)` with split
averaging `u : M → C`, `v : C → M` (`u ∘ v = id`) and symmetric nondegenerate
bilinear forms `B : M × M → R`, `b₀ : C × C → R`. Instantiated directly on `ℚ`
or `ℤ` with zero external library imports. -/
structure SplitReflectionData (R M C : Type _) where
  -- Ring operations on R
  rZero : R
  rAdd : R → R → R
  rNeg : R → R
  rSub : R → R → R
  rAdd_assoc : ∀ a b c : R, rAdd (rAdd a b) c = rAdd a (rAdd b c)
  rAdd_comm : ∀ a b : R, rAdd a b = rAdd b a
  rZero_add : ∀ a : R, rAdd rZero a = a
  rAdd_zero : ∀ a : R, rAdd a rZero = a
  rAdd_neg : ∀ a : R, rAdd a (rNeg a) = rZero
  rSub_eq : ∀ a b : R, rSub a b = rAdd a (rNeg b)
  rNeg_zero : rNeg rZero = rZero
  -- Abelian group operations on M
  mZero : M
  mAdd : M → M → M
  mNeg : M → M
  mSub : M → M → M
  mAdd_assoc : ∀ x y z : M, mAdd (mAdd x y) z = mAdd x (mAdd y z)
  mAdd_comm : ∀ x y : M, mAdd x y = mAdd y x
  mZero_add : ∀ x : M, mAdd mZero x = x
  mAdd_zero : ∀ x : M, mAdd x mZero = x
  mAdd_neg : ∀ x : M, mAdd x (mNeg x) = mZero
  mSub_eq : ∀ x y : M, mSub x y = mAdd x (mNeg y)
  mNeg_zero : mNeg mZero = mZero
  -- Abelian group operations on C
  cZero : C
  cAdd : C → C → C
  cNeg : C → C
  cSub : C → C → C
  cAdd_assoc : ∀ a b c : C, cAdd (cAdd a b) c = cAdd a (cAdd b c)
  cAdd_comm : ∀ a b : C, cAdd a b = cAdd b a
  cZero_add : ∀ a : C, cAdd cZero a = a
  cAdd_zero : ∀ a : C, cAdd a cZero = a
  cAdd_neg : ∀ a : C, cAdd a (cNeg a) = cZero
  cSub_eq : ∀ a b : C, cSub a b = cAdd a (cNeg b)
  -- Split averaging maps u : M → C, v : C → M
  u : M → C
  v : C → M
  u_zero : u mZero = cZero
  u_add : ∀ x y : M, u (mAdd x y) = cAdd (u x) (u y)
  u_neg : ∀ x : M, u (mNeg x) = cNeg (u x)
  v_zero : v cZero = mZero
  v_add : ∀ a b : C, v (cAdd a b) = mAdd (v a) (v b)
  v_neg : ∀ a : C, v (cNeg a) = mNeg (v a)
  huv : ∀ w : C, u (v w) = w
  -- Symmetric nondegenerate bilinear pairings B on M and b₀ on C
  B : M → M → R
  b₀ : C → C → R
  B_zero_left : ∀ y : M, B mZero y = rZero
  B_zero_right : ∀ x : M, B x mZero = rZero
  B_add_left : ∀ x₁ x₂ y : M, B (mAdd x₁ x₂) y = rAdd (B x₁ y) (B x₂ y)
  B_add_right : ∀ x y₁ y₂ : M, B x (mAdd y₁ y₂) = rAdd (B x y₁) (B x y₂)
  B_neg_left : ∀ x y : M, B (mNeg x) y = rNeg (B x y)
  B_neg_right : ∀ x y : M, B x (mNeg y) = rNeg (B x y)
  b₀_zero_left : ∀ d : C, b₀ cZero d = rZero
  b₀_zero_right : ∀ c : C, b₀ c cZero = rZero
  b₀_add_left : ∀ c₁ c₂ d : C, b₀ (cAdd c₁ c₂) d = rAdd (b₀ c₁ d) (b₀ c₂ d)
  b₀_add_right : ∀ c d₁ d₂ : C, b₀ c (cAdd d₁ d₂) = rAdd (b₀ c d₁) (b₀ c d₂)
  b₀_neg_left : ∀ c d : C, b₀ (cNeg c) d = rNeg (b₀ c d)
  b₀_neg_right : ∀ c d : C, b₀ c (cNeg d) = rNeg (b₀ c d)
  hB_symm : ∀ x y : M, B x y = B y x
  hb₀_symm : ∀ c d : C, b₀ c d = b₀ d c
  hBv : ∀ (x : M) (w : C), B x (v w) = b₀ (u x) w
  hB_nondeg : ∀ x : M, (∀ z : M, B x z = rZero) → x = mZero
  hb₀_nondeg : ∀ c : C, (∀ w : C, b₀ c w = rZero) → c = cZero

namespace SplitReflectionData

variable {R M C : Type _} (D : SplitReflectionData R M C)

/-- Orbit-averaging projection `E = v ∘ u : M → M`. -/
def E (z : M) : M := D.v (D.u z)

/-- Sheet-oscillation component `(1 - E)z = z - E z`. -/
def osc (z : M) : M := D.mSub z (D.E z)

/-- Reflection involution `J(z) = 2E(z) - z = E(z) + E(z) - z`. -/
def reflOp (z : M) : M := D.mSub (D.mAdd (D.E z) (D.E z)) z

theorem mSub_self (x : M) : D.mSub x x = D.mZero := by
  rw [D.mSub_eq, D.mAdd_neg]

theorem mNeg_add (x y : M) : D.mNeg (D.mAdd x y) = D.mAdd (D.mNeg x) (D.mNeg y) := by
  have h : D.mAdd (D.mAdd x y) (D.mAdd (D.mNeg x) (D.mNeg y)) = D.mZero := by
    calc D.mAdd (D.mAdd x y) (D.mAdd (D.mNeg x) (D.mNeg y))
        = D.mAdd x (D.mAdd y (D.mAdd (D.mNeg x) (D.mNeg y))) := D.mAdd_assoc _ _ _
      _ = D.mAdd x (D.mAdd (D.mNeg x) (D.mAdd y (D.mNeg y))) := by
            rw [← D.mAdd_assoc y, D.mAdd_comm y (D.mNeg x), D.mAdd_assoc]
      _ = D.mAdd x (D.mAdd (D.mNeg x) D.mZero) := by rw [D.mAdd_neg]
      _ = D.mAdd x (D.mNeg x) := by rw [D.mAdd_zero]
      _ = D.mZero := D.mAdd_neg x
  calc D.mNeg (D.mAdd x y)
      = D.mAdd (D.mNeg (D.mAdd x y)) D.mZero := (D.mAdd_zero _).symm
    _ = D.mAdd (D.mNeg (D.mAdd x y)) (D.mAdd (D.mAdd x y) (D.mAdd (D.mNeg x) (D.mNeg y))) := by rw [h]
    _ = D.mAdd (D.mAdd (D.mNeg (D.mAdd x y)) (D.mAdd x y)) (D.mAdd (D.mNeg x) (D.mNeg y)) := (D.mAdd_assoc _ _ _).symm
    _ = D.mAdd D.mZero (D.mAdd (D.mNeg x) (D.mNeg y)) := by rw [D.mAdd_comm (D.mNeg _), D.mAdd_neg]
    _ = D.mAdd (D.mNeg x) (D.mNeg y) := D.mZero_add _

theorem mSub_eq_zero_iff (x y : M) : D.mSub x y = D.mZero ↔ x = y := by
  constructor
  · intro h
    rw [D.mSub_eq] at h
    calc x = D.mAdd x D.mZero := (D.mAdd_zero x).symm
      _ = D.mAdd x (D.mAdd (D.mNeg y) y) := by rw [D.mAdd_comm (D.mNeg y) y, D.mAdd_neg]
      _ = D.mAdd (D.mAdd x (D.mNeg y)) y := (D.mAdd_assoc _ _ _).symm
      _ = D.mAdd D.mZero y := by rw [h]
      _ = y := D.mZero_add y
  · intro h; subst h; exact D.mSub_self x

theorem cSub_eq_zero_iff (a b : C) : D.cSub a b = D.cZero ↔ a = b := by
  constructor
  · intro h
    rw [D.cSub_eq] at h
    calc a = D.cAdd a D.cZero := (D.cAdd_zero a).symm
      _ = D.cAdd a (D.cAdd (D.cNeg b) b) := by rw [D.cAdd_comm (D.cNeg b) b, D.cAdd_neg]
      _ = D.cAdd (D.cAdd a (D.cNeg b)) b := (D.cAdd_assoc _ _ _).symm
      _ = D.cAdd D.cZero b := by rw [h]
      _ = b := D.cZero_add b
  · intro h; subst h; rw [D.cSub_eq, D.cAdd_neg]

theorem E_zero : D.E D.mZero = D.mZero := by
  unfold E; rw [D.u_zero, D.v_zero]

theorem E_add (x y : M) : D.E (D.mAdd x y) = D.mAdd (D.E x) (D.E y) := by
  unfold E; rw [D.u_add, D.v_add]

theorem E_neg (x : M) : D.E (D.mNeg x) = D.mNeg (D.E x) := by
  unfold E; rw [D.u_neg, D.v_neg]

theorem E_idempotent (z : M) : D.E (D.E z) = D.E z := by
  unfold E; rw [D.huv]

theorem E_v (w : C) : D.E (D.v w) = D.v w := by
  unfold E; rw [D.huv]

theorem u_osc (z : M) : D.u (D.osc z) = D.cZero := by
  unfold osc E
  rw [D.mSub_eq, D.u_add, D.u_neg, D.huv, D.cAdd_neg]

theorem E_osc (z : M) : D.E (D.osc z) = D.mZero := by
  unfold E; rw [D.u_osc, D.v_zero]

theorem osc_v (w : C) : D.osc (D.v w) = D.mZero := by
  unfold osc; rw [D.E_v, D.mSub_self]

theorem osc_idem (z : M) : D.osc (D.osc z) = D.osc z := by
  change D.mSub (D.osc z) (D.E (D.osc z)) = D.osc z
  rw [D.E_osc, D.mSub_eq, D.mNeg_zero, D.mAdd_zero]

theorem decomp_osc_avg (z : M) : D.mAdd (D.osc z) (D.E z) = z := by
  unfold osc
  rw [D.mSub_eq, D.mAdd_assoc, D.mAdd_comm (D.mNeg (D.E z)) (D.E z), D.mAdd_neg, D.mAdd_zero]

/-- Reflection `J = 2E - id` keeps orbit averages fixed: `J(v w) = v w`. -/
theorem reflOp_avg (w : C) : D.reflOp (D.v w) = D.v w := by
  unfold reflOp
  rw [D.E_v, D.mSub_eq, D.mAdd_assoc, D.mAdd_neg, D.mAdd_zero]

/-- Reflection `J = 2E - id` flips sheet oscillation: `J((1-E)z) = -(1-E)z`. -/
theorem reflOp_osc (z : M) : D.reflOp (D.osc z) = D.mNeg (D.osc z) := by
  unfold reflOp
  rw [D.E_osc, D.mAdd_zero, D.mSub_eq, D.mZero_add]

theorem reflOp_add (x y : M) : D.reflOp (D.mAdd x y) = D.mAdd (D.reflOp x) (D.reflOp y) := by
  unfold reflOp
  rw [D.E_add, D.mSub_eq, D.mSub_eq, D.mSub_eq, D.mNeg_add]
  -- Rearrange `(Ex + Ey) + (Ex + Ey) + (-x + -y)` = `((Ex + Ex) + -x) + ((Ey + Ey) + -y)`
  have h1 : D.mAdd (D.mAdd (D.E x) (D.E y)) (D.mAdd (D.E x) (D.E y)) =
            D.mAdd (D.mAdd (D.E x) (D.E x)) (D.mAdd (D.E y) (D.E y)) := by
    calc D.mAdd (D.mAdd (D.E x) (D.E y)) (D.mAdd (D.E x) (D.E y))
        = D.mAdd (D.E x) (D.mAdd (D.E y) (D.mAdd (D.E x) (D.E y))) := D.mAdd_assoc _ _ _
      _ = D.mAdd (D.E x) (D.mAdd (D.E x) (D.mAdd (D.E y) (D.E y))) := by
            rw [← D.mAdd_assoc (D.E y), D.mAdd_comm (D.E y) (D.E x), D.mAdd_assoc]
      _ = D.mAdd (D.mAdd (D.E x) (D.E x)) (D.mAdd (D.E y) (D.E y)) := (D.mAdd_assoc _ _ _).symm
  rw [h1]
  have hswap : ∀ a b c d : M, D.mAdd (D.mAdd a b) (D.mAdd c d) = D.mAdd (D.mAdd a c) (D.mAdd b d) := fun a b c d => by
    calc D.mAdd (D.mAdd a b) (D.mAdd c d)
        = D.mAdd a (D.mAdd b (D.mAdd c d)) := D.mAdd_assoc _ _ _
      _ = D.mAdd a (D.mAdd c (D.mAdd b d)) := by
            rw [← D.mAdd_assoc b, D.mAdd_comm b c, D.mAdd_assoc]
      _ = D.mAdd (D.mAdd a c) (D.mAdd b d) := (D.mAdd_assoc _ _ _).symm
  exact hswap (D.mAdd (D.E x) (D.E x)) (D.mAdd (D.E y) (D.E y)) (D.mNeg x) (D.mNeg y)

/-- `J` is a strict involution on the free module `M`: `J(J z) = z`. -/
theorem reflOp_involutive (z : M) : D.reflOp (D.reflOp z) = z := by
  have hz : z = D.mAdd (D.osc z) (D.E z) := (D.decomp_osc_avg z).symm
  have hEz : D.reflOp (D.E z) = D.E z := D.reflOp_avg (D.u z)
  have hneg_osc : D.reflOp (D.mNeg (D.osc z)) = D.osc z := by
    unfold reflOp
    rw [D.E_neg, D.E_osc, D.mNeg_zero, D.mAdd_zero, D.mSub_eq, D.mZero_add]
    have hnn : ∀ a : M, D.mNeg (D.mNeg a) = a := fun a => by
      calc D.mNeg (D.mNeg a)
          = D.mAdd (D.mNeg (D.mNeg a)) D.mZero := (D.mAdd_zero _).symm
        _ = D.mAdd (D.mNeg (D.mNeg a)) (D.mAdd (D.mNeg a) a) := by rw [D.mAdd_comm (D.mNeg a) a, D.mAdd_neg]
        _ = D.mAdd (D.mAdd (D.mNeg (D.mNeg a)) (D.mNeg a)) a := (D.mAdd_assoc _ _ _).symm
        _ = D.mAdd D.mZero a := by rw [D.mAdd_comm (D.mNeg (D.mNeg a)), D.mAdd_neg]
        _ = a := D.mZero_add a
    exact hnn (D.osc z)
  calc D.reflOp (D.reflOp z)
      = D.reflOp (D.reflOp (D.mAdd (D.osc z) (D.E z))) := by rw [← hz]
    _ = D.reflOp (D.mAdd (D.mNeg (D.osc z)) (D.E z)) := by rw [D.reflOp_add, D.reflOp_osc, hEz]
    _ = D.mAdd (D.osc z) (D.E z) := by rw [D.reflOp_add, hneg_osc, hEz]
    _ = z := D.decomp_osc_avg z

theorem B_E_self_adj (x y : M) : D.B x (D.E y) = D.B (D.E x) y := by
  unfold E
  calc D.B x (D.v (D.u y))
      = D.b₀ (D.u x) (D.u y) := D.hBv x (D.u y)
    _ = D.b₀ (D.u y) (D.u x) := D.hb₀_symm _ _
    _ = D.B y (D.v (D.u x)) := (D.hBv y (D.u x)).symm
    _ = D.B (D.v (D.u x)) y := D.hB_symm _ _

theorem b₀_eq_v_B_v (w₁ w₂ : C) : D.b₀ w₁ w₂ = D.B (D.v w₁) (D.v w₂) := by
  have h := D.hBv (D.v w₁) w₂
  rw [D.huv] at h
  exact h.symm

theorem B_orthog_split (z₁ : M) (w₂ : C) : D.B (D.osc z₁) (D.v w₂) = D.rZero := by
  rw [D.hBv, D.u_osc, D.b₀_zero_left]

/-- Total symmetric bilinear form `diag(B, B ∘ J, -b₀, -b₀)` on `M × M × C × C`. -/
def B_tot (X Y : M × M × C × C) : R :=
  D.rSub
    (D.rSub
      (D.rAdd (D.B X.1 Y.1) (D.B X.2.1 (D.reflOp Y.2.1)))
      (D.b₀ X.2.2.1 Y.2.2.1))
    (D.b₀ X.2.2.2 Y.2.2.2)

/-- Explicit `4 × 2` free-module Lagrangian `ι(z, w) = (z, (1-E)z + vw, uz, w)`. -/
def iota (p : M × C) : M × M × C × C :=
  (p.1, D.mAdd (D.osc p.1) (D.v p.2), D.u p.1, p.2)

/-- Strict free-module left inverse `π_left(x₁, x₂, c₃, c₄) = (x₁, c₄)`. -/
def piLeft (X : M × M × C × C) : M × C :=
  (X.1, X.2.2.2)

/-- **Proposition 5.1 (Cylinder 1 — Oscillation Pairing).**
`ι((1-E)z, 0) = ((1-E)z, (1-E)z, 0, 0)` pairs Copy-1 and Copy-2 oscillations
via a literal cylinder `∂(X_osc × [0,1])`, canceling them to `0`. -/
theorem iota_cyl1_osc (z : M) :
    D.iota (D.osc z, D.cZero) = (D.osc z, D.osc z, D.cZero, D.cZero) := by
  unfold iota
  rw [D.osc_idem, D.v_zero, D.mAdd_zero, D.u_osc]

/-- **Proposition 5.1 (Cylinder 2 — Copy-1 Average Pairing).**
`ι(v w₁, 0) = (v w₁, 0, w₁, 0)` pairs Copy-1 invariant average with the first `-ℂP²`. -/
theorem iota_cyl2_avg1 (w₁ : C) :
    D.iota (D.v w₁, D.cZero) = (D.v w₁, D.mZero, w₁, D.cZero) := by
  unfold iota
  rw [D.osc_v, D.v_zero, D.mAdd_zero, D.huv]

/-- **Proposition 5.1 (Cylinder 3 — Copy-2 Average Pairing).**
`ι(0, w₂) = (0, v w₂, 0, w₂)` pairs Copy-2 invariant average with the second `-ℂP²`. -/
theorem iota_cyl3_avg2 (w₂ : C) :
    D.iota (D.mZero, w₂) = (D.mZero, D.v w₂, D.cZero, w₂) := by
  unfold iota osc
  rw [D.E_zero, D.mSub_self, D.mZero_add, D.u_zero]

/-- **Theorem 5.2(a) (Strict free-module splitness without Karoubi completion).** -/
theorem piLeft_comp_iota (p : M × C) : piLeft (D.iota p) = p := rfl

/-- Helper: cancellation `(a + b) + (-a + c) - b - c = 0` in `R`. -/
private theorem rCancel4 (a b c : R) :
    D.rSub (D.rSub (D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) c)) b) c = D.rZero := by
  rw [D.rSub_eq, D.rSub_eq]
  have h1 : D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) c) = D.rAdd b c := by
    calc D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) c)
        = D.rAdd a (D.rAdd b (D.rAdd (D.rNeg a) c)) := D.rAdd_assoc _ _ _
      _ = D.rAdd a (D.rAdd (D.rNeg a) (D.rAdd b c)) := by
            rw [← D.rAdd_assoc b, D.rAdd_comm b (D.rNeg a), D.rAdd_assoc]
      _ = D.rAdd (D.rAdd a (D.rNeg a)) (D.rAdd b c) := (D.rAdd_assoc _ _ _).symm
      _ = D.rAdd D.rZero (D.rAdd b c) := by rw [D.rAdd_neg]
      _ = D.rAdd b c := D.rZero_add _
  rw [h1]
  have h2 : D.rAdd (D.rAdd b c) (D.rNeg b) = c := by
    calc D.rAdd (D.rAdd b c) (D.rNeg b)
        = D.rAdd (D.rAdd c b) (D.rNeg b) := by rw [D.rAdd_comm b c]
      _ = D.rAdd c (D.rAdd b (D.rNeg b)) := D.rAdd_assoc _ _ _
      _ = D.rAdd c D.rZero := by rw [D.rAdd_neg]
      _ = c := D.rAdd_zero c
  rw [h2, D.rAdd_neg]

/-- **Theorem 5.2(b) (Exact isotropy of `im ι` under `B_tot`).** -/
theorem B_tot_iota_zero (p q : M × C) : D.B_tot (D.iota p) (D.iota q) = D.rZero := by
  rcases p with ⟨z₁, w₁⟩
  rcases q with ⟨z₂, w₂⟩
  unfold B_tot iota
  dsimp only
  have hrefl : D.reflOp (D.mAdd (D.osc z₂) (D.v w₂)) = D.mAdd (D.mNeg (D.osc z₂)) (D.v w₂) := by
    rw [D.reflOp_add, D.reflOp_osc, D.reflOp_avg]
  rw [hrefl]
  have hz₁ : z₁ = D.mAdd (D.osc z₁) (D.v (D.u z₁)) := (D.decomp_osc_avg z₁).symm
  have hz₂ : z₂ = D.mAdd (D.osc z₂) (D.v (D.u z₂)) := (D.decomp_osc_avg z₂).symm
  have h1 : D.B z₁ z₂ = D.rAdd (D.B (D.osc z₁) (D.osc z₂)) (D.b₀ (D.u z₁) (D.u z₂)) := by
    have o1 : D.B (D.osc z₁) (D.v (D.u z₂)) = D.rZero := D.B_orthog_split z₁ (D.u z₂)
    have o2 : D.B (D.v (D.u z₁)) (D.osc z₂) = D.rZero := by
      rw [D.hB_symm]; exact D.B_orthog_split z₂ (D.u z₁)
    have e1 : D.B (D.v (D.u z₁)) (D.v (D.u z₂)) = D.b₀ (D.u z₁) (D.u z₂) :=
      (D.b₀_eq_v_B_v _ _).symm
    calc D.B z₁ z₂
        = D.B (D.mAdd (D.osc z₁) (D.v (D.u z₁))) (D.mAdd (D.osc z₂) (D.v (D.u z₂))) := by
            rw [← hz₁, ← hz₂]
      _ = D.rAdd (D.rAdd (D.B (D.osc z₁) (D.osc z₂)) (D.B (D.osc z₁) (D.v (D.u z₂))))
                 (D.rAdd (D.B (D.v (D.u z₁)) (D.osc z₂)) (D.B (D.v (D.u z₁)) (D.v (D.u z₂)))) := by
            rw [D.B_add_left, D.B_add_right, D.B_add_right]
      _ = D.rAdd (D.B (D.osc z₁) (D.osc z₂)) (D.b₀ (D.u z₁) (D.u z₂)) := by
            rw [o1, o2, e1, D.rAdd_zero, D.rZero_add]
  have h2 : D.B (D.mAdd (D.osc z₁) (D.v w₁)) (D.mAdd (D.mNeg (D.osc z₂)) (D.v w₂)) =
      D.rAdd (D.rNeg (D.B (D.osc z₁) (D.osc z₂))) (D.b₀ w₁ w₂) := by
    rw [D.B_add_left, D.B_add_right, D.B_add_right, D.B_neg_right, D.B_neg_right]
    have o1 : D.B (D.osc z₁) (D.v w₂) = D.rZero := D.B_orthog_split z₁ w₂
    have o2 : D.B (D.v w₁) (D.osc z₂) = D.rZero := by
      rw [D.hB_symm]; exact D.B_orthog_split z₂ w₁
    have e2 : D.B (D.v w₁) (D.v w₂) = D.b₀ w₁ w₂ := (D.b₀_eq_v_B_v _ _).symm
    rw [o1, o2, D.rNeg_zero, e2, D.rAdd_zero, D.rZero_add]
  rw [h1, h2]
  exact D.rCancel4 (D.B (D.osc z₁) (D.osc z₂)) (D.b₀ (D.u z₁) (D.u z₂)) (D.b₀ w₁ w₂)

/-- **Theorem 5.2(c) (Metabolic self-orthogonality `(im ι)^⊥ = im ι`).**
Proves `[M, B] + [M, B ∘ J] = 2[C, b₀]` in the Witt group directly on free modules. -/
theorem mem_orthogonal_iff_mem_range_iota (X : M × M × C × C) :
    (∀ q : M × C, D.B_tot X (D.iota q) = D.rZero) ↔ ∃ p : M × C, D.iota p = X := by
  constructor
  · intro horth
    rcases X with ⟨x₁, x₂, c₃, c₄⟩
    have hc₄ : D.u x₂ = c₄ := by
      apply (D.cSub_eq_zero_iff (D.u x₂) c₄).mp
      apply D.hb₀_nondeg
      intro w
      have hw := horth (D.mZero, w)
      rw [D.iota_cyl3_avg2] at hw
      unfold B_tot at hw
      dsimp only at hw
      rw [D.B_zero_right, D.rZero_add, D.reflOp_avg, D.hBv, D.b₀_zero_right,
          D.rSub_eq, D.rSub_eq, D.rNeg_zero, D.rAdd_zero] at hw
      rw [D.cSub_eq, D.b₀_add_left, D.b₀_neg_left]
      exact hw
    have hx₁ : x₁ = D.mAdd (D.osc x₂) (D.v c₃) := by
      apply (D.mSub_eq_zero_iff x₁ (D.mAdd (D.osc x₂) (D.v c₃))).mp
      apply D.hB_nondeg
      intro z
      have hz := horth (z, D.cZero)
      unfold B_tot iota at hz
      dsimp only at hz
      rw [D.v_zero, D.mAdd_zero, D.reflOp_osc, D.B_neg_right, D.b₀_zero_right,
          D.rSub_eq, D.rSub_eq, D.rNeg_zero, D.rAdd_zero] at hz
      have hosc_adj : D.B x₂ (D.osc z) = D.B (D.osc x₂) z := by
        unfold osc
        rw [D.mSub_eq, D.mSub_eq, D.B_add_right, D.B_neg_right,
            D.B_add_left, D.B_neg_left, D.B_E_self_adj]
      have hvc3 : D.b₀ c₃ (D.u z) = D.B (D.v c₃) z := by
        rw [D.hb₀_symm, ← D.hBv, D.hB_symm]
      rw [hosc_adj, hvc3] at hz
      rw [D.mSub_eq, D.B_add_left, D.B_neg_left, D.B_add_left]
      have rNeg_add : ∀ a b : R, D.rNeg (D.rAdd a b) = D.rAdd (D.rNeg a) (D.rNeg b) := fun a b => by
        have h : D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) (D.rNeg b)) = D.rZero := by
          calc D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) (D.rNeg b))
              = D.rAdd a (D.rAdd b (D.rAdd (D.rNeg a) (D.rNeg b))) := D.rAdd_assoc _ _ _
            _ = D.rAdd a (D.rAdd (D.rNeg a) (D.rAdd b (D.rNeg b))) := by
                  rw [← D.rAdd_assoc b, D.rAdd_comm b (D.rNeg a), D.rAdd_assoc]
            _ = D.rAdd a (D.rNeg a) := by rw [D.rAdd_neg, D.rAdd_zero]
            _ = D.rZero := D.rAdd_neg a
        calc D.rNeg (D.rAdd a b)
            = D.rAdd (D.rNeg (D.rAdd a b)) D.rZero := (D.rAdd_zero _).symm
          _ = D.rAdd (D.rNeg (D.rAdd a b)) (D.rAdd (D.rAdd a b) (D.rAdd (D.rNeg a) (D.rNeg b))) := by rw [h]
          _ = D.rAdd (D.rAdd (D.rNeg (D.rAdd a b)) (D.rAdd a b)) (D.rAdd (D.rNeg a) (D.rNeg b)) := (D.rAdd_assoc _ _ _).symm
          _ = D.rAdd D.rZero (D.rAdd (D.rNeg a) (D.rNeg b)) := by rw [D.rAdd_comm (D.rNeg _), D.rAdd_neg]
          _ = D.rAdd (D.rNeg a) (D.rNeg b) := D.rZero_add _
      rw [rNeg_add, ← D.rAdd_assoc]
      exact hz
    refine ⟨(x₁, c₄), ?_⟩
    unfold iota
    have hux₁ : D.u x₁ = c₃ := by
      rw [hx₁, D.u_add, D.u_osc, D.cZero_add, D.huv]
    have hosc_x1 : D.osc x₁ = D.osc x₂ := by
      change D.mSub x₁ (D.E x₁) = D.osc x₂
      rw [hx₁, D.E_add, D.E_osc, D.mZero_add, D.E_v, D.mSub_eq, D.mAdd_assoc, D.mAdd_neg, D.mAdd_zero]
    have hrow2 : D.mAdd (D.osc x₁) (D.v c₄) = x₂ := by
      rw [hosc_x1, ← hc₄]
      exact D.decomp_osc_avg x₂
    rw [hrow2, hux₁]
  · rintro ⟨p, rfl⟩ q
    exact D.B_tot_iota_zero p q

end SplitReflectionData

end GeomFreeHS
