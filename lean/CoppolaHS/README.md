# `CoppolaHS` — Lean 4 Formal Spine (Scoped Geometric Spine Beta)

**Author:** Alan J. Coppola (`ajjcoppola@gmail.com`)  
**Toolchain:** `leanprover/lean4:v4.29.0-rc8` + `mathlib4`  
**Verification status:** `0 sorry`, `0` custom axioms (`[propext, Classical.choice, Quot.sound]`), `0` warnings.

## Build & Verify

```bash
cd lean/CoppolaHS
lake build CoppolaHS
```

## Five-Module Spine for No Free $\mathbb{Z}_p$-Actions on $M^N$ ($N \ge 6$)

| Module | Role in Two-Part Proof |
|--------|------------------------|
| `CoppolaHS/U1Nowhere1LC.lean` | **Part I (Unconditional):** Coherent covering sections across inverse towers of compact group quotients (`exists_continuous_section_of_coherent`), Cantor intersection (`eventually_subset_of_iInter_subset`), and **Theorem U1** (`not_hasCoherentSectionTower` / `not_exists_continuous_section_of_connected_free_prof`). |
| `CoppolaHS/KaroubiFreeLagrangian.lean` | **Part II (§5):** Explicit $4 \times 2$ free-module reflection Lagrangian $\iota$ over any commutative ring $R$ proving $[\Phi] + [\Phi_{\mathrm{refl}}] = 0$ (`isotropic_sum_form`, `direct_sum_decomposition`) without $\tfrac{1}{2} \in R$ or Karoubi idempotent completion. |
| `CoppolaHS/SpectralFiltrationNilpotence.lean` | **Part II (§6):** $s$-step Čech–Mayer–Vietoris filtration staircase (`endomorphism_pow_vanishes_of_graded_zero`) showing $\nu_k = 0$ on $E_\infty \implies \nu_k^s = 0$ on $L_4$. |
| `CoppolaHS/CyclotomicTower.lean` | **Part II (§7):** Cyclotomic trace / rank-versus-divisibility contradiction at finite stages (`cyclotomic_stage_contradiction`, `tower_contradiction`). |
| `CoppolaHS/SingleLensFullExclusion.lean` | **Part II (§7–§8):** Single-lens exponent $k=1$ (odd $p$) / $k=2$ ($p=2$), `lensFactor_ge_three`, `no_two_divisible_by_lens_factor`, and top-level relative spine `no_free_padic_manifold_action_ge_6` over `ClassicalManifoldSurgeryInterface`. |

For human-readable translations of all 22 definitions, lemmas, theorems, and corollaries, see [`../../docs/LEAN_TO_HUMAN_SUMMARY.md`](../../docs/LEAN_TO_HUMAN_SUMMARY.md) ([`PDF`](../../docs/LEAN_TO_HUMAN_SUMMARY.pdf)).
