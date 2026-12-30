# `geom-free-hs-gt6` Seminar & YouTube Production Suite (Depth-5 Geometric Edition)

> **Work in progress into 2027. No new proof of Hilbert–Smith is claimed.** The talks explore how to picture the argument from first principles. Interface 7.1 is assumed.

**Author:** **Alan J. Coppola** (`ajjcoppola@gmail.com`) *(with AI drafting, diagram-code, and verification assistance via Grok Build)*  
**Location:** [`free-hs/seminars/`](./) on `main`  
**Preprint:** [`../arxiv/main.pdf`](../arxiv/main.pdf) · **Companion monograph:** [`../paper/main.pdf`](../paper/main.pdf) · **Video Pilot Shot List:** [`../../blog/VIDEO_PILOT_EP1_EP7.md`](../../blog/VIDEO_PILOT_EP1_EP7.md)

---

## Four-Part Seminar Series (Live 50m + 10m Q&A / 8-Episode YouTube Arc)

Every seminar includes an interactive **Reveal.js + KaTeX** deck (press `S` for presenter notes), a standalone **1920×1080 PDF**, **cross-path comparison tables**, **300-DPI geometric whiteboards**, and a **word-for-word Live & YouTube presenter script** (`SCRIPT.md`) with Q&A trap banks.

| Seminar | Focus & Key Path-Comparison Tables | Interactive Deck & PDF | Word-for-Word Script | Featured Whiteboards |
|---|---|---|---|---|
| **Seminar 1** | **Five Paths to Hilbert–Smith (1960–2026) & Part I: Covering Towers, Cantor Slices & the Menger Wall**<br/>• *Tables:* Five paths head-to-head; `9d15` bug audit vs. Depth-5; 5 sharpness test spaces ($\mu^N$, Walsh, Raymond, $S^3\times\mathbb{R}^{N-3}$, $M^N$) | [`index.html`](seminar1-paths-and-covering-tower/index.html) · [`PDF`](seminar1-paths-and-covering-tower/seminar1-paths-and-covering-tower.pdf) | [`SCRIPT.md`](seminar1-paths-and-covering-tower/SCRIPT.md) | `wb01`, `wb02` |
| **Seminar 2** | **The Pullback Hinge & Iterated Sheet-Peeling (Replacing Spectral Sequences)**<br/>• *Tables:* 4 ways to tame wild $Y$; 4 regimes for $G$-signature vanishing (Hirzebruch vs. cut-first vs. transfer vs. sheet-peeling); 3 nilpotence frameworks | [`index.html`](seminar2-pullback-lens-and-sheet-peeling/index.html) · [`PDF`](seminar2-pullback-lens-and-sheet-peeling/seminar2-pullback-lens-and-sheet-peeling.pdf) | [`SCRIPT.md`](seminar2-pullback-lens-and-sheet-peeling/SCRIPT.md) | `wb03`, `wb04`, `wb_ref_cech_mv_staircase` |
| **Seminar 3** | **Witt Theory in 3 Sentences, the 3-Cylinder Lagrangian $\iota$ & Why Dim 4 Needs Freeness**<br/>• *Tables:* 5 candidate invariants tested against gates; Dim 3 vs. Dim 4 (linear $C_p$ on $\mathbb{CP}^2$) vs. Dim $N\ge 6$; 3 ways to split idempotent $E$ (OpenAI vs. Dabrowski vs. 3-cyl $\iota$) | [`index.html`](seminar3-witt-cobordism-and-3cylinders/index.html) · [`PDF`](seminar3-witt-cobordism-and-3cylinders/seminar3-witt-cobordism-and-3cylinders.pdf) | [`SCRIPT.md`](seminar3-witt-cobordism-and-3cylinders/SCRIPT.md) | `wb05`, `wb_ref_subdivision_scale` |
| **Seminar 4** | **Dual Inverse Limits, the 3-Line $Q_i$-Fourier Restriction, 6-Gate Stress Test & Open Frontiers**<br/>• *Tables:* Dual inverse limits unified; 4 divisibility engines head-to-head; Final Algebraic-to-Geometric Dictionary; 6-Gate gauntlet + Open Frontiers | [`index.html`](seminar4-dual-limits-qi-fourier-and-gates/index.html) · [`PDF`](seminar4-dual-limits-qi-fourier-and-gates/seminar4-dual-limits-qi-fourier-and-gates.pdf) | [`SCRIPT.md`](seminar4-dual-limits-qi-fourier-and-gates/SCRIPT.md) | `wb06`, `wb07`, `wb08` |

