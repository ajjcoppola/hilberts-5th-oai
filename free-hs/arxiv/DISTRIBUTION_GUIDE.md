# Publication, Archiving, and Distribution Playbook (`arxiv/main.pdf`)

This playbook organizes the recommended release order for our **two-paper architecture**, updated for **December 2026 arXiv gatekeeping policies**:

- **Paper 1 — Formal Expository Preprint (`arxiv/main.pdf`):** Concise, self-contained 17-page geometric reading of the free $p$-adic manifold exclusion ($N \ge 6$), conditional on Classical Controlled-Surgery Interface 7.1 (`GeomPoincareTailSpec`), with 10 high-readability whiteboard diagrams and inline `[Lean: ...]` pointers to `../lean-spine/`.
- **Paper 2 — Companion Comparative Monograph (`../paper/main.pdf`):** Extended reference collateral with the 5-path comparative survey, counterexample gates, and lecture suite (`../seminars/`).

---

## Recommended Launch Sequence

### Step 1 — Quiet Expert Review First (Before Public Upload)
1. Tag a review snapshot (e.g., `v0.9-review`) on `main` and share the canonical path (`free-hs/`) with 2–3 transformation-group / geometric-topology specialists (e.g., Binghamton-network contacts) for a focused sanity check on Interface 7.1 (`GeomPoincareTailSpec`) and Proposition 4.1. *(Note: Alex Dabrowski replied on Dec 13, 2026 that he is working full-time as an LLM engineer and cannot join as co-author, while sharing `tail_signatures_expanded.pdf`, now audited in `audits/dabrowski-2026-10/`.)*
2. Ask one focused question on **Lean Zulip (`#mathematics`)** framing `free-hs/lean-spine/` candidly as an arithmetic and algebraic skeleton: *"Here is a zero-dependency algebraic skeleton for the three-cylinder Lagrangian and $Q_i$-subcover Fourier restriction; what would a faithful Mathlib formalization of `GeomPoincareTailSpec` look like?"* (Ask for feedback; do not over-announce.)

### Step 2 — Zenodo (CERN) Permanent DOI First (Zero Gatekeeping)
Unlike arXiv, **Zenodo** (https://zenodo.org) has no endorsement barrier and mints a **permanent, versioned DOI** for the complete research bundle (PDFs + Lean 4 skeleton + Python checks + 1080p60 Manim MP4s):
1. Connect your GitHub account at Zenodo (`Settings -> GitHub`) and toggle **ON** `ajjcoppola/hilberts-5th-oai`.
2. Create a GitHub Release (`v1.0-free-hs`) attaching `free-hs/arxiv/main.pdf`, companion `free-hs/paper/main.pdf`, `free-hs/arxiv/arxiv-submission.tar.gz`, and the 6 Manim MP4 clips.
3. Zenodo automatically archives the snapshot and mints a permanent DOI (`10.5281/zenodo.xxxxxxx`) + a Concept DOI.

### Step 3 — arXiv Submission (`math.GT` + `math.AT`, Once Endorser Is Confirmed)
arXiv policies as of December 2026 are strict—verify every requirement before clicking submit:

- **Endorsement:** New submitters without an institutional `.edu` address and prior arXiv math authorship require a **personal endorsement** from an established `math.GT` author. Arrange your endorser during Step 1 before initiating upload.
- **Submission Caps:** arXiv enforces a limit of **2 new submissions per month and 3 active**, and **rejected submissions count against this limit**. Submit only Paper 1 (`arxiv/main.pdf`) first; wait until it clears moderation before considering any companion submission.
- **Authorship Compliance:** arXiv policy requires listed authors to be accountable human researchers (`Alan J. Coppola` is sole author in `main.tex` and arXiv metadata), with AI assistance disclosed transparently in Section 8 (*AI assistance and verification methodology*).
- **Hand-Verified References:** Every single reference in `refs.bib` (21 entries) has been hand-verified against primary bibliographic records.
- **Upload File:** `arxiv-submission.tar.gz` (flat tarball with `main.tex`, pre-compiled `main.bbl`, `refs.bib`, and `figures/fig01..fig10.png`; AutoTeX-tested with zero warnings).
- **Categories:**
  - Primary: `math.GT` (Geometric Topology)
  - Cross-list: `math.AT` (Algebraic Topology)
  - *(Hold `cs.LO` until the Lean library is ported to Mathlib with substantive topological formalization.)*
- **MSC 2020:** `57S10, 57S25 (Primary); 57R67, 55R10 (Secondary)`
- **License:** `arXiv.org perpetual, non-exclusive license` (preserves full flexibility for subsequent journal submission) or `CC BY 4.0`.
- **Recommended arXiv Comments Field:**
  > 18 pages, 10 figures. Expository geometric reading of the free p-adic exclusion (N >= 6), conditional on Controlled-Surgery Interface 7.1 (GeomPoincareTailSpec). Companion zero-dependency Lean 4.16.0 algebraic verification skeleton (0 sorry), Lean learning workbook, and 2026 preprint audits at https://github.com/ajjcoppola/hilberts-5th-oai (free-hs/ and audits/).

### Step 4 — Secondary Open Repositories & Indexing
Once the Zenodo DOI and arXiv ID are live, mirror cleanly to:

| Venue | URL | Purpose |
| :--- | :--- | :--- |
| **HAL** | https://hal.science | Widely indexed European open archive; supports direct arXiv import and permanent identifiers |
| **OSF Preprints** | https://osf.io/preprints | Open Science Framework workspace linking PDF, Lean code, companion monograph, and seminar videos |
| **ResearchGate** | https://www.researchgate.net | Researcher discovery and citation alerts |
| **Google Scholar / Semantic Scholar / zbMATH Open** | Automatic | Automatically harvests arXiv, Zenodo, and HAL (MSC 2020 codes included) |

### Step 5 — Seminars, YouTube & Journal Submission
- **Seminars & YouTube:** Position the series as *"Reading the 2026 Hilbert–Smith Proofs Geometrically: The Free Case ($N \ge 6$)"*, crediting OpenAI (2026) and Dabrowski (2026), stating the `GeomPoincareTailSpec` honesty boundary in the first 45 seconds and pinned comment, and pairing Alan's narration with the whiteboards + 1080p60 Manim clips.
- **Mathstodon (`mathstodon.xyz`) / Bluesky (`#mathsky`):** Concise visual threads featuring `SheetPeelingBalls.mp4` and `CharacterWheelCollapse.mp4` linking to the Zenodo DOI / arXiv ID.
- **Peer-Reviewed Journal Targets (After Expert Feedback):**
  - *Expositiones Mathematicae* (strongest fit for a crisp, self-contained expository geometric reading conditional on a controlled-surgery interface)
  - *Algebraic & Geometric Topology* or *Topology and its Applications* (if the controlled-surgery bridge or geometric simplifications are expanded into a full research contribution)
  - *Experimental Mathematics* (if paired with a Mathlib formalization of `GeomPoincareTailSpec`).
