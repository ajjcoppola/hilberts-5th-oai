# `GeomFreeHS` — Lean 4 Algebraic and Arithmetic Verification Skeleton

> **Work in progress into 2027. No new proof of Hilbert–Smith is claimed.** These checks cover selected algebraic steps, not the geometric input in Interface 7.1.

This standalone, zero-dependency Lean 4.16.0 library machine-checks the **algebraic, filtration, Lagrangian-cobordism, Fourier-periodicity, and arithmetic-germ lemmas** in [`../arxiv/main.pdf`](../arxiv/main.pdf) with **zero `sorry`** and **zero custom axioms**.

## Honest Scope & Boundary

- **What IS formally verified here:**
  1. Uniqueness of inverse-limit covering sections (`limit_section_unique`) and non-vacuous modus-tollens deductions from Yang's dimension bound (`YangPatchData`, `yangPatchData_nonempty`, `no_coherent_sections_of_yang`, `exists_broken_covering_stage`).
  2. Elementary $s$-step ball-peeling filtration nilpotence (`sheet_peeling_nilpotent`, `off_Qi_trace_eq_zero`).
  3. The full Karoubi-free $4 \times 2$ free-module Lagrangian identity (`SplitReflectionData`, `reflOp_involutive`, `iota_cyl1_osc`/`iota_cyl2_avg1`/`iota_cyl3_avg2`, `piLeft_comp_iota`, `B_tot_iota_zero`, `mem_orthogonal_iff_mem_range_iota`).
  4. The three-line $Q_i$-subcover Fourier-periodicity divisibility lemma (`intSum_mul_of_periodic`, `pow_prime_dvd_signature_of_Qi_restriction`, `pow_prime_dvd_signature_of_factor_through_Qi`).
  5. Scale-$0^+$ germ equivalence and finite-stage arithmetic collision (`GermEq`, `finite_stage_collision`, `not_pow_lensExponent_dvd_two`, `no_free_padic_manifold_action`).
- **What is NOT formalized here:**
  - Topological $N$-manifolds, Haar integration / Fourier–Haar pullback classifying maps, Edwards–Kirby isotopies, controlled symmetric $L$-theory, and well-definedness of $\operatorname{Sign}_{G_i}$ as a homomorphism on the controlled Witt group over $L^{2M-1}(p^k)$. Those geometric and controlled-surgery inputs are packaged explicitly into the interface record `GeomPoincareTailSpec` (Interface 7.1 of `arxiv/main.pdf`).
  - For the Mathlib point-set topology verification of continuity and `IsClosedEmbedding s_∞`, see `../lean-mathlib/U1Nowhere1LC.lean`. For a large-scale Mathlib development of controlled tail signatures, see A. Dabrowski's `HSFormal` (`adbrw/HS_proof`).

## Module-to-Paper Map

| Lean Module | Paper Section & Results | Verified Declarations |
|---|---|---|
| `GeomFreeHS/CoveringTower.lean` | §2 (Prop. 2.1, Thm. 2.3) | `limit_section_unique`, `YangPatchData`, `yangPatchData_nonempty`, `no_coherent_sections_of_yang`, `exists_broken_covering_stage`, `shrinking_cascade_consistent` |
| `GeomFreeHS/SheetPeeling.lean` | §4 (Prop. 4.1) | `iterate_mem_filtration`, `sheet_peeling_nilpotent`, `off_Qi_trace_eq_zero` |
| `GeomFreeHS/ThreeCylinderLagrangian.lean` | §5 (Prop. 5.1, Thm. 5.2) | `reflOp_avg`, `reflOp_osc`, `reflOp_involutive`, `iota_cyl1_osc`, `iota_cyl2_avg1`, `iota_cyl3_avg2`, `piLeft_comp_iota`, `B_tot_iota_zero`, `mem_orthogonal_iff_mem_range_iota` |
| `GeomFreeHS/QiSubcoverFourier.lean` | §6 (Thm. 6.1) | `intSum_mul_of_periodic`, `pow_prime_dvd_signature_of_Qi_restriction`, `pow_prime_dvd_signature_of_factor_through_Qi` |
| `GeomFreeHS/ScaleZeroGerm.lean` | §6 (Prop. 6.3) | `germ_refl`, `germ_symm`, `germ_trans`, `finite_stage_collision` |
| `GeomFreeHS/MasterExclusion.lean` | §7 (Thm. 1.1, Interface 7.1, Thm. 7.2) | `lensExponent`, `two_lt_pow_lensExponent`, `not_pow_lensExponent_dvd_two`, `GeomPoincareTailSpec`, `no_free_padic_manifold_action` |

## Build & Verify (~2 seconds, zero external dependencies)

```bash
cd free-hs/lean-spine
lake clean && lake build
```