---

## AI Video Production Playbook & Rendered Manim Clips

See [`AI_VIDEO_PRODUCTION_GUIDE.md`](AI_VIDEO_PRODUCTION_GUIDE.md) for:
- Why diffusion image/video AI fails on math diagrams (and our exact 80/20 hybrid stack: Alan's real voice + Descript + zoomed SVG whiteboards + targeted **Manim Community** animations).
- Six ready-to-paste **Manim scene blueprints** (`CantorSliceLift`, `CosetBumpToWheel`, `SheetPeelingBalls`, `ThreeCylinderIota`, `MicroscopeGateI0`, `CharacterWheelCollapse`).
- Complete 8-episode YouTube arc, thumbnail concepts, and math-integrity QA checklist.

**All 6 broadcast 1080p60 Manim clips are rendered and visually audited in [`animations/rendered/`](animations/README.md):**
- [`CantorSliceLift.mp4`](animations/rendered/CantorSliceLift.mp4) *(16.7 s, 1080p60, 1.9 MB)* — Ep 2: Covering tower, Cantor slice $U\times\mathbb{Z}_p \subset \mathbb{R}^N$, Yang contradiction & Menger $\mu^N$ gate.
- [`CosetBumpToWheel.mp4`](animations/rendered/CosetBumpToWheel.mp4) *(15.7 s, 1080p60, 1.8 MB)* — Ep 3: Gaussian coset bumps $\to$ rigid $90^\circ$ rotation on $S^{2M-1}$ $\to$ pullback square over $L^{2M-1}(4)$.
- [`SheetPeelingBalls.mp4`](animations/rendered/SheetPeelingBalls.mp4) *(20.8 s, 1080p60, 2.8 MB)* — Ep 4: Pullback lens space $L^{2M-1}(p^k)$ geodesic balls peeling off $S^{2M-1}$ across $\Delta_{\mathrm{lens}} > 0$ into zero-diagonal block permutation matrices.
- [`ThreeCylinderIota.mp4`](animations/rendered/ThreeCylinderIota.mp4) *(16.7 s, 1080p60, 2.1 MB)* — Ep 6: Reflection $J = 2E - 1$ wave flip, 3 literal cylinder cobordisms ($4\times 2$ Lagrangian $\iota$), non-free 4D fixed-point gate.
- [`MicroscopeGateI0.mp4`](animations/rendered/MicroscopeGateI0.mp4) *(15.4 s, 1080p60, 2.3 MB)* — Ep 7: 2-tier cover, $3\times 3\to 12\times 12$ mesh refinement, coset clouds snapping crisp across Gate $i=i_0$, scale-$0^+$ germ.
- [`CharacterWheelCollapse.mp4`](animations/rendered/CharacterWheelCollapse.mp4) *(23.7 s, 1080p60, 2.8 MB)* — Ep 7: 3-Line $Q_i$-Subcover Fourier Restriction ($C_9 \to C_3$, $C_8 \to C_2$ parity fix, finite-stage contradiction $+2$ vs. $p^k \mid \sigma_i$).

---

## Upgraded Geometric Whiteboard Suite (`figures/`)

All 8 new whiteboards (300-DPI PNG + vector SVG) live in [`figures/`](figures/) and are rebuilt deterministically via:

```bash
python3 free-hs/seminars/scripts/draw_seminar_whiteboards.py
python3 free-hs/seminars/scripts/build_geom_seminars.py
bash free-hs/seminars/scripts/export_seminar_pdfs.sh
```
