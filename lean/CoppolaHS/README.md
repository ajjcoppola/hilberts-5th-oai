# CoppolaHS — Lean extension on Dabrowski arithmetic

Archive-paper formalization layer (Alan J. Coppola, 2026-10-17).

**AI disclaimer:** This work is AI-assisted and AI-generated using Cursor, with Grok, Anthropic, and OpenAI models, under the author’s direction. See [`../../docs/AI_DISCLAIMER.md`](../../docs/AI_DISCLAIMER.md).

| Module | Role |
|--------|------|
| `CyclotomicTower.lean` | `p^k ∣ F(1)` from a product of `k` prime-power cyclotomics (Theorem F arithmetic) |
| `QuinnIndex.lean` | Abstract `I(X) ≡ 1 (mod 8)` + product formula hypotheses |
| `PadicExclusionENR.lean` | Conditional Theorems E/F shells |
| `ChallengeENR.lean` / `SolutionENR.lean` | Comparator-style statement + relative solution notes |
| `DranishnikovHM6.lean` | Borel-join connectivity, Dranishnikov cup-length valuation gate, HM-6 escape from ENR packaging (2026-10-18) |
| `U1Nowhere1LC.lean` | **Coherent covering sections, Cantor nested-compactness continuity, closed slice embedding (`IsClosedEmbedding`), Theorem U1 (`u1_no_coherent_sections`), broken stage (`u1_exists_broken_stage`), & shrinking-$U_k$ sharpness (`0 sorry`, `#print axioms` = `propext, Classical.choice, Quot.sound`)** |
| `KaroubiFreeLagrangian.lean` | **Explicit $4\times 2$ free-module block Lagrangian `iota` (`piLeft_comp_iota`, `B_tot_iota_zero`, `mem_orthogonal_iff_mem_range_iota`) over arbitrary commutative rings (`0 sorry`)** |
| `SpectralFiltrationNilpotence.lean` | **Čech–Mayer–Vietoris spectral sequence abutment filtration nilpotence (`spectral_filtration_nilpotent`: $\nu = 0$ on $F^a/F^{a+1} \Rightarrow \nu^s = 0$, constructive `propext, Quot.sound`)** |
| `SingleLensFullExclusion.lean` | **Single-lens coset freeness (`not_pow_dvd_pow_of_lt`), unified $p=2$/odd-$p$ arithmetic (`not_prime_pow_lensExponent_dvd_two`), & master exclusion deduction (`no_free_padic_manifold_action_of_poincare_tail`)** |

**Upstream Dabrowski pin:** `dabrowski/upstream-palomar/` @ `b75523f` (`palomar-review/module-system-20261015`), Lean `v4.35.0-rc3`, mathlib `1a547d8`.

**Honest boundary:** no controlled L-theory reimplementation of Dabrowski §§7–13 for ENRs. Geometric BFMW / OpenAI / Dabrowski inputs remain named hypotheses. HM-6 continuous $clc_{\mathbb{Z}}$ glue is not formalized.

## Build (mathlib)

```bash
source ~/.elan/env
cd lean/CoppolaHS
lake exe cache get
lake build CoppolaHS
```

## Build Dabrowski HSFormal

```bash
cd dabrowski/upstream-palomar
lake exe cache get
lake build HSFormal
# then: lake env lean --run … or #print axioms via a small driver
```
