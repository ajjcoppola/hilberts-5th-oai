---
name: Simplified HS6 Papers and Dabrowski Outreach
overview: Rebase branch free-hs-gt6 onto release/beta-free-padic-manifolds-n6 and replace the uncompiled Grok Bot Markdown/sorry stubs with a zero-sorry Lean 4 simplified spine, a complete LaTeX/PDF archive paper, three 1-hour LaTeX/PDF seminar papers with vector whiteboard figures, and a partnership outreach package for Alex Dabrowski.
todos:
  - id: rebase-free-hs-gt6-branch
    content: Rebase branch free-hs-gt6 cleanly onto release/beta-free-padic-manifolds-n6 and mirror plan files to .cursor/plans/
    status: in_progress
  - id: render-free-hs-gt6-figures
    content: Render 4 high-DPI vector/PNG figures for free-hs-gt6 (covering tower, spectral-sequence-free union filtration, 4x2 Lagrangian, and 750-LOC vs 100k-LOC HSFormal bridge)
    status: pending
  - id: build-zero-sorry-simplified-lean
    content: Replace Grok Bot sorry stubs with zero-sorry, heavily commented learner-friendly Lean 4 simplified spine modules matching Lean v4.35.0-rc3 + Mathlib 1a547d8
    status: pending
  - id: compile-simplified-archive-paper
    content: Write and compile the new Archive paper (free-hs-gt6/papers/simplified-free-hs-n6/main.tex & main.pdf) incorporating all understandability directives, theory reviews, Lean rubric, and Dabrowski comparison
    status: pending
  - id: compile-three-seminar-papers
    content: Write and compile the three 1-hour Seminar papers in LaTeX and PDF (free-hs-gt6/seminars/seminar1..3/main.tex & main.pdf) with worked examples, tables, and diagrams
    status: pending
  - id: save-dabrowski-letter-and-push
    content: Save final outreach letter to Alex Dabrowski (alex@dabrow.cc), log Sherlock session, verify all builds, and push free-hs-gt6
    status: pending
isProject: false
---

# Simplified N>=6 Free Hilbert-Smith Archive, Seminar Papers, and Dabrowski Collaboration Plan

## Sherlock Mode Diagnosis Summary

Investigation of the shared Grok Bot transcript (`https://grok.com/share/bGVnYWN5LWNvcHk_35b9f1fd-507f-4151-a2f0-e66889107a7e`), the remote branch `origin/free-hs-gt6` (`9c73a02e`), and Alex Dabrowski's upstream repository (`https://github.com/adbrw/HS_proof`) isolated five concrete gaps to resolve:

