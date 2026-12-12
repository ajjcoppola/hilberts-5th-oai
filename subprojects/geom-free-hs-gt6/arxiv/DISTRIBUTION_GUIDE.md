# Modern Publication & Distribution Playbook (`arxiv/main.pdf`)

This guide covers every major venue where mathematicians and formal-verification researchers publish, archive, cite, and distribute preprints and Lean 4 artifacts today, plus exact submission steps for our **two-paper architecture**:

- **Paper 1 — Formal Publication Preprint (`arxiv/main.pdf`):** Concise, direct 17-page geometric proof with 10 high-readability whiteboard diagrams and inline `[Lean: ...]` cross-references pointing to the standalone zero-dependency Lean 4 spine (`../lean-spine/`).
- **Paper 2 — Companion Expository / Review Monograph (`../paper/main.pdf`):** Comprehensive reference collateral containing the 5-path historical comparison, counterexample gates ($\Sigma^4$, Menger $\mu^N$, Walsh, cut-first smearing), and seminar/animation guide (`../seminars/`).

---

## 1. arXiv (Primary Preprint Server — Do This First)

arXiv remains the gold-standard timestamped preprint server in geometric topology and formal mathematics.

- **Upload file:** `arxiv-submission.tar.gz` (already built and verified in this directory; contains flat `main.tex`, pre-compiled `main.bbl`, `refs.bib`, and 10 high-readability whiteboard diagrams `figures/fig01..fig10.png` with zero `../` parent paths and zero LaTeX warnings).
- **Primary Category:** `math.GT` (Geometric Topology)
- **Cross-list Categories:**
  - `math.AT` (Algebraic Topology)
  - `cs.LO` (Logic in Computer Science — covers Lean 4 formalization)
- **MSC 2020 Classes:** `57S10, 57S25 (Primary); 57R67, 55R10, 68V20 (Secondary)`
- **Recommended License:** `arXiv.org perpetual, non-exclusive license` (safest if you plan to submit later to a traditional journal that asks for copyright/exclusive license) OR `CC BY 4.0` (best for open-access journals like *Geometry & Topology* / *Algebraic & Geometric Topology* and maximum reuse).
- **Recommended Comments Field:**
  > 17 pages, 10 figures. Standalone zero-dependency Lean 4.16.0 formal spine (0 sorry, 0 custom axioms) available at https://github.com/ajjcoppola/hilberts-5th-oai (branch free-hs-gt6, directory subprojects/geom-free-hs-gt6/lean-spine/). Companion expository monograph and 1080p60 Manim animations in the same repository.
- **Note on First-Time Endorsement:** If submitting to `math.GT` for the first time without an institutional `.edu` address, arXiv asks for a one-time endorsement from an existing `math.GT` author (an endorsement code is generated automatically during step 1 of submission and takes ~2 minutes for an endorser to approve).
- **AI Authorship Policy Note:** Before clicking submit, verify arXiv's current author-listing policy for AI tools (arXiv policy requires listed authors to be accountable human researchers and asks that AI tools be credited in the Acknowledgments/Methodology rather than as co-authors). If arXiv moderation asks for human-only author metadata, keep `Alan J. Coppola` in the arXiv metadata `Authors:` field and move the `ajjax.coppola` AI research agent credit into the Acknowledgments/title footnote.

---

## 2. Zenodo (CERN) — Permanent Citability & DOI for Paper + Lean Spine + Videos

Unlike arXiv (which only hosts LaTeX source/PDF), **Zenodo** (https://zenodo.org) mints a **permanent, versioned DOI** for your entire research bundle (PDF + Lean 4 library + Python checks + 1080p60 Manim MP4s) and stores it at CERN indefinitely.

- **Best workflow (GitHub–Zenodo Bridge):**
  1. Log into Zenodo with your GitHub account (`Settings -> GitHub`).
  2. Flip the toggle **ON** for `ajjcoppola/hilberts-5th-oai`.
  3. Create a GitHub Release (e.g., tag `v1.0-geom-free-hs-gt6`).
  4. Zenodo automatically archives a snapshot tarball and mints a permanent DOI (e.g., `10.5281/zenodo.xxxxxxx`) + a "Concept DOI" that always resolves to the latest version.
  5. Paste that Zenodo DOI into your arXiv comments field (or v2 update) and GitHub README!

---

## 3. GitHub Releases (Executable Code + Companion Paper + Video Suite)

Create a clean Release on `https://github.com/ajjcoppola/hilberts-5th-oai/releases` tagged `v1.0-arxiv` attaching:
1. `geom-free-hs-gt6-arxiv.pdf` (`arxiv/main.pdf`)
2. `geom-free-hs-gt6-companion-expository.pdf` (`paper/main.pdf`)
3. `arxiv-submission.tar.gz`
4. The 6 rendered 1080p60 Manim MP4 clips (`seminars/animations/rendered/*.mp4`)
5. Direct pointer to `subprojects/geom-free-hs-gt6/lean-spine/` (`lake build` verifies in <2s with 0 dependencies).

---

## 4. Secondary Open Preprint Repositories (Broad Indexing & Discoverability)

Once the arXiv ID (or Zenodo DOI) is live, mirror the preprint to these widely indexed repositories (all free, indexed by Google Scholar, Semantic Scholar, and OpenAlex):

| Venue | URL | Why Use It | Best Practice |
| :--- | :--- | :--- | :--- |
| **HAL** | https://hal.science | Premier European/French open archive; direct arXiv import; strong math indexing | Deposit with `math.GT` + link arXiv ID & Zenodo DOI |
| **OSF Preprints** | https://osf.io/preprints | Center for Open Science; lets you attach PDF + Lean spine + companion paper + videos in one browsable project page | Mint OSF DOI or link existing Zenodo/arXiv ID |
| **ResearchGate** | https://www.researchgate.net | High visibility among university faculty; sends alerts to researchers citing Yang, Quinn, Ranicki, Pardon | Upload `arxiv/main.pdf`, link GitHub/Zenodo |
| **Google Scholar** | https://scholar.google.com | Automatically indexes arXiv, Zenodo, and HAL within 3–10 days | Claim/merge paper on your Scholar profile |
| **Semantic Scholar / OpenAlex / zbMATH Open** | Automatic | Harvests arXiv + Zenodo automatically | Ensure MSC 2020 codes are present (already included in `main.tex`) |

---

## 5. Community Announcement & Peer-Feedback Channels

Where active geometric topologists and Lean 4 formalizers actually read and discuss new results:

1. **Lean Zulip (`leanprover.zulipchat.com`):**
   - Post in `#announce` or `#mathematics` highlighting the standalone zero-dependency Lean 4.16.0 spine (`lake build` in <2s, 0 `sorry`, 0 custom axioms), the explicit `GeomPoincareTailSpec` honesty boundary, and the 3-line $Q_i$-subcover Fourier restriction theorem replacing cyclotomic polynomials.
2. **Mathstodon (`mathstodon.xyz`) & Bluesky (`#mathsky`):**
   - Post a short 4-part visual thread pairing the arXiv link with clips from our 6 broadcast 1080p60 Manim animations (`CantorSliceLift.mp4`, `CosetBumpToWheel.mp4`, `SheetPeelingBalls.mp4`, `ThreeCylinderIota.mp4`, `MicroscopeGateI0.mp4`, `CharacterWheelCollapse.mp4`).
3. **MathOverflow (`mathoverflow.net`):**
   - MathOverflow is Q&A (not a general preprint announcement board), so use it strategically for **focused open-frontier questions** (e.g., asking specialists about controlled surgery formalization in Lean 4 or extending the geometric exclusion beyond free actions to isolated fixed-point strata), linking the arXiv preprint as context.
4. **Direct Personal Emails to Specialists:**
   - Send a concise 6-line note with the arXiv link + Lean spine repo to researchers working on Hilbert--Smith / controlled $L$-theory / Lean formalization (e.g., Alex Dabrowski, John Pardon, Shmuel Weinberger, Erik Pedersen, Alexander Dranishnikov).

---

## 6. Peer-Reviewed Journal Targets (Next Stage After arXiv Feedback)

Once the preprint has settled on arXiv for 2–4 weeks and incorporated any community feedback:

- **Primary Topology Journals (for `arxiv/main.pdf`):**
  - *Algebraic & Geometric Topology* (MSP — Diamond/Green Open Access, very receptive to clean geometric proofs + formalization companions)
  - *Geometry & Topology* (MSP — flagship journal for geometric topology)
  - *Journal of Topology* (LMS)
  - *Topology and its Applications* (especially if pairing with the nowhere-$1$-LC / Menger wall theorems)
- **Formalization / Experimental Venues (for the Lean 4 spine + geometric simplification paper):**
  - *Experimental Mathematics* (welcomes machine-verified mathematical simplifications and explicit geometric visualizations)
  - *Journal of Automated Reasoning* or *ITP / CPP* (conference/journal track for the `GeomFreeHS` Lean 4 spine and Karoubi-free three-cylinder Lagrangian formalization)
- **Expository Venues (for Companion Paper 2, `../paper/main.pdf`):**
  - *Expositiones Mathematicae*, *Bulletin of the AMS* (expository track), or *Notices of the AMS* (condensed feature version with the Manim visuals).
