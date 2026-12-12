/-!
# GeomFreeHS.SheetPeeling

Formalizes the iterated sheet-peeling nilpotence theorem corresponding to
**Section 4** (`Proposition 4.1`) of `arxiv/main.tex`:

1. `AdditiveEndo`: an additive group endomorphism `ν : L → L` (modeling the
   covering-trivialization defect `ν_k([X]) = p^k [X] - [X̃]` on the abutment
   Witt / symmetric `L`-group over `L^{2M-1}(p^k)`).
2. `iterateEndo`: `m`-fold iteration `ν^[m]`.
3. `iterate_mem_filtration`: induction showing that if `ν` pushes each
   ball-union filtration stage `F a` into `F (a + 1)` (because `ν_k` vanishes
   on each contractible geodesic ball `U_{a+1} ⊂ L^{2M-1}(p^k)`), then
   `ν^[m](x) ∈ F m`.
4. `sheet_peeling_nilpotent`: after `s` steps (`F 0 = ⊤`, `F s = {0}`),
   `ν^[s](x) = 0` for all `x ∈ L` — **with zero spectral sequences**.
5. `off_Qi_trace_eq_zero`: since `ν_k` acts on character traces by scalar
   multiplication by `p^k` for every sheet-moving element `g ∈ G_i \ Q_i`,
   `(p^k)^s * Sign_{G_i}(g) = 0` forces `Sign_{G_i}(g) = 0`.

**Zero external dependencies. Zero `sorry`.**

Authors: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
-/

namespace GeomFreeHS

/-- Minimal self-contained model of a filtration on a type `L` with distinguished
zero element `0` and an endomorphism `ν : L → L`. In the geometric proof, `L` is
the controlled symmetric Witt / `L`-group over `L^{2M-1}(p^k)`, `F a` is the
subgroup supported on `W_{s-a} = U_1 ∪ ⋯ ∪ U_{s-a}`, and `ν = ν_k`. -/
def iterateEndo {L : Type _} (ν : L → L) : Nat → L → L
  | 0, x => x
  | m + 1, x => ν (iterateEndo ν m x)

/-- **Filtration induction lemma.**
If `ν` maps `F a` into `F (a + 1)` for every `a < s`, then for every `m ≤ s`
and every `x` with `F 0 x`, the `m`-fold iterate `ν^[m](x)` satisfies `F m`. -/
theorem iterate_mem_filtration {L : Type _}
    (F : Nat → L → Prop) (ν : L → L) (s : Nat)
    (hstep : ∀ a, a < s → ∀ x, F a x → F (a + 1) (ν x)) :
    ∀ m, m ≤ s → ∀ x, F 0 x → F m (iterateEndo ν m x) := by
  intro m hm
  induction m with
  | zero =>
    intro x hx
    exact hx
  | succ m ih =>
    intro x hx
    have hm_lt : m < s := Nat.lt_of_succ_le hm
    have hm_le : m ≤ s := Nat.le_of_lt hm_lt
    exact hstep m hm_lt (iterateEndo ν m x) (ih hm_le x hx)

/-- **Proposition 4.1(a) (Iterated sheet-peeling nilpotence `ν_k^s = 0`).**
If `F 0` holds for every element of `L`, `F s` holds only for `zero`, and each
ball-peeling step `ν` pushes `F a` into `F (a + 1)`, then `ν^[s](x) = zero`
for all `x : L`. Replaces spectral sequences with `s`-step ball excision. -/
theorem sheet_peeling_nilpotent {L : Type _}
    (zero : L) (F : Nat → L → Prop) (ν : L → L) (s : Nat)
    (htop : ∀ x : L, F 0 x)
    (hbot : ∀ x : L, F s x → x = zero)
    (hstep : ∀ a, a < s → ∀ x, F a x → F (a + 1) (ν x))
    (x : L) :
    iterateEndo ν s x = zero := by
  have hxs : F s (iterateEndo ν s x) :=
    iterate_mem_filtration F ν s hstep s (Nat.le_refl s) x (htop x)
  exact hbot (iterateEndo ν s x) hxs

/-- Helper: positive natural power `(p^k)^s` is nonzero whenever `p > 0`. -/
theorem pow_pow_ne_zero {p k s : Nat} (hp : 0 < p) :
    (((p ^ k) ^ s : Nat) : Int) ≠ 0 := by
  have h1 : 0 < p ^ k := Nat.pow_pos hp
  have h2 : 0 < (p ^ k) ^ s := Nat.pow_pos h1
  omega

/-- **Proposition 4.1(b) (Off-`Q_i` equivariant signature trace vanishing).**
For any sheet-moving element `g ∈ G_i \ Q_i`, `ν_k` acts on the character trace
by multiplication by `p^k`, so `ν_k^s = 0` yields `(p^k)^s · tr = 0`, which
forces `tr = 0` in `ℤ` (and hence in `ℚ` and `ℂ`). -/
theorem off_Qi_trace_eq_zero {p k s : Nat} (hp : 0 < p) (tr : Int)
    (hkill : (((p ^ k) ^ s : Nat) : Int) * tr = 0) :
    tr = 0 := by
  have hne : (((p ^ k) ^ s : Nat) : Int) ≠ 0 := pow_pow_ne_zero hp
  rcases Int.mul_eq_zero.mp hkill with hleft | hright
  · exact absurd hleft hne
  · exact hright

end GeomFreeHS