- **Stale branch base and missing release assets:** The cloud handoff committed `free-hs-gt6` (`9c73a02e`) onto an October 23, 2026 commit (`a475b229`) rather than `release/beta-free-padic-manifolds-n6` (`a6f7042`), omitting [`/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/CoppolaHS.lean`](/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/CoppolaHS.lean), [`/Users/ajjc/proj/Hilberts-5th-OAI/docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.md`](/Users/ajjc/proj/Hilberts-5th-OAI/docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.md), and all high-DPI whiteboards, while dropping `figures/*.jpg` entirely.
- **Markdown outlines only (zero `.tex` and zero `.pdf`):** `origin/free-hs-gt6` contains only a 95-line Markdown note (`free-hs-gt6/papers/simplified-free-hs-n6.md`) and a 35-line seminar outline (`free-hs-gt6/seminars/seminar-series-outline.md`), with no LaTeX sources or compiled PDFs.
- **Uncompiled `sorry` stubs in `free-hs-gt6/lean/`:** The four Lean stubs on `origin/free-hs-gt6` lack a `lakefile.toml`, import nonexistent Mathlib paths (`Mathlib.NumberTheory.Cyclotomic.Polynomial`), reference an unbound variable `a`, and leave `True := by sorry` placeholders, whereas [`/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/CoppolaHS/SingleLensFullExclusion.lean`](/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/CoppolaHS/SingleLensFullExclusion.lean) already compiles against Lean `v4.35.0-rc3` and Mathlib `1a547d8` (identical to Dabrowski's `HSFormal` pin) with `0 sorry`.
- **Mathematical precision on what simplifies vs. what remains an interface:** Spectral-sequence pages $E_r^{a,b}$, Karoubi completion, Balmer-Schlichting splitting, and Roberts's fixed-point lemma genuinely drop out for free $\mathbb{Z}_p$-actions ($N \ge 6$) via an elementary $s$-step ball-union filtration $W_1 \subset \cdots \subset W_s = L^{2M-1}(p^k)$ and the $4 \times 2$ free-module reflection $\iota$. However, because topological homeomorphisms $h_g$ preserve no fixed triangulation, shrinking meshes $\eta_i \downarrow 0$ and the scale-$0^+$ tail germ (`SingleLensPoincareTailSpec`) remain essential and must be stated transparently as the exact bridge to Dabrowski's `HSFormal` and his 49-page `tail_signatures_expanded.pdf`.
- **Outreach recipient verification:** Correct spelling is **Alex Dabrowski** (not Dambrowski), email `alex@dabrow.cc` (verified from `HSproof.tex`), GitHub `adbrw/HS_proof`, X `@alexdbrw`.

## Architecture of the Simplified Proof & Seminar Suite

```mermaid
flowchart TD
  subgraph branchBase ["Branch: free-hs-gt6 (rebased onto release/beta-free-padic-manifolds-n6)"]
    PartI["Part I: Coherent Covering Sections & Yang N+2 (U1Nowhere1LC.lean, 0 sorry)"]
    LensMap["Two-Mode Fourier-Haar Lens Cover S^(2M-1) -> L^(2M-1)(p^k)"]
    UnionFil["Elementary s-Step Ball-Union Filtration W_1..W_s (No E_r Spectral Sequence Pages)"]
    CycDiv["Character Vanishing & Cyclotomic Product p^k | sigma (CyclotomicTower.lean)"]
    FreeLag["Karoubi-Free 4x2 Reflection Lagrangian iota: sigma = +2 (KaroubiFreeLagrangian.lean)"]
    TailSpec["Explicit Scale-0+ Germ Interface (SingleLensPoincareTailSpec <-> Dabrowski HSFormal)"]
    Contra["Minimal k Collision: k=1 (odd p | 2) and k=2 (4 | 2 at p=2)"]
  end

  PartI -->|"Excludes 1-LC; Menger mu^N forces Poincare duality"| LensMap
  LensMap --> UnionFil
  UnionFil -->|"nu_k^s = 0"| CycDiv
  LensMap --> TailSpec
  FreeLag --> TailSpec
  CycDiv --> Contra
  TailSpec -->|"F(1) = 2 & prod Phi | F"| Contra
```

## Planned Deliverables (Under `free-hs-gt6/` on Rebased Branch `free-hs-gt6`)

### 1. Clean Branch Setup & Zero-`sorry` Lean 4 Simplified Spine
- Fetch `origin/free-hs-gt6` and rebase/recreate `free-hs-gt6` cleanly on top of [`release/beta-free-padic-manifolds-n6`](/Users/ajjc/proj/Hilberts-5th-OAI/README.md) (`a6f7042`) so nothing from the `v0.1.0-geometric-spine-beta` release is lost or altered.
- Replace the four broken `sorry` stubs in `free-hs-gt6/lean/` with compiled, heavily commented, learner-friendly Lean 4 modules wired into [`/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/lakefile.toml`](/Users/ajjc/proj/Hilberts-5th-OAI/lean/CoppolaHS/lakefile.toml) (`0 sorry`, standard 3 axioms, identical Lean `v4.35.0-rc3` + Mathlib `1a547d8` toolchain as `adbrw/HS_proof`), adding line-by-line human pedagogical comments explaining every typeclass, `structure` interface, and tactic step.

### 2. Vector/300-DPI Geometric Figure Suite (`free-hs-gt6/figures/` via `scripts/draw_free_hs_gt6_figures.py`)
- **`fig1_covering_tower_and_yang_slice.{png,svg}`:** Replaces the missing Grok JPG with a crisp geometric diagram of the unbranched $C_{p^k}$-covering tower, Cantor intersection slice $s_\infty : U \hookrightarrow E$, Yang $N+2 \le N$ contradiction, and Menger $\mu^N$ sharpness barrier.
- **`fig2_union_filtration_without_spectral_sequences.{png,svg}`:** Visualizes how covering $L^{2M-1}(p^k)$ by $s$ balls $W_m = U_1 \cup \cdots \cup U_m$ replaces the entire $E_r^{a,b}$ spectral sequence machine with an $s$-step union staircase where disjoint $p^k$ sheets kill $\nu_k$ one ball at a time.
- **`fig3_4x2_free_lagrangian_cancellation.{png,svg}`:** Geometric/matrix whiteboard of $\iota(z,w) = (z, z - Ez + vw, uz, w)$ canceling $(1-E)z$ without Karoubi completion or Balmer-Schlichting splitting to leave $2[\mathbb{CP}^2]$ ($\sigma = +2$).
- **`fig4_750_loc_spine_vs_100k_hsformal_bridge.{png,svg}`:** Side-by-side architectural map comparing `CoppolaHS` (~750 LOC) and Alex Dabrowski's `HSFormal` (~100k LOC, 239 modules), pinpointing where `SingleLensPoincareTailSpec` meets `HSFormal` and which `HSFormal` subsystems (Karoubi/Balmer-Schlichting corners, spectral sequence pages, fixed-point inductors in the free case) our simplified spine streamlines.

### 3. New LaTeX + PDF Archive Paper (`free-hs-gt6/papers/simplified-free-hs-n6/main.tex` & `main.pdf`)
- **Title:** *Simplifying the Signature Obstruction for Free $p$-Adic Actions on Manifolds ($N \ge 6$): Union Filtrations, Karoubi-Free Reflections, and an Anatomy of 750 vs. 100,000 Lines of Lean 4*
- **Authorship & Posture:** First author `ajjax.coppola` (AI research agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness); second author and human editor **Alan J. Coppola** (`ajjcoppola@gmail.com`), incorporating the full open-collaborative review posture of [`/Users/ajjc/proj/Hilberts-5th-OAI/docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.md`](/Users/ajjc/proj/Hilberts-5th-OAI/docs/AI_AUTHORSHIP_AND_OPEN_REVIEW.md).
- **Core Sections:**
  - §§1-2: Covering-tower nowhere-$1$-LC theorem and why Menger $\mu^N$ ($N \ge 6$) forces local Poincaré self-duality.
  - §3: Self-contained expository review of the three underlying theories (Character/Cyclotomic evaluation, Chain Signatures & Scale-$0^+$ Germs, and $s$-Step Ball-Union Filtrations vs. Spectral Sequences).
  - §§4-5: The stripped-down Part II argument (Fourier-Haar lens cover, $s$-step ball-union filtration without spectral sequences, $4 \times 2$ free Lagrangian $\iota$ without Karoubi/Balmer-Schlichting, and $p^k \mid 2$ at $k=1,2$), with candid demarcation of the `SingleLensPoincareTailSpec` shrinking-mesh interface.
  - §6: Detailed mathematical & formalization comparison with Alex Dabrowski's `HSproof.pdf` and 49-page `tail_signatures_expanded.pdf`, plus the diagnostic analysis of why `CoppolaHS` is ~750 lines while `HSFormal` is ~100,000 lines across 239 modules.
  - §7: Extended human reading rubric for Lean 4 learners.

### 4. Three Complete 1-Hour Seminar Papers in LaTeX + PDF (`free-hs-gt6/seminars/`)
Each 1-hour seminar will be produced as a full pedagogical `.tex` + compiled `.pdf` lecture manuscript (with pacing cues, blackboard diagrams, worked examples, comparison callouts, and line-by-line Lean walkthroughs) plus companion Reveal/PDF slides if desired:
- **Seminar 1 (`free-hs-gt6/seminars/seminar1-covering-towers-1lc/main.tex` & `main.pdf`):** *Covering Towers, Cantor Slices, Nowhere-$1$-LC Orbit Spaces, and Reading `U1Nowhere1LC.lean` Line by Line*.
- **Seminar 2 (`free-hs-gt6/seminars/seminar2-lens-filtration-characters/main.tex` & `main.pdf`):** *Free Lens Sheets, Bare $s$-Step Union Filtrations (Replacing Spectral Sequences), Character Theory, and Cyclotomic Divisibility* (including complete filtration, character-trace, and cyclotomic evaluation tables in LaTeX).
- **Seminar 3 (`free-hs-gt6/seminars/seminar3-free-lagrangian-and-dabrowski-bridge/main.tex` & `main.pdf`):** *The Karoubi-Free $4 \times 2$ Reflection, Signature $+2$ vs. $p^k \mid 2$, and Partnering Across 750-Line Spines and 100k-Line Formalizations*.

### 5. Alex Dabrowski Partnership Letter & Sherlock Session Log
- Save the polished outreach letter to `free-hs-gt6/docs/LETTER_TO_ALEX_DABROWSKI.md` (and `.pdf`), addressed to **Alex Dabrowski** (`alex@dabrow.cc`, `github.com/adbrw/HS_proof`).
- Log the Sherlock investigation outcome per protocol once switched to Agent mode.

## Verification Gates
- `lake build` passes with `0 sorry`, `0` custom axioms, and `0` warnings across both `lean/CoppolaHS` and the `free-hs-gt6` simplified spine.
- All 4 new `.tex` manuscripts (1 Archive paper + 3 one-hour Seminar papers) compile cleanly via `tectonic -X compile --only-cached main.tex` with zero missing figures or undefined references.
- Visual inspection via `Read` of all 4 newly rendered PNG diagrams (`fig1..fig4`) for crisp typography and zero label overlap.
- Mirror plan copies to `~/.cursor/plans/` and `.cursor/plans/` upon switching to Agent mode.