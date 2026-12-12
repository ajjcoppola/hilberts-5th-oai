/-!
# GeomFreeHS.QiSubcoverFourier

Formalizes the **three-line `Q_i`-subcover Fourier restriction divisibility lemma**
corresponding to **Section 6 (`Theorem 6.1`)** of `arxiv/main.tex`,
replacing cyclotomic polynomials and Gauss's lemma with character periodicity.

## Mathematical idea

Let `G_i = C_{p^a}` and `Q_i = p^k G_i ≅ C_{p^{a-k}}` (`a ≥ k`), so the index is
`[G_i : Q_i] = p^k` and `|Q_i| = q := p^(a - k)` with `p^a = p^k * q`.

1. By sheet-peeling (`GeomFreeHS.SheetPeeling.off_Qi_trace_eq_zero`),
   `Sign_{G_i}(g) = 0` for all `g ∉ Q_i`.
2. By discrete Fourier inversion on `G_i`, each character eigenspace integer
   signature `m_j ∈ ℤ` (`0 ≤ j < p^a`) satisfies
   ```
     m_j = (1 / |G_i|) ∑_{g ∈ Q_i} Sign_{G_i}(g) · conj(χ_j(g)),
   ```
   which depends **only on the restriction** `χ_j|_{Q_i}`.
3. Since `χ_{j + c · q}|_{Q_i} = χ_j|_{Q_i}` for every shift `0 ≤ c < p^k`,
   the function `m : Nat → Int` is **`q`-periodic**: `m (j + q) = m j`.
4. Summing `m j` over `j = 0, ..., p^k · q - 1` decomposes into `p^k` identical
   blocks of length `q`, yielding
   ```
     σ = ∑_{j = 0}^{p^k · q - 1} m_j  =  p^k · ∑_{r = 0}^{q - 1} m_r  ∈  p^k ℤ!
   ```

**Zero cyclotomic polynomials. Zero Gauss's lemma. Zero external dependencies. Zero `sorry`.**

Author: Alan J. Coppola (with AI assistance via Grok Build).
-/

namespace GeomFreeHS

/-- Sum of an integer sequence `f : Nat → Int` on `[start, start + len)`. -/
def intSum (f : Nat → Int) (start : Nat) : Nat → Int
  | 0 => 0
  | n + 1 => intSum f start n + f (start + n)

/-- Splitting a sum of length `len₁ + len₂` into two contiguous blocks. -/
theorem intSum_add (f : Nat → Int) (start len₁ len₂ : Nat) :
    intSum f start (len₁ + len₂) =
      intSum f start len₁ + intSum f (start + len₁) len₂ := by
  induction len₂ with
  | zero =>
    simp [intSum]
  | succ n ih =>
    have h1 : start + (len₁ + n) = (start + len₁) + n := (Nat.add_assoc start len₁ n).symm
    calc intSum f start (len₁ + (n + 1))
        = intSum f start ((len₁ + n) + 1) := by rw [Nat.add_assoc]
      _ = intSum f start (len₁ + n) + f (start + (len₁ + n)) := rfl
      _ = (intSum f start len₁ + intSum f (start + len₁) n) + f ((start + len₁) + n) := by rw [ih, h1]
      _ = intSum f start len₁ + (intSum f (start + len₁) n + f ((start + len₁) + n)) := Int.add_assoc _ _ _
      _ = intSum f start len₁ + intSum f (start + len₁) (n + 1) := rfl

/-- If `f` is `q`-periodic (`∀ j, f (j + q) = f j`), shifting any sum block
by `q` leaves its value unchanged. -/
theorem intSum_shift_periodic (f : Nat → Int) (q : Nat)
    (hper : ∀ j : Nat, f (j + q) = f j) (start len : Nat) :
    intSum f (start + q) len = intSum f start len := by
  induction len with
  | zero => rfl
  | succ n ih =>
    have hshift : (start + q) + n = (start + n) + q := by omega
    unfold intSum
    rw [ih, hshift, hper (start + n)]

/-- Shifting a `q`-periodic sum block by `c * q` leaves its value unchanged. -/
theorem intSum_shift_mul_periodic (f : Nat → Int) (q : Nat)
    (hper : ∀ j : Nat, f (j + q) = f j) (c len : Nat) :
    intSum f (c * q) len = intSum f 0 len := by
  induction c with
  | zero => simp
  | succ k ih =>
    have hmul : (k + 1) * q = k * q + q := Nat.succ_mul k q
    rw [hmul, intSum_shift_periodic f q hper (k * q) len, ih]

/-- **Core Block-Periodicity Sum Identity.**
For any `q`-periodic function `m : Nat → Int` (`m (j + q) = m j`), the sum
over `d` full periods (`d * q` characters) equals `d` times the sum over one
period `[0, q)`. -/
theorem intSum_mul_of_periodic (m : Nat → Int) (d q : Nat)
    (hper : ∀ j : Nat, m (j + q) = m j) :
    intSum m 0 (d * q) = (d : Int) * intSum m 0 q := by
  induction d with
  | zero =>
    simp [intSum]
  | succ c ih =>
    have hmul : (c + 1) * q = c * q + q := Nat.succ_mul c q
    rw [hmul, intSum_add m 0 (c * q) q, Nat.zero_add, ih,
        intSum_shift_mul_periodic m q hper c q]
    have hcast : ((c + 1 : Nat) : Int) = (c : Int) + 1 := by omega
    rw [hcast, Int.add_mul, Int.one_mul]

/-- **Theorem 6.1 (3-Line `Q_i`-Subcover Fourier Divisibility).**
Let `G_i = C_{p^a}` and `Q_i = p^k G_i` (`k ≤ a`), so `|G_i| = p^k · p^(a - k)`.
Suppose the integer character-eigenspace signatures `m : Nat → Int` depend only
on the restriction `χ_j|_{Q_i}` — equivalently, `m` is `p^(a - k)`-periodic.
Then the ordinary signature `σ = ∑_{j=0}^{p^a - 1} m_j` is divisible by `p^k`! -/
theorem pow_prime_dvd_signature_of_Qi_restriction
    (p a k : Nat) (hka : k ≤ a) (m : Nat → Int)
    (hper : ∀ j : Nat, m (j + p ^ (a - k)) = m j) :
    ((p ^ k : Nat) : Int) ∣ intSum m 0 (p ^ a) := by
  have hexp : p ^ a = p ^ k * p ^ (a - k) := by
    rw [← Nat.pow_add, Nat.add_sub_cancel' hka]
  rw [hexp, intSum_mul_of_periodic m (p ^ k) (p ^ (a - k)) hper]
  exact ⟨intSum m 0 (p ^ (a - k)), rfl⟩

/-- Convenience restatement using `m_j = F(j mod q)` directly: any function
factoring through the `p^k`-to-`1` restriction map `j ↦ j % p^(a - k)`
automatically satisfies `p^k`-periodicity, so `p^k ∣ σ`. -/
theorem pow_prime_dvd_signature_of_factor_through_Qi
    (p a k : Nat) (hka : k ≤ a)
    (m : Nat → Int) (mQ : Nat → Int)
    (hfactor : ∀ j : Nat, m j = mQ (j % p ^ (a - k))) :
    ((p ^ k : Nat) : Int) ∣ intSum m 0 (p ^ a) := by
  apply pow_prime_dvd_signature_of_Qi_restriction p a k hka m
  intro j
  rw [hfactor (j + p ^ (a - k)), hfactor j, Nat.add_mod_right]

end GeomFreeHS
