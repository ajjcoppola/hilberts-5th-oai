# Geometric Simplification Subproject: `geom-free-hs-gt6`

**Checkpoint (do not merge to `main` yet):** [`checkpoint/geom-free-hs-gt6-2026-12-10`](CHECKPOINT_2026-12-10.md) — five-depth Sherlock+`/loop` freeze from 2026-12-10 on branch `free-hs-gt6`.

**Template base:** [`cursor/free-hs-gt6-figures-arxiv-9d15`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/cursor/free-hs-gt6-figures-arxiv-9d15)  
**Cross-pollinated with:**
- `papers/free-padic-manifold-exclusion/` (Unified Part I + Part II Scoped Geometric Spine Beta)
- `papers/free-rn-geometric-hs/` (Binghamton $\mathbb{R}^N$ geometry, Walsh, Siebenmann, Edwards–Kirby, Serre AHSS)
- `papers/fourier-haar-geometric-crux/` (Two-mode Fourier–Haar map, smooth $\Sigma^4$ fixed-point trap, $4\times 2$ Lagrangian)
- `papers/u1-orbit-1lc-lean/` (Nowhere-$1$-LC covering-section obstruction & Menger $\mu^N$ barrier)
- `free-hs-gt6/` (Zero-`sorry` Lean 4 spine `FreeHSGt6`, Archive & Seminar papers)

## Objective

Recursively simplify the free $N \ge 6$ Hilbert–Smith exclusion proof across **5 Sherlock-Mode + `/loop` passes (Depth 1 → Depth 5)** so that a geometric or algebraic topologist can read the entire argument through:
1. **Covering spaces & inverse limits** pushed to the hilt,
2. **Geometric classes that persist** (or crisp geometric interpretations of nilpotence, Lagrangians, and Witt theory where algebra is genuinely indispensable),
3. **Programmatically verified pictures, tables, and commutative diagrams** (fixing the mathematical errors in `9d15`'s three AI-generated JPGs).

## Directory Map

| Path | Role |
|------|------|
| `DEPTH_LEDGER.md` | Live tracking table of Depth 1..5 simplifications & counterexample gates |
| `sherlock/depth{1..5}_sherlock.md` | Six-step Sherlock Mode audits at each depth |
| `paper/main.tex` & `paper/main.pdf` | Evolving geometric arXiv-style manuscript (template derived from `9d15`) |
| `figures/` | High-DPI PNG + SVG programmatic geometric figures |
| `scripts/draw_geom_figures.py` | Reproducible figure renderer |
| `checks/` | Python verification scripts for covering transfers, Witt cobordism, cyclotomic averaging |
| `seminars/` | 4-part Live & YouTube seminar suite (Reveal.js + KaTeX decks, 1920×1080 PDFs, word-for-word scripts, 8 upgraded geometric whiteboards `wb01`–`wb08`, AI Video Production Playbook) |
