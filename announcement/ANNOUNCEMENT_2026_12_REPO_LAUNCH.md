# Reading the 2026 Hilbert–Smith Proofs as a Geometric Topologist: An Open Repository and Our 2027 Series

Two preprints appeared this fall claiming a proof of the Hilbert–Smith conjecture in every finite dimension: one from OpenAI in September, and one from Alex Dabrowski in October, accompanied by a large Lean 4 formalization.

If you grew up in geometric topology, your first reaction to both papers is a mix of excitement and fog. The conjecture itself is concrete. Take a connected finite-dimensional manifold and ask whether the *p*-adic integers, that compact Cantor-set group built as an inverse limit of finite cyclic groups, can act on it continuously and faithfully. Classic theorems of Newman and Montgomery–Zippin say that ruling out the *p*-adic integers settles Hilbert's fifth problem for group actions. Yet both 2026 arguments live deep inside derived sheaf categories, controlled algebraic *L*-theory, and asymptotic completions where the underlying manifold is hard to see.

I have reorganized my public repository at [github.com/ajjcoppola/hilberts-5th-oai](https://github.com/ajjcoppola/hilberts-5th-oai) around a single question: what does the core mechanism of these 2026 proofs look like when you strip away every piece of algebra you can and look at it with geometric eyes?

To make that question tractable, I narrowed my focus on purpose to the cleaner, easier subproblem: **free** actions of the *p*-adic integers on topological manifolds of dimension six and higher. Restricting to free actions removes fixed-point strata, and staying in dimension six and above keeps us away from four-dimensional surgery anomalies. That lets covering towers, lens spaces, ball-by-ball excision, cylinder cobordisms, and discrete Fourier sums sit in plain view.

---

## What Is in the Repository

The repository on `main` now rests on two pillars, with my earlier homology-manifold explorations collapsed neatly into an `archive/` folder (and preserved on frozen branch `archive/legacy-hm6` and annotated `archive/*` tags) so visitors do not have to wade through old drafts.

### Pillar 1: A Geometric Reading of the Free Case ($N \ge 6$)

The [`free-hs/`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/main/free-hs) directory holds the expository and verification work on the free high-dimensional case:

- **Formal Expository Preprint (18 pages, 10 whiteboard figures):** [*A Geometric Reading of the Free p-Adic Manifold Exclusion ($N \ge 6$)*](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/free-hs/arxiv/main.pdf) — traces the path from Yang's dimension obstruction on the orbit space, through a two-mode Fourier–Haar pullback to a smooth lens space, ball-by-ball sheet-peeling over finitely many geodesic balls, a three-cylinder cobordism that avoids Karoubi idempotent completion, and a three-line Fourier divisibility argument that collides with signature $+2$ at a single finite stage (using exponent $k = 2$ at $p = 2$, where $4 \nmid 2$).
- **Companion Comparative Monograph:** [*Comparative Exposition, Counterexample Gates, and Seminar Suite*](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/free-hs/paper/main.pdf) — places this geometric reading beside Yang (1960), Pardon's three-manifold theorem (2013), OpenAI (2026), and Dabrowski (2026), and walks through the counterexamples that keep honest proofs on the rails (the Menger compactum $\mu^N$ and the linear $C_p$-rotation on $\mathbb{CP}^2$ with three isolated fixed points).
- **Lean 4 Algebraic Skeleton, Learning Workbook, and Seminars:** A zero-dependency Lean 4.16.0 verification skeleton ([`free-hs/lean-spine/`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/main/free-hs/lean-spine)) that compiles in two seconds with zero `sorry`s, a hands-on Lean 4 workbook ([`free-hs/lean-study/`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/main/free-hs/lean-study)) and [three-rung learning roadmap](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/docs/LEAN4_LEARNING_ROADMAP.md) for topologists learning to read Lean proofs, three standalone Python numerical checks, four Reveal.js seminar slide decks with speaker scripts, and six 1080p60 Manim animations.

### Pillar 2: Independent Audits of the 2026 Preprints

The [`audits/`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/main/audits) directory collects my reverse-verification ledgers for both 2026 proofs, indexed side by side in [`SHERLOCK_AUDIT_INDEX.md`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/audits/SHERLOCK_AUDIT_INDEX.md):

- **OpenAI Preprint Audit (September 2026):** [`Hilbert_Smith_Audit.pdf`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/audits/openai-2026-09/Hilbert_Smith_Audit.pdf) together with the lemma dependency ledger and Menger sponge stress test.
- **Alex Dabrowski Preprint Audit (October 2026) and Expanded Addendum:** [`Dabrowski_HS_Audit.pdf`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/audits/dabrowski-2026-10/docs/Dabrowski_HS_Audit.pdf), plus a new section-by-section audit addendum ([`TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/audits/dabrowski-2026-10/TAIL_SIGNATURES_EXPANDED_AUDIT_ADDENDUM.md)) examining Alex Dabrowski's 49-page expanded exposition [`tail_signatures_expanded.pdf`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/audits/dabrowski-2026-10/tail_signatures_expanded.pdf) (from [`adbrw/HS_proof`](https://github.com/adbrw/HS_proof)). Alex kindly pointed me to that expanded text when we corresponded; he has moved out of academia into full-time engineering and cannot collaborate on the project, so the work in this repository is entirely my own responsibility.

---

## The Honesty Section

I am not claiming a standalone classical proof of the Hilbert–Smith conjecture, and I am not claiming to have formalized manifold topology in Lean. Every page in this repository separates what we have into three strict buckets.

First, what is proved unconditionally as algebraic lemmas and machine-checked in [`free-hs/lean-spine/`](https://github.com/ajjcoppola/hilberts-5th-oai/tree/main/free-hs/lean-spine) (zero `sorry`, standard axioms only): the abstract covering-tower / Yang-patch modus tollens schema (`YangPatchData`, with a non-vacuity witness — Lean assumes Yang's dimension equality as a hypothesis field), ball-by-ball filtration nilpotence $\nu_k^s = 0$ and off-$Q_i$ character-trace vanishing, the equivariant reflection $J = 2E - 1$ with its explicit three-cylinder $4 \times 2$ free-module Lagrangian giving signature $+2$, the three-line $Q_i$-subcover Fourier divisibility proof, and the finite-stage collision ($p \nmid 2$ for odd primes; $4 \nmid 2$ at $p = 2$). The two-mode Fourier–Haar pullback onto $S^{2M-1} \to L^{2M-1}(p^k)$, Haar integration, Edwards–Kirby isotopies, and well-definedness of $\operatorname{Sign}_{G_i}$ are **not** formalized in `lean-spine/` (see that directory's README and Interface 7.1 below).

Second, what is isolated as an explicit classical interface: **Interface 7.1 (`GeomPoincareTailSpec`)**. Extracting finite-dimensional rational symmetric $G_i$-forms along shrinking triangulations of $S^N \times \mathbb{CP}^2$ and showing that the equivariant signature descends to a well-defined additive homomorphism on the controlled Witt group over $L^{2M-1}(p^k)$ is **not** reproved in our preprint and is **not** formalized in `free-hs/lean-spine/`. In our addendum on `tail_signatures_expanded.pdf`, we map Interface 7.1 directly onto the controlled *L*-theory engine of Ranicki, Carlsson–Pedersen, and Dabrowski so a reader can see the exact seam where geometric topology hands off to controlled chain algebra.

Third, what remains open: replacing that shrinking-mesh chain extraction with a direct high-dimensional geometric cobordism construction over the lens space, and building a genuine Mathlib formalization of Interface 7.1 before extending the geometric picture beyond free actions.

---

## Coming in the New Year: Weaving Blogs, Videos, Seminars, and Paper Reviews

William Thurston wrote that the real product of mathematics is human understanding. A 239-module Lean proof can certify that an argument has no formal gaps, and a dense research preprint can record the theorems, yet neither one automatically puts the picture inside a working mathematician's head.

Starting in the new year, I plan to weave four formats together around this single goal of human understanding for the free case of the OpenAI and Alex Dabrowski proofs:

- **Substack & Medium Essay Series:** A six-part series unpacking one geometric idea at a time—starting from [Part 1](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/blog/01_why_free_actions_dim6_reveal_the_geometry.md), already drafted in the repository—covering covering towers and the Menger wall, Gaussian-bump lens pullbacks, ball-by-ball sheet-peeling, three-cylinder cobordisms, the three-line Fourier collision, and learning Lean 4 as a geometric topologist.
- **YouTube Video Channel & Seminar Walkthroughs:** Short, focused 12-to-15-minute episodes built from our four seminar decks, zoomed 300-DPI whiteboards, and broadcast Manim animations (starting with pilot episodes on the five paths to Hilbert–Smith and the three-line Fourier collapse, scripted in [`VIDEO_PILOT_EP1_EP7.md`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/blog/VIDEO_PILOT_EP1_EP7.md)).
- **Open Paper Reviews & Continuous Development:** Live walkthroughs and public reviews of both OpenAI's preprint and Alex Dabrowski's `HSproof.pdf`, `tail_signatures_expanded.pdf`, and `HSFormal` Lean modules—inviting critiques, corrections, and better geometric simplifications directly through the open-source repository.

Everything is being developed continuously in the open at [github.com/ajjcoppola/hilberts-5th-oai](https://github.com/ajjcoppola/hilberts-5th-oai). Every new essay, video, seminar deck, and paper release will be published on my Substack and YouTube channel and announced across Medium, X, and LinkedIn (along with mathematical community channels as the papers mature).

If you spot a sharper geometric argument for Interface 7.1, a cleaner Lean proof for our workbook, or an error in our audits, open an issue or write to me at `ajjcoppola@gmail.com`.

---

*Author: Alan J. Coppola, with Ajjax (AI research tools from Grok, Anthropic, Google, and OpenAI inside Cursor / Grok Build) assisting with exposition drafting, diagram code, numerical scripts, and Lean 4 skeleton verification under my mathematical direction. Errors remain mine. See [`docs/AI_DISCLAIMER.md`](https://github.com/ajjcoppola/hilberts-5th-oai/blob/main/docs/AI_DISCLAIMER.md).*
