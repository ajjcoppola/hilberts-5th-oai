# Free $p$-Adic Actions on Manifolds ($N \ge 6$): Geometric Reading (`free-hs/`)

> **Work in progress into 2027. No new proof of Hilbert–Smith is claimed.** We are looking for geometric realizations of the existing arguments. Interface 7.1 remains an assumption here.

**Author:** **Alan J. Coppola** (`ajjcoppola@gmail.com`; Ph.D., SUNY Binghamton, 1980)  
*(with AI drafting, diagram-code, numerical-check, and Lean-skeleton assistance via Grok Build; see [`../docs/AI_DISCLAIMER.md`](../docs/AI_DISCLAIMER.md))*

## Objective

Study the cleaner, easier **free high-dimensional ($N \ge 6$) subproblem** of the Hilbert–Smith conjecture so that the geometric topologist's core mechanism stands out directly:

1. **Covering towers & inverse limits** pushed to the hilt (`CoveringTower.lean`, nowhere-$1$-LC via Yang 1960),
2. **Smooth pullback lens bundles** $S^{2M-1} \to L^{2M-1}(p^k)$ via two-mode Fourier–Haar averaging,
3. **Ball-by-ball iterated sheet-peeling** ($\nu_k^s = 0$, replacing spectral-sequence bookkeeping),
4. **Three-cylinder cobordisms** ($G_i$-equivariant reflection $J = 2E - 1$ + $4\times 2$ Lagrangian $\iota$, bypassing Karoubi completion), and
5. **Three-line $Q_i$-subcover Fourier restriction** ($p^k \mid \sigma_i$ without cyclotomic polynomials), colliding with $\sigma_i = +2$ at $k=1$ (odd $p$) and $k=2$ ($p=2$, $4 \nmid 2$).

Where the argument invokes shrinking-mesh controlled chain-level symmetric forms, that classical dependency is isolated explicitly as **Interface 7.1 (`GeomPoincareTailSpec`)** and mapped section-by-section against A. Dabrowski's 49-page expanded exposition in [`../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md`](../audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md).

## Directory Map

| Path | Role |
|---|---|
| [`arxiv/`](arxiv/) | **Formal Preprint (`main.pdf`, `main.tex`, `refs.bib`, `arxiv-submission.tar.gz`, `DISTRIBUTION_GUIDE.md`):** 18-page expository & conditional reading with 10 programmatically rendered whiteboard figures (`fig01`–`fig10`), hand-verified bibliography, and Zenodo/arXiv launch guide |
| [`lean-spine/`](lean-spine/) | **Zero-Dependency Lean 4.16.0 Algebraic & Arithmetic Verification Skeleton (`GeomFreeHS`):** 6 modules checking covering-tower deduction (`YangPatchData`, `yangPatchData_nonempty`), sheet-peeling nilpotence, three-cylinder $4\times 2$ Lagrangian, $Q_i$-Fourier periodicity, scale-$0^+$ germ, and finite-stage contradiction (`lake build` ~2s, `0 sorry`, standard axioms only). *Manifold topology and controlled surgery are not formalized here.* |
| [`lean-study/`](lean-study/) | **Geometric Topologist's Lean 4 Learning Workbook:** Hands-on `sorry`-marked exercises + verified `0 sorry` solutions extending `GeomFreeHS` (covering tower, non-free $\mathbb{CP}^2$ Atiyah–Singer defect obstruction, Quinn-index parity generalization, $Q_i$-Fourier re-proof) |
| [`lean-mathlib/`](lean-mathlib/) | Point-set topology Mathlib companion (`U1Nowhere1LC.lean` — `MulAction.isClosedMap_quotient` & closed slice embedding) |
| [`checks/`](checks/) | Three standalone Python numerical verification scripts (`verify_transfer.py`, `verify_witt_geometry.py`, `verify_subcover_avg.py`) |
| [`seminars/`](seminars/) | 4-part Live & YouTube seminar suite (Reveal.js + KaTeX decks, 1920×1080 PDFs, word-for-word `SCRIPT.md` guides, 8 whiteboards `wb01`–`wb08`, `AI_VIDEO_PRODUCTION_GUIDE.md`, and 6 broadcast 1080p60 Manim animations) |
| [`paper/`](paper/) | Companion expository & comparative monograph (reference collateral) |
| [`DEPTH_LEDGER.md`](DEPTH_LEDGER.md) · [`sherlock/`](sherlock/) | Five-depth Sherlock-mode simplification ledger and audit notes |
