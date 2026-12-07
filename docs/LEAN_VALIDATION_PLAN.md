# Lean 4 Validated Proofs Plan (`lean/CoppolaHS` v2)

**Author:** Alan J. Coppola (`ajjcoppola@gmail.com`)  
**Date:** December 5, 2026  
**Existing Lean package:** [`../lean/CoppolaHS/`](../lean/CoppolaHS/) (`leanprover/lean4:v4.35.0-rc3`, Mathlib `1a547d8`)

---

## 1. Current Baseline & Verification Gate

Our existing Lean 4 library `lean/CoppolaHS/` already compiles cleanly via `lake build CoppolaHS` with five foundational modules:
- `CyclotomicTower.lean` — proves $\prod_{i < k} \Phi_{p^{a+1-i}}(1) = p^k$ and $|I| < p^k \land p^k \mid I \Rightarrow I = 0$.
- `QuinnIndex.lean` — formalizes $I(X) \equiv 1 \pmod 8$ and multiplicativity $I(X \times Y) = I(X) I(Y)$.
- `PadicExclusionENR.lean` & `ChallengeENR.lean` — conditional exclusion shells for HM-5.
- `DranishnikovHM6.lean` — Borel-join connectivity, cup-length valuation gates, and HM-6 ENR-escape arithmetic.

