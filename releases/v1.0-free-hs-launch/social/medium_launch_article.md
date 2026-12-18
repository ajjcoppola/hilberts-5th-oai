# Reading the 2026 Hilbert–Smith Proofs as a Geometric Topologist: An Open Repository and Our 2027 Series

*Cross-post note for Medium:* Publish on **Substack first**, then use **Medium → Stories → Import a story** (or set the canonical link in Story Settings → Advanced Settings → Canonical Link to your Substack post URL) so search engines treat Substack as the primary source. Embed the same 4 whiteboard JPGs from `blog/distribution/whiteboards/`.

---

**[EMBED WHITEBOARD 1: `blog/distribution/whiteboards/wb00_hilberts5th_launch.jpg`]**  
*Caption:* Overview of `hilberts-5th-oai` (`v1.0-free-hs-launch`): five geometric moves for free p-adic actions in dimension N ≥ 6, Part I releasing today (Pillar 1 + Blog + Docs), Part II following next (Audits & 2027 series), and the Three-Bucket Honesty Boundary.

---

Two preprints appeared this fall claiming a proof of the Hilbert–Smith conjecture in every finite dimension: one from OpenAI in September, and one from Alex Dabrowski in October, accompanied by a large Lean 4 formalization.

If you grew up in geometric topology, your first reaction to both papers is a mix of excitement and fog. Take a connected finite-dimensional manifold and ask whether the *p*-adic integers **ℤₚ** can act on it continuously and faithfully. Classic theorems of Newman and Montgomery–Zippin say ruling out **ℤₚ** settles Hilbert's fifth problem for group actions. Yet both 2026 proofs live deep inside derived sheaf categories, controlled algebraic *L*-theory, and asymptotic completions where the underlying manifold is hard to see.

I reorganized my public GitHub repository — **[github.com/ajjcoppola/hilberts-5th-oai](https://github.com/ajjcoppola/hilberts-5th-oai)** — and built a fast static HTML summary site — **[ajjcoppola.github.io/hilberts-5th-oai](https://ajjcoppola.github.io/hilberts-5th-oai/)** — around one question: *what does the core mechanism of these 2026 proofs look like when you strip away every piece of algebra you can and look at it geometrically?*

To make that question concrete, I restricted on purpose to **free** actions of **ℤₚ** on topological manifolds of dimension **N ≥ 6**. That clears away fixed-point strata and four-dimensional surgery anomalies so five elementary geometric moves stand out directly:

1. **Covering towers & the Menger wall:** Yang's 1960 theorem forces the orbit space to be nowhere 1-LC, while Bestvina/Dranishnikov's free ℤₚ-action on the Menger sponge μᴺ proves why local Poincaré duality must enter.
2. **Smooth lens pullback:** Two-mode Fourier–Haar averaging maps a compact chart slice onto the smooth lens bundle S²ᴹ⁻¹ → L²ᴹ⁻¹(pᵏ).
3. **Ball-by-ball sheet-peeling (no spectral sequences):** Peeling off pᵏ trivial sheets over finitely many geodesic balls gives νₖˢ = 0 and kills off-subgroup signature traces.
4. **Three diagonal cylinders (no Karoubi completion):** An equivariant reflection J = 2E − 1 and an explicit 4 × 2 free-module Lagrangian ι leave signature σ = +2 directly on free modules.
5. **A 3-line discrete Fourier collision (no cyclotomic polynomials):** Off-Qᵢ vanishing forces integer character-eigenspace signatures to repeat pᵏ-to-1 around the character wheel, colliding with σ = +2 (using k = 2 at p = 2, where 4 ∤ 2).

**[EMBED WHITEBOARD 2: `blog/distribution/whiteboards/wb01_roadmap_comparing_paths.jpg`]**  
**[EMBED WHITEBOARD 3: `blog/distribution/whiteboards/wb05_witt_cobordism_3cylinders.jpg`]**  
**[EMBED WHITEBOARD 4: `blog/distribution/whiteboards/wb07_three_line_qi_fourier_collision.jpg`]**

## What Ships Today vs. Coming Next

- **Releasing Today (`v1.0-free-hs-launch`):** Pillar 1 (`free-hs/` — 18-page preprint, 10 whiteboards, companion monograph, 6-module zero-`sorry` Lean 4 algebraic skeleton, 3-rung Lean 4 learning workbook, 3 Python checks, 4 seminar decks, 6 Manim 1080p60 clips), Launch + Part 1 blog essays, and our 30-second Static HTML Summary Portal.
- **Following Next:** Pillar 2 independent audits of OpenAI (Sept. 2026) and Alex Dabrowski (Oct. 2026 + 49-page `tail_signatures_expanded.pdf`), plus our 2027 6-part essay and 8-episode YouTube series.

## Radical Candor: Three Strict Buckets

1. **Proved unconditionally & machine-checked in `free-hs/lean-spine/` (zero `sorry`, ~2s build):** the algebraic, filtration, three-cylinder Lagrangian, Qᵢ-Fourier, and finite-stage arithmetic collision lemmas. **Not** machine-checked there: Haar integration / Fourier–Haar pullback classifying maps (classical geometry + Interface 7.1).
2. **Explicitly isolated Classical Controlled-Surgery Interface 7.1 (`GeomPoincareTailSpec`):** shrinking-mesh rational symmetric forms and Witt-invariant equivariant signatures over L²ᴹ⁻¹(pᵏ) are **not** reproved in our preprint or formalized in `lean-spine/`; our audit addendum maps Interface 7.1 directly to Ranicki, Carlsson–Pedersen, and Dabrowski's `tail_signatures_expanded.pdf`.
3. **Open Frontiers:** replacing that chain-level extraction with a direct geometric cobordism over the lens space, and formalizing Interface 7.1 in Mathlib.

---

**Start with the 30-second summaries:** [ajjcoppola.github.io/hilberts-5th-oai](https://ajjcoppola.github.io/hilberts-5th-oai/)  
**Full Substack edition & 2027 series:** *[Insert Substack URL after publishing]*  
**GitHub repository:** [github.com/ajjcoppola/hilberts-5th-oai](https://github.com/ajjcoppola/hilberts-5th-oai)  
**Feedback / critiques:** Open a GitHub issue or email `ajjcoppola@gmail.com`.

*Author: Alan J. Coppola, with AI drafting, diagram-code, numerical-script, and Lean 4 skeleton assistance via Cursor / Grok Build under my mathematical direction. Errors remain mine.*
