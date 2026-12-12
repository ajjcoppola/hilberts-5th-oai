#!/usr/bin/env python3
"""Build four interactive Reveal.js + KaTeX seminar decks for the
`geom-free-hs-gt6` Depth-5 Geometric Simplification series (Live + YouTube).

Decks written under subprojects/geom-free-hs-gt6/seminars/:
  1. seminar1-paths-and-covering-tower/index.html
  2. seminar2-pullback-lens-and-sheet-peeling/index.html
  3. seminar3-witt-cobordism-and-3cylinders/index.html
  4. seminar4-dual-limits-qi-fourier-and-gates/index.html

Each deck embeds rich comparison tables across proof paths (Pardon 2013,
OpenAI Sep 2026, Dabrowski Oct 2026, Scoped Spine Beta, Depth-5 geom-free-hs-gt6),
high-resolution 300-DPI geometric whiteboards (../figures/wb01..08.png),
and full presenter speaker notes (press 'S').

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

HTML_SHELL = """<!DOCTYPE html>
<!-- Authorship: ajjax.coppola (AI agent directed by Alan Coppola, using Google, Anthropic, Grok, and OpenAI tools inside a Grok Build harness) and Alan J. Coppola (Second author & editor, ajjcoppola@gmail.com). -->
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.css" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/theme/white.css" />
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" />
  <style>
    :root {{
      --r-main-font: "Iowan Old Style", "Palatino Linotype", Palatino, Georgia, serif;
      --r-heading-font: "Iowan Old Style", Palatino, Georgia, serif;
      --r-main-color: #1c2127;
      --accent: #8b3222;
      --blue: #1d4e89;
      --green: #1f6f50;
      --gold: #9c6b19;
      --purple: #5b3e85;
    }}
    .reveal {{ font-size: 24px; background: #fcfbf7; }}
    .reveal .slides {{ text-align: left; }}
    .reveal h1, .reveal h2, .reveal h3 {{ color: var(--accent); text-transform: none; line-height: 1.16; }}
    .reveal h2 {{ font-size: 1.50em; }}
    .reveal h3 {{ font-size: 1.18em; margin-bottom: 0.30em; }}
    .reveal .title-slide {{ text-align: center; }}
    .reveal .subtitle {{ color: #47413b; font-size: 0.84em; margin-top: 0.25em; }}
    .reveal .meta {{ color: #635c55; font-size: 0.64em; margin-top: 0.75em; line-height: 1.45; }}
    .reveal .act-bar {{
      display: flex; justify-content: space-between; align-items: center;
      font-size: 0.52em; letter-spacing: 0.07em; text-transform: uppercase;
      color: #6b635b; border-bottom: 1.5px solid #dfd8cc; padding-bottom: 0.20em; margin-bottom: 0.42em;
    }}
    .reveal .badge {{
      display: inline-block; padding: 0.08em 0.48em; border-radius: 3px;
      font-size: 0.58em; font-weight: bold; margin-right: 0.35em; vertical-align: middle;
      letter-spacing: 0.03em;
    }}
    .reveal .badge.unc {{ background: #e8f5ee; color: #1f6f50; border: 1px solid #1f6f50; }}
    .reveal .badge.cmp {{ background: #eaf2fb; color: #1d4e89; border: 1px solid #1d4e89; }}
    .reveal .badge.d5  {{ background: #fdf5e2; color: #8c5e12; border: 1px solid #9c6b19; }}
    .reveal .badge.opn {{ background: #fbeaea; color: #a62626; border: 1px solid #a62626; }}
    .reveal .box {{
      background: #f5f1e8; border-left: 4px solid var(--accent);
      padding: 0.42em 0.70em; margin: 0.35em 0; font-size: 0.82em;
    }}
    .reveal .thm {{
      background: #e8f5ee; border-left: 4px solid var(--green);
      padding: 0.42em 0.70em; margin: 0.35em 0; font-size: 0.82em;
    }}
    .reveal .def {{
      background: #eaf2fb; border-left: 4px solid var(--blue);
      padding: 0.42em 0.70em; margin: 0.35em 0; font-size: 0.82em;
    }}
    .reveal .warn {{
      background: #fbeaea; border-left: 4px solid #a62626;
      padding: 0.42em 0.70em; margin: 0.35em 0; font-size: 0.82em;
    }}
    .reveal .cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0.85em; align-items: start; }}
    .reveal .cols3 {{ display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 0.65em; align-items: start; }}
    .reveal .fig-wrap {{ text-align: center; margin: 0.15em 0; }}
    .reveal .fig-wrap img {{
      max-height: 490px; max-width: 99%; width: auto; height: auto;
      border: 1px solid #d5cec2; border-radius: 5px; box-shadow: 0 3px 10px rgba(0,0,0,0.08);
    }}
    .reveal .fig-cap {{ font-size: 0.58em; color: #5a534c; margin-top: 0.18em; text-align: center; }}
    .reveal table {{ font-size: 0.61em; width: 100%; border-collapse: collapse; margin: 0.28em 0; }}
    .reveal th, .reveal td {{ border-bottom: 1px solid #d8d1c7; padding: 0.30em 0.42em; text-align: left; vertical-align: top; }}
    .reveal th {{ background: #efe9dc; color: #1c2127; font-weight: bold; }}
    .reveal tr.hl td {{ background: #e8f5ee; font-weight: 500; }}
    .reveal tr.warnrow td {{ background: #fdf3f2; }}
    .reveal ul, .reveal ol {{ font-size: 0.82em; line-height: 1.36; margin-left: 1.1em; }}
    .reveal li {{ margin-bottom: 0.24em; }}
    .reveal .eq {{ font-size: 0.88em; margin: 0.28em 0; text-align: center; }}
    .reveal .small {{ font-size: 0.66em; color: #555; }}
    .reveal .footer-disc {{
      position: absolute; bottom: 8px; left: 16px; right: 110px;
      font-size: 11px; color: #8a8279; z-index: 20;
    }}
  </style>
</head>
<body>
  <div class="reveal">
    <div class="slides">
{slides_html}
    </div>
    <div class="footer-disc"><code>geom-free-hs-gt6</code> · <code>ajjax.coppola</code> (AI agent directed by Alan Coppola) &amp; Alan J. Coppola · {short_label} · Press <strong>S</strong> for presenter script cues</div>
  </div>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/math/math.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/notes/notes.js"></script>
  <script>
    Reveal.initialize({{
      width: 1280,
      height: 720,
      margin: 0.05,
      hash: true,
      slideNumber: "c/t",
      transition: "fade",
      plugins: [RevealMath.KaTeX, RevealNotes],
      katex: {{
        delimiters: [
          {{ left: "$$", right: "$$", display: true }},
          {{ left: "$", right: "$", display: false }},
          {{ left: "\\\\(", right: "\\\\)", display: false }},
          {{ left: "\\\\[", right: "\\\\]", display: true }}
        ]
      }}
    }});
  </script>
</body>
</html>
"""


def s_title(title: str, subtitle: str, series_tag: str, notes: str) -> str:
    return f"""      <section class="title-slide">
        <p style="font-size:0.65em; letter-spacing:0.09em; text-transform:uppercase; color:#1f6f50; font-weight:bold; margin-bottom:0.4em;">{series_tag}</p>
        <h2>{title}</h2>
        <p class="subtitle">{subtitle}</p>
        <p class="meta"><strong><code>ajjax.coppola</code></strong> (AI research agent directed by Alan Coppola · Grok Build)<br/>
        and <strong>Alan J. Coppola</strong> (Second author &amp; human editor · SUNY Binghamton Ph.D. 1980 · <code>ajjcoppola@gmail.com</code>)<br/>
        Subproject <code>subprojects/geom-free-hs-gt6/</code> (Branch <code>free-hs-gt6</code> · Depth-5 Geometric Edition · December 2026)</p>
        <aside class="notes">{notes}</aside>
      </section>"""


def s_slide(act: str, timing: str, heading: str, body: str, notes: str) -> str:
    return f"""      <section>
        <div class="act-bar"><span>{act}</span><span>{timing}</span></div>
        <h3>{heading}</h3>
{body}
        <aside class="notes">{notes}</aside>
      </section>"""


def s_wb(act: str, timing: str, heading: str, img_file: str, caption: str, notes: str) -> str:
    body = f"""        <div class="fig-wrap">
          <img src="../figures/{img_file}" alt="{heading}" />
          <div class="fig-cap">{caption}</div>
        </div>"""
    return s_slide(act, timing, heading, body, notes)


# ===========================================================================
# SEMINAR 1: Five Paths to Hilbert-Smith & Part I (Covering Tower + Menger Wall)
# ===========================================================================

def build_seminar1():
    slides = [
        s_title(
            "Seminar 1: Five Paths to Hilbert–Smith &amp; the Covering-Tower Wall",
            "Why Free $p$-Adic Actions ($N \\ge 6$) Cut Straight Through the Algebra — and Why Covering Lifts Alone Stop at the Menger Sponge",
            "Geometric Topologist's Seminar Series · Part 1 of 4 (Live 50m / YouTube Ep. 1–2)",
            "Welcome to Seminar 1 of 4. Hook the audience immediately: Hilbert's 5th problem for locally compact groups reduces to a single bizarre question — can the p-adic integers act faithfully on a manifold? In autumn 2026, two massive signature preprints appeared (OpenAI and Dabrowski). Today we compare all five historical and 2026 paths side-by-side, then prove Part I completely by hand: the orbit space is nowhere 1-LC, and see exactly why the Menger sponge forces Part II."
        ),
        s_slide(
            "Act I · The Problem &amp; Honesty Frame", "00–05 min",
            "The Question: Can Cantor Dust Act Smoothly-Enough on $\\mathbb{R}^N$?",
            """        <div class="thm">
          <strong>Theorem (Scoped Free $N \\ge 6$ Exclusion):</strong> Let $p$ be a prime and $N \\ge 6$. No connected Hausdorff topological $N$-manifold without boundary admits a continuous <strong>free</strong> action of the $p$-adic integers $\\mathbb{Z}_p = \\varprojlim_k \\mathbb{Z}/p^k\\mathbb{Z}$.
        </div>
        <div class="cols">
          <div class="box">
            <strong>Why scope to FREE actions in $N \\ge 6$?</strong>
            <ul>
              <li>Eliminates fixed-point singularities (Newman charts still handle the general case, but hide the core clash).</li>
              <li>Eliminates 4-manifold surgery pathologies while keeping the <em>full geometric heart</em> of Hilbert–Smith.</li>
              <li>Lets a geometric topologist follow every step with covering spaces, inverse limits, and 5-manifold cobordism.</li>
            </ul>
          </div>
          <div class="warn">
            <strong>Candor Rule (Up Front, Always):</strong>
            <ul>
              <li>We do <strong>not</strong> claim an unreviewed standalone proof of the full classical Hilbert–Smith conjecture.</li>
              <li>Part I, pullback lens maps, sheet-peeling, 3-cylinder $\\iota$, and 3-line $Q_i$ Fourier are proved &amp; verified.</li>
              <li>The shrinking-mesh chain extraction interface (<code>SingleLensPoincareTailSpec</code>) is flagged explicitly.</li>
            </ul>
          </div>
        </div>""",
            "Set the Pólya tone right away. State the theorem clearly, explain why free N >= 6 is the cleanest laboratory in geometric topology, and put the honesty boundary on slide 2 so no mathematician thinks we are overselling."
        ),
        s_wb(
            "Act I · Comparing All Five Paths", "05–12 min",
            "Whiteboard 1 — Five Paths to Hilbert–Smith (1960–2026)",
            "wb01_roadmap_comparing_paths.png",
            "Walk left-to-right: each layer of algebraic machinery in OpenAI &amp; Dabrowski was built to clear a specific geometric trap. Depth-5 geometry keeps only what survives all six traps.",
            "PAUSE on this whiteboard for 3 full minutes. In YouTube mode, zoom column by column from Pardon (2013) to Depth-5 Geometry. Emphasize: comparing paths is not gossip — it reveals WHY every algebraic widget exists!"
        ),
        s_slide(
            "Act I · Path Comparison Table", "12–18 min",
            "<span class='badge cmp'>COMPARISON</span> Master Table: Five Paths Compared Head-to-Head",
            """        <table>
          <thead>
            <tr>
              <th>Path / Paper</th>
              <th>Scope</th>
              <th>Core Geometric Engine</th>
              <th>Algebraic / Formal Load</th>
              <th>Signature / Divisibility Mechanism</th>
              <th>Sharpest Gate / Limitation</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. Pardon (2013)</strong></td>
              <td>$N = 3$ (faithful)</td>
              <td>Minimal surface $F^2 \\subset M^3$ + Nielsen realization</td>
              <td>Pure 3D topology; zero $L$-theory</td>
              <td>Mapping class group obstruction (no signature)</td>
              <td><strong>Breaks at $N \\ge 4$:</strong> smooth $\\Sigma^4$ has 3 fixed pts</td>
            </tr>
            <tr>
              <td><strong>2. OpenAI (Sep 2026)</strong></td>
              <td>All finite $N$</td>
              <td>Odd-sphere $S^d$ chart + Serre finiteness telescope</td>
              <td>Heavy: sheaf Witt lattice, Balmer–Walter, dense doubling (no Lean)</td>
              <td>Equal parts $4/p^k$ vs. fixed denominator lattice</td>
              <td>Unrefereed; high categorical barrier to human read</td>
            </tr>
            <tr>
              <td><strong>3. Dabrowski (Oct 2026)</strong></td>
              <td>All finite $N$</td>
              <td>Euclidean chart + PL dual cells on $S^N \\times \\mathbb{CP}^2$</td>
              <td>238 Lean modules; Karoubi completion, NegK, $\\Phi_{p^a}$</td>
              <td>Single-$p$ divisibility $\\Phi_{p^a}(1) = p \\mid \\sigma = 1$</td>
              <td>Single-$p$ fails on ENR HM-5 whenever $p \\mid I(X)$</td>
            </tr>
            <tr>
              <td><strong>4. Scoped Spine Beta</strong> (Dec 7)</td>
              <td>Free $\\mathbb{Z}_p$, $N \\ge 6$</td>
              <td>Two-mode Fourier–Haar lens map $\\mathcal{F}_k$ + $S^N\\times\\mathbb{CP}^2$</td>
              <td>No Karoubi/B–S; Čech–MV SS + 750-LOC Lean (0 sorry)</td>
              <td>Cyclotomic tower $\\prod \\Phi_{p^{a-r}}(1) = p^k \\mid 2$</td>
              <td>Still invokes spectral sequences &amp; Gauss's lemma</td>
            </tr>
            <tr class="hl">
              <td><strong>5. Depth-5 Geometry</strong> (<code>geom-free-hs-gt6</code>)</td>
              <td>Free $\\mathbb{Z}_p$, $N \\ge 6$</td>
              <td>Covering tower + pullback $L^{2M-1}(p^k)$ + shrinking $\\eta_i\\downarrow 0$</td>
              <td><strong>NO SS, NO cyclotomics, NO Karoubi</strong> (3-sentence Witt)</td>
              <td>Sheet-peeling $\\nu_k^s=0$ + 3-cyl $\\iota$ + <strong>3-line $Q_i$ Fourier</strong></td>
              <td>Explicit classical $\\eta_i\\downarrow 0$ chain-extraction interface</td>
            </tr>
          </tbody>
        </table>""",
            "This table is the intellectual backbone of the whole 4-part seminar series. Point out how Row 2 and Row 3 are cousins in the same 'integrality vs p-divisibility' family, how Row 4 stripped out Karoubi completion and fixed p=2 and ENR Quinn index, and how Row 5 (our 5-depth simplification) eliminated spectral sequences AND cyclotomic polynomials!"
        ),
        s_slide(
            "Act I · What Five Sherlock Depths Fixed", "18–22 min",
            "<span class='badge d5'>AUDIT</span> Catching Our Own Bugs: Template <code>9d15</code> vs. Depth-5 Spine",
            """        <p class="small">Real math research (especially AI-assisted!) shows its own mistakes openly. Depth 1 caught four serious defects in our earlier <code>9d15</code> draft:</p>
        <table>
          <thead>
            <tr>
              <th style="width:22%">Component</th>
              <th style="width:36%">Defect in Earlier <code>9d15</code> Template</th>
              <th style="width:42%">Depth-5 Geometric Correction</th>
            </tr>
          </thead>
          <tbody>
            <tr class="warnrow">
              <td><strong>Covering-tower diagram</strong></td>
              <td>Reversed dimensions: drew chart $\\mathbb{R}^{N+2}$ vs. $\\dim(M)\\le N$ and called $M$ smooth.</td>
              <td>Closed slice $s_\\infty : U \\hookrightarrow \\mathbb{R}^N \\subset M^N$ forces $N+2 = \\dim_{\\mathbb{Z}}(U) \\le N$ on topological $M^N$.</td>
            </tr>
            <tr class="warnrow">
              <td><strong>Lens-filtration diagram</strong></td>
              <td>Had deck group $g$ acting on the <em>base</em> $L^{2M-1}(p^k)$ and called $\\nu$ a degree $-1$ map.</td>
              <td>$C_{p^k}$ acts freely <em>upstairs</em> on $S^{2M-1}$; $\\bar{\\rho}_k$ classifies the strict pullback cover $Z^+/(p^k H) \\to Z^+/H$.</td>
            </tr>
            <tr class="warnrow">
              <td><strong>Lagrangian diagram</strong></td>
              <td>Wrote a $2\\times 4$ matrix and claimed $\\operatorname{diag}(+1,-1)$ had signature $+1$!</td>
              <td>Exact $4\\times 2$ free-module map $\\iota$ = three diagonal cylinder cobordisms canceling oscillation to $0$ and doubling average to $+2$.</td>
            </tr>
            <tr class="warnrow">
              <td><strong>Controlled $L$-theory claim</strong></td>
              <td>Claimed "zero controlled $L$-theory required."</td>
              <td>Honest boundary: shrinking meshes $\\eta_i \\downarrow 0$ form an inverse system of triangulations whose chain extraction is marked explicitly.</td>
            </tr>
          </tbody>
        </table>
        <div class="box"><strong>Lesson for AI-assisted math:</strong> Never trust AI-generated image pixels for equations or arrows — generate diagrams programmatically from verified equations and audit every single pixel!</div>""",
            "Audiences LOVE intellectual honesty. Showing the exact bugs we caught in 9d15 immediately establishes credibility and sets up our AI-video recommendation later: never let image-gen AI hallucinate math diagrams."
        ),
        s_slide(
            "Act II · Part I: Covering Towers", "22–28 min",
            "<span class='badge unc'>UNCONDITIONAL</span> The Inverse-Limit Covering Tower $M^N \\cong \\varprojlim E_k$",
            """        <p>Suppose $\\mathbb{Z}_p$ acts <strong>freely and continuously</strong> on a connected Hausdorff $N$-manifold $M^N$. Every open subgroup $p^k\\mathbb{Z}_p$ gives a Hausdorff quotient $E_k := M^N/(p^k\\mathbb{Z}_p)$ and an unbranched regular $p^k$-sheeted covering map:</p>
        <div class="eq">$$r_k : E_k = M^N/(p^k\\mathbb{Z}_p) \\longrightarrow Y = M^N/\\mathbb{Z}_p, \\qquad \\pi_k : E_{k+1} \\xrightarrow{\\;p:1\\;} E_k.$$</div>
        <div class="thm">
          <strong>Proposition (Coherent Sections $\\Rightarrow$ Closed Cantor Slice):</strong> If a connected open set $U \\subset Y$ admits compatible continuous sections $s_k : U \\to E_k$ ($r_k\\circ s_k = \\mathrm{id}_U$, $\\pi_k \\circ s_{k+1} = s_k$), then
          $$s_\\infty := \\varprojlim_k s_k : U \\longrightarrow \\varprojlim_k E_k \\cong M^N$$
          is a <strong>closed topological embedding</strong> into $q^{-1}(U) \\subset M^N$, and $q^{-1}(U) \\cong U \\times \\mathbb{Z}_p$.
        </div>
        <ul>
          <li><strong>3-line proof:</strong> For each $u \\in U$, the nested compact coset fibers $C_k(u) = q_k^{-1}(s_k(u))$ shrink to a unique point $s_\\infty(u)$ by Cantor's intersection theorem ($\\bigcap_k p^k\\mathbb{Z}_p = \\{0\\}$).</li>
          <li>Compactness of $p^k\\mathbb{Z}_p$ makes $q_k$ closed, so $s_\\infty$ is continuous; $q \\circ s_\\infty = \\mathrm{id}_U$ makes it a closed embedding!</li>
        </ul>""",
            "Walk through this slowly. A first-year graduate student can verify every word. Note the beauty of Cantor's intersection theorem turning coherent finite-cover lifts into an honest closed topological slice inside a Euclidean chart."
        ),
        s_wb(
            "Act II · Whiteboard Walkthrough", "28–35 min",
            "Whiteboard 2 — Covering Tower, Closed Cantor Slice &amp; the Menger Wall",
            "wb02_covering_tower_cantor_slice.png",
            "Left: stacked p^k-sheeted covers with lifted sections s_k. Middle: closed slice s_∞(U) inside R^N crashing Yang's N+2 against N. Right: why Menger μ^N survives Part I.",
            "Point directly to the red slice inside the Cantor stack in Panel B. Say aloud: 'If Y were 1-LC at even ONE point, every loop in U contracts in V, every finite cover trivializes coherently over U, and U embeds as a closed subset of R^N. Then dim_Z(U) <= N. But C. T. Yang proved in 1960 that dim_Z(U) = N + 2!'"
        ),
        s_slide(
            "Act II · Part I Theorem &amp; Proof", "35–40 min",
            "<span class='badge unc'>UNCONDITIONAL</span> Theorem: $Y = M^N/\\mathbb{Z}_p$ Is Nowhere $1$-LC",
            """        <div class="thm">
          <strong>Theorem (Nowhere $1$-LC — Lean 4 <code>U1Nowhere1LC.lean</code>, 0 sorry):</strong>
          <ol>
            <li>The orbit space $Y = M^N/\\mathbb{Z}_p$ fails semilocal simple connectivity ($1$-LC) at <em>every</em> point $y_0 \\in Y$.</li>
            <li>Every nonempty connected open set $U \\subset Y$ carries a nontrivial unbranched $p$-sheeted covering.</li>
          </ol>
        </div>
        <div class="cols">
          <div class="def">
            <strong>4-Step Deduction:</strong>
            <ol>
              <li>Assume $1$-LC at $y_0$: find $y_0 \\in U \\subset V$ with $\\pi_1(U) \\to \\pi_1(V)$ trivial.</li>
              <li>Shrink $U$ so $q^{-1}(U)$ lies inside an open Euclidean chart $\\mathbb{R}^N \\subset M^N$ (possible since $\\mathbb{Z}_p$-orbits are compact and we can pass to a small open subgroup $H = p^j\\mathbb{Z}_p$).</li>
              <li>Covering-space lifting gives compatible sections $s_k : U \\to E_k$, hence $s_\\infty : U \\hookrightarrow \\mathbb{R}^N$.</li>
              <li>Monotonicity of $\\dim_{\\mathbb{Z}}$ on closed subsets: $N + 2 = \\dim_{\\mathbb{Z}}(U) \\le \\dim_{\\mathbb{Z}}(\\mathbb{R}^N) = N \\Rightarrow \\bot$.</li>
            </ol>
          </div>
          <div class="box">
            <strong>Binghamton Lineage Note:</strong><br/>
            C. T. Yang (1960), Bredon–Raymond–Williams (1961), and Coppola (1980) showed that the $+2$ jump in $\\dim_{\\mathbb{Z}}(M/\\mathbb{Z}_p) = N + 2$ sits <em>purely in $p$-torsion</em> (over $\\mathbb{Q}$, transfer forces $\\dim_{\\mathbb{Q}}(Y) = N$!).<br/><br/>
            Part I weaponizes that $+2$ jump directly via covering spaces — before touching a single quadratic form!
          </div>
        </div>""",
            "Highlight the Binghamton historical thread: over Q, p-adic transfer forces dim_Q(Y) = N. The Yang N+2 jump is pure p-torsion, and covering-space lifts catch it immediately."
        ),
        s_slide(
            "Act III · Sharpness Comparison", "40–46 min",
            "<span class='badge cmp'>COMPARISON</span> Why Covering Towers Alone Cannot Finish: Five Test Spaces",
            """        <table>
          <thead>
            <tr>
              <th>Test Space $X$</th>
              <th>Free $\\mathbb{Z}_p$ Action?</th>
              <th>Orbit Space $Y = X/\\mathbb{Z}_p$</th>
              <th>What Part I Sees</th>
              <th>Missing Ingredient Needed for Part II</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Walsh Cantor map</strong> $M^N \\to \\mathbb{R}^N$ (1976)</td>
              <td>No (non-group light-open Cantor map)</td>
              <td>$\\mathbb{R}^N$ (locally contractible, $1$-LC!)</td>
              <td><strong>Sharply separated!</strong> $\\mathbb{Z}_p$-orbits are nowhere $1$-LC</td>
              <td>Already ruled out by Part I alone</td>
            </tr>
            <tr class="warnrow">
              <td><strong>Menger sponge $\\mu^N$</strong> ($N \\ge 6$)</td>
              <td><strong>YES!</strong> (Bestvina / Dranishnikov)</td>
              <td>Nowhere $1$-LC, $\\dim_{\\mathbb{Z}}(\\mu^N/\\mathbb{Z}_p) = N+2$</td>
              <td><strong>Indistinguishable from $M^N$!</strong> ($\\mu^N$ is $LC^{N-1}$, $\\dim_{\\mathbb{Z}}=N$)</td>
              <td><strong>Local degree-$N$ Poincaré self-duality</strong> ($\\mu^N$ has none!)</td>
            </tr>
            <tr>
              <td><strong>Raymond $clc^1_{\\mathbb{F}_p}$</strong> (1961)</td>
              <td>Applies to $M^N/\\mathbb{Z}_p$</td>
              <td>Trivializes $r_k$ on <em>shrinking</em> $U_1 \\supsetneq U_2 \\supsetneq \\cdots$</td>
              <td>Intersection $\\bigcap_k U_k = \\{y_0\\}$ has empty interior — no slice!</td>
              <td>Needs uniform finite scale $\\Delta_{\\mathrm{lens}} > 0$ (Seminar 2)</td>
            </tr>
            <tr>
              <td><strong>Cylinder $S^3 \\times \\mathbb{R}^{N-3}$</strong></td>
              <td>Admits free $C_{p^k}$ for every $k$</td>
              <td>$L^3(p^k) \\times \\mathbb{R}^{N-3}$ ($1$-LC!)</td>
              <td>Shows finite $C_{p^k}$ alone cannot contradict $1$-LC at $\\infty$</td>
              <td>Chart reduction inside $\\mathbb{R}^N$ + Brouwer deg $1$ of $F_0$</td>
            </tr>
            <tr class="hl">
              <td><strong>Manifold $M^N$</strong> ($N \\ge 6$)</td>
              <td><strong>Target: NO</strong></td>
              <td>Nowhere $1$-LC; $\\dim(Y)$ could even be $\\infty$!</td>
              <td>Part I forbids naive ball covers directly on $Y$</td>
              <td><strong>Export mod-$p^k$ cover to smooth $L^{2M-1}(p^k)$ + Signature!</strong></td>
            </tr>
          </tbody>
        </table>""",
            "Spend real time on row 2 (Menger mu^N). This is the single sharpest pedagogical insight in the whole field: ANY argument using only covering spaces, local connectivity LC^{N-1}, and cohomological dimension dim_Z = N MUST FAIL, because Menger mu^N satisfies ALL of them and DOES carry a free Z_p-action! That proves geometrically why Part II MUST use local Poincaré duality."
        ),
        s_slide(
            "Act III · Bridge to Seminar 2", "46–50 min",
            "Takeaway &amp; Cliffhanger for Seminar 2",
            """        <div class="cols">
          <div class="thm">
            <strong>What We Proved Today:</strong>
            <ul>
              <li>Five proof paths mapped; every algebraic tool tied to a concrete geometric trap.</li>
              <li><strong>Part I complete:</strong> $Y = M^N/\\mathbb{Z}_p$ is nowhere $1$-LC (inverse-limit Cantor slice $s_\\infty : U \\hookrightarrow \\mathbb{R}^N$ vs. Yang $N+2$).</li>
              <li><strong>Menger $\\mu^N$ barrier:</strong> proves local Poincaré self-duality (signature) is unavoidable in Part II.</li>
            </ul>
          </div>
          <div class="def">
            <strong>The Cliffhanger for Seminar 2:</strong><br/>
            We just proved $Y = M^N/\\mathbb{Z}_p$ is wild everywhere — nowhere $1$-LC, possibly infinite covering dimension! So how on earth can we do finite ball-cover excision?<br/><br/>
            <strong>Next time:</strong> Gaussian coset bumps + Haar character averaging build a <em>strict pullback square</em> exporting wild $Z^+/H$ onto a smooth compact lens space $L^{2M-1}(p^k)$ — and ball-by-ball <strong>sheet-peeling</strong> replaces spectral sequences!
          </div>
        </div>""",
            "End on a crisp cliffhanger. In live seminar mode, open the floor for 10 minutes of Q&A (expect questions about Yang's theorem, Menger mu^N, and why p=2 differs from odd p — preview that Seminar 4 settles p=2 cleanly with k=2)."
        ),
    ]
    out = ROOT / "seminar1-paths-and-covering-tower" / "index.html"
    out.write_text(
        HTML_SHELL.format(
            title="Seminar 1 — Five Paths to Hilbert–Smith & the Covering-Tower Wall",
            slides_html="\n\n".join(slides),
            short_label="Seminar 1/4 · Paths &amp; Covering Tower",
        ),
        encoding="utf-8",
    )
    print(f"wrote {out} ({len(slides)} slides)")


# ===========================================================================
# SEMINAR 2: Pullback Lens Space & Iterated Sheet-Peeling (Replacing SS!)
# ===========================================================================

def build_seminar2():
    slides = [
        s_title(
            "Seminar 2: The Pullback Hinge &amp; Iterated Sheet-Peeling",
            "Exporting Wild Orbit Spaces onto Smooth Lens Spaces $L^{2M-1}(p^k)$ — and Replacing Spectral Sequences by Ball-by-Ball Peeling",
            "Geometric Topologist's Seminar Series · Part 2 of 4 (Live 50m / YouTube Ep. 3–4)",
            "Welcome back to Seminar 2! Last time we proved Y = M^N/Z_p is nowhere 1-LC and saw why Menger mu^N forces local Poincaré duality. Today we solve the wild-quotient bottleneck with a single strict pullback square onto a smooth lens space, explain why 1-line Hirzebruch multiplicativity fails for Z_p, and replace the entire Čech-Mayer-Vietoris spectral sequence by iterated sheet-peeling."
        ),
        s_slide(
            "Act I · Taming Wild Orbit Spaces", "00–07 min",
            "<span class='badge cmp'>COMPARISON</span> Four Ways to Escape the Wild Orbit Quotient $Y = M^N/\\mathbb{Z}_p$",
            """        <p class="small">Part I proved $Y$ is nowhere $1$-LC (and could even have $\\dim(Y) = \\infty$!). How do the four high-dimensional approaches avoid doing excision directly on $Y$?</p>
        <table>
          <thead>
            <tr>
              <th>Strategy</th>
              <th>Surrogate Target Space</th>
              <th>How It Handles $\\dim(Y) = \\infty$</th>
              <th>Geometric Tradeoff</th>
            </tr>
          </thead>
          <tbody>
            <tr class="warnrow">
              <td><strong>Naive direct excision on $Y$</strong></td>
              <td>$Y = M^N/\\mathbb{Z}_p$ itself</td>
              <td><strong>FAILS:</strong> nerve dimension unbounded; Raymond $U_m \\to \\{y_0\\}$</td>
              <td>Dead end (also breaks McAuley 2001 order-$(n+1)$ cover!)</td>
            </tr>
            <tr>
              <td><strong>OpenAI (Sep 2026)</strong></td>
              <td>Odd-sphere telescope $S^d \\xrightarrow{D_s} S^d \\simeq K(\\mathbb{Q}, d)$</td>
              <td>Serre finiteness of $\\pi_j(S^d)$ ($j > d$ odd) kills obstructions on arbitrarily huge nerves</td>
              <td>Clever, but forces sheaf Witt lattices &amp; dense doubling</td>
            </tr>
            <tr>
              <td><strong>Dabrowski (Oct 2026)</strong></td>
              <td>General free $C_p$-space $T$ ($k=1$ only)</td>
              <td>Compact $Z^+/H^0 \\to Z^+/H$ trivializes over finitely many opens $U_1,\\dots,U_s$</td>
              <td>Only $p^1$ sheets $\\Rightarrow$ misses $p\\mid I(X)$ on ENR; needs 238 modules</td>
            </tr>
            <tr class="hl">
              <td><strong>Depth-5 Pullback Hinge</strong> (<code>geom-free-hs-gt6</code>)</td>
              <td><strong>One smooth lens space</strong> $S^{2M-1} \\to L^{2M-1}(p^k)$ ($k=1$ odd $p$, $k=2$ for $p=2$)</td>
              <td>Compact smooth $(2M-1)$-manifold has finite ball cover $U_1,\\dots,U_s$ AND uniform cap gap $\\Delta_{\\mathrm{lens}} > 0$!</td>
              <td><strong>Cleanest geometry:</strong> rigid unitary rotations $z \\mapsto e^{2\\pi i a/p^k} z$!</td>
            </tr>
          </tbody>
        </table>""",
            "Pause on this table! Most listeners wonder: 'Wait, if Y might have infinite covering dimension, doesn't your nerve cover have infinite dimension?' NO! Because we push the data forward onto ONE fixed smooth compact lens space L^{2M-1}(p^k) whose ball count s is finite regardless of dim(Y)!"
        ),
        s_slide(
            "Act I · Two-Mode Fourier–Haar Map", "07–14 min",
            "<span class='badge unc'>UNCONDITIONAL</span> Building $\\mathcal{F}_k = (F_0, \\widetilde{\\rho}_k)$ from Gaussian Coset Bumps",
            """        <p>Pass to a deep open subgroup $H = p^j\\mathbb{Z}_p \\cong \\mathbb{Z}_p$ moving $\\overline{B(0,2)} \\subset \\mathbb{R}^N$ by $< 1/64$, and fix the minimal exponent $k = 1$ ($p \\ge 3$) or $k = 2$ ($p = 2$) so that <strong>$p^k > 2$</strong>.</p>
        <div class="cols">
          <div class="def">
            <strong>Mode 0 (Macroscopic Coordinate Average):</strong>
            $$F_0(x) := \\int_H h\\cdot x\\, d\\mu_H(h) \\in \\mathbb{R}^N$$
            <ul>
              <li>$H$-invariant (factors through $Z^+/H$).</li>
              <li>Close to $\\mathrm{id}$ on $\\partial B(0,2)$ $\\Rightarrow$ Brouwer <strong>degree $1$</strong> on $S^N = \\mathbb{R}^N \\cup \\{\\infty\\}$!</li>
            </ul>
          </div>
          <div class="thm">
            <strong>Mode $\\chi_k$ (Microscopic Coset Phase):</strong>
            $$F_{\\chi_k}(x) := \\int_H \\overline{\\chi_k(h)}\\,\\Phi(hx)\\, d\\mu_H(h) \\in \\mathbb{C}^M \\setminus \\{0\\}$$
            <ul>
              <li>Freeness separates the $p^k$ compact cosets $(a + p^k H)x_0$ by $\\Delta_0 > 0$.</li>
              <li>Smooth bump $\\phi_{x_0} \\equiv 1$ on $a=0$, $0$ on $a\\ne 0$ gives $|F_{\\chi_k}(x_0)| \\ge p^{-k} > 0$.</li>
              <li>Compactness of $Z^+$ needs only $M < \\infty$ bumps; normalize $\\widetilde{\\rho}_k = F_{\\chi_k}/\\|F_{\\chi_k}\\| : Z^+ \\to S^{2M-1}$!</li>
            </ul>
          </div>
        </div>
        <div class="box">
          <strong>Strict Pullback Square:</strong> Since $\\widetilde{\\rho}_k(gx) = \\chi_k(g)\\widetilde{\\rho}_k(x)$ and $C_{p^k}$ acts freely on both compact Hausdorff total spaces, $Z^+/(p^k H) \\xrightarrow{\\sim} (Z^+/H) \\times_{L^{2M-1}(p^k)} S^{2M-1}$ is a homeomorphism!
        </div>""",
            "Explain the Fourier-Haar trick in plain English: F_0 is the DC (zero-frequency) mode — it keeps the global sphere degree 1. F_{chi_k} is the first harmonic mod p^k — it turns wild topological homeomorphisms into literal rigid rotations by 2*pi/p^k on a smooth sphere!"
        ),
        s_wb(
            "Act I · Whiteboard Walkthrough", "14–21 min",
            "Whiteboard 3 — The Pullback Hinge: Coset Bumps $\\to$ Rigid $S^{2M-1}$ $\\to$ Smooth $L^{2M-1}(p^k)$",
            "wb03_fourier_haar_pullback_lens.png",
            "Left: Gaussian bump isolates coset a=0. Center: rigid unitary phase wheel and strict pullback square. Right: smooth lens space gives finite ball cover s < ∞ and uniform cap gap Δ_lens > 0.",
            "Walk left-to-right on Whiteboard 3. Emphasize the bug we caught in 9d15: C_{p^k} NEVER acts on the lens space base L^{2M-1}(p^k); it rotates the sphere S^{2M-1} upstairs!"
        ),
        s_slide(
            "Act II · Why 1-Line Hirzebruch Fails", "21–29 min",
            "<span class='badge cmp'>COMPARISON</span> Four Regimes for $G$-Signature Vanishing on Free Covers",
            """        <p class="small">Wait: if $C_{p^k}$ acted freely on a smooth closed $4$-manifold $\\widetilde{X}^4$, Hirzebruch's signature multiplicativity would give $\\sigma(\\widetilde{X}) = p^k\\sigma(\\widetilde{X}/C_{p^k})$ in <strong>one line</strong>! Why can't we do that for $\\mathbb{Z}_p$?</p>
        <table>
          <thead>
            <tr>
              <th>Geometric Regime</th>
              <th>Tool / Formula</th>
              <th>Verdict for $\\mathbb{Z}_p$ on $M^N$</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. Smooth free $C_{p^k}$-manifold $\\widetilde{X}^4$</strong></td>
              <td>Hirzebruch $\\sigma(\\widetilde{X}) = p^k \\sigma(\\widetilde{X}/C_{p^k})$</td>
              <td>Works in 1 line — <strong>blocked for $\\mathbb{Z}_p$</strong> because $\\mathbb{Z}_p$ is torsion-free (no finite subgroup $C_{p^k} \\subset \\mathbb{Z}_p$)!</td>
            </tr>
            <tr class="warnrow">
              <td><strong>2. Cut-first transversality slice</strong> $Q_0^4 = \\widetilde{F}_0^{-1}(0)$</td>
              <td>Oriented bordism $\\Omega_4^{SO}(L^{2M-1}(p^k))$</td>
              <td><strong>FAILS (Cut-First Trap):</strong> $F_0$ is $H$-invariant, so cobordisms in $F_0^{-1}(B(0,2\\delta))$ traverse full $H$-orbits and smear $\\widetilde{\\rho}_k$ across chord $\\ge \\sin(\\pi/p^k)$!</td>
            </tr>
            <tr class="warnrow">
              <td><strong>3. Ordinary homology transfer</strong></td>
              <td>$\\pi_{k*}\\pi_k^* = p^k\\mathrm{id}$ on $H_*$</td>
              <td><strong>Insufficient:</strong> holds verbatim on Menger $\\mu^N$ and solenoids too!</td>
            </tr>
            <tr class="hl">
              <td><strong>4. Shrinking-mesh carrier over $L^{2M-1}(p^k)$</strong></td>
              <td><strong>Iterated Sheet-Peeling</strong> $\\nu_k^s = 0$ ($\\nu_k[X] = p^k[X] - [\\widetilde{X}]$)</td>
              <td><strong>WORKS:</strong> keeps $S^N\\times\\mathbb{CP}^2$ intact under Edwards–Kirby isotopies $\\beta_i\\downarrow 0$, proving controlled $\\mathrm{Sign}_{G_i}(g) = 0$ ($\\forall g\\notin Q_i$)!</td>
            </tr>
          </tbody>
        </table>""",
            "This table answers the #1 question every geometric topologist asks in the middle of a Hilbert-Smith talk: 'Why do you need nilpotence at all when Hirzebruch multiplicativity is 1 line?' Answer: torsion-freeness of Z_p + the cut-first orbit-smearing trap!"
        ),
        s_slide(
            "Act II · Sheet-Peeling vs. Spectral Sequences", "29–36 min",
            "<span class='badge d5'>DEPTH-5</span> Geometrizing Nilpotence: $\\nu_k([X]) = p^k[X] - [\\widetilde{X}]$",
            """        <div class="def">
          <strong>What IS the operator $\\nu_k = p^k\\,\\mathrm{id} - \\mathbb{Q}[C_{p^k}]\\otimes (-)$ geometrically?</strong><br/>
          Tensoring a controlled object $X$ over $L^{2M-1}(p^k)$ with the regular permutation module $\\tau_k = \\mathbb{Q}[C_{p^k}]$ forms its <strong>pullback $p^k$-sheeted cover</strong> $\\widetilde{X} = X \\times_{L^{2M-1}(p^k)} S^{2M-1}$. So
          $$\\nu_k([X]) \\;:=\\; p^k\\,[X] \\;-\\; [\\widetilde{X}]$$
          is literally the <strong>covering-trivialization defect</strong>!
        </div>
        <div class="cols">
          <div class="thm">
            <strong>Ball-by-Ball Peeling Proof ($s$ steps, ZERO spectral sequences!):</strong>
            <ol>
              <li>Cover $L^{2M-1}(p^k) = U_1 \\cup \\cdots \\cup U_s$ by $s$ contractible geodesic balls; set $W_m = U_1 \\cup \\cdots \\cup U_m$ ($W_0 = \\varnothing$).</li>
              <li>Over each single ball $U_\\alpha$, $\\pi_k^{-1}(U_\\alpha) \\cong U_\\alpha \\times C_{p^k}$ splits into $p^k$ disjoint caps separated by $\\Delta_{\\mathrm{lens}} > 0$.</li>
              <li>Once mesh + blur $\\eta_i + \\beta_i < \\Delta_{\\mathrm{lens}}$, $\\widetilde{X}|_{U_\\alpha} \\cong X|_{U_\\alpha}^{\\sqcup p^k}$, so <strong>$\\nu_k|_{U_\\alpha} = 0$</strong>.</li>
              <li>By Mayer–Vietoris excision $W_m/W_{m-1} \\simeq U_m/(W_{m-1}\\cap U_m)$, each $\\nu_k$ peels off $U_m$ and pushes support into $W_{m-1}$. After $s$ applications: support $\\subseteq W_0 = \\varnothing \\implies \\mathbf{\\nu_k^s = 0}$!</li>
            </ol>
          </div>
          <div class="box">
            <strong>Instant Payoff — Controlled $G$-Signature Vanishing:</strong><br/>
            On $G_i = H/K_i \\cong C_{p^{a_i}}$ with subcover kernel $Q_i = p^k G_i$:
            <ul>
              <li>$g \\in Q_i$ fixes all $p^k$ lens sheets $\\Rightarrow \\chi_{\\tau_k}(g) = p^k \\Rightarrow \\chi_{\\nu_k}(g) = 0$.</li>
              <li>$g \\notin Q_i$ moves all $p^k$ sheets freely $\\Rightarrow \\chi_{\\tau_k}(g) = 0 \\Rightarrow \\chi_{\\nu_k}(g) = p^k$.</li>
            </ul>
            Therefore $\\nu_k^s[V_i, b_i] = 0$ forces
            $$(p^k)^s \\cdot \\mathrm{Sign}_{G_i}(V_i, b_i)(g) = 0 \\;\\Longrightarrow\\; \\mathbf{\\mathrm{Sign}_{G_i}(g) = 0\\;(\\forall g \\notin Q_i)}!$$
          </div>
        </div>""",
            "Walk through the peeling argument with your hands! Four overlapping balls on the board: hit it with nu_k once, ball 4 disappears. Hit it again, ball 3 disappears. After s steps, nothing is left! No double complexes, no E_r^{a,b} spectral sequence indices needed!"
        ),
        s_wb(
            "Act II · Whiteboard Walkthrough", "36–43 min",
            "Whiteboard 4 — Why 1-Line Hirzebruch Fails &amp; Ball-by-Ball Sheet-Peeling",
            "wb04_sheet_peeling_vs_hirzebruch.png",
            "Top: smooth Hirzebruch ideal vs. torsion-freeness + cut-first smearing arc on S^{2M-1}. Bottom: four overlapping geodesic balls peeled off one by one by ν_k until W_0 = ∅.",
            "On YouTube, this whiteboard begs to be animated! Imagine the four overlapping translucent circles on L^{2M-1}(p^k) vanishing one at a time as nu_k sweeps across them."
        ),
        s_slide(
            "Act III · Comparing Three Nilpotence Frameworks", "43–48 min",
            "<span class='badge cmp'>COMPARISON</span> Three Views of the Same Nilpotence Engine",
            """        <div class="cols">
          <div>
            <table>
              <thead>
                <tr>
                  <th>Framework</th>
                  <th>Machinery Used</th>
                  <th>Audience Fit</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>Dabrowski (2026)</strong></td>
                  <td>Controlled Mayer–Vietoris excision in $L_4(\\mathcal{A}_G(T))$ ($k=1$)</td>
                  <td>Controlled $L$-theory specialists &amp; Lean monolith</td>
                </tr>
                <tr>
                  <td><strong>Scoped Spine Beta</strong></td>
                  <td>Čech–Mayer–Vietoris spectral sequence $E_1^{a,b} \\Rightarrow L_{b-a}$; <code>SpectralFiltrationNilpotence.lean</code></td>
                  <td>Algebraic topologists (explicit $F^0 \\supset F^1 \\supset \\cdots \\supset F^s = 0$ staircase)</td>
                </tr>
                <tr class="hl">
                  <td><strong>Depth-5 Sheet-Peeling</strong></td>
                  <td>Growing ball union $W_m = U_1\\cup\\cdots\\cup U_m$; $\\nu_k = p^k[X]-[\\widetilde{X}]$ kills one ball per step</td>
                  <td><strong>Geometric topologists &amp; YouTube viewers!</strong> Pure covering-space transfer</td>
                </tr>
              </tbody>
            </table>
            <div class="box"><strong>Key insight:</strong> All three prove the <em>exact same algebraic equation</em> $\\nu_k^s = 0$ (verified in Lean 4 with 0 sorry and in <code>checks/verify_transfer.py</code>) — Depth-5 simply reveals its geometric soul!</div>
          </div>
          <div class="fig-wrap">
            <img src="../figures/wb_ref_cech_mv_staircase.png" style="max-height:365px;" alt="Čech-MV staircase comparison" />
            <div class="fig-cap">For algebraic topologists: the equivalent Čech–MV spectral-sequence staircase (Scoped Spine Beta) that ball-by-ball peeling replaces.</div>
          </div>
        </div>""",
            "Show both views side-by-side! Algebraic topologists in the room immediately see how ball-by-ball peeling maps to the diagonal b-a=4 filtration staircase, while geometric topologists never need to open a spectral sequence textbook."
        ),
        s_slide(
            "Act III · Bridge to Seminar 3", "48–50 min",
            "Takeaway &amp; Cliffhanger for Seminar 3",
            """        <div class="cols">
          <div class="thm">
            <strong>What We Proved Today:</strong>
            <ul>
              <li>Gaussian coset bumps + Haar averaging export wild $Z^+/H$ onto smooth $L^{2M-1}(p^k)$ via a strict pullback square (defeating $\\dim(Y)=\\infty$).</li>
              <li>Torsion-freeness + cut-first smearing block 1-line Hirzebruch, so we use ball-by-ball <strong>sheet-peeling</strong> $\\nu_k^s = 0$.</li>
              <li>Sheet-peeling forces <strong>$\\mathrm{Sign}_{G_i}(g) = 0$ for every $g \\in G_i \\setminus Q_i$</strong>!</li>
            </ul>
          </div>
          <div class="def">
            <strong>The Cliffhanger for Seminar 3:</strong><br/>
            We now know every sheet-moving element $g \\notin Q_i$ has equivariant signature $0$. To get a contradiction, we need a <em>nonzero</em> persistent signature class ($\\sigma = +2$) — without using Karoubi completion or Balmer–Schlichting!<br/><br/>
            <strong>Next time:</strong> Witt theory in <strong>3 geometric sentences</strong>, why fixed points destroy dimension 4 (smooth $\\Sigma^4$), and the <strong>3 diagonal cylinder cobordisms</strong> hiding inside the $4\\times 2$ Lagrangian $\\iota$!
          </div>
        </div>""",
            "Wrap Seminar 2 cleanly. Preview the three literal cylinder tubes of Seminar 3."
        ),
    ]
    out = ROOT / "seminar2-pullback-lens-and-sheet-peeling" / "index.html"
    out.write_text(
        HTML_SHELL.format(
            title="Seminar 2 — The Pullback Hinge & Iterated Sheet-Peeling",
            slides_html="\n\n".join(slides),
            short_label="Seminar 2/4 · Pullback Lens &amp; Sheet-Peeling",
        ),
        encoding="utf-8",
    )
    print(f"wrote {out} ({len(slides)} slides)")


# ===========================================================================
# SEMINAR 3: Witt in 3 Sentences, 3-Cylinder Lagrangian iota & Smooth Sigma^4
# ===========================================================================

def build_seminar3():
    slides = [
        s_title(
            "Seminar 3: Witt Theory in 3 Sentences &amp; the 3-Cylinder Lagrangian $\\iota$",
            "Why No Simpler Invariant Survives the Gates, Why Fixed Points Break Dimension 4, and How Three Cylinder Cobordisms Eliminate Karoubi Completion",
            "Geometric Topologist's Seminar Series · Part 3 of 4 (Live 50m / YouTube Ep. 5–6)",
            "Welcome to Seminar 3! Many geometric topologists glaze over the moment they hear 'Witt groups', 'Lagrangians', and 'Karoubi idempotent completion'. Today we strip away every ounce of mystery: first we prove why signature/Witt is genuinely unavoidable (by testing four simpler invariants against concrete counterexamples), then we teach all the Witt theory you ever need in 3 sentences of 5-manifold cobordism, and finally we unpack the 4x2 matrix iota as three literal cylinder cobordisms!"
        ),
        s_slide(
            "Act I · Why Signature Is Unavoidable", "00–08 min",
            "<span class='badge cmp'>COMPARISON</span> Five Candidate Invariants Tested Against Adversarial Gates",
            """        <p class="small">Before buying into Witt theory, a good Pólya mathematician asks: <em>could we finish the proof with a simpler invariant?</em></p>
        <table>
          <thead>
            <tr>
              <th style="width:22%">Candidate Invariant</th>
              <th style="width:20%">Gate Failed</th>
              <th style="width:58%">Exact Counterexample Witness</th>
            </tr>
          </thead>
          <tbody>
            <tr class="warnrow">
              <td><strong>1. Euler characteristic $\\chi$</strong></td>
              <td>Cobordism / odd dim</td>
              <td>$\\chi(S^N \\times \\mathbb{CP}^2) = 0$ for every odd $N$; moreover $\\chi$ is <em>not</em> invariant under oriented cobordism.</td>
            </tr>
            <tr class="warnrow">
              <td><strong>2. Čech / singular $\\check{H}^*$</strong></td>
              <td>Menger $\\mu^N$ barrier</td>
              <td>Menger $\\mu^N$ ($N \\ge 6$) is $LC^{N-1}$ with $\\dim_{\\mathbb{Z}}(\\mu^N) = N$ and admits free $\\mathbb{Z}_p$-actions!</td>
            </tr>
            <tr class="warnrow">
              <td><strong>3. Cohomotopy $\\pi_N(S^{N-q})$</strong></td>
              <td>Yang torsion wall</td>
              <td>Positive-stem $p$-primary torsion is killed when multiplying by $D_s$ ($p^k \\mid s$) to clear Yang's $p$-torsion on $Y - V$.</td>
            </tr>
            <tr class="warnrow">
              <td><strong>4. Intersection form WITH fixed points</strong></td>
              <td>Smooth $\\Sigma^4$ gate</td>
              <td>$\\Sigma^4 = \\mathbb{CP}^2 \\#_{C_p}(S^1\\times S^3)^{\\# p}$ has smooth $C_p$-action with $\\sigma = +1 \\notin p\\mathbb{Z}$, balanced by <strong>3 isolated fixed points</strong>!</td>
            </tr>
            <tr class="hl">
              <td><strong>5. Free Witt class / Signature $\\sigma$</strong></td>
              <td><strong>Passes ALL gates!</strong></td>
              <td>Requires local degree-$N$ Poincaré self-duality (kills $\\mu^N$); $\\mathbb{Z}$-valued non-torsion (survives Yang wall); subdivision-invariant as $\\eta_i \\downarrow 0$!</td>
            </tr>
          </tbody>
        </table>""",
            "This table justifies Witt theory completely. Don't apologize for using signature — celebrate WHY it is the exact Goldilocks invariant: blind to subdivision noise, blind to torsion walls, lethal to Menger sponges, and unobstructed when actions are free!"
        ),
        s_slide(
            "Act I · Dimension 3 vs. Dimension 4 vs. Dimension N ≥ 6", "08–14 min",
            "<span class='badge cmp'>COMPARISON</span> Why Pardon's 3D Trick Breaks in Dimension 4 — the Smooth $\\Sigma^4$ Trap",
            """        <table>
          <thead>
            <tr>
              <th>Dimension Regime</th>
              <th>Geometry of Invariant Hypersurface / Slice</th>
              <th>What Happens to $C_p$ / $\\mathbb{Z}_p$</th>
              <th>Lesson for Our Proof</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>$N = 3$ (Pardon 2013)</strong></td>
              <td>2-scale Urysohn hull $\\to$ minimal surface $F^2 \\subset M^3$ with nontrivial $G$-action on $H_1(F^2)$</td>
              <td>Surface mapping-class group + Nielsen realization forbid arbitrary $p^k$-actions on bounded genus</td>
              <td>Works brilliantly in dim 3 — <strong>zero</strong> quadratic forms needed</td>
            </tr>
            <tr class="warnrow">
              <td><strong>$N = 4$ (Fixed-point trap!)</strong></td>
              <td>Urysohn shell $\\Sigma_t$ still exists in every $N \\ge 3$ with nontrivial $\\check{H}^1$ (Theorem U2)...</td>
              <td>...but $\\Sigma^4 = \\mathbb{CP}^2 \\#_{C_p}(S^1\\times S^3)^{\\# p}$ acts nontrivially on $H^1$ while fixing $H_2 = \\langle+1\\rangle$ ($\\sigma = +1 \\notin p\\mathbb{Z}$)!</td>
              <td>Atiyah–Singer $G$-signature defect at 3 fixed points $= -\\sum \\cot(a_m\\pi/p)\\cot(b_m\\pi/p) = +1$! <strong>Free action is mandatory!</strong></td>
            </tr>
            <tr class="hl">
              <td><strong>$N \\ge 6$ (Free action)</strong></td>
              <td>Keep $S^N \\times \\mathbb{CP}^2$ intact; free action excises $\\mathrm{Fix}(p^{k-1}H) = \\varnothing$ completely</td>
              <td>No Atiyah–Singer fixed-point defects exist; $N$ equatorial cuts + 3-cylinder $\\iota$ yield pure $\\sigma = +2$</td>
              <td>Clean high-dimensional laboratory (verified numerically in <code>checks/verify_witt_geometry.py</code>)</td>
            </tr>
          </tbody>
        </table>""",
            "Highlight Theorem U2! Even though Pardon's Urysohn shell generalizes to ALL N >= 3, smooth Sigma^4 proves you CANNOT deduce signature divisibility from nontrivial H^1 action alone when fixed points are allowed. Free action eliminates those 3 fixed-point cotangent defects completely."
        ),
        s_slide(
            "Act II · Witt Theory in Three Sentences", "14–21 min",
            "<span class='badge d5'>DEPTH-5</span> All the Witt Theory a Geometric Topologist Needs (3 Sentences!)",
            """        <div class="thm">
          <ol>
            <li><strong>Forms = $4$-manifold intersections.</strong> A symmetric bilinear form $(V, Q)$ over $\\mathbb{Q}$ models the middle intersection pairing on $H_2(X^4;\\mathbb{Q})$ of a closed oriented $4$-manifold $X^4$ (e.g., $\\mathbb{CP}^2 \\leftrightarrow \\langle +1 \\rangle$, $-\\mathbb{CP}^2 \\leftrightarrow \\langle -1 \\rangle$).</li>
            <li><strong>Lagrangian = bounding a $5$-manifold.</strong> Whenever $X^4 = \\partial W^5$ bounds a compact oriented $5$-manifold, Poincaré–Lefschetz duality makes $L = \\ker\\bigl(H_2(X^4;\\mathbb{Q}) \\to H_2(W^5;\\mathbb{Q})\\bigr)$ a half-dimensional self-orthogonal subspace ($L = L^\\perp$). Such a subspace is a <em>Lagrangian</em>, and $(V, Q)$ is <em>metabolic</em> ($\\sigma = 0$).</li>
            <li><strong>Witt equivalence = oriented cobordism.</strong> $(V_1, Q_1) \\sim_{\\mathrm{Witt}} (V_2, Q_2)$ iff $(V_1, Q_1) \\oplus (V_2, -Q_2)$ admits a Lagrangian $L = L^\\perp$ — the algebraic shadow of $\\partial W^5 = X_1^4 \\sqcup (-X_2^4)$.</li>
          </ol>
        </div>
        <div class="box">
          <strong>Why subdivision doesn't hurt us as mesh $\\eta_i \\downarrow 0$:</strong> Refining a triangulation of $\\mathbb{CP}^2$ explodes the simplex count ($18 \\to 72 \\to \\infty$), but every barycentric subdivision only adds canceling hyperbolic pairs $\\langle +1 \\rangle \\oplus \\langle -1 \\rangle$ — leaving $\\sigma = n_+ - n_- = +1$ rock-solid!
        </div>""",
            "Read those three sentences aloud slowly! Tell the audience: 'If you know that the signature of a bounding 4-manifold is zero because the kernel in H_2 is half-dimensional and self-orthogonal, you ALREADY know Witt theory!'"
        ),
        s_wb(
            "Act II · Reference Whiteboard — Subdivision Invariance", "21–27 min",
            "Refining Triangulations ($\\eta_i \\downarrow 0$): Why $\\sigma(\\mathbb{CP}^2) = +1$ Never Drifts",
            "wb_ref_subdivision_scale.png",
            "As the triangulation mesh refines (1/3 → 1/6 → η_i ↓ 0), chain dimension explodes, yet every subdivision adds only canceling (+1, -1) hyperbolic pairs — keeping net signature σ = +1 strictly constant!",
            "Show this classic whiteboard from our free-action branch! It makes subdivision invariance visceral: look at CP^1 meeting its push-off CP^1' at a single +1 transverse intersection across coarse, medium, and fine meshes."
        ),
        s_slide(
            "Act II · Reflection &amp; the 3-Cylinder Meaning of ι", "27–35 min",
            "<span class='badge d5'>DEPTH-5</span> Eliminating Karoubi Completion: Three Literal Cylinder Cobordisms",
            """        <p>Every sheeted chain $z \\in M = C \\otimes \\mathbb{Q}[G_i]$ splits orthogonally into <strong>orbit-average</strong> $Ez = v(uz)$ (constant across sheets) plus <strong>sheet-oscillation</strong> $(1-E)z$ (sums to $0$). The reflection $J := 2E - 1$ keeps orientation $+1$ on average and flips oscillation to $-1$.</p>
        <div class="cols">
          <div class="def">
            <strong>Why Reflection Works Directly on Free Modules:</strong><br/>
            $J^2 = (2E - 1)^2 = 1 + 4(E^2 - E) \\simeq 1$, so $(M, B \\circ J)$ is already Poincaré-invertible on free $M$ without ever splitting $M$ into projective summands!
            <ul>
              <li>Average part: $+b_0$ in Copy 1 and $+b_0$ in Copy 2 $\\Rightarrow$ <strong>doubles to $2[\\mathbb{CP}^2]$ ($\\sigma = +2$)</strong>.</li>
              <li>Oscillation part: $+B$ in Copy 1 and $-B$ in Copy 2 $\\Rightarrow$ <strong>cancels to $0$</strong>!</li>
            </ul>
          </div>
          <div class="thm">
            <strong>The $4\\times 2$ Lagrangian $\\iota(z, w) = (z,\\; (1-E)z + vw,\\; uz,\\; w)$ Splits Into 3 Cylinders:</strong>
            <ol>
              <li>$\\iota((1-E)z, 0) = ((1-E)z,\\, (1-E)z,\\, 0,\\, 0)$ — <em>Cylinder 1:</em> $\\partial(X_{\\mathrm{osc}}\\times[0,1])$ cancels Copy 1 vs. Copy 2 oscillation!</li>
              <li>$\\iota(vw_1, 0) = (vw_1,\\, 0,\\, w_1,\\, 0)$ — <em>Cylinder 2:</em> cancels Copy 1 average vs. first $-\\mathbb{CP}^2$.</li>
              <li>$\\iota(0, w_2) = (0,\\, vw_2,\\, 0,\\, w_2)$ — <em>Cylinder 3:</em> cancels Copy 2 average vs. second $-\\mathbb{CP}^2$.</li>
            </ol>
            <strong>Strict left inverse:</strong> $\\pi_{\\mathrm{left}}(x_1, x_2, c_3, c_4) = (x_1, c_4)$!
          </div>
        </div>""",
            "This is the big 'Aha!' moment of Seminar 3. What looked like an intimidating 4x2 algebraic matrix is literally three product cylinders X x [0,1] glued end-to-end! And because pi_left is an elementary coordinate projection, Karoubi completion disappears completely."
        ),
        s_wb(
            "Act II · Whiteboard Walkthrough", "35–42 min",
            "Whiteboard 5 — Witt Cobordism, Average vs. Oscillation, Three Cylinders of $\\iota$ &amp; $\\Sigma^4$",
            "wb05_witt_cobordism_3cylinders.png",
            "Top-left: 5-manifold cobordism tube W^5. Top-middle: flat average (+2) vs. flipped oscillation (0). Top-right: smooth Σ^4 with 3 fixed points. Bottom: the 3 literal cylinder cobordisms of ι.",
            "Walk through all four panels of Whiteboard 5. Pause on Panel B (the flat green average bar vs. the blue/red flipped sine waves) and Panel D (the three horizontal cylinder tubes). Every geometric topologist in the room will nod immediately."
        ),
        s_slide(
            "Act III · Comparing Three Extraction Paths", "42–47 min",
            "<span class='badge cmp'>COMPARISON</span> Extracting the Persistent Signature Class Across Three Proofs",
            """        <table>
          <thead>
            <tr>
              <th>Proof Path</th>
              <th>How the Averaging Idempotent $E$ Is Handled</th>
              <th>Categorical Machinery Required</th>
              <th>Resulting Signature Value</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>OpenAI (Sep 2026)</strong></td>
              <td>Sheaf pushforward $Rt_*\\mathcal{H}$ in idempotent-complete derived category $\\mathcal{T}(S^d)$</td>
              <td>Balmer–Walter localization + dense doubling + character coproduct</td>
              <td>$4/p^k$ equal parts against a fixed denominator lattice</td>
            </tr>
            <tr>
              <td><strong>Dabrowski (Oct 2026)</strong></td>
              <td>Split homotopy idempotent $E^2 \\simeq E$ via Karoubi completion $\\operatorname{Idem}(\\mathcal{A})$</td>
              <td>Karoubi idempotent completion + Balmer–Schlichting + $K_{-m}$</td>
              <td>$\\sigma = +1$ (single copy of $\\mathbb{CP}^2$, then $p \\mid 1$)</td>
            </tr>
            <tr class="hl">
              <td><strong>Depth-5 Geometry</strong> (<code>geom-free-hs-gt6</code>)</td>
              <td><strong>Never split $E$!</strong> Form reflection sum $(M, B) \\oplus (M, B\\circ(2E-1))$ on free $M$ + 3-cylinder $\\iota$</td>
              <td><strong>None!</strong> Pure free-module arithmetic (Lean 4 <code>KaroubiFreeLagrangian.lean</code>, 0 sorry)</td>
              <td><strong>$\\sigma = +2$</strong> ($2[\\mathbb{CP}^2]$; needs $p^k > 2$, so $k=2$ at $p=2$!)</td>
            </tr>
          </tbody>
        </table>
        <div class="box">
          <strong>Notice the clean tradeoff!</strong> Avoiding Karoubi completion doubles the signature from $+1$ to $+2$. That costs nothing for odd primes ($p \\nmid 2$), and for $p = 2$ it simply tells us to take $k = 2$ ($L^{2M-1}(4)$) so $4 \\nmid 2$!
        </div>""",
            "Highlight that tradeoff — mathematicians LOVE seeing an honest tradeoff! Skipping Karoubi completion costs a factor of 2 in the signature (+1 -> +2), which is effortlessly absorbed by choosing k=2 when p=2!"
        ),
        s_slide(
            "Act III · Bridge to Seminar 4", "47–50 min",
            "Takeaway &amp; Cliffhanger for Seminar 4",
            """        <div class="cols">
          <div class="thm">
            <strong>What We Proved Today:</strong>
            <ul>
              <li>Tested 5 invariants: Witt/signature is uniquely capable of clearing $\\mu^N$, Yang's torsion wall, and $\\eta_i\\downarrow 0$ subdivision.</li>
              <li>Smooth $\\Sigma^4$ proves free action is mandatory in dim $\\ge 4$.</li>
              <li>Witt theory = 3 sentences of $5$-manifold cobordism; $\\iota$ = 3 diagonal cylinder cobordisms giving persistent <strong>$\\sigma_i = +2$</strong> without Karoubi completion!</li>
            </ul>
          </div>
          <div class="def">
            <strong>The Finale in Seminar 4:</strong><br/>
            We have $\\mathrm{Sign}_{G_i}(g) = 0$ off $Q_i$ (Seminar 2) and persistent $\\sigma_i = +2$ (Seminar 3). How do we deduce $p^k \\mid \\sigma_i$ — <em>without a single cyclotomic polynomial or Gauss's lemma</em>?<br/><br/>
            <strong>Next time:</strong> Dual inverse limits, the <strong>3-line $Q_i$-subcover Fourier miracle</strong>, the master 6-gate stress test, and the open HM-6 &amp; surgery frontiers!
          </div>
        </div>""",
            "Close Seminar 3 with momentum leading straight into the 3-line Fourier climax of Seminar 4."
        ),
    ]
    out = ROOT / "seminar3-witt-cobordism-and-3cylinders" / "index.html"
    out.write_text(
        HTML_SHELL.format(
            title="Seminar 3 — Witt Theory in 3 Sentences & the 3-Cylinder Lagrangian ι",
            slides_html="\n\n".join(slides),
            short_label="Seminar 3/4 · Witt Cobordism &amp; 3-Cylinder ι",
        ),
        encoding="utf-8",
    )
    print(f"wrote {out} ({len(slides)} slides)")


# ===========================================================================
# SEMINAR 4: Dual Inverse Limits, 3-Line Q_i Fourier, 6 Gates & Open Frontiers
# ===========================================================================

def build_seminar4():
    slides = [
        s_title(
            "Seminar 4: Dual Inverse Limits, the 3-Line $Q_i$-Fourier Miracle &amp; the 6-Gate Stress Test",
            "Unifying Covering Towers with Shrinking Triangulations, Replacing Cyclotomic Polynomials in 3 Lines, and Mapping the Open Frontier",
            "Geometric Topologist's Seminar Series · Part 4 of 4 (Live 50m / YouTube Ep. 7–8)",
            "Welcome to the grand finale, Seminar 4! Today we pull the entire proof into one unified picture of TWO synchronized inverse limits, unveil the Depth-4 crown jewel — a 3-line character-restriction proof of p^k | sigma_i that eliminates cyclotomic polynomials and Gauss's lemma completely — run the whole argument through all 6 adversarial counterexample gates, and lay out the honest open frontiers for co-authors."
        ),
        s_slide(
            "Act I · Dual Inverse Limits Unified", "00–07 min",
            "<span class='badge d5'>UNIFICATION</span> Two Synchronized Inverse Limits Run the Whole Proof",
            """        <table>
          <thead>
            <tr>
              <th>Inverse Limit</th>
              <th>Objects &amp; Bonding Maps</th>
              <th>Geometric Role</th>
              <th>What Persists / Collides at $i \\ge i_0$</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>1. Group &amp; Covering Tower</strong></td>
              <td>$H \\cong \\mathbb{Z}_p = \\varprojlim_i G_i$ ($G_i = C_{p^{a_i}}$), $M^N = \\varprojlim_k E_k$; 2-tier $E_{a_i} \\xrightarrow{Q_i} E_k \\xrightarrow{C_{p^k}} Y$</td>
              <td>Part I rules out $1$-LC; $\\bar{\\rho}_k$ classifies pullback $L^{2M-1}(p^k)$; index $[G_i : Q_i] = p^k$ gives $p^k$-to-$1$ character fibers</td>
              <td>3-line $Q_i$-subcover Fourier restriction forces <strong>$p^k \\mid \\sigma_i$</strong> at every resolved stage $i \\ge \\max(i_0, k)$</td>
            </tr>
            <tr class="hl">
              <td><strong>2. Shrinking Triangulations &amp; Scale-$0^+$ Germ</strong></td>
              <td>Barycentric refinements $Y_1 \\leftarrow Y_2 \\leftarrow \\cdots$ on $W = S^N\\times\\mathbb{CP}^2$ ($\\eta_i, \\beta_i \\downarrow 0$); germ $\\prod\\mathbb{Z}/\\bigoplus\\mathbb{Z}$</td>
              <td>Discards finitely many blurry coarse meshes ($i < i_0$ where $\\eta_i + \\beta_i \\ge \\Delta_{\\mathrm{lens}}$) so caps stay strictly disjoint</td>
              <td>Brouwer degree $1$ of $F_0: S^N\\to S^N$ + $N$ equatorial cuts + 3-cylinder $\\iota$ lock in <strong>$\\sigma_i = +2$</strong> for ALL $i \\ge i_0$</td>
            </tr>
          </tbody>
        </table>
        <div class="box">
          <strong>Nothing mystical happens at $\\infty$:</strong> Quotienting $\\prod_{i=1}^\\infty \\mathbb{Z} / \\bigoplus_{i=1}^\\infty \\mathbb{Z}$ is just shorthand for: <em>zoom the microscope past the finite threshold $i_0$, then pick ANY single finite integer $i \\ge \\max(i_0, k)$ where both equations hold on the SAME integer $\\sigma_i$!</em>
        </div>""",
            "Demystify the corona/germ quotient right here! Many topologists hear 'Higson-Roe corona' or 'prod / oplus' and imagine heavy functional analysis. No: it literally just throws away the first i_0 blurry frames!"
        ),
        s_wb(
            "Act I · Whiteboard Walkthrough", "07–14 min",
            "Whiteboard 6 — Dual Inverse Limits: 2-Tier Covers Synced with Shrinking Meshes",
            "wb06_dual_inverse_limits_germ.png",
            "Top: 2-tier covering factorization E_{a_i} → E_k → Y grouping p^{a_i} micro-sheets into p^k lens super-sheets. Bottom: coarse blurry meshes (i < i_0) crossing Gate i_0 into crisp separated caps where σ_i = +2 locks in.",
            "Trace the two horizontal tracks together! Point at the golden vertical line Gate i = i_0: to the left, coset clouds overlap and numbers bounce around (-7, 13, 0, 5); to the right, every cap is separated and sigma_i = +2 is frozen forever."
        ),
        s_slide(
            "Act II · The 3-Line Q_i-Subcover Miracle", "14–22 min",
            "<span class='badge d5'>DEPTH-5 CROWN JEWEL</span> Theorem: 3-Line $Q_i$-Subcover Proof of $p^k \\mid \\sigma_i$ (Zero Cyclotomics!)",
            """        <div class="thm">
          <strong>Theorem ($Q_i$-Subcover Fourier Divisibility — Verified in <code>checks/verify_subcover_avg.py</code>):</strong><br/>
          Let $(V_i, b_i)$ be a finite-dimensional rational symmetric $G_i$-form ($G_i = C_{p^{a_i}}$, $Q_i = p^k G_i$, $a_i \\ge k$) with $\\mathrm{Sign}_{G_i}(g) = 0$ for every $g \\in G_i \\setminus Q_i$ (Seminar 2 sheet-peeling). Then <strong>$p^k \\mid \\sigma(V_i, b_i)$</strong>.
        </div>
        <div class="def">
          <strong>Complete Proof (3 Lines):</strong>
          <ol>
            <li>Extend $b_i$ to a $G_i$-invariant Hermitian form on $V_i \\otimes \\mathbb{C} = \\bigoplus_{j=0}^{p^{a_i}-1} V_i(\\chi_j)$. Orthogonal eigenspaces have <strong>integer</strong> signatures $m_j = n_+(\\chi_j) - n_-(\\chi_j) \\in \\mathbb{Z}$ with $\\mathrm{Sign}_{G_i}(g) = \\sum_j m_j \\chi_j(g)$.</li>
            <li>By discrete Fourier inversion and vanishing of $\\mathrm{Sign}_{G_i}$ outside $Q_i$:
            $$m_j = \\frac{1}{|G_i|}\\sum_{g\\in G_i} \\mathrm{Sign}_{G_i}(g)\\overline{\\chi_j(g)} = \\frac{1}{|G_i|}\\sum_{g\\in Q_i} \\mathrm{Sign}_{G_i}(g)\\overline{\\chi_j(g)}.$$
            This depends <strong>only on the restriction $\\chi_j|_{Q_i}$</strong>! Because $[G_i : Q_i] = p^k$, restriction $\\widehat{G_i} \\twoheadrightarrow \\widehat{Q_i}$ is exactly <strong>$p^k$-to-$1$</strong>, so all $p^k$ shifted characters $\\chi_{j + c\\cdot p^{a_i-k}}$ ($0 \\le c < p^k$) share the <em>exact same integer</em> $m_j \\in \\mathbb{Z}$!</li>
            <li>Summing over all $p^{a_i}$ characters:
            $$\\sigma(V_i, b_i) = \\sum_{j=0}^{p^{a_i}-1} m_j = p^k \\sum_{j=0}^{p^{a_i-k}-1} m_j \\;\\in\\; p^k\\mathbb{Z}. \\quad\\blacksquare$$</li>
          </ol>
        </div>""",
            "STOP AND SAVOR THIS PROOF! Pause for 5 seconds after line 3. There is NO Gauss's lemma, NO cyclotomic polynomial irreducibility, NO algebraic number theory! Just finite-group Fourier inversion + index [G_i : Q_i] = p^k forcing integer eigenspace signatures into equal p^k-tuples!"
        ),
        s_wb(
            "Act II · Whiteboard Walkthrough", "22–29 min",
            "Whiteboard 7 — The $p^k$-to-$1$ Character Wheel, 3-Line Proof &amp; Head-On Collision",
            "wb07_three_line_qi_fourier_collision.png",
            "Left: C_9 → C_3 (three colored equal triangles for p=3, k=1) and C_8 → C_2 (four blues + four reds for p=2, k=2!). Center: the 3-line proof & telescoping bridge to Lean CyclotomicTower. Right: σ_i = +2 collides with p^k | σ_i.",
            "Point at the 9-point wheel on the left: the three blue dots have the EXACT same integer signature, the three green dots match, the three red dots match — so the total sum MUST be divisible by 3! Now look below at p=2, k=2 (8 dots): four blues match, four reds match, so the sum MUST be divisible by 4! And 4 does not divide 2! Game over!"
        ),
        s_slide(
            "Act II · Comparing All Four Divisibility Engines", "29–35 min",
            "<span class='badge cmp'>COMPARISON</span> Four Ways to Prove Signature Divisibility Head-to-Head",
            """        <table>
          <thead>
            <tr>
              <th>Divisibility Engine</th>
              <th>Core Mechanism</th>
              <th>Yields</th>
              <th>Handles $p=2$ &amp; ENR $I(X)$?</th>
              <th>Algebraic Cost</th>
            </tr>
          </thead>
          <tbody>
            <tr class="warnrow">
              <td><strong>1. Dabrowski (Oct 2026)</strong></td>
              <td>Single cyclotomic evaluation $\\Phi_{p^a}(1) = p$</td>
              <td>$p^1 \\mid \\sigma$</td>
              <td>$p=2$ ok ($2\\nmid 1$); <strong>MISSES ENR</strong> whenever $p \\mid I(X)$ (e.g. $I(X)=9, p=3$)</td>
              <td>Gauss's lemma + cyclotomic irreducibility</td>
            </tr>
            <tr>
              <td><strong>2. OpenAI (Sep 2026)</strong></td>
              <td>Equal-parts isometry $\\bar{z}_i(a) = \\frac{4\\deg}{p^k}\\bar{u}_d$ vs. fixed Witt lattice</td>
              <td>$p^k$-arbitrarily deep denominator clash</td>
              <td><strong>Yes</strong> (both $p=2$ and ENR $I(X)$ via $4 I(X)/p^k$)</td>
              <td>Heavy sheaf Witt lattice + character coproducts</td>
            </tr>
            <tr>
              <td><strong>3. Lean <code>CyclotomicTower</code></strong> (Scoped Spine Beta)</td>
              <td>Vanishing at $k$ powers $g^{p^r}$ $\\Rightarrow \\prod_{r=0}^{k-1}\\Phi_{p^{a-r}}(t) \\mid F(t)$</td>
              <td>$p^k \\mid \\sigma$ (any $k$)</td>
              <td><strong>Yes</strong> ($k=2$ at $p=2$; $p^k > 2|I(X)|$ on ENR)</td>
              <td>Telescoping $\\prod\\Phi = \\sum t^{c p^{a-k}}$ + Gauss (Lean 0 sorry)</td>
            </tr>
            <tr class="hl">
              <td><strong>4. Depth-5 $Q_i$-Subcover Fourier</strong> (<code>geom-free-hs-gt6</code>)</td>
              <td>$\\mathrm{Sign}_{G_i}=0$ off $Q_i \\Rightarrow \\widehat{G_i}\\twoheadrightarrow\\widehat{Q_i}$ ($p^k$-to-$1$) forces equal $p^k$-tuples $m_j \\in \\mathbb{Z}$</td>
              <td><strong>$p^k \\mid \\sigma$ in 3 lines!</strong></td>
              <td><strong>Yes!</strong> ($p\\mid 2$ odd; $4\\mid 2$ at $p=2$; generalizes to any $k$)</td>
              <td><strong>Zero cyclotomic polynomials!</strong> Pure finite-group Fourier orthogonality</td>
            </tr>
          </tbody>
        </table>
        <div class="small" style="margin-top:0.3em;"><strong>Exact bridge between #3 and #4:</strong> $\\prod_{r=0}^{k-1} \\Phi_{p^{a_i-r}}(t) = \\frac{t^{p^{a_i}}-1}{t^{p^{a_i-k}}-1} = \\sum_{c=0}^{p^k-1} t^{c\\cdot p^{a_i-k}}$ — the Lean cyclotomic tower is the generating-function shadow of our $p^k$-to-$1$ character wheel!</div>""",
            "This table is a showstopper for mathematicians in the room. It explains how Dabrowski's single-p gap on non-resolvable ENR manifolds (when p | I(X)) led first to the CyclotomicTower repair in Lean, and then to the Depth-4 epiphany that the telescoping product is literally just Q_i-character periodicity!"
        ),
        s_slide(
            "Act III · Final Algebraic-to-Geometric Dictionary", "35–40 min",
            "<span class='badge d5'>SYNTHESIS</span> What Dropped Out vs. What Proved Genuinely Essential",
            """        <table>
          <thead>
            <tr>
              <th style="width:24%">Original Algebraic Device</th>
              <th style="width:16%">Depth-5 Status</th>
              <th style="width:60%">Geometric Replacement or True Geometric Meaning</th>
            </tr>
          </thead>
          <tbody>
            <tr class="hl">
              <td><strong>Spectral sequence $E_r^{a,b}$</strong></td>
              <td><strong>REPLACED</strong></td>
              <td>Growing ball-union staircase $W_m = U_1 \\cup \\cdots \\cup U_m$ on smooth $L^{2M-1}(p^k)$.</td>
            </tr>
            <tr class="hl">
              <td><strong>Cyclotomic polynomials + Gauss</strong></td>
              <td><strong>REPLACED</strong></td>
              <td>3-line $Q_i$-subcover Fourier restriction: $\\widehat{G_i} \\twoheadrightarrow \\widehat{Q_i}$ is $p^k$-to-$1$ ($m_{j+cp^{a-k}} = m_j \\in \\mathbb{Z}$).</td>
            </tr>
            <tr class="hl">
              <td><strong>Karoubi / Balmer–Schlichting</strong></td>
              <td><strong>REPLACED</strong></td>
              <td>3 diagonal cylinder cobordisms encoded directly on free modules by $\\iota$ with $\\pi_{\\mathrm{left}}$.</td>
            </tr>
            <tr>
              <td><strong>Nilpotence $\\nu_k^s = 0$</strong></td>
              <td><strong>GEOMETRIZED</strong></td>
              <td>Iterated sheet-peeling $\\nu_k[X] = p^k[X] - [\\widetilde{X}]$ = controlled Lefschetz $G$-signature vanishing off $Q_i$.</td>
            </tr>
            <tr>
              <td><strong>Witt groups / Lagrangians</strong></td>
              <td><strong>ESSENTIAL</strong></td>
              <td>3-sentence $5$-manifold cobordism: $L = \\ker(H_2(\\partial W^5)\\to H_2(W^5)) = L^\\perp$ (needed for $\\mu^N$ &amp; $\\eta_i\\downarrow 0$).</td>
            </tr>
            <tr>
              <td><strong>Scale-$0^+$ germ $\\prod/\\bigoplus$</strong></td>
              <td><strong>ESSENTIAL</strong></td>
              <td>Discarding finitely many blurry coarse triangulations ($i < i_0$ where $\\eta_i + \\beta_i \\ge \\Delta_{\\mathrm{lens}}$).</td>
            </tr>
          </tbody>
        </table>""",
            "Summarize the entire 5-depth simplification campaign on one clean slide: three algebraic beasts REPLACED completely, one GEOMETRIZED as sheet-peeling, and two proved genuinely ESSENTIAL — yet explainable in plain geometric English."
        ),
        s_wb(
            "Act III · Master 6-Gate Stress Test &amp; Honesty Boundary", "40–46 min",
            "Whiteboard 8 — All Six Counterexample Gates Passed &amp; Three-Bucket Honesty Boundary",
            "wb08_six_gates_and_open_frontier.png",
            "Every step clears all 6 adversarial traps (Menger μ^N, Walsh Cantor maps, S^3×R^{N-3}, smooth Σ^4, cut-first smearing, p=2 parity). Bottom: strict separation of Proved, Interface, and Open Frontiers.",
            "Walk across the 6 green PASS badges, then zoom into the bottom golden bar! Never blur Bucket 1 (proved & Lean-checked), Bucket 2 (explicit controlled-surgery chain-extraction interface), and Bucket 3 (open frontiers for co-authors)."
        ),
        s_slide(
            "Act III · Open Frontiers &amp; Call for Collaborators", "46–50 min",
            "<span class='badge opn'>OPEN FRONTIER</span> Where You Can Jump In (Co-Authors &amp; Formalizers)",
            """        <div class="cols">
          <div class="warn">
            <strong>Open Problem O1 — Class HM-6 ($\\dim_{\\mathbb{Z}} X = n < \\infty$, $\\dim X = \\infty$):</strong><br/>
            Every 2026 exclusion engine (OpenAI ENR, Dabrowski $k$-tower, bounded-dim Euler no-go) fails when $\\dim_{\\mathbb{Z}} X = n$ but covering dimension $\\dim X = \\infty$.
            <ul>
              <li>Borel-join Edwards–Walsh + Williams stages pass all finite algebraic gates (G0–G4).</li>
              <li><strong>Open glue P3:</strong> can local integer Poincaré duality ($clc_{\\mathbb{Z}}$) be glued continuously across simplex boundaries over Yang's $(n+2)$-dimensional orbit space?</li>
            </ul>
          </div>
          <div class="def">
            <strong>Open Problem O2 — Pure Dim $\\ge 14$ Surgery Replacement + Lean Extension:</strong>
            <ul>
              <li><strong>Geometry:</strong> Can controlled topological surgery in dim $N + 8 \\ge 14$ turn our Edwards–Kirby isotopies $\\Psi_t^{g,g'}$ directly into compact manifold cobordisms over $L^{2M-1}(p^k)$, removing rational sequence-tail extraction ($K_{-m} = 0$) altogether?</li>
              <li><strong>Lean 4:</strong> Formalize the 3-line $Q_i$-subcover Fourier theorem directly inside <code>FreeHSGt6</code> alongside <code>CyclotomicDivisibility.lean</code>!</li>
            </ul>
          </div>
        </div>
        <div class="thm" style="margin-top:0.35em;">
          <strong>Reproducible Artifacts (Branch <code>free-hs-gt6</code> · Tag <code>checkpoint/geom-free-hs-gt6-2026-12-10</code>):</strong>
          Paper PDF + TeX · 8 High-DPI Whiteboards (PNG+SVG) · 3 Python Verification Scripts · Zero-<code>sorry</code> Lean 4 Spine · 4 Seminar Decks &amp; Live/YouTube Scripts. Contact: <code>ajjcoppola@gmail.com</code>
        </div>""",
            "Close the 4-part series with an open invitation to geometric topologists, cohomological-dimension specialists, and Lean 4 formalizers. Thank the audience and invite questions!"
        ),
    ]
    out = ROOT / "seminar4-dual-limits-qi-fourier-and-gates" / "index.html"
    out.write_text(
        HTML_SHELL.format(
            title="Seminar 4 — Dual Inverse Limits, 3-Line Q_i Fourier & the 6-Gate Stress Test",
            slides_html="\n\n".join(slides),
            short_label="Seminar 4/4 · Dual Limits, Q_i Fourier &amp; 6 Gates",
        ),
        encoding="utf-8",
    )
    print(f"wrote {out} ({len(slides)} slides)")


def main():
    build_seminar1()
    build_seminar2()
    build_seminar3()
    build_seminar4()
    print("All 4 geom-free-hs-gt6 Reveal.js seminar decks built.")


if __name__ == "__main__":
    main()