**Axiom & Soundness Gate:** Every unconditional module below must compile with **zero `sorry`**, **zero custom `axiom`**, **zero `native_decide`**, and pass `#print axioms` using **only** `{propext, Classical.choice, Quot.sound}`. Any external/classical input in a relative theorem (such as Yang's $\dim_{\mathbb{Z}}(U) = N+2$ or the controlled carrier-tail interface) must be passed explicitly as a `structure` parameter in the theorem type signature.

---

## 2. Five-Tier Formalization Roadmap

### Tier 1 — Exact Algebra, $4 \times 2$ Free-Module Lagrangian, and Spectral Filtration (Immediate, 100% Mathlib-Ready)

1. **`CoppolaHS/SingleLensDivisibility.lean` (Validates Theorem U4):**
   - Formalize the coset permutation character of $G = \mathbb{Z}/p^a\mathbb{Z}$ on $G/Q \cong \mathbb{Z}/p^k\mathbb{Z}$ ($k \le a$), proving $\chi_{\tau_k}(g^{p^r}) = 0$ for all $0 \le r < k$.
   - Chain pairwise coprimality of $\Phi_{p^{a-r}}(t)$ in Mathlib into `CyclotomicTower.pow_prime_dvd_eval_one_of_cyclotomic_tower` to prove $p^k \mid F(1) = \sigma$.
   - Discharge the unified arithmetic contradiction `¬ ((p : ℤ) ^ k ∣ 2)` for $(p \ge 3, k = 1)$ and $(p = 2, k = 2)$.
2. **`CoppolaHS/KaroubiFreeLagrangian.lean` (Validates Theorem U5):**
   - Define the $4 \times 2$ block linear map $\iota : \mathcal{C}\oplus C \to \mathcal{C}\oplus\mathcal{C}\oplus C\oplus C$, $(z,w) \mapsto (z,\, z - v(uz) + vw,\, uz,\, w)$, over any commutative ring $R$ with $1/2$.
   - Prove `pi_left_comp_iota = id`, `iota_isotropic` ($\iota^T \mathbf{B}\iota = 0$), and `mem_orthogonal_iff_mem_range_iota` ($(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota$).
   - Prove positive rational scaling invariance of signature (`q_i⁻¹ > 0 ⇒ sig = +2`).
3. **`CoppolaHS/SpectralFiltrationNilpotence.lean` (Validates Theorem 5.2):**
   - Prove that if an additive endomorphism $\nu$ maps each step $F^a$ into $F^{a+1}$ along an $s$-step filtration $F^0 = L \supset \cdots \supset F^s = 0$ ($\nu = 0$ on $E_\infty^a = F^a/F^{a+1}$), then $\nu^{[s]} = 0$.

### Tier 2 — Exact Cyclotomic Proof of the 4-Manifold Fixed-Point Counterexample (Validates Theorem U2.2)

4. **`CoppolaHS/FourManifoldCounterexample.lean`:**
   - Express the three Atiyah–Singer cotangent terms on $\Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1\times S^3)^{\# p}$ algebraically in $\mathbb{Q}(\zeta_p)$ (zero floating-point approximations) and prove via `field_simp; ring` for every odd prime $p \ge 3$ and primitive $p$-th root $\zeta$:
     $$\frac{(\zeta + 1)(\zeta^2 + 1)}{(\zeta - 1)(\zeta^2 - 1)} + \frac{(\zeta^{-1} + 1)(\zeta + 1)}{(\zeta^{-1} - 1)(\zeta - 1)} + \frac{(\zeta^{-2} + 1)(\zeta^{-1} + 1)}{(\zeta^{-2} - 1)(\zeta^{-1} - 1)} = 1.$$
   - Combine with the $\mathbb{Z}[C_p]$-representation on $H^1(\Sigma^4)$ and trivial action on $H_2(\Sigma^4) = \langle +1 \rangle$ to certify Theorem U2.2 unconditionally.

### Tier 3 — Mathlib Haar Measure & Covering-Tower Topology (Validates Theorems U3 & U1)

5. **`CoppolaHS/FourierHaarLensMap.lean` (Validates Theorem U3):**
   - Use Mathlib's `MeasureTheory.Measure.haarMeasure` on compact Hausdorff groups $H$ to prove $\chi_k$-equivariance $F_{\chi_k}(gx) = \chi_k(g)F_{\chi_k}(x)$, disjointness of $(a + p^k H)x_0$ when $H_{x_0} \le p^k H$, and strict positivity $\int_H \overline{\chi_k}\,\phi_{x_0} = p^{-k} > 0$.
6. **`CoppolaHS/WalshNowhere1LC.lean` (Validates Theorem U1):**
   - Construct the explicit $G$-equivariant homeomorphism $\varprojlim_k (U \times G/K_k) \simeq U \times G$ and closed topological slice embedding $U \hookrightarrow q^{-1}(U)$, $u \mapsto (u, 0)$, deducing `¬ SemilocallySimplyConnectedAt Y⁰ y₀` from a transparent `CohomologicalDimensionSpec` hypothesis (`dimZ_mono_closed` + `yang_dimZ_orbit`).

### Tier 4 — End-to-End Relative Shells & Automated Axiom Checker

7. **`CoppolaHS/FreeRnExclusionShell.lean` + `scripts/check_lean_axioms.sh`:**
   - Wire Tiers 1–3 into the machine-checked proof of Corollary R3 given `CarrierTailInterface`, plus an automated shell gate verifying `#print axioms` on every exported theorem.

### Tier 5 — Optional Upstream `HSFormal` Karoubi-Elimination Branch

8. **Karoubi-free refactor of `HSFormal` (`dabrowski/upstream-palomar/`):**
   - Replace Balmer–Schlichting Karoubi completion (`GraphCorner` / `Karoubi`) in a branch of `HSFormal` by `KaroubiFreeLagrangian.lean` + `SingleLensDivisibility.lean`, cutting formal proof complexity while keeping Comparator green.

---

## 3. Summary Matrix

| Tier | Target Theorems | Mathlib Readiness | Est. Size |
|------|-----------------|-------------------|-----------|
| **Tier 1** | U4, U5, Thm 5.2 ($p^k \mid \sigma$, $4\times 2$ $\iota$, $\nu^s=0$) | 100% ready | ~350 LOC |
| **Tier 2** | U2.2 ($\Sigma^4$ Atiyah–Singer defect $= 1$) | 100% ready | ~120 LOC |
| **Tier 3** | U3, U1 (Fourier–Haar lens map, Walsh nowhere-$1$-LC) | High (`haarMeasure`, `TopCat`) | ~400 LOC |
| **Tier 4** | R3 shell + automated `#print axioms` CI gate | 100% ready | ~150 LOC |
| **Tier 5** | Upstream `HSFormal` Karoubi-free branch | Needs 15 GB `HSFormal` cache | Refactor |

*AI disclosure:* Developed by Alan J. Coppola with AI assistance in Cursor (Grok, Anthropic, and OpenAI models).
