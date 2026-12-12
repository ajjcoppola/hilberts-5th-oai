/-!
# GeomFreeHS.ScaleZeroGerm

Formalizes the **Scale-`0⁺` Germ** (`∏ ℤ / ⨁ ℤ`) and resolution gate `i ≥ i₀`
corresponding to **Section 6.1** (`Proposition 6.2`) of `arxiv/main.tex`:

1. `GermEq`: equivalence relation on integer sequences `Nat → Int` declaring
   two sequences equivalent modulo `⨁ ℤ` iff they agree for all sufficiently
   large indices `i ≥ i₀` (discarding the finitely many coarse triangulation
   scales where `η_i + β_i ≥ Δ_lens`).
2. `germ_refl`, `germ_symm`, `germ_trans`: proves `GermEq` is an equivalence
   relation on `Nat → Int`.
3. `finite_stage_collision`: if a sequence `σ : Nat → Int` represents the
   constant germ `+2` (eventually `σ i = 2` for `i ≥ i₀`) AND is divisible
   by `d` for every resolved covering stage `i ≥ k`, then evaluating at the
   explicit finite integer stage `i* = max i₀ k` yields `d ∣ 2` directly in `ℤ`!

**Zero external dependencies. Zero `sorry`.**

Authors: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
-/

namespace GeomFreeHS

/-- Scale-`0⁺` germ equivalence in `∏_{i ∈ ℕ} ℤ / ⨁_{i ∈ ℕ} ℤ`:
two sequences agree in the germ iff they agree beyond some finite resolution
gate `i₀`. Geometrically, `i < i₀` are the coarse triangulation scales where
mesh + holonomy blur `η_i + β_i` exceeds the lens gap `Δ_lens`. -/
def GermEq (u v : Nat → Int) : Prop :=
  ∃ i₀ : Nat, ∀ i : Nat, i₀ ≤ i → u i = v i

theorem germ_refl (u : Nat → Int) : GermEq u u :=
  ⟨0, fun _ _ => rfl⟩

theorem germ_symm {u v : Nat → Int} (h : GermEq u v) : GermEq v u := by
  rcases h with ⟨i₀, hi₀⟩
  exact ⟨i₀, fun i hi => (hi₀ i hi).symm⟩

theorem germ_trans {u v w : Nat → Int} (h1 : GermEq u v) (h2 : GermEq v w) :
    GermEq u w := by
  rcases h1 with ⟨i₁, hi₁⟩
  rcases h2 with ⟨i₂, hi₂⟩
  refine ⟨Nat.max i₁ i₂, fun i hi => ?_⟩
  have hle1 : i₁ ≤ i := Nat.le_trans (Nat.le_max_left i₁ i₂) hi
  have hle2 : i₂ ≤ i := Nat.le_trans (Nat.le_max_right i₁ i₂) hi
  exact (hi₁ i hle1).trans (hi₂ i hle2)

/-- **Proposition 6.2 (Finite-stage realization of a scale-`0⁺` germ collision).**
If `(σ_i)` agrees in the germ `∏ ℤ / ⨁ ℤ` with the constant sequence `2`
(macroscopic degree-`1` persistent class + 3-cylinder reflection `ι`) and satisfies
`d ∣ σ_i` for every sufficiently deep stage `i ≥ i₁` (microscopic `Q_i`-subcover
Fourier divisibility), then `d ∣ 2` holds as an ordinary integer divisibility at
the single finite stage `i* = max i₀ i₁`. -/
theorem finite_stage_collision
    (σ : Nat → Int) (d : Int)
    (hgerm_two : GermEq σ (fun _ => (2 : Int)))
    (htail_dvd : ∃ i₁ : Nat, ∀ i : Nat, i₁ ≤ i → d ∣ σ i) :
    d ∣ (2 : Int) := by
  rcases hgerm_two with ⟨i₀, hi₀⟩
  rcases htail_dvd with ⟨i₁, hi₁⟩
  let iStar : Nat := Nat.max i₀ i₁
  have h_eq : σ iStar = 2 := hi₀ iStar (Nat.le_max_left i₀ i₁)
  have h_dvd : d ∣ σ iStar := hi₁ iStar (Nat.le_max_right i₀ i₁)
  rw [h_eq] at h_dvd
  exact h_dvd

end GeomFreeHS
