# From Coherent Covering Sections to Poincaré Self-Duality: Excluding Free *p*-Adic Group Actions on Topological Manifolds

**Unified two-part manuscript + Lean 4 formalization (`CoppolaHS`)** — `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, December 7, 2026).

| File | Role |
|------|------|
| [`main.tex`](main.tex) | Complete two-part LaTeX manuscript |
| [`main.pdf`](main.pdf) | Compiled PDF (`tectonic -X compile --only-cached main.tex`) |
| [`../../lean/CoppolaHS/`](../../lean/CoppolaHS/) | Kernel-verified Lean 4 spine (`U1Nowhere1LC`, `KaroubiFreeLagrangian`, `SpectralFiltrationNilpotence`, `CyclotomicTower`, `SingleLensFullExclusion`) |
| [`../../docs/figures/u1_arxiv/`](../../docs/figures/u1_arxiv/) | Figures 1–3 (PNG + SVG) |

## Architecture

- **Part I (§§2–3):** Rules out $1$-LC points in $M^N/\mathbb{Z}_p$ by a 6-line coherent covering-section slice (`U1Nowhere1LC.lean`), proves nontrivial $C_p$-covers exist on every connected open set, and proves via $\mu^N$ ($N \ge 6$) and Raymond's $clc^1_{\mathbb{F}_p}$ shrinking cascade why top-dimensional Poincaré self-duality is necessary.
- **Part II (§§4–6):** Supplies local Poincaré self-duality directly from peer-reviewed foundations (`[CP95]`, `[Ran80I/II]`, `[Ran92]`, `[Wei13]`, `[EdwKir71]`), crediting the 2026 signature paradigm of OpenAI and Dabrowski while eliminating derived sheaves, Karoubi completion, and Balmer–Schlichting splitting via the multi-mode Fourier–Haar lens map $\mathcal{F}_k$, the explicit $4 \times 2$ free-module Lagrangian $\iota$ (`KaroubiFreeLagrangian.lean`), and the Čech–Mayer–Vietoris spectral sequence (`SpectralFiltrationNilpotence.lean` + `SingleLensFullExclusion.lean`).

**Authorship & Open Review:** By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). See [`../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
