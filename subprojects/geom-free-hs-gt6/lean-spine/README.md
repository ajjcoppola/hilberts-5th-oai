# `GeomFreeHS` — Self-Contained Lean 4 Formal Spine for the arXiv Paper

This standalone Lean 4 library formalizes every algebraic, covering-tower, filtration, Lagrangian-cobordism, Fourier-restriction, scale-\(0^+\)-germ, and parity-contradiction theorem in the formal arXiv manuscript [`../arxiv/main.pdf`](../arxiv/main.pdf) with **zero external dependencies** (no Mathlib download required) and **zero `sorry`**.

## Module-to-Paper Map

| Lean Module | Paper Section & Theorems | Core Verified Theorems |
|---|---|---|
| `GeomFreeHS/CoveringTower.lean` | §2 (Prop. 2.1, Thm. 2.2) | `limit_section_unique`, `no_coherent_sections_of_yang`, `exists_broken_covering_stage`, `shrinking_cascade_consistent` |
| `GeomFreeHS/SheetPeeling.lean` | §4 (Prop. 4.1) | `iterate_mem_filtration`, `sheet_peeling_nilpotent`, `off_Qi_trace_eq_zero` |
| `GeomFreeHS/ThreeCylinderLagrangian.lean` | §5 (Prop. 5.1, Thm. 5.2) | `reflOp_avg`, `reflOp_osc`, `reflOp_involutive`, `iota_cyl1_osc`, `iota_cyl2_avg1`, `iota_cyl3_avg2`, `piLeft_comp_iota`, `B_tot_iota_zero`, `mem_orthogonal_iff_mem_range_iota` |
| `GeomFreeHS/QiSubcoverFourier.lean` | §6 (Thm. 6.1) | `intSum_mul_of_periodic`, `pow_prime_dvd_signature_of_Qi_restriction`, `pow_prime_dvd_signature_of_factor_through_Qi` |
| `GeomFreeHS/ScaleZeroGerm.lean` | §6 (Prop. 6.2) | `germ_refl`, `germ_symm`, `germ_trans`, `finite_stage_collision` |
| `GeomFreeHS/MasterExclusion.lean` | §7 (Thm. 1.1, Thm. 7.1) | `lensExponent`, `two_lt_pow_lensExponent`, `not_pow_lensExponent_dvd_two`, `GeomPoincareTailSpec`, `no_free_padic_manifold_action` |

*(For the Mathlib point-set topology twin proving continuity and `IsClosedEmbedding s_∞` via `MulAction.isClosedMap_quotient`, see `../../../lean/CoppolaHS/CoppolaHS/U1Nowhere1LC.lean`.)*

## Build & Verify (takes ~2 seconds)

```bash
cd subprojects/geom-free-hs-gt6/lean-spine
lake build
```

Verify zero `sorry` and zero custom axioms:
```bash
lake env lean -e 'import GeomFreeHS'
```
