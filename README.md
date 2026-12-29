# Reading Hilbert–Smith as a geometric topologist

> **Work in progress, continuing into 2027. We claim no new proof of Hilbert–Smith.** This repository is a record of our reading of the OpenAI and Alex Dabrowski arguments. The release number identifies a collection of study materials, not a completed proof.

I worked on Hilbert–Smith as a graduate student at Binghamton. When I [read the news in October](https://mathoverflow.net/questions/515824/how-to-complete-an-ai-generated-verification-of-an-openai-proof-for-the-hilbert), I wanted to understand the arguments for myself. I wrote about [that first reading](https://ajjcop.substack.com/p/hilberts-5th-and-the-hilbertsmith) and [the geometric questions I’m taking into 2027](https://ajjcop.substack.com/p/reading-the-2026-hilbertsmith-proofs).

The question now is concrete. Can we build a geometric object whose boundary and symmetries realize a step described in algebra? We are starting from first principles with free actions in dimensions six and higher. **Interface 7.1 is assumed here, not proved.** The Lean files check selected algebraic steps. Neither those checks nor our audits verify the entire argument. Older drafts should be read in that light.

**Author:** **Alan J. Coppola** (`ajjcoppola@gmail.com`; Ph.D., SUNY Binghamton, 1980, advisor Louis F. McAuley)  
**AI assistance disclosure:** AI research tools (Grok, Anthropic, Google, and OpenAI models inside Cursor / Grok Build) assisted with drafting exposition, programmatic whiteboard figures, Python checks, and Lean 4 skeleton verification under the author's continuous mathematical direction and review. See [`docs/AI_DISCLAIMER.md`](docs/AI_DISCLAIMER.md).  
**Launch Release (`v1.0-free-hs-launch`):** Self-contained release bundle & 30-second HTML summary portal at [`releases/v1.0-free-hs-launch/index.html`](releases/v1.0-free-hs-launch/index.html) (Roll-Up Summary Index: [`releases/v1.0-free-hs-launch/rollup_summary.html`](releases/v1.0-free-hs-launch/rollup_summary.html) · Launch Announcement: [`blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md`](blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md) · Substack/Social Kit: [`blog/distribution/`](blog/distribution/)).

---

## Repository Focus (Two Pillars)

This repository concentrates on two tightly linked objectives:

1. **Pillar 1 — Free $p$-Adic Actions on Manifolds ($N \ge 6$) ([`free-hs/`](free-hs/)):**  
   Work from covering spaces and their sheets toward a geometric realization of the algebraic steps. The [study notes](free-hs/README.md) identify the missing geometric input and distinguish it from the calculations we can already check.

2. **Pillar 2 — Sherlock-Mode Audits of the 2026 Hilbert–Smith Preprints ([`audits/`](audits/)):**  
   Independent reverse-verification ledgers, counterexample stress tests, and interface maps for the two major 2026 Hilbert–Smith claims—**OpenAI (Sept. 23, 2026)** and **A. Dabrowski (Oct. 8, 2026)**, including an audit addendum for Dabrowski's 49-page expanded exposition **`tail_signatures_expanded.pdf`** mapping directly onto our Interface 7.1.

---

## Quick Navigation

| Area | Contents | Key Entry Points |
|---|---|---|
| **Launch Release & Summary Portal** | Self-contained `v1.0-free-hs-launch` portal (9 thirty-second HTML summaries, Roll-Up Index, Substack/X/LinkedIn/Medium kit, SHA-256 manifest) | [`Release Index`](releases/v1.0-free-hs-launch/index.html) · [`Roll-Up Summaries`](releases/v1.0-free-hs-launch/rollup_summary.html) · [`Launch Blog`](blog/ANNOUNCEMENT_2026_12_REPO_LAUNCH.md) · [`Social Kit`](blog/distribution/social_posts_launch.md) |
| **Pillar 1: Free-HS ($N \ge 6$)** | 18-page arXiv preprint, 10 whiteboard figures, Lean 4 algebraic skeleton (`0 sorry`), Lean 4 learning workbook, 3 numerical checks, 4-part seminar suite + 6 Manim animations | [`free-hs/README.md`](free-hs/README.md) · [`free-hs/arxiv/main.pdf`](free-hs/arxiv/main.pdf) · [`free-hs/lean-spine/`](free-hs/lean-spine/) · [`free-hs/lean-study/`](free-hs/lean-study/) · [`free-hs/seminars/`](free-hs/seminars/) |
| **Pillar 2: 2026 Audits** | Unified comparison index + Sherlock-mode audits of OpenAI (2026-09) and Dabrowski (2026-10 + 49-pp `tail_signatures_expanded.pdf`) | [`audits/SHERLOCK_AUDIT_INDEX.md`](audits/SHERLOCK_AUDIT_INDEX.md) · [`audits/openai-2026-09/Hilbert_Smith_Audit.pdf`](audits/openai-2026-09/Hilbert_Smith_Audit.pdf) · [`audits/dabrowski-2026-10/docs/Dabrowski_HS_Audit.pdf`](audits/dabrowski-2026-10/docs/Dabrowski_HS_Audit.pdf) · [`Addendum`](audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md) |
| **Blog & Video Series** | Public essay series (Part 0 refreshed + Part 1 drafted, 6-part roadmap) + YouTube pilot production shot lists (Ep 1 & Ep 7) | [`blog/README.md`](blog/README.md) · [`Part 0`](blog/00_hilberts_5th_solved_dev_story.md) · [`Part 1`](blog/01_why_free_actions_dim6_reveal_the_geometry.md) · [`Video Pilot`](blog/VIDEO_PILOT_EP1_EP7.md) |
| **Lean 4 Roadmap** | 3-Rung Geometric Topologist's Lean 4 Ladder (`lean-spine/` $\to$ Mathlib `U1Nowhere1LC` $\to$ reading `adbrw/HS_proof/HSFormal`) | [`docs/LEAN4_LEARNING_ROADMAP.md`](docs/LEAN4_LEARNING_ROADMAP.md) · [`free-hs/lean-study/README.md`](free-hs/lean-study/README.md) |
| **Archive** | Collapsed historical HM-1..HM-6 campaign, earlier drafts, and immutable `archive/*` git tags | [`archive/README.md`](archive/README.md) · [`docs/ARCHIVE_INDEX.md`](docs/ARCHIVE_INDEX.md) |

---

## Honesty Boundary (Three Strict Buckets)

1. **Proved unconditionally & machine-checked in our algebraic Lean 4 skeleton (`0 sorry`, standard axioms only):**  
   Abstract covering-tower / Yang-patch modus tollens schema (`YangPatchData`, with non-vacuity witness `yangPatchData_nonempty` — Lean assumes Yang's $\dim_{\mathbb{Z}}=N+2$ as a field, it does not formalize Yang 1960), $s$-step filtration nilpotence $\nu_k^s = 0$ and off-$Q_i$ character-trace vanishing as algebraic lemmas, $G_i$-equivariant reflection $J = 2E - 1$ with the 3-cylinder $4\times 2$ Lagrangian $\iota$ ($\sigma = +2$), the 3-line $Q_i$-subcover Fourier divisibility theorem ($p^k \mid \sigma_i$), and the finite-stage collision ($p \nmid 2$ for odd $p$; $4 \nmid 2$ at $p=2, k=2$). **Not** machine-checked in `lean-spine/`: Haar integration, the Fourier–Haar classifying map / pullback square, Edwards–Kirby isotopies, manifold topology, or well-definedness of $\operatorname{Sign}_{G_i}$ (those sit in Interface 7.1 / classical geometry).
2. **Explicit Classical Controlled-Surgery Interface (`GeomPoincareTailSpec`, Interface 7.1):**  
   Extracting rational symmetric $G_i$-forms along shrinking triangulations $\eta_i \downarrow 0$ with an additive equivariant signature homomorphism $\operatorname{Sign}_{G_i}(\cdot)(g)$ on the controlled symmetric Witt group over $L^{2M-1}(p^k)$ is **not** formalized in `free-hs/lean-spine/`; it is stated openly as Interface 7.1 and cross-mapped in [`audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md`](audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md) to Ranicki / Carlsson–Pedersen / Dabrowski's `tail_signatures_expanded.pdf` and `HSFormal`.
3. **Open Frontiers:**  
   (O1) Replacing chain-level controlled surgery (Interface 7.1) with a direct high-dimensional geometric cobordism construction over $L^{2M-1}(p^k)$; (O2) Connecting our 3-line $Q_i$-Fourier and sheet-peeling lemmas directly to Mathlib controlled $L$-theory and extending the geometric picture beyond free actions.

---

## Reproducing Locally

```bash
# 1. Build the zero-dependency Lean 4 algebraic verification skeleton (~2 seconds, 0 sorry)
cd free-hs/lean-spine && lake build

# 2. Build the Lean 4 learning workbook solutions (~2 seconds, 0 sorry)
cd ../lean-study && lake build

# 3. Run all 3 numerical Python verification scripts
cd ../checks && python3 verify_transfer.py && python3 verify_witt_geometry.py && python3 verify_subcover_avg.py

# 4. Recompile the 18-page arXiv preprint (0 warnings, 0 overfull hboxes)
cd ../arxiv && pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```
