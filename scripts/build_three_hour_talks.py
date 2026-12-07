#!/usr/bin/env python3
"""Generate three complete 1-hour graduate/conference Reveal.js + KaTeX decks.

Decks generated under presentations/:
  1. talk1-free-rn-spectral/index.html   (24 slides, 50m + 10m Q&A)
  2. talk2-pardon-fourier-haar/index.html (24 slides, 50m + 10m Q&A)
  3. talk3-hm-boundary-lean/index.html    (24 slides, 50m + 10m Q&A)

All image paths point to ../shared-figures/*.png so both local file:// viewing
and HTTP serving from presentations/ (scripts/export_slides_pdf.sh) work cleanly.

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parents[1]
PRES = ROOT / "presentations"

CSS_TEMPLATE = """<!DOCTYPE html>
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
      --r-main-color: #1a1a1a;
      --accent: #8b3a2a;
      --blue: #3d5a80;
      --green: #2f6b4f;
    }}
    .reveal {{ font-size: 26px; background: #faf8f5; }}
    .reveal .slides {{ text-align: left; }}
    .reveal h1, .reveal h2, .reveal h3 {{ color: var(--accent); text-transform: none; line-height: 1.18; }}
    .reveal h2 {{ font-size: 1.55em; }}
    .reveal h3 {{ font-size: 1.22em; margin-bottom: 0.35em; }}
    .reveal .title-slide {{ text-align: center; }}
    .reveal .subtitle {{ color: #4a453f; font-size: 0.82em; margin-top: 0.3em; }}
    .reveal .meta {{ color: #666; font-size: 0.66em; margin-top: 0.8em; }}
    .reveal .act-bar {{
      display: flex; justify-content: space-between; align-items: center;
      font-size: 0.54em; letter-spacing: 0.07em; text-transform: uppercase;
      color: #6b635b; border-bottom: 1px solid #ddd6cc; padding-bottom: 0.22em; margin-bottom: 0.45em;
    }}
    .reveal .badge {{
      display: inline-block; padding: 0.08em 0.48em; border-radius: 3px;
      font-size: 0.62em; font-weight: bold; margin-right: 0.35em; vertical-align: middle;
    }}
    .reveal .badge.unc {{ background: #d5e8dc; color: #1f5138; border: 1px solid #2f6b4f; }}
    .reveal .badge.rel {{ background: #d6e4f0; color: #264060; border: 1px solid #3d5a80; }}
    .reveal .badge.opn {{ background: #efe4c6; color: #7a5c12; border: 1px solid #b08d3a; }}
    .reveal .box {{
      background: #f3efe8; border-left: 4px solid var(--accent);
      padding: 0.48em 0.75em; margin: 0.4em 0; font-size: 0.84em;
    }}
    .reveal .thm {{
      background: #eaf2ee; border-left: 4px solid var(--green);
      padding: 0.48em 0.75em; margin: 0.4em 0; font-size: 0.84em;
    }}
    .reveal .def {{
      background: #ebf1f6; border-left: 4px solid var(--blue);
      padding: 0.48em 0.75em; margin: 0.4em 0; font-size: 0.84em;
    }}
    .reveal .cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0.9em; align-items: start; }}
    .reveal .fig-wrap {{ text-align: center; margin: 0.25em 0; }}
    .reveal .fig-wrap img {{
      max-height: 455px; max-width: 98%; width: auto; height: auto;
      border: 1px solid #dfd9cf; border-radius: 4px; box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }}
    .reveal .fig-cap {{ font-size: 0.60em; color: #5a534c; margin-top: 0.2em; text-align: center; }}
    .reveal table {{ font-size: 0.66em; width: 100%; border-collapse: collapse; margin: 0.35em 0; }}
    .reveal th, .reveal td {{ border-bottom: 1px solid #d8d1c7; padding: 0.32em 0.45em; text-align: left; }}
    .reveal th {{ background: #efeae1; color: #1a1a1a; }}
    .reveal ul, .reveal ol {{ font-size: 0.84em; line-height: 1.38; margin-left: 1.1em; }}
    .reveal li {{ margin-bottom: 0.28em; }}
    .reveal .small {{ font-size: 0.68em; color: #555; }}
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
    <div class="footer-disc"><code>ajjax.coppola</code> (AI agent directed by Alan Coppola; Google, Anthropic, Grok &amp; OpenAI in Grok Build) &amp; Alan J. Coppola (Editor) · {short_label} · Press <strong>S</strong> for notes</div>
  </div>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/dist/reveal.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/math/math.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/reveal.js@5.1.0/plugin/notes/notes.js"></script>
  <script>
    Reveal.initialize({{
      width: 1280,
      height: 720,
      margin: 0.06,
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


def slide(act: str, timing: str, heading: str, body: str, notes: str) -> str:
    return f"""      <section>
        <div class="act-bar"><span>{act}</span><span>{timing}</span></div>
        <h3>{heading}</h3>
{body}
        <aside class="notes">{notes}</aside>
      </section>"""


def title_slide(title: str, subtitle: str, venue: str, notes: str) -> str:
    return f"""      <section class="title-slide">
        <h2>{title}</h2>
        <p class="subtitle">{subtitle}</p>
        <p class="meta"><strong><code>ajjax.coppola</code></strong> (AI agent directed by Alan Coppola · Google, Anthropic, Grok &amp; OpenAI in Grok Build)<br/>
        and <strong>Alan J. Coppola</strong>, Second Author &amp; Editor (SUNY Binghamton Ph.D. 1980 · <code>ajjcoppola@gmail.com</code>)<br/>
        {venue} · Open Collaborative Beta Release: <code>github.com/ajjcoppola/hilberts-5th-oai</code></p>
        <aside class="notes">{notes}</aside>
      </section>"""


# ===========================================================================
# TALK 1 — Free p-Adic Actions on R^N (N >= 6) & Two Spectral Sequences
# ===========================================================================

def build_talk1() -> Tuple[str, str]:
    s: List[str] = []
    s.append(title_slide(
        "Free $p$-Adic Actions on High-Dimensional Euclidean Space",
        "Covering Towers, Sphere Homotopy, and a Two-Spectral-Sequence Architecture ($\\mathbb{R}^N, N \\ge 6$)",
        "Graduate &amp; Research Topology Seminar",
        "Welcome! Frame the hour clearly up front: we separate unconditional geometric theorems proved from scratch (U1–U8) from what still rests on controlled chain-tail extraction (R3)."
    ))

    s.append(slide("Act I · Lineage & Framing", "00–03 min", "60-Minute Lecture Roadmap &amp; Candor Rule", """
        <div class="cols">
          <div>
            <ol>
              <li><strong>Act I (00–12m):</strong> Why restrict to <em>free</em> $\\mathbb{Z}_p$-actions on $\\mathbb{R}^N$ ($N \\ge 6$), and how three SUNY Binghamton threads meet here.</li>
              <li><strong>Act II (12–25m):</strong> Borel single-point escape, the $S^3\\times\\mathbb{R}^{N-3}$ homotopy gate, and <strong>Theorem U1</strong> ($\\mathbb{R}^N/\\mathbb{Z}_p$ is nowhere $1$-LC).</li>
              <li><strong>Act III (25–38m):</strong> Framed submanifolds $\\pi_N(S^{N-q})$ in the AHSS, Serre's nerve engine, and Edwards–Kirby isotopies vs. the cut-first trap.</li>
              <li><strong>Act IV (38–50m + 10m Q&amp;A):</strong> Two-spectral-sequence collision ($p^k \\mid 2$) &amp; Open Surgery Problem O2.</li>
            </ol>
          </div>
          <div class="box">
            <strong>Strict Candor Rule:</strong><br/>
            <span class="badge unc">UNCONDITIONAL</span> Proved from scratch here; independent of autumn 2026 preprints.<br/><br/>
            <span class="badge rel">RELATIVE</span> Conditional on named controlled carrier-tail extraction.<br/><br/>
            <span class="badge opn">OPEN</span> Concrete geometric surgery target for collaborators.
          </div>
        </div>""",
        "Set expectations immediately: audiences appreciate knowing which theorems are 100% classical/unconditional and exactly where the 2026 machinery enters."
    ))

    s.append(slide("Act I · Lineage & Framing", "03–06 min", "Conceptual Lineage: 1931 $\\to$ Binghamton $\\to$ 2026", """
        <div class="fig-wrap">
          <img src="../shared-figures/chart3_binghamton_to_2026_timeline.png" alt="Conceptual lineage chart" />
          <div class="fig-cap">Five eras: classical reduction to $\\mathbb{Z}_p$, Louis McAuley's Binghamton school, high-dimensional geometric topology, the autumn 2026 signature preprints, and our geometric-spectral synthesis.</div>
        </div>""",
        "Walk left-to-right: Walsh ('73), Fintushel ('75), and Coppola ('80) all worked under Louis McAuley at Binghamton on decomposition/orbit maps."
    ))

    s.append(slide("Act I · Lineage & Framing", "06–09 min", "Why Autumn 2026 Preprints Felt Geometrically Opaque", """
        <ul>
          <li><strong>OpenAI (Sept 23, 2026):</strong> Works inside $D^b(\\mathrm{Sh}_{\\mathbb{R}}(S^d))$ with Balmer–Walter triangular Witt localization and a $2^{e_d}$ collar-doubling lattice ($e_d = 3(9^d-1)/4$).</li>
          <li><strong>A. Dabrowski (Oct 8, 2026):</strong> Works inside Karoubi-completed asymptotic sequence categories $\\mathrm{Kar}\\,\\mathcal{B}_{\\mathbf{G},Z}(T\\times S^n)$, invoking Balmer–Schlichting splitting and Weibel negative $K$-theory $K_{-m}(\\mathbb{Q}[G_i])=0$.</li>
        </ul>
        <div class="box">
          <strong>Our Goal Today:</strong> Strip away both fixed-point singularities and dimension-$4$ pathologies by asking:<br/>
          <em>Can $\\mathbb{Z}_p$ act continuously and <strong>freely</strong> on Euclidean space $\\mathbb{R}^N$ for $N \\ge 6$?</em>
        </div>""",
        "Explain why dropping dim 4 and assuming freeness on R^N is the cleanest laboratory: nothing essential to high-dimensional Hilbert-Smith is lost, while all geometric tools unlock."
    ))

    s.append(slide("Act I · Lineage & Framing", "09–12 min", "Three Gifts of Free $\\mathbb{Z}_p$ on $\\mathbb{R}^N$ ($N \\ge 6$)", """
        <div class="def">
          <strong>Gift 1 — Global Unbranched Principal Tower:</strong> $\\mathrm{Fix}(p^\\ell\\mathbb{Z}_p) = \\varnothing$ everywhere on $\\mathbb{R}^N$, so every $r_k : Z_k = \\mathbb{R}^N/(p^k\\mathbb{Z}_p) \\to Y^\\circ = \\mathbb{R}^N/\\mathbb{Z}_p$ is an unbranched $p^k$-sheeted regular covering, and the unit-ball domain $Z^+$ never shrinks!
        </div>
        <div class="def">
          <strong>Gift 2 — High-Dimensional Geometric Topology ($N \\ge 6$):</strong> Unlocks Siebenmann's (1968) homotopy characterization of $\\mathbb{R}^N$, Edwards–Kirby (1971) canonical ambient isotopies, and Kirby–Siebenmann (1977) topological transversality (using $\\mathbb{CP}^4$, fiber dim $8 \\neq 4$).
        </div>
        <div class="def">
          <strong>Gift 3 — Binghamton Spectral Sequences:</strong> Fintushel's orbit-bundle forms + Walsh's covering criteria + Coppola's inverse-system transfer organize the proof into two geometric spectral sequences.
        </div>""",
        "Pause here at minute 12 before entering Act II: every student in the room can picture an unbranched p^k-sheeted covering map!"
    ))

    s.append(slide("Act II · Covers, Borel Escape & Walsh 1-LC", "12–15 min", "Why Finite $C_{p^k}$ Fails at $\\infty$ While $\\mathbb{Z}_p$ Escapes", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U8.1 (Borel Single-Point Escape):</strong>
          Extend the free action on $\\mathbb{R}^N$ to $S^N = \\mathbb{R}^N \\cup \\{\\infty\\}$ with $\\mathrm{Fix} = \\{\\infty\\}$.
          <ul>
            <li>For <strong>finite $C_{p^k}$</strong>, $E_2^{r,N} = H^r(C_{p^k}; H^N(S^N,\\{\\infty\\};\\mathbb{F}_p)) \\cong \\mathbb{F}_p$ for <em>all</em> $r \\ge 0$ — an infinite periodic tail contradicting $\\dim(\\mathbb{R}^N/C_{p^k}) = N$.</li>
            <li>For <strong>$\\mathbb{Z}_p = \\varprojlim C_{p^k}$</strong>, inflation kills mod-$p$ classes above degree $1$: $H^2_{\\mathrm{cont}}(\\mathbb{Z}_p;\\mathbb{Z}) \\cong \\mathbb{Z}[1/p]/\\mathbb{Z}$ and $H^{\\ge 3}_{\\mathrm{cont}} = 0$, halting at C. T. Yang's Prüfer jump $\\dim_{\\mathbb{Z}}(\\mathbb{R}^N/\\mathbb{Z}_p) = N + 2$!</li>
          </ul>
        </div>""",
        "This answers the first question every topologist asks: why doesn't P. A. Smith's fixed-point theorem on R^N immediately rule out Z_p?"
    ))

    s.append(slide("Act II · Covers, Borel Escape & Walsh 1-LC", "15–18 min", "The Cylinder Gate $S^3 \\times \\mathbb{R}^{N-3}$: Why $\\pi_*(\\mathbb{R}^N)=0$ Matters", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U8.2 (Siebenmann Gate):</strong>
          For $N \\ge 6$, the smooth open $N$-manifold $M_{\\mathrm{cyl}} = S^3 \\times \\mathbb{R}^{N-3}$ is orientable, $1$-LC at infinity ($\\pi_1(S^3\\times S^{N-4}) = 0$), and <strong>admits free smooth $C_{p^k}$-actions</strong> for every $k \\ge 1$!
        </div>
        <ul>
          <li>By <strong>Siebenmann (1968)</strong>, an open $N$-manifold ($N \\ge 5$) is homeomorphic to $\\mathbb{R}^N$ iff it is $1$-LC at $\\infty$ <em>and</em> $\\pi_j(M) = 0$ for all $j$.</li>
          <li>$S^3 \\times \\mathbb{R}^{N-3}$ fails to be $\\mathbb{R}^N$ <strong>solely</strong> because $\\pi_3 = \\mathbb{Z} \\neq 0$ (orbits wrap macroscopically around $S^3$).</li>
          <li>On $\\mathbb{R}^N$, passing to $H = p^j\\mathbb{Z}_p$ traps orbits inside a Euclidean ball where $\\pi_* = 0$.</li>
        </ul>""",
        "Great sanity check for graduate students: S^3 x R^3 looks locally Euclidean and simply connected at infinity, yet carries free C_{p^k} actions!"
    ))

    s.append(slide("Act II · Covers, Borel Escape & Walsh 1-LC", "18–21 min", "Visualizing the Tower &amp; Walsh's Cantor Decompositions", """
        <div class="fig-wrap">
          <img src="../shared-figures/rn_fig1_free_rn_tower_and_walsh.png" alt="Free R^N tower and Walsh nowhere 1-LC" />
          <div class="fig-cap">Left: Borel escape &amp; $S^3\\times\\mathbb{R}^3$ gate. Right: Proof of Theorem U1 separating $\\mathbb{R}^N/\\mathbb{Z}_p$ from Walsh's (1976) light-open Cantor maps.</div>
        </div>""",
        "Point to Panel B: John Walsh proved PL manifolds have light-open maps onto R^N with Cantor fibers! Why isn't R^N/Z_p like that?"
    ))

    s.append(slide("Act II · Covers, Borel Escape & Walsh 1-LC", "21–23 min", "Theorem U1: $\\mathbb{R}^N/\\mathbb{Z}_p$ Is Nowhere $1$-LC (6-Line Proof)", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U1 (Nowhere-$1$-LC):</strong>
          Unlike Walsh's Cantor maps $M^N \\to \\mathbb{R}^N$, the orbit space $Y^\\circ = \\mathbb{R}^N/\\mathbb{Z}_p$ fails semilocal simple connectivity ($1$-LC) at <strong>every</strong> point $y_0 \\in Y^\\circ$.
        </div>
        <ol>
          <li>Suppose loops in $U \\ni y_0$ contracted inside $V \\supset U$.</li>
          <li>Every unbranched $p^k$-cover $r_k : Z_k \\to Y^\\circ$ restricts over $U$ to a trivial cover: $r_k^{-1}(U) \\cong U \\times C_{p^k}$.</li>
          <li>Inverse limit over $k$: $q^{-1}(U) \\cong \\varprojlim_k (U \\times C_{p^k}) \\cong U \\times \\mathbb{Z}_p$.</li>
          <li>Then $U \\times \\{0\\}$ is a <strong>closed</strong> subspace of the open $N$-manifold $q^{-1}(U) \\subset \\mathbb{R}^N$, forcing $\\dim_{\\mathbb{Z}}(U) \\le N$ — contradicting Yang's $\\dim_{\\mathbb{Z}}(U) = N + 2$! $\\blacksquare$</li>
        </ol>""",
        "Dwell on this 4-step proof! Every line is elementary covering space theory + closed monotonicity of cohomological dimension."
    ))

    s.append(slide("Act II · Covers, Borel Escape & Walsh 1-LC", "23–25 min", "Orbit Dimension Dichotomy: $N+2$ vs. $\\infty$ &amp; McAuley's Break", """
        <div class="fig-wrap">
          <img src="../shared-figures/pb_fig3_yang_n_plus_2_nerve_wall.png" alt="Yang N+2 nerve wall" />
          <div class="fig-cap">Yang forces $\\dim_{\\mathbb{Z}}(Y)=N+2$ (never $\\infty$), so Alexandroff leaves covering $\\dim(Y) \\in \\{N+2, \\infty\\}$; rational transfer keeps $\\dim_{\\mathbb{Q}}(Y)=N$.</div>
        </div>""",
        "Mention Dranishnikov (2016): on compacta, N+2 exists (Raymond-Williams/Levin), while dim(X/Z_p)=infinity on a finite-dim compactum is still open for Z_p!"
    ))

    s.append(slide("Act III · Sphere Homotopy & Edwards-Kirby", "25–28 min", "Weaving Higher Homotopy Groups of Spheres $\\pi_N(S^{N-q})$", """
        <div class="def">
          <strong>Pontryagin–Thom Dictionary:</strong> Smooth normal-framed $q$-dimensional submanifolds $(K^q, \\nu_{\\mathrm{fr}}) \\subset B(0,1/2) \\subset \\mathbb{R}^N$ correspond $1$-to-$1$ to sphere homotopy classes $\\theta \\in \\pi_N(S^{N-q})$.
        </div>
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U6.1 (Haar Cohomotopy Surjectivity):</strong>
          For every $0 \\le q \\le N-2$ and every $\\theta \\in \\pi_N(S^{N-q})$ (Hopf $\\eta$, quaternionic $\\nu \\in \\mathbb{Z}/24$, Serre's $\\alpha_1 \\in \\mathbb{Z}/p$), Haar averaging of $P_\\theta : S^N \\to S^{N-q} \\subset \\mathbb{R}^{N-q+1}$ stays within $1/2$ of $S^{N-q}$ for small $H$, so radial projection gives $a_\\theta : Y \\to S^{N-q}$ with $[a_\\theta \\circ q] = \\theta$!
        </div>""",
        "Every framed submanifold of R^N descends up to homotopy to the wild orbit space Y!"
    ))

    s.append(slide("Act III · Sphere Homotopy & Edwards-Kirby", "28–31 min", "Torsion Stem Absorption vs. Serre's Odd-Sphere Nerve Engine", """
        <div class="cols">
          <div class="box">
            <strong>Trap (Theorem U6.2):</strong><br/>
            In the cohomotopy AHSS $E_2^{r,-t}(P_m) = H^r(P_m; \\pi_{N-q+t}(S^{N-q}))$, sliding $a_\\theta$ off $Y - V$ across Yang's $p$-torsion requires post-composing with $D_s$ ($p^k \\mid s$). For $q \\ge 1$, $\\theta_{(p)}$ has finite $p$-exponent $p^u$, so $D_s$ <strong>annihilates $\\theta_{(p)}$ itself</strong> once $k > u$!
          </div>
          <div class="thm">
            <strong>Engine (Theorem U6.3):</strong><br/>
            Because $\\dim(Y)$ may be $\\infty$, a finite nerve $P_m$ can have $\\dim P_m = 10^7 \\gg d$. For <strong>odd $d \\ge 3$</strong>, Serre's finiteness of <em>all</em> $\\pi_j(S^d)$ ($j > d$) turns $\\mathrm{Tel}(S^d \\xrightarrow{D_2} \\cdots)$ into $K(\\mathbb{Q}, d)$, killing obstructions in all dimensions simultaneously!
          </div>
        </div>""",
        "Contrast odd spheres with even spheres S^{2m}, where Hopf's infinite group pi_{4m-1}(S^{2m}) = Z + torsion blocks arbitrary-dimensional nerves!"
    ))

    s.append(slide("Act III · Sphere Homotopy & Edwards-Kirby", "31–35 min", "Topological Transversality Order &amp; Edwards–Kirby (1971)", """
        <div class="fig-wrap">
          <img src="../shared-figures/rn_fig2_ahss_spheres_vs_cut_first_trap.png" alt="AHSS vs Cut-first trap and Edwards-Kirby" />
          <div class="fig-cap">Left: Cohomotopy AHSS rows. Right: Why cutting $\\widetilde{F}_0^{-1}(0) \\subset \\mathbb{R}^N\\times\\mathbb{CP}^4$ first fails, and how Edwards–Kirby fixes holonomy on $[-\\epsilon,\\epsilon]^N\\times\\mathbb{CP}^4$.</div>
        </div>""",
        "Walk carefully through Panel B: why can't we just apply Kirby-Siebenmann transversality to F_0 x id : R^N x CP^4 -> R^N first?"
    ))

    s.append(slide("Act III · Sphere Homotopy & Edwards-Kirby", "35–38 min", "Theorem U7: Cut-First Trap vs. Ambient Isotopy Holonomy", """
        <ul>
          <li><strong>Why Cut-First Fails (U7.1):</strong> Perturbing $F_0 \\leadsto \\widetilde{F}_0$ ($\\|\\widetilde{F}_0 - F_0\\| < \\delta$) breaks $H$-invariance: $(h_g\\times\\mathrm{id})(Q_0^8) \\neq Q_0^8$. Any cobordism $V_g^9 \\subset F_0^{-1}(B(0,2\\delta))\\times\\mathbb{CP}^4\\times I$ spans <em>full $H$-orbits</em> of width $2D$ in $\\mathbb{R}^N$, rotating lens coordinates $\\widetilde{\\rho}_k$ all the way around $C_{p^k} \\subset S^{2M-1}$!</li>
          <li><strong>Edwards–Kirby Ambient Fix (U7.2):</strong> Fix $k$ first (keeping $L^{2M-1}(p^k)$ and coset gap $\\Delta_k > 0$ fixed) and take $\\ell \\gg k$ so $\\beta_\\ell \\ll \\Delta_k$. By <strong>Edwards–Kirby (1971)</strong> local contractibility of $\\mathrm{Homeo}(\\mathbb{R}^N)$, every holonomy defect $k_{g,g'} = h_g h_{g'} h_{gg'}^{-1} \\in p^\\ell H$ deforms to $\\mathrm{id}$ via a <strong>canonical ambient topological isotopy</strong> $\\Psi_t^{g,g'}$ of width $O(\\beta_\\ell) \\to 0$!</li>
        </ul>""",
        "Notice why two subgroup depths (k fixed, l -> infinity) are needed even on free R^N: on twisted Cantor orbits, level-k diameter can exceed level-k gap!"
    ))

    s.append(slide("Act IV · Two-Spectral-Sequence Collision", "38–41 min", "The Non-Shrinking Multi-Mode Fourier–Haar Bridge", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U3 (Fourier–Haar Lens Map on Free $\\mathbb{R}^N$):</strong>
          On $Z^+ = F_0^{-1}(\\overline{B(0,1)}) \\subset \\mathbb{R}^N$, integrating smooth bumps $\\Phi \\in C^\\infty_c(\\mathbb{R}^N, \\mathbb{R}^M)$ against $1$ and $\\overline{\\chi_k}$ ($\\chi_k : H \\twoheadrightarrow C_{p^k} \\subset S^1$) gives
          $$\\mathcal{F}_k(x) = \\left(F_0(x),\\ \\frac{F_{\\chi_k}(x)}{\\|F_{\\chi_k}(x)\\|}\\right) : Z^+ \\longrightarrow \\overline{B(0,1)} \\times S^{2M-1},$$
          recording Brouwer degree $1$ on $B^N$ and an unbranched $C_{p^k}$-equivariant phase over $L^{2M-1}(p^k)$.
        </div>""",
        "Contrast with Dabrowski's single C_p partition-of-unity detector: both modes here are literal Fourier-Haar integrals on R^N, and we get C_{p^k} for arbitrary k!"
    ))

    s.append(slide("Act IV · Two-Spectral-Sequence Collision", "41–44 min", "SS-1: Microscopic Čech–Mayer–Vietoris Spectral Sequence", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U4 (Čech–MV Nilpotence &amp; $p^k$-Divisibility):</strong>
          Cover $L^{2M-1}(p^k)$ by $s$ trivializing closed balls $U_1,\\dots,U_s$. On the nerve spectral sequence
          $$E_1^{a,b} = \\bigoplus_{|\\sigma|=a+1} L_b\\bigl(\\mathcal{A}_{\\mathbf{G}, T_{U_\\sigma}}(T_k)\\bigr) \\Longrightarrow L_{b-a}\\bigl(\\mathcal{A}_{\\mathbf{G}}(T_k)\\bigr),$$
          every $U_\\sigma$ has $p^k$ disjoint sheets, so $\\nu_k = p^k\\,\\mathrm{id} - \\mathbb{Q}[C_{p^k}]\\otimes(-)$ vanishes on $E_1$, hence on $E_\\infty^{a,b} = F^a/F^{a+1}$. Filtration length $s$ gives $\\nu_k^s = 0$, and $\\prod_{r=0}^{k-1}\\Phi_{p^{a_i-r}}(1) = p^k \\mid \\sigma$!
        </div>""",
        "Point out how clean this is: nilpotence is literally the standard filtration lemma of a length-s Čech spectral sequence!"
    ))

    s.append(slide("Act IV · Two-Spectral-Sequence Collision", "44–47 min", "SS-2: Macroscopic Cube Excision &amp; Karoubi-Free $4\\times 2$ $\\iota$", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U5 (Karoubi-Free Reflection):</strong>
          Stay on free modules $\\mathcal{C}_i = C_i \\otimes \\mathbb{Q}[G_i]$ (no Karoubi completion, no Balmer–Schlichting!) via $\\widetilde{\\mathfrak{d}} = [\\mathcal{C}, \\Phi/2] + [\\mathcal{C}, \\Phi_{\\mathrm{refl}}/2]$. The explicit $4\\times 2$ free-module Lagrangian
          $$\\iota(z,w) = \\bigl(z,\\ (1-vu)z + vw,\\ uz,\\ w\\bigr)$$
          cancels $(1-E)$ sheets and identifies $U_*\\widetilde{\\mathfrak{d}} = 2\\,[C, q_i^{-1}\\phi/2]$. After $N$-cube excision onto $\\mathbb{CP}^4$, Sylvester inertia ($q_i^{-1} > 0$) gives $\\sigma = +2$!
        </div>""",
        "Emphasize that p=2 was killed cleanly because single-lens k=2 gives 4 | 2 (contradiction!), and odd p >= 3 gives p | 2 at k=1!"
    ))

    s.append(slide("Act IV · Two-Spectral-Sequence Collision", "47–49 min", "Full Architecture Diagram &amp; Arithmetic Collision", """
        <div class="fig-wrap">
          <img src="../shared-figures/rn_fig3_edwards_kirby_cech_spectral_crux.png" alt="Two-spectral-sequence synthesis" />
          <div class="fig-cap">SS-1 ($p^k \\mid \\sigma$ on $L^{2M-1}(p^k)$) collides with SS-2 ($\\sigma = +2$ from $N$-cube excision + $4\\times 2$ Lagrangian $\\iota$).</div>
        </div>""",
        "Pause on this diagram — the entire 1-hour proof architecture sits on this single slide."
    ))

    s.append(slide("Act IV · Two-Spectral-Sequence Collision", "49–50 min + Q&amp;A", "Summary Scoreboard &amp; Open Surgery Problem O2", """
        <div class="fig-wrap">
          <img src="../shared-figures/chart1_results_status_map.png" alt="Program scoreboard" />
          <div class="fig-cap">Discussion / Co-Author Invitation: Can controlled topological surgery in dim $N+8 \\ge 14$ turn Edwards–Kirby isotopies $\\Psi_t^{g,g'}$ directly into manifold cobordisms (Problem O2)?</div>
        </div>""",
        "Open the floor for Q&A! Highlight Open Problem O2 for geometric topologists and O1 for cohomological dimension specialists."
    ))

    html = CSS_TEMPLATE.format(
        title="Talk 1 — Free p-Adic Actions on R^N (N >= 6) & Two Spectral Sequences",
        short_label="Talk 1: Free R^N (N >= 6) & Spectral Sequences",
        slides_html="\n\n".join(s),
    )
    readme = """# Talk 1 (60 Min): Free *p*-Adic Actions on $\\mathbb{R}^N$ ($N \\ge 6$) & Two Spectral Sequences

- **Live Reveal.js + KaTeX deck:** [`index.html`](index.html) (press `S` for speaker notes)
- **GitHub-viewable 1920x1080 PDF:** [`talk1-free-rn-spectral.pdf`](talk1-free-rn-spectral.pdf)
- **Companion manuscript:** [`../../papers/free-rn-geometric-hs/main.pdf`](../../papers/free-rn-geometric-hs/main.pdf)
"""
    return html, readme


# ===========================================================================
# TALK 2 — Pardon 3D Shells, 4D Fixed-Point Trap, Fourier-Haar & 4x2 iota
# ===========================================================================

def build_talk2() -> Tuple[str, str]:
    s: List[str] = []
    s.append(title_slide(
        "Beyond Pardon's Three-Manifold Theorem",
        "Fixed-Point Obstructions in Dimension 4, Multi-Mode Fourier–Haar Lens Maps, and Karoubi-Free Signatures",
        "Department Colloquium / Geometric Topology Conference",
        "Colloquium framing: start from Pardon's famous 2013 JAMS paper in 3D, show what we proved survives in all dimensions, and exhibit the smooth 4-manifold counterexample that explains why higher dimensions require fixed-point excision."
    ))

    s.append(slide("Act I · Pardon 2013 in 3D", "00–04 min", "Colloquium Roadmap: From 3D Surfaces to Fourier–Haar Modes", """
        <ol>
          <li><strong>Act I (00–12m):</strong> How John Pardon (2013) solved Hilbert–Smith in dimension $3$ — two Euclidean scales, wild hulls $Z = K \\cup L$, minimal surfaces, and 2D Nielsen realization.</li>
          <li><strong>Act II (12–25m):</strong> Moving around 3D obstructions — <strong>Theorem U2.1</strong> (invariant Urysohn shells in all $N \\ge 3$) vs. <strong>Theorem U2.2</strong> (our smooth $4$-manifold counterexample $\\Sigma^4$).</li>
          <li><strong>Act III (25–38m):</strong> Why character/signature arguments work geometrically — severing $\\infty$, fold cancellation, and the <strong>Multi-Mode Fourier–Haar Lens Map $\\mathcal{F}_k$</strong>.</li>
          <li><strong>Act IV (38–50m + 10m Q&amp;A):</strong> Single-lens $p^k$-divisibility &amp; eliminating Karoubi/Balmer–Schlichting via our explicit $4\\times 2$ free-module Lagrangian $\\iota$.</li>
        </ol>""",
        "Keep Act I accessible to first-year graduate students: draw the two scales!"
    ))

    s.append(slide("Act I · Pardon 2013 in 3D", "04–08 min", "Two Scales Inside One Euclidean Chart", """
        <div class="fig-wrap">
          <img src="../shared-figures/pb_fig1_two_scale_pardon_vs_haar.png" alt="Pardon 3D vs Haar stabilized" />
          <div class="fig-cap">Left: Pardon's coarse genus-2 handlebody $K_0$, $\\eta$-fuzz $Z = K \\cup L$, and minimal surface $F^2$. Right: Haar coordinate map $F_0$ stabilizing macroscopic figures in $\\mathbb{R}^n\\times\\mathbb{CP}^2$.</div>
        </div>""",
        "Contrast Pardon's codimension-1 surface shell on the left with Haar coordinate stabilization on the right."
    ))

    s.append(slide("Act I · Pardon 2013 in 3D", "08–12 min", "Where Pardon Actually Got His $p$-Sheeted Manifold Cover", """
        <ul>
          <li><strong>Steps 1–4 (All dimensions):</strong> Deep subgroup $H = p^j\\mathbb{Z}_p$ moves $< \\eta$. Coarse handlebody $K = (HK_0)^+$ + tiny arc $L = (HL_0)^+$ meeting along $Hx_1 \\cup Hx_2$ gives nontrivial action on $\\check{H}^1(Z;\\mathbb{Z})$.</li>
          <li><strong>Step 5 (3D-only):</strong> Open shell $U = (N_\\epsilon^{\\mathrm{inv}}(Z)^+)_0 - Z$ has $H_2(U)=\\mathbb{Z}$.
            <ol>
              <li>Freedman–Hass–Scott least-area disjointness + Agol's Kakimizu lattice $\\implies$ embedded surface $F^2 \\subset U$ fixed up to homotopy;</li>
              <li>Waldhausen homotopy $\\Rightarrow$ isotopy $\\implies H \\twoheadrightarrow C_p \\subset \\mathrm{MCG}(F^2)$;</li>
              <li><strong>2D Nielsen Realization</strong> $\\implies$ smooth $p$-sheeted branched cover $F^2 \\to F^2/C_p$, where $\\mathrm{rk}_{\\mathbb{F}_p}(H_1(F^2)^{C_p}) \\le 2 < 4$!</li>
            </ol>
          </li>
        </ul>""",
        "Ask the audience: if we bypass minimal-surface singularities AND Nielsen realization in dimension >= 4, does Pardon's intersection-form contradiction survive?"
    ))

    s.append(slide("Act II · Urysohn Shells & The 4D Trap", "12–16 min", "Theorem U2.1: Strictly Invariant Urysohn Shells in All $N \\ge 3$", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U2.1 (Higher-Dimensional Pardon Shells):</strong>
          For <em>every</em> $N \\ge 3$, define the $H$-invariant distance ratio between $Z = K \\cup L$ and $E_{\\mathrm{out}} = \\mathbb{R}^N - V_\\epsilon$:
          $$\\Phi_{\\mathrm{Ur}}(x) = \\frac{d_{\\mathrm{inv}}(x,Z)}{d_{\\mathrm{inv}}(x,Z) + d_{\\mathrm{inv}}(x, E_{\\mathrm{out}})}.$$
          Every compact level set $\\Sigma_t = \\Phi_{\\mathrm{Ur}}^{-1}(t)$ ($0 < t < 1$) is <strong>strictly $H$-invariant</strong> (no isotopy or $\\mathrm{MCG}$ needed!) and carries a <strong>nontrivial $H$-action on $\\check{H}^1(\\Sigma_t;\\mathbb{Z})$</strong>!
        </div>
        <p class="small"><em>Proof key:</em> Cover $\\mathbb{R}^N = \\Phi_{\\mathrm{Ur}}^{-1}([0, t+\\delta]) \\cup \\Phi_{\\mathrm{Ur}}^{-1}([t-\\delta, 1])$; vanishing of $\\check{H}^1(\\mathbb{R}^N;\\mathbb{Z})$ makes restriction into the band equivariantly injective without connectedness assumptions; take $\\delta \\downarrow 0$.</p>""",
        "Surprise #1: We CAN get a strictly invariant separator with nontrivial H^1 action in every dimension N >= 3 without minimal surfaces!"
    ))

    s.append(slide("Act II · Urysohn Shells & The 4D Trap", "16–21 min", "Theorem U2.2: Smooth 4-Manifold Counterexample $\\Sigma^4$", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U2.2 (Why Step 5 Still Breaks in Dim $\\ge 4$):</strong>
          For every odd prime $p$, let $C_p$ act on $\\mathbb{CP}^2$ by $[z_0 : \\zeta_p z_1 : \\zeta_p^2 z_2]$ and take the equivariant connected sum along one free orbit with $p$ copies of $S^1\\times S^3$:
          $$\\Sigma^4 = \\mathbb{CP}^2 \\#_{C_p} (S^1 \\times S^3)^{\\# p}.$$
          <ol>
            <li>$C_p$ acts <strong>nontrivially</strong> on $H^1(\\Sigma^4;\\mathbb{Z}) \\cong \\mathbb{Z}[C_p]$; yet</li>
            <li>$H_2(\\Sigma^4;\\mathbb{Z})^{C_p} \\cong \\mathbb{Z}$ retains the unimodular form $\\langle +1 \\rangle$ of <strong>signature $+1 \\notin p\\mathbb{Z}$</strong>!</li>
          </ol>
        </div>
        <div class="box">
          <strong>Atiyah–Singer Defect Balance:</strong> Three isolated fixed points on $\\mathbb{CP}^2$ absorb the congruence via $-\\sum_{m=0}^2 \\cot(a_m\\pi/p)\\cot(b_m\\pi/p) = +1$! Excising $\\mathrm{Fix}(p^{k-1}H)$ is therefore <strong>geometrically mandatory</strong> for $N \\ge 4$.
        </div>""",
        "This is the 'aha!' moment of the colloquium: even on a SMOOTH 4-manifold with a SMOOTH C_p action, Pardon's Step 5 fails unless fixed points are excised!"
    ))

    s.append(slide("Act II · Urysohn Shells & The 4D Trap", "21–25 min", "Visualizing the Three Breakthroughs Side by Side", """
        <div class="fig-wrap">
          <img src="../shared-figures/pb_fig7_fourier_haar_and_4manifold_trap.png" alt="Fourier-Haar, Sigma^4 trap, and Karoubi-free iota" />
          <div class="fig-cap">(A) Multi-mode Fourier–Haar lens map; (B) Smooth $4$-manifold $\\Sigma^4$ fixed-point trap; (C) Karoubi-free $4\\times 2$ Lagrangian $\\iota$.</div>
        </div>""",
        "Show how Panel B directly forces the construction in Panel A!"
    ))

    s.append(slide("Act III · Characters & Fourier-Haar", "25–29 min", "Why Character + Signature Arguments Work (Lens Toy Model)", """
        <div class="fig-wrap">
          <img src="../shared-figures/pb_fig5_character_fourier_lens_vs_padic.png" alt="Why character argument works" />
          <div class="fig-cap">(A) Punching out $U \\ni b_a$ severs the glue at $\\infty$; (B) Quadratic signature cancels homotopy folds $\\langle+1\\rangle\\perp\\langle-1\\rangle=0$; (C) Chamber phase $\\beta(x)=\\zeta^r$ shifts Fourier cosets.</div>
        </div>""",
        "Walk through all three panels: why global cohomology missed nontrivial characters (glue at infinity!), why sheet count fails (folds!), and how OpenAI's coset partition equals Dabrowski's cyclotomic divisibility."
    ))

    s.append(slide("Act III · Characters & Fourier-Haar", "29–33 min", "Pancake Chambers &amp; Why $Z_k = W/(p^k G)$ Isn't Euclidean", """
        <div class="cols">
          <div class="fig-wrap">
            <img src="../shared-figures/pb_fig2_pancake_chambers_concentration.png" alt="Pancake chambers" />
            <div class="fig-cap">Local preimage $q^{-1}(V) = W_0 \\sqcup \\cdots \\sqcup W_{p^k-1}$ in $W$.</div>
          </div>
          <div>
            <ul>
              <li>$Z_k = W/(p^k G)$ looks Euclidean at scale $1$ via Haar, <strong>but</strong> at scale $0$ still has $\\dim_{\\mathbb{Z}}(Z_k)=n+2$ (no Poincaré duality!).</li>
              <li>Genuine Euclidean $p^k$-chambers exist <strong>upstairs in $W$</strong> over a tiny patch $V \\subset Y$.</li>
              <li>Any $V$-supported map $h$ has $\\deg(hq) = p^k m_0 \\in p^k\\mathbb{Z}$ — proving directly why degree-$1$ Haar maps need $D_s$ to slide into $V$!</li>
            </ul>
          </div>
        </div>""",
        "Clarifies the two-step quotient paradox completely."
    ))

    s.append(slide("Act III · Characters & Fourier-Haar", "33–38 min", "Theorem U3: Going Beyond $F_0$ — Multi-Mode Fourier–Haar", """
        <div class="def">
          Everyone previously used only the <strong>zeroth Fourier–Haar mode</strong> $F_0(x) = \\int_H 1\\cdot(hx)\\,d\\mu_H(h) \\in \\mathbb{R}^n$ (giving Brouwer degree $1$). What about higher characters $\\chi_k : H \\twoheadrightarrow C_{p^k} \\subset S^1$?
        </div>
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U3:</strong>
          On $Z^+ = F_0^{-1}(\\overline{B(0,\\rho_+)}) \\subset \\Omega - \\mathrm{Fix}(p^{k-1}H)$, every $x_0$ has $H_{x_0} \\subseteq p^k H$, so its $p^k$ cosets $(a+p^k H)x_0$ are disjoint compacta. Integrating smooth bumps $\\Phi \\in C^\\infty_c(\\mathbb{R}^n,\\mathbb{R}^M)$ gives
          $$F_{\\chi_k}(x) = \\int_H \\overline{\\chi_k(h)}\\,\\Phi(hx)\\,d\\mu_H(h) \\in \\mathbb{C}^M - \\{0\\}, \\qquad F_{\\chi_k}(gx) = \\chi_k(g)F_{\\chi_k}(x),$$
          embedding $(F_0, F_{\\chi_k}/\\|F_{\\chi_k}\\|) : Z^+ \\to B^n \\times S^{2M-1}$ over <strong>one lens space $L^{2M-1}(p^k)$</strong>!
        </div>""",
        "Highlight the simplicity: smooth bumps in R^n integrated against conj(chi_k) replace abstract orbit-space partitions of unity!"
    ))

    s.append(slide("Act IV · Single-Lens p^k & Karoubi-Free iota", "38–42 min", "The $C^0$ Non-Commutativity Barrier &amp; Two Escapes", """
        <div class="cols">
          <div class="fig-wrap">
            <img src="../shared-figures/pb_fig4_equatorial_collar_knife.png" alt="Equatorial collar knife" />
            <div class="fig-cap">Wild $C^0$ point fibers vs. $d$ nested equatorial collars ($L_d = 2^{e_d}$).</div>
          </div>
          <div>
            <div class="box">
              <strong>Why not smooth $F_0$ for Sard's theorem?</strong><br/>
              Group-Haar averaging smooths along $H$ (exact invariance), while spatial mollification smooths along $\\mathbb{R}^n$. Because $h(x+v) \\neq hx + v$, spatial smoothing breaks $H$-invariance!
            </div>
            <p class="small">OpenAI keeps exact $C^0$ maps and pays $2^{e_d}$ across collars; Dabrowski cuts along smooth PL equators of $S^n\\times\\mathbb{CP}^2$ (zero $2$-power loss) at the cost of sequence propagation $\\to 0$.</p>
          </div>
        </div>""",
        "This single slide explains to any differential geometer why Hilbert-Smith is hard for C^0 actions and trivial for C^1 actions."
    ))

    s.append(slide("Act IV · Single-Lens p^k & Karoubi-Free iota", "42–46 min", "Theorems U4 &amp; U5: Single-Lens $p^k \\mid \\sigma$ &amp; $4\\times 2$ Lagrangian $\\iota$", """
        <ul>
          <li><span class="badge unc">THM U4</span> <strong>Single-Lens $p^k$-Divisibility:</strong> Over $L^{2M-1}(p^k)$, every $g_i^{p^r}$ ($0 \\le r < k$) shifts $C_{p^k}$ freely (trace $0$), so $\\prod_{r=0}^{k-1}\\Phi_{p^{a_i-r}}(t) = \\sum_{c=0}^{p^k-1} t^{c p^{a_i-k}}$ divides $F(t)$ in $\\mathbb{Z}[t]$, forcing <strong>$p^k \\mid F(1) = \\sigma$</strong> in one shot!</li>
          <li><span class="badge unc">THM U5</span> <strong>Karoubi-Free $4\\times 2$ Lagrangian:</strong> On free modules $\\mathcal{C}_i = C_i \\otimes \\mathbb{Q}[G_i]$, $[\\mathcal{C},\\Phi/2] + [\\mathcal{C},\\Phi_{\\mathrm{refl}}/2]$ avoids Karoubi completion and Balmer–Schlichting splitting via
          $$\\iota = \\begin{pmatrix} 1 & 0 \\\\ 1-vu & v \\\\ u & 0 \\\\ 0 & 1 \\end{pmatrix} : \\mathcal{C}\\oplus C \\longrightarrow \\mathcal{C}^2 \\oplus C^2,$$
          giving $\\sigma = +2$ vs. $p^k \\mid 2$: <strong>$p \\mid 2$ ($k=1$, odd $p$)</strong> and <strong>$4 \\mid 2$ ($k=2$, $p=2$)</strong>!</li>
        </ul>""",
        "Note that exact Fraction Gaussian elimination on a 40x40 indefinite test system verified iota^T B iota = 0 and im(iota)^perp = im(iota)."
    ))

    s.append(slide("Act IV · Single-Lens p^k & Karoubi-Free iota", "46–50 min + Q&amp;A", "Why Sequence Tails Remain ($\\sqrt{|G_i|}$ Diagnostic) &amp; Scoreboard", """
        <div class="box">
          <strong>Diagnostic Check C5:</strong> In $\\iota$, the row block $u = \\sum_{g\\in G_i} A_{g,i}$ has Euclidean operator norm $\\|u\\|_2 = \\sqrt{|G_i|} = p^{a_i/2} \\to \\infty$, while its geometric $S^n$-propagation is $0$ ($f(\\widehat{h}_g x) = f(x)$). That is why propagation-only sequence categories work where naive Banach norm-squeezing stalls!
        </div>
        <div class="fig-wrap">
          <img src="../shared-figures/chart1_results_status_map.png" alt="Scoreboard" style="max-height: 300px;" />
        </div>""",
        "Thank the audience and invite questions on U1–U9, R1–R3, and Open Problems O1–O2!"
    ))

    html = CSS_TEMPLATE.format(
        title="Talk 2 — Beyond Pardon's 3-Manifold Theorem: Fourier-Haar & Karoubi-Free Signatures",
        short_label="Talk 2: Pardon Shells, 4D Trap & Fourier–Haar",
        slides_html="\n\n".join(s),
    )
    readme = """# Talk 2 (60 Min): Beyond Pardon's 3-Manifold Theorem — 4D Trap, Fourier–Haar & Karoubi-Free $\\iota$

- **Live Reveal.js + KaTeX deck:** [`index.html`](index.html) (press `S` for speaker notes)
- **GitHub-viewable 1920x1080 PDF:** [`talk2-pardon-fourier-haar.pdf`](talk2-pardon-fourier-haar.pdf)
- **Companion research note:** [`../../papers/fourier-haar-geometric-crux/main.pdf`](../../papers/fourier-haar-geometric-crux/main.pdf)
"""
    return html, readme


# ===========================================================================
# TALK 3 — Generalized Manifolds HM-1..HM-6 & Lean 4 Validation Roadmap
# ===========================================================================

def build_talk3() -> Tuple[str, str]:
    s: List[str] = []
    s.append(title_slide(
        "Where $p$-Adic Exclusion Stops",
        "Generalized Manifolds HM-1..HM-6, Quinn Index Arithmetic, and the Lean 4 Validation Roadmap",
        "Co-Author Workshop Seminar (Geometric Topology &amp; Formal Verification)",
        "Co-author recruitment lecture: designed for specialists in generalized/homology manifolds, cohomological dimension (Edwards-Walsh/Dranishnikov), and Lean 4 / Mathlib formalization."
    ))

    s.append(slide("Act I · Counterexamples & HM-1..HM-6", "00–04 min", "Workshop Roadmap: Two Co-Author Tracks", """
        <div class="cols">
          <div>
            <ol>
              <li><strong>Act I (00–12m):</strong> Stress-testing Hilbert–Smith proofs against sponges, solenoids, Raymond–Williams compacta, and HM-1..HM-6.</li>
              <li><strong>Act II (12–25m):</strong> Nowhere-Euclidean BFMW generalized manifolds (HM-5): why single-$p$ breaks at $I(X)=9, p=3$ and how single-lens $p^k$ wins.</li>
              <li><strong>Act III (25–38m):</strong> Simplicial inverse-limit no-go (U9.3) &amp; Open Frontier O1: HM-6 ($\\dim_{\\mathbb{Z}}=n, \\dim=\\infty$) Borel-join Edwards–Walsh tower.</li>
              <li><strong>Act IV (38–50m + 10m Q&amp;A):</strong> Lean 4 formalization plan (<code>lean/CoppolaHS</code> v2, Tiers 1–5, strict 3-axiom gate).</li>
            </ol>
          </div>
          <div class="box">
            <strong>Why Test Beyond Manifolds?</strong><br/>
            Any purported proof of Hilbert–Smith that also excludes Menger sponges, solenoids, or Raymond–Williams compacta is <strong>false</strong> (like McAuley 2001). Mapping the exact boundary isolates which Euclidean axioms carry the load!
          </div>
        </div>""",
        "Explain the 'reverse-verification by counterexample' philosophy from Pólya and Binghamton seminar tradition."
    ))

    s.append(slide("Act I · Counterexamples & HM-1..HM-6", "04–08 min", "The $p$-Adic Solenoid &amp; Non-Manifold Sanity Models", """
        <div class="cols">
          <div class="fig-wrap">
            <img src="../shared-figures/blog_padic_solenoid.png" alt="p-adic solenoid" />
            <div class="fig-cap">Model M2: $p$-adic solenoid $\\Sigma_p = \\varprojlim S^1$, free $\\mathbb{Z}_p$-action with orbit $S^1$.</div>
          </div>
          <div>
            <ul>
              <li><strong>M1 (Menger $\\mu^n$):</strong> Free $\\mathbb{Z}_p$-actions exist (Anderson / Dranishnikov); lacks Euclidean charts &amp; local duality.</li>
              <li><strong>M2 (Solenoid $\\Sigma_p$):</strong> Locally Cantor $\\times (-1,1)$; fails local connectedness $lc^0$.</li>
              <li><strong>M3 (Raymond–Williams $X_n$):</strong> Realizes $\\dim X_n = n$ and $\\dim(X_n/\\mathbb{Z}_p) = n+2$ — proving Yang's $n+2$ jump alone never yields a contradiction!</li>
            </ul>
          </div>
        </div>""",
        "Both 2026 preprints stop cleanly before reaching M1, M2, M3 because chart/duality hypotheses fail first."
    ))

    s.append(slide("Act I · Counterexamples & HM-1..HM-6", "08–12 min", "The Six-Class Generalized Manifold Landscape (HM-1..HM-6)", """
        <div class="fig-wrap">
          <img src="../shared-figures/chart2_hm1_to_hm6_landscape.png" alt="HM-1 to HM-6 landscape" />
          <div class="fig-cap">Complete classification of $p$-adic exclusion across weakened homology and cohomology manifolds.</div>
        </div>""",
        "Walk row-by-row from HM-1 (red counterexamples) through HM-5 (green Quinn-index separation) to HM-6 (gold open frontier)."
    ))

    s.append(slide("Act II · Quinn Index & HM-5 Separation", "12–16 min", "Explicit Counterexamples HM-1 &amp; HM-2 vs. Reductions HM-3 &amp; HM-4", """
        <ul>
          <li><span class="badge unc">HM-1</span> <strong>Drop $clc_{\\mathbb{Z}}$ / $\\mathbb{F}_p$-regularity:</strong> Because $\\check{H}^*(\\mathbb{Z}_p;\\mathbb{Q}) = \\mathbb{Q}$, Cantor-fibered Vietoris maps over $\\mathbb{Q}$ give $\\mathbb{Q}$-cm counterexamples (Raymond 1965).</li>
          <li><span class="badge unc">HM-2</span> <strong>Shrinking-Necklace Bouquet:</strong> Spheres $S^{2m-1}$ of radius $2^{-i}$ tangent at $x_\\infty$ with $\\mathbb{Z}_p \\twoheadrightarrow C_{p^i}$; faithful &amp; continuous, failing local $H_{2m-1}$ only at $x_\\infty$.</li>
          <li><span class="badge rel">HM-3</span> <strong>Polyhedral $L$-hm:</strong> $X - |K^{(n-2)}|$ is a dense, connected, $\\mathrm{Homeo}(X)$-invariant topological $n$-manifold!</li>
          <li><span class="badge rel">HM-4</span> <strong>Resolvable ENR $\\mathbb{Z}$-hm ($I(X)=1$):</strong> By Daverman (1980) + Edwards–Quinn, $X \\times \\mathbb{R}^2$ is a genuine topological $(n+2)$-manifold!</li>
        </ul>""",
        "Point out how surprising Daverman + Edwards-Quinn is on HM-4: even if X has NO manifold points at all (ghastly generalized manifold), X x R^2 IS a topological manifold when I(X) = 1!"
    ))

    s.append(slide("Act II · Quinn Index & HM-5 Separation", "16–21 min", "HM-5 Crown Jewel: Nowhere-Euclidean BFMW Spaces ($I(X) \\neq 1$)", """
        <div class="def">
          <strong>Bryant–Ferry–Mio–Weinberger (1996):</strong> For $n \\ge 6$, there exist compact ENR $\\mathbb{Z}$-homology $n$-manifolds $X$ with $X_{\\mathrm{man}} = \\varnothing$ and arbitrary <strong>Quinn resolution index</strong> $I(X) \\equiv 1 \\pmod 8$ ($I(X) \\in \\{\\dots,-7, 1, 9, 17, 25,\\dots\\}$). Since $I(X\\times Y) = I(X)I(Y)$, $X\\times Y$ is <em>never</em> a manifold when $I(X) \\neq 1$!
        </div>
        <div class="thm">
          <span class="badge unc">THEOREM U9.2</span> <strong>Single-$p$ Arithmetic Fails When $p \\mid I(X)$:</strong>
          Slicing $X \\times \\mathbb{CP}^2$ yields scalar signature $I(X)$. Dabrowski's single-$C_p$ detector gives only $\\Phi_{p^a}(1) = p \\mid \\sigma$: for <strong>$I(X) = 9, p = 3$</strong> or <strong>$I(X) = 25, p = 5$</strong>, $I(X) \\in p\\mathbb{Z}$ holds with <em>no contradiction</em>!
        </div>""",
        "This was our first Lean-verified arithmetic discovery in QuinnIndex.lean + CyclotomicTower.lean!"
    ))

    s.append(slide("Act II · Quinn Index & HM-5 Separation", "21–25 min", "Two Repairs on HM-5: ENR Retract Summands &amp; Single-Lens $p^k$", """
        <div class="cols">
          <div class="box">
            <strong>Repair A (OpenAI Rephrase):</strong><br/>
            Keep target $S^d$ standard; replace source by $\\widehat{M} = X \\times S^{d-n}$. Since $\\widehat{M}$ is a retract of a finite polyhedron $B$ and $\\mathcal{T}(S^d)$ is idempotent-complete, $Rf_{t*}\\underline{\\mathbb{C}}_{\\widehat{M}} \\in \\mathcal{T}(S^d)$ without triangulation, dividing $4 I(X)$ by $p^k > 4|I(X)|L_d$.
          </div>
          <div class="thm">
            <strong>Repair B (Our Single-Lens $p^k$, Thm U4):</strong><br/>
            Using our Fourier–Haar map into $L^{2M-1}(p^k)$ with $p^k > 2|I(X)|$, single-lens cyclotomic divisibility forces $p^k \\mid 2 I(X)$ — killing $I(X)=9$ at $p=3, k=3$ ($27 \\nmid 18$)!
          </div>
        </div>""",
        "Both repairs kill every nonzero Quinn index I(X) != 0 across all primes p."
    ))

    s.append(slide("Act III · Inverse-Limit No-Go & Open HM-6", "25–30 min", "Theorem U9.3: Bounded-Dimension Simplicial Inverse-Limit No-Go", """
        <div class="thm">
          <span class="badge unc">UNCONDITIONAL</span> <strong>Theorem U9.3 (Simplicial Bonding Fiber Obstruction):</strong>
          In any bounded-dimension simplicial inverse limit $X = \\varprojlim (E_i, \\pi_i)$ with compatible $C_{p^i}$-actions where the step kernel $K_i \\cong C_p$ acts freely on regular point-inverse fibers $F_x = \\pi_i^{-1}(x)$:
          <ol>
            <li><strong>$\\dim F_x = 0$ ($p$ points):</strong> Limit has Cantor fibers $\\implies$ fails $lc^0$ (solenoid).</li>
            <li><strong>Connected acyclic $F_x$:</strong> Impossible! $\\mathbb{F}_p$-acyclic violates Smith's theorem; $\\mathbb{Q}$-acyclic finite complex violates Lefschetz/Euler $1 = \\chi(F_x) = p\\,\\chi(F_x/C_p) \\equiv 0 \\pmod p$!</li>
            <li><strong>$\\chi(F_x) \\equiv 0 \\pmod p$ with positive cycles:</strong> Kills local $H_n$ (sponge / RW).</li>
          </ol>
        </div>""",
        "That Euler characteristic calculation 1 == 0 mod p explains in two lines why nobody since Raymond-Williams (1963) ever built a bounded-dim cohomology manifold counterexample!"
    ))

    s.append(slide("Act III · Inverse-Limit No-Go & Open HM-6", "30–35 min", "Open Frontier O1: Class HM-6 ($\\dim_{\\mathbb{Z}} X = n < \\infty, \\dim X = \\infty$)", """
        <ul>
          <li><strong>How HM-6 Escapes Everything:</strong> Relaxing topological covering dimension to $\\dim X = \\infty$ while keeping $\\dim_{\\mathbb{Z}} X = n < \\infty$ (Edwards–Walsh 1981; Dranishnikov 1988) escapes ENR retract membership, fixed-dimension triangulations, <em>and</em> the bounded-dimension Euler obstruction ($\\dim E_i \\to \\infty$)!</li>
          <li><strong>Borel-Join Splicing Architecture:</strong> $E_{i+1} = (E_i \\Delta_q EW_d) \\times_{C_{p^{i+1}}} S^{2m_i-1}$ with growing odd spheres and Edwards–Walsh $(n+2)$-cells bypassing Williams's (1967) torus obstruction.</li>
          <li><strong>Verified Gates:</strong> Symbolic harness (<code>hm6_equivariant_ew_harness.py</code>, Gates G0–G4) + Stage N2 ($n=5, p=3$ lens cochains) + Lean <code>DranishnikovHM6.lean</code> all <strong>PASS</strong>!</li>
        </ul>
        <div class="box">
          <span class="badge opn">CO-AUTHOR PROBLEM O1</span> Can continuous local degree-$n$ $clc_{\\mathbb{Z}}$ Poincaré duality be glued across simplex boundaries $\\partial\\sigma$ over Yang's $(n+2)$-dimensional orbit space?
        </div>""",
        "Direct pitch to cohomological-dimension specialists: finite-stage algebra passes; the continuous clc_Z glue is the exact open prize."
    ))

    s.append(slide("Act III · Inverse-Limit No-Go & Open HM-6", "35–38 min", "Orbit Dimension &amp; Quotient-Sheet Reference Map", """
        <div class="fig-wrap">
          <img src="../shared-figures/pb_fig6_orbit_tower_sheets_and_dim.png" alt="Orbit tower and dimension dichotomy" />
          <div class="fig-cap">Summary of scale-$0$ vs. scale-$1$ behavior on $Z_k$ and the exact $\\dim_{\\mathbb{Z}}=n+2$ vs. $\\dim\\in\\{n+2,\\infty\\}$ map.</div>
        </div>""",
        "Bridge from topology to Act IV (Lean 4 formalization)."
    ))

    s.append(slide("Act IV · Lean 4 Validation Plan", "38–43 min", "Lean 4 Formalization Architecture (<code>lean/CoppolaHS</code> v2)", """
        <div class="fig-wrap">
          <img src="../shared-figures/chart4_lean_tier_architecture.png" alt="Lean 4 tier architecture" />
          <div class="fig-cap">Compiled baseline + 5-tier formalization roadmap under strict <code>#print axioms</code> gate (<code>propext</code>, <code>Classical.choice</code>, <code>Quot.sound</code> only).</div>
        </div>""",
        "Walk through the green live row (already compiled in Lake!) and Tiers 1–4."
    ))

    s.append(slide("Act IV · Lean 4 Validation Plan", "43–47 min", "Concrete Lean Modules Ready to Formalize Immediately", """
        <table>
          <tr><th>Tier / Module</th><th>Theorem Certified</th><th>Mathlib Ingredients</th></tr>
          <tr><td><strong>T1:</strong> <code>SingleLensDivisibility</code></td><td>Thm U4 ($p^k \\mid \\sigma$; $p\\nmid 2$, $4\\nmid 2$)</td><td><code>Polynomial.cyclotomic</code>, coset trace $0$</td></tr>
          <tr><td><strong>T1:</strong> <code>KaroubiFreeLagrangian</code></td><td>Thm U5 ($4\\times 2$ $\\iota$, $\\mathrm{im}\\,\\iota^\\perp = \\mathrm{im}\\,\\iota$)</td><td><code>LinearMap</code>, <code>BilinForm</code> over comm. ring</td></tr>
          <tr><td><strong>T1:</strong> <code>SpectralFiltrationNilpotence</code></td><td>Thm 5.2 ($\\nu=0$ on $E_\\infty \\Rightarrow \\nu^s=0$)</td><td><code>AddSubgroup</code> finite filtration induction</td></tr>
          <tr><td><strong>T2:</strong> <code>FourManifoldCounterexample</code></td><td>Thm U2.2 ($\\Sigma^4$ defect sum $= 1$)</td><td>Exact identity in $\\mathbb{Q}(\\zeta_p)$ via <code>field_simp; ring</code></td></tr>
          <tr><td><strong>T3:</strong> <code>FourierHaarLensMap</code> + <code>Walsh1LC</code></td><td>Thms U3 &amp; U1</td><td><code>Measure.haarMeasure</code>, inverse-limit slice</td></tr>
        </table>""",
        "Highlight Tier 2's neat trick: no trigonometry needed in Lean — write -cot*cot in Q(zeta_p) as rational functions of zeta_p and prove the sum equals 1 by ring!"
    ))

    s.append(slide("Act IV · Lean 4 Validation Plan", "47–50 min + Q&amp;A", "Full Program Scoreboard &amp; Collaboration Tracks", """
        <div class="fig-wrap">
          <img src="../shared-figures/chart1_results_status_map.png" alt="Program scoreboard" style="max-height: 350px;" />
        </div>
        <p class="small"><strong>Three ways to collaborate:</strong> (1) Cohomological dimension / $clc_{\\mathbb{Z}}$ glue on HM-6 (O1); (2) Controlled topological surgery on $\\mathbb{R}^N\\times\\mathbb{CP}^4$ from Edwards–Kirby isotopies (O2); (3) Lean 4 formalization of Tiers 1–4 in <code>lean/CoppolaHS</code>.</p>""",
        "Conclude and open the workshop floor!"
    ))

    html = CSS_TEMPLATE.format(
        title="Talk 3 — Generalized Manifolds HM-1..HM-6 & Lean 4 Validation Roadmap",
        short_label="Talk 3: HM-1..HM-6 Boundary & Lean 4 Roadmap",
        slides_html="\n\n".join(s),
    )
    readme = """# Talk 3 (60 Min): Generalized Manifolds HM-1..HM-6, Quinn Index & Lean 4 Roadmap

- **Live Reveal.js + KaTeX deck:** [`index.html`](index.html) (press `S` for speaker notes)
- **GitHub-viewable 1920x1080 PDF:** [`talk3-hm-boundary-lean.pdf`](talk3-hm-boundary-lean.pdf)
- **Companion archive paper & Lean plan:** [`../../papers/padic-homology-manifolds/main.pdf`](../../papers/padic-homology-manifolds/main.pdf), [`../../docs/LEAN_VALIDATION_PLAN.md`](../../docs/LEAN_VALIDATION_PLAN.md)
"""
    return html, readme


# ===========================================================================
# TALK 4 — Spectral Sequences, Exact Sequences, Tail Geometry & Lean Spine
# ===========================================================================

def build_talk4() -> Tuple[str, str]:
    s: List[str] = []
    s.append(title_slide(
        "Where Signature Tails Live Geometrically",
        "Spectral Sequences, Exact Sequences, and the Scoped Geometric Spine Beta in Lean 4",
        "Graduate / Co-Author Seminar on the Two-Part $N \\ge 6$ Exclusion Proof",
        "Walk the audience visually through the two parts of our Scoped Geometric Spine Beta: how Part I (U1) forces Part II (Poincaré self-duality), where infinite tail invariants actually live in space, and how the 750-line Lean 4 spine validates the deductions."
    ))

    s.append(slide("Act I · Scoped Geometric Spine Beta", "00–08 min", "Why Release a Scoped Geometric Spine Beta Now?", """
        <div class="cols">
          <div class="box">
            <strong>The 2026 Verification Bottleneck:</strong><br/>
            30-page derived-category preprints and 100k-line formalization monoliths take years of closed human refereeing while hiding the geometry from working topologists.
          </div>
          <div class="thm">
            <strong>Scoped Geometric Spine Beta:</strong><br/>
            1. Scope to <em>free</em> $\\mathbb{Z}_p$-actions on manifolds ($N \\ge 6$).<br/>
            2. Write every move in classical geometry.<br/>
            3. Label classical interfaces explicitly.<br/>
            4. Validate the spine in ~750 readable lines of Lean 4 (<code>0 sorry</code>).
          </div>
        </div>""",
        "Frame the talk around Thurston's 'On Proof and Progress in Mathematics': human inspectability + machine-checked spine."
    ))

    s.append(slide("Act I · Scoped Geometric Spine Beta", "08–15 min", "End-to-End Two-Part Architecture (Part I $\\to$ Part II)", """
        <div class="fig-wrap">
          <img src="../shared-figures/u1_fig3_u1_to_poincare_completion.png" alt="Part I to Part II architecture" />
          <div class="fig-cap">Part I (U1 coherent sections) rules out $1$-LC points and proves via $\\mu^N$ ($N\\ge 6$) why Part II (local Poincaré self-duality) is unavoidable.</div>
        </div>""",
        "Trace the exact baton pass from the blue box (U1) through the gold box (Menger mu^N barrier) into the green boxes (Part II)."
    ))

    s.append(slide("Act II · Where Tail Invariants Live", "15–20 min", "Geometric Meaning of Tail Invariants: The Magnification Ray", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_geometric_tail_microscope.png" alt="Geometric tail microscope" />
          <div class="fig-cap">$\\sigma_{\\mathrm{tail}}(\\alpha) \\in \\mathbb{Z}^{\\mathbb{N}} / \\mathbb{Z}^{(\\mathbb{N})}$ is the stabilized optical germ at scale $\\eta_i \\to 0^+$ along the Cantor-orbit magnification ray!</div>
        </div>""",
        "Dwell on this picture: finitely many coarse scales i < i_0 blur cosets together (direct sum, killed to 0!); past i_0, every magnification resolves all p^k sheets cleanly!"
    ))

    s.append(slide("Act II · Geometric Whiteboards", "20–24 min", "Whiteboard 1: What Is a Signature at Decreasing Scale $\\eta_i \\downarrow 0$?", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_wb1_signature_at_decreasing_scale.png" alt="Whiteboard 1 signature at decreasing scale" />
          <div class="fig-cap">Subdividing a mesh explodes chain dimension via canceling hyperbolic pairs $H_{\\mathrm{hyp}}(+1,-1)$ while keeping net signature invariant; $\\eta_i \\downarrow 0$ is needed so $\\mathbb{Z}_p$-holonomy drops below $\\Delta_{\\mathrm{lens}}$.</div>
        </div>""",
        "Explain why a static manifold needs only one triangulation, whereas a topological Z_p action preserves no triangulation and forces passage to eta_i -> 0."
    ))

    s.append(slide("Act II · Geometric Whiteboards", "24–28 min", "Whiteboard 2: What Is a &ldquo;Germ&rdquo; at Decreasing Scale $\\eta_i \\downarrow 0$?", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_wb2_germ_at_decreasing_scale.png" alt="Whiteboard 2 germ at decreasing scale" />
          <div class="fig-cap">Just as $[f]_{x_0}$ ignores behavior outside $B(x_0,\\varepsilon)$, $\\prod \\mathbb{Z} / \\bigoplus \\mathbb{Z}$ discards finitely many coarse stages $i &lt; i_0$ where cosets overlap.</div>
        </div>""",
        "Connect standard calculus germs at x_0 directly to controlled sequence germs as mesh eta_i -> 0."
    ))

    s.append(slide("Act II · Geometric Whiteboards", "28–32 min", "Whiteboard 3: The Infinite Signature Tail Contradiction on One Board", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_wb3_infinite_signature_tail_argument.png" alt="Whiteboard 3 infinite signature tail collision" />
          <div class="fig-cap">For every $i \\ge \\max(i_0, k)$, one finite-dimensional form $(V_i, b_i)$ satisfies $\\sigma_i = +2$ (macroscopic equators) and $p^k \\mid \\sigma_i$ (microscopic lens sheets).</div>
        </div>""",
        "Show how the two tracks collide at any single integer stage i >= max(i_0, k)."
    ))

    s.append(slide("Act II · Smooth Surrogate Cover", "32–36 min", "Whiteboard 4: What Is the Lens Space Cover $S^{2M-1} \\to L^{2M-1}(p^k)$ Doing for Us?", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_wb4_what_the_lens_space_cover_does.png" alt="Whiteboard 4 what the lens space cover does" />
          <div class="fig-cap">Because $M^N/\\mathbb{Z}_p$ is wild and nowhere $1$-LC, $\\widetilde{\\rho}_k$ exports mod-$p^k$ phase onto a compact smooth manifold $L^{2M-1}(p^k)$ with finite ball count $s &lt; \\infty$ and rigid sheet gap $\\Delta_{\\mathrm{lens}} &gt; 0$.</div>
        </div>""",
        "Highlight the three miracles of the lens space cover: finite nerve s < infinity, rigid unitary sheet separation, and k=2 on L^{2M-1}(4) killing p=2."
    ))

    s.append(slide("Act II · Where Tail Invariants Live", "24–32 min", "Borel Cohomology ($N+2$ Halt) vs. Macroscopic Excision ($\\sigma = +2$)", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_ss2_smith_yang_vs_macro_excision.png" alt="Borel SS vs Macroscopic Excision" />
          <div class="fig-cap">Left: Classical Borel spectral sequence halts at Yang's $N+2$ Prüfer wall. Right: $N$-fold equatorial Poincaré excision lands on $\\pm 2[\\mathbb{CP}^2]$.</div>
        </div>""",
        "Compare side by side why ordinary cohomology stops at N+2 while quadratic Poincaré excision extracts +2."
    ))

    s.append(slide("Act III · Čech Staircase & Exact Sequences", "32–40 min", "Microscopic Čech–MV Grid &amp; Staircase Nilpotence ($\\nu_k^s = 0$)", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_ss1_cech_mayer_vietoris_staircase.png" alt="Cech-MV grid and staircase" />
          <div class="fig-cap">Over every nerve simplex $U_\\sigma \\subset L^{2M-1}(p^k)$, $p^k$ disjoint sheets force $\\nu_k = 0$ on $E_1$ and $E_\\infty$, stepping down $F^0 \\supset \\cdots \\supset F^s = 0$.</div>
        </div>""",
        "Point to the staircase on the right: constructively proved in SpectralFiltrationNilpotence.lean using only propext and Quot.sound!"
    ))

    s.append(slide("Act III · Čech Staircase & Exact Sequences", "40–46 min", "The Three Exact Sequences Connecting Cuts to Forms $(V_i, b_i)$", """
        <div class="fig-wrap">
          <img src="../shared-figures/fig_es_three_exact_sequences.png" alt="Three exact sequences" />
          <div class="fig-cap">ES-1 (collar/equator localization), ES-2 (corona tail extraction $\\partial=0$), and ES-3 (Rothenberg decoration isomorphism via $K_{-r}(\\mathbb{Q}[G_i])=0$).</div>
        </div>""",
        "Walk down ES-1, ES-2, ES-3 so every algebraic step has an explicit geometric address."
    ))

    s.append(slide("Act IV · Lean-to-Human Spine", "46–50 min + Q&amp;A", "Kernel-Verified Lean 4 Spine (<code>0 sorry</code>, Standard 3 Axioms)", """
        <table>
          <tr><th>Lean Module</th><th>Main Verified Statements</th><th>Kernel Axioms</th></tr>
          <tr><td><code>U1Nowhere1LC</code></td><td><code>isClosedEmbedding_limitSection</code>, <code>u1_no_coherent_sections</code>, <code>u1_exists_broken_stage</code></td><td><code>propext, choice, Quot.sound</code></td></tr>
          <tr><td><code>KaroubiFreeLagrangian</code></td><td>$4\\times 2$ $\\iota$: <code>piLeft_comp_iota</code>, <code>B_tot_iota_zero</code>, $(\\mathrm{im}\\,\\iota)^\\perp = \\mathrm{im}\\,\\iota$</td><td><code>propext, choice, Quot.sound</code></td></tr>
          <tr><td><code>SpectralFiltrationNilpotence</code></td><td><code>spectral_filtration_nilpotent</code> ($\\nu=0$ on $F^a/F^{a+1} \\Rightarrow \\nu^s=0$)</td><td><code>propext, Quot.sound</code></td></tr>
          <tr><td><code>SingleLensFullExclusion</code></td><td><code>not_prime_pow_lensExponent_dvd_two</code> ($p\\nmid 2, 4\\nmid 2$), master deduction</td><td><code>propext, choice, Quot.sound</code></td></tr>
        </table>
        <p class="small">Full Lean-to-Human statement dictionary in <code>docs/LEAN_TO_HUMAN_SUMMARY.pdf</code> · Beta branch: <code>release/beta-free-padic-manifolds-n6</code></p>""",
        "Invite co-authors and seminar participants to clone the beta branch and run lake build CoppolaHS!"
    ))

    html = CSS_TEMPLATE.format(
        title="Talk 4 — Spectral Sequences, Exact Sequences & Geometric Signature Tails",
        short_label="Talk 4: Spectral/Exact Sequences & Tail Microscope",
        slides_html="\n\n".join(s),
    )
    readme = """# Talk 4 (60 Min): Where Signature Tails Live Geometrically — Spectral & Exact Sequences + Lean Spine

- **Live Reveal.js + KaTeX deck:** [`index.html`](index.html) (press `S` for speaker notes)
- **GitHub-viewable 1920x1080 PDF:** [`talk4-spectral-sequences-and-tails.pdf`](talk4-spectral-sequences-and-tails.pdf)
- **Companion unified beta paper:** [`../../papers/free-padic-manifold-exclusion/main.pdf`](../../papers/free-padic-manifold-exclusion/main.pdf)
"""
    return html, readme


def main():
    builders = [
        ("talk1-free-rn-spectral", build_talk1),
        ("talk2-pardon-fourier-haar", build_talk2),
        ("talk3-hm-boundary-lean", build_talk3),
        ("talk4-spectral-sequences-and-tails", build_talk4),
    ]
    for folder, fn in builders:
        html, readme = fn()
        d = PRES / folder
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(html, encoding="utf-8")
        (d / "README.md").write_text(readme, encoding="utf-8")
        print(f"wrote {d / 'index.html'}")


if __name__ == "__main__":
    main()
