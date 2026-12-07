# Fourier–Haar Lens Modes, Fixed-Point Excision, and a Karoubi-Free Reflection

**Research note (`ajjax.coppola` and Alan J. Coppola)** — December 7, 2026.

| File | Role |
|------|------|
| [`main.tex`](main.tex) | Standalone LaTeX source |
| [`main.pdf`](main.pdf) | Compiled PDF (`tectonic -X compile main.tex`) |
| [`../../scripts/fourier_haar_geometric_note_checks.py`](../../scripts/fourier_haar_geometric_note_checks.py) | Exact rational & numerical verification suite (`5/5 PASS`) |
| [`../../docs/FOURIER_HAAR_GEOMETRIC_NOTE.md`](../../docs/FOURIER_HAAR_GEOMETRIC_NOTE.md) | Web-readable Markdown edition |

## Four unconditional theorems in this note

1. **Theorem 2.1 (Higher-dimensional Pardon Urysohn shells):** Pardon's two-scale hull $Z = K \cup L$ and Haar-invariant metric extend to every dimension $N \ge 3$ to give strictly $\mathbb{Z}_p$-invariant level sets $\Sigma_t$ with nontrivial action on $\check{H}^1(\Sigma_t;\mathbb{Z})$.
2. **Theorem 2.2 (Smooth 4-manifold fixed-point counterexample):** On $\Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1 \times S^3)^{\# p}$, $C_p$ acts smoothly and nontrivially on $H^1(\Sigma^4;\mathbb{Z})$ while fixing $H_2(\Sigma^4;\mathbb{Z}) = \langle +1 \rangle$ ($\sigma = 1 \notin p\mathbb{Z}$), balanced by three Atiyah–Singer cotangent fixed-point defects. Excising $\mathrm{Fix}(p^{k-1}H)$ is therefore geometrically mandatory in dimension $\ge 4$.
3. **Theorem 3.1 & Theorem 4.1 (Multi-mode Fourier–Haar lens map & single-lens $p^k$-divisibility):** Integrating smooth Euclidean bumps against $\overline{\chi_k}$ embeds a $p^{k-1}H$-free chart ball into $B^n \times S^{2M-1}$ covering a single lens space $L^{2M-1}(p^k)$, where permutation nilpotence forces $\prod_{r=0}^{k-1}\Phi_{p^{a-r}}(1) = p^k \mid \sigma$ in one shot.
4. **Theorem 5.1 (Karoubi-free reflection & explicit $4 \times 2$ free-module Lagrangian $\iota$):** Replaces Karoubi idempotent completion and Balmer–Schlichting splitting by $[\mathcal{C}, \Phi/2] + [\mathcal{C}, \Phi_{\mathrm{refl}}/2]$ and an explicit $4 \times 2$ free-module Lagrangian $\iota$, giving signature $+2$ vs. $p^k \mid 2$ ($k=1$ for odd $p$, $k=2$ for $p=2$).

**Authorship & Open Review:** By `ajjax.coppola` (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, `ajjcoppola@gmail.com`). Full topological-manifold exclusion remains relative to the shrinking-mesh carrier and sequence-tail framework (`SingleLensPoincareTailSpec`). See [`../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf`](../../docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.pdf).
