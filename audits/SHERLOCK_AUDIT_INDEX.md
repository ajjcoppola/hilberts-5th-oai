# Sherlock-Mode Audit Index: The 2026 Hilbert–Smith Preprints & Our Free $N \ge 6$ Reading

> **Work in progress into 2027. No new proof of Hilbert–Smith is claimed.** These are reading notes and checks on individual steps, not certification of either preprint.

**Author:** **Alan J. Coppola** (`ajjcoppola@gmail.com`) *(with AI-assisted verification via Grok Build)*

This directory collects independent reverse-verification audits of the two major 2026 preprints claiming the Hilbert–Smith conjecture in every finite dimension, together with a direct interface map to our cleaner **free $N \ge 6$ geometric reading** in [`../free-hs/`](../free-hs/).

---

## Side-by-Side Comparison

| Proof / Program | Date | Scope | Primary Algebraic Engine | Divisibility Mechanism | Lean 4 Verification | Audit Deliverables |
|---|---|---|---|---|---|---|
| **OpenAI** (*The Hilbert–Smith conjecture in every finite dimension*) | Sept. 23, 2026 | General effective $\mathbb{Z}_p$ on finite-dim manifolds | Derived-category sheaf Witt groups + signature lattice on $S^d$ | Equal parts $4/p^k$ via sheaf Witt transfer | None released | [`openai-2026-09/Hilbert_Smith_Audit.pdf`](openai-2026-09/Hilbert_Smith_Audit.pdf) · [`01_proof_overview.md`](openai-2026-09/01_proof_overview.md) · [`02_audit_ledger.md`](openai-2026-09/02_audit_ledger.md) · [`03_sponge_stress_test.md`](openai-2026-09/03_sponge_stress_test.md) |
| **A. Dabrowski** (*Integral tail signatures and the Hilbert–Smith conjecture* + 49-pp expanded exposition) | Oct. 8 & Oct. 12, 2026 | General effective $\mathbb{Z}_p$ on finite-dim manifolds | Controlled symmetric $L_4(\mathcal{A}_G(T))$ + Karoubi localization `[CP95]` + Balmer–Schlichting `[BS01]` idempotent splitting | Mayer–Vietoris nilpotence $\nu^s = 0$ + character detector $\implies 1 \in p\mathbb{Z}$ | `adbrw/HS_proof/HSFormal` (239 Lean `v4.35.0-rc3` files, `SafeVerify`/`comparator`) | [`dabrowski-2026-10/docs/Dabrowski_HS_Audit.pdf`](dabrowski-2026-10/docs/Dabrowski_HS_Audit.pdf) · [`05_vs_openai.md`](dabrowski-2026-10/docs/05_vs_openai.md) · [`tail_signatures_expanded.pdf`](dabrowski-2026-10/tail_signatures_expanded.pdf) · [**Expanded Addendum**](dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md) |
| **Coppola Free-HS ($N \ge 6$)** (*A Geometric Reading of the Free $p$-Adic Manifold Exclusion*) | Dec. 2026 | **Free** $\mathbb{Z}_p$ on topological $N$-manifolds ($N \ge 6$), **conditional on Interface 7.1** | Covering towers + 2-mode Fourier–Haar pullback to $L^{2M-1}(p^k)$ + $G_i$-equivariant reflection $J = 2E - 1$ + 3-cylinder $4\times 2$ Lagrangian (**no Karoubi/BS splitting**) | Ball-by-ball sheet-peeling ($\nu_k^s = 0$) + 3-line $Q_i$-subcover Fourier restriction ($p^k \mid 2$, $k=2$ at $p=2$) | `free-hs/lean-spine/` (6 zero-dep algebraic skeleton modules, `0 sorry`) + `U1Nowhere1LC.lean` | [`../free-hs/arxiv/main.pdf`](../free-hs/arxiv/main.pdf) · [`../free-hs/DEPTH_LEDGER.md`](../free-hs/DEPTH_LEDGER.md) |

---

## Key Audit Findings Across Both 2026 Papers

1. **Shared Mathematical Family:** Neither 2026 argument uses Yang's cohomological dimension raising (1960) or Pardon's 3-manifold minimal-surface / mapping-class theorem (2013). Both manufacture a **persistent integral signature unit** from a Euclidean chart and Haar averaging, then force **$p$-divisibility** via local covering trivializations over a fixed compact free detector space.
2. **Sharpest Counterexample Gates:**
   - **Menger compactum $\mu^N$ ($N \ge 6$):** Admits a free $\mathbb{Z}_p$-action (Bestvina 1988, Dranishnikov 1988/1995), proving covering-tower nowhere-$1$-LC alone cannot exclude $\mathbb{Z}_p$; local manifold Poincaré duality is essential.
   - **Linear $C_p$-rotation on $\mathbb{CP}^2$ (odd $p \ge 3$):** Has $\sigma = +1 \notin p\mathbb{Z}$ balanced by 3 isolated fixed points (Atiyah–Singer 1968), proving freeness (or explicit fixed-point excision/compression) is mandatory in dimension $\ge 4$.
   - **Prime $p = 2$ parity:** Any reflection doubling ($\sigma = +2$) requires exponent $k = 2$ ($L^{2M-1}(4)$, $4 \nmid 2$) because $2 \mid 2$ produces no contradiction.
3. **Why Start with Free $N \ge 6$:** Studying the free high-dimensional case removes fixed-point strata, Balmer–Schlichting Karoubi completion, and 4D surgery obstructions, leaving the controlled chain extraction (**Interface 7.1 / `GeomPoincareTailSpec`**) isolated cleanly in one place—and directly cross-indexed against Dabrowski's 49-page expanded exposition.
