# Coherent Covering Sections, Nowhere-$1$-LC Orbit Spaces, and the Scope of Covering-Tower Obstructions (With Lean 4 Proof)

**Standalone Part I short paper (`ajjax.coppola` and Alan J. Coppola, December 7, 2026)** — **Zero** reliance on OpenAI or Dabrowski machinery; topological core verified in Lean 4 (`CoppolaHS/U1Nowhere1LC.lean`).

| File | Role |
|------|------|
| [`main.tex`](main.tex) | Self-contained arXiv LaTeX source (only peer-reviewed classical citations + Mathlib4) |
| [`main.pdf`](main.pdf) | Compiled PDF (`tectonic -X compile --only-cached main.tex`) |
| [`../../lean/CoppolaHS/CoppolaHS/U1Nowhere1LC.lean`](../../lean/CoppolaHS/CoppolaHS/U1Nowhere1LC.lean) | Kernel-verified Lean 4 proof (`0 sorry`, `#print axioms` = `propext, Classical.choice, Quot.sound`) |
| [`../../docs/figures/u1_arxiv/`](../../docs/figures/u1_arxiv/) | Publication figures (PNG + SVG) |

## Summary of What Is Proved

1. **Theorem 1.1 (`u1_no_coherent_sections`, Lean-verified):** No connected $N$-manifold ($N \ge 1$, including $N \ge 6$) admits a continuous free $\mathbb{Z}_p$-action whose orbit space $M^N/\mathbb{Z}_p$ is semilocally simply connected ($1$-LC) at even one point (no $\dim(Y) < \infty$ assumption needed; separates $p$-adic quotients unconditionally from Walsh's 1976 Cantor decompositions).
2. **Theorem 1.2 (`u1_exists_broken_stage`, Lean-verified):** Every nonempty connected open set $U \subset M^N/\mathbb{Z}_p$ carries a nontrivial unbranched $p$-sheeted covering ($\check{H}^1(U;\mathbb{F}_p) \neq 0$ and $H_1^{\mathrm{sing}}(U;\mathbb{F}_p) \neq 0$).
3. **Theorem 1.3 (`shrinking_cascade_point_intersection_consistent` + Menger $\mu^N$ barrier):** Explains rigorously why U1 alone *cannot* eliminate general non-$1$-LC free $\mathbb{Z}_p$-actions in dimension $N \ge 6$ ($\mu^N$ is $LC^{N-1}$ and admits free $\mathbb{Z}_p$-actions; Raymond's $clc^1_{\mathbb{F}_p}$ shrinks $U_1 \supsetneq U_2 \supsetneq \cdots$ to $\{y_0\}$ of dimension $0 \le N$).

**Authorship & Open Review:** By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). See [`../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
