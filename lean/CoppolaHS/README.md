# `CoppolaHS` — Lean 4 Formal Spine (Scoped Geometric Spine Beta)

**Authors:** `ajjax.coppola` *(AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness)* and **Alan J. Coppola** *(Second author and human editor, `ajjcoppola@gmail.com`)*  
**Toolchain:** `leanprover/lean4:v4.35.0-rc3` + `mathlib4` (`1a547d8`)  
**Verification status:** `0 sorry`, `0` custom axioms (`[propext, Classical.choice, Quot.sound]`), `0` warnings (`2894` build jobs).

## Build & Verify

```bash
cd lean/CoppolaHS
lake build CoppolaHS
```

## Five-Module Spine for No Free $\mathbb{Z}_p$-Actions on $M^N$ ($N \ge 6$)

| Module | Role in Two-Part Proof |
|--------|------------------------|
| `CoppolaHS/U1Nowhere1LC.lean` | **Part I (Unconditional):** Coherent covering sections across inverse towers of compact group quotients (`continuous_limitSection`, `isClosedEmbedding_limitSection`), Cantor intersection (`exists_index_subset_of_iInter_subset_isOpen`), and **Theorem U1** (`u1_no_coherent_sections`, `u1_exists_broken_stage` over `YangManifoldPatchSpec`). |
| `CoppolaHS/KaroubiFreeLagrangian.lean` | **Part II (§5):** Explicit $4 \times 2$ free-module reflection Lagrangian $\iota$ over any commutative ring $R$ proving $[M, B] + [M, B(2E-1)] = 2[C, b_0]$ (`piLeft_comp_iota`, `B_tot_iota_zero`, `mem_orthogonal_iff_mem_range_iota`) without Karoubi idempotent completion or Balmer–Schlichting splitting. |
| `CoppolaHS/SpectralFiltrationNilpotence.lean` | **Part II (§6):** $s$-step Čech–Mayer–Vietoris filtration staircase (`iterate_mem_filtration`, `spectral_filtration_nilpotent`) showing $\nu_k = 0$ on $E_\infty \implies \nu_k^s = 0$ on $L_4$. |
| `CoppolaHS/CyclotomicTower.lean` | **Part II (§6):** Prime-power cyclotomic product evaluation (`eval_one_cyclotomic_prime_pow_tower`, `pow_prime_dvd_eval_one_of_cyclotomic_tower`, `abs_lt_pow_of_dvd_eq_zero`). |
| `CoppolaHS/SingleLensFullExclusion.lean` | **Part II (§6):** Single-lens exponent $k=1$ (odd $p$) / $k=2$ ($p=2$) (`lensExponent`, `not_pow_dvd_pow_of_lt`, `not_prime_pow_lensExponent_dvd_two`) and master deduction `no_free_padic_manifold_action_of_poincare_tail` over `SingleLensPoincareTailSpec`. |

For plain-English translations of all 22 definitions, lemmas, theorems, and corollaries, see [`../../docs/LEAN_TO_HUMAN_SUMMARY.md`](../../docs/LEAN_TO_HUMAN_SUMMARY.md) ([`PDF`](../../docs/LEAN_TO_HUMAN_SUMMARY.pdf)), and for our open collaborative review statement see [`../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
