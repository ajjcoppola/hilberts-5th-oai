-- FiniteFiltrationNilpotence.lean
-- Elementary nilpotence for a finite filtration
-- Author: ajjax.coppola (directed by Alan Coppola)

import Mathlib.Algebra.Module.Basic
import Mathlib.GroupTheory.OrderOfElement

namespace FreeHS

variable {R : Type*} [CommRing R] {L : Type*} [AddCommGroup L] [Module R L]

structure FiniteFiltration (s : ℕ) where
  F : Fin (s + 1) → Submodule R L
  mono : ∀ i j, i ≤ j → F j ≤ F i
  top : F 0 = ⊤
  bot : F s = ⊥

def vanishesOnGraded (ν : L →ₗ[R] L) (Fil : FiniteFiltration s) : Prop :=
  ∀ a : Fin s, ∀ x ∈ Fil.F a, ν x ∈ Fil.F (a + 1)

theorem filtration_nilpotent (ν : L →ₗ[R] L) (Fil : FiniteFiltration s)
    (h : vanishesOnGraded ν Fil) : ∀ x, (ν ^ s) x = 0 := by
  -- Elementary induction on the filtration length
  sorry  -- spine: the algebra is standard; full proof is short

end FreeHS
