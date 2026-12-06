#!/usr/bin/env python3
"""Render publication figures for the standalone U1 + Lean 4 arXiv paper.

Outputs under docs/figures/u1_arxiv/:
  fig1_u1_coherent_section_slice.{png,svg}
  fig2_u1_sharpness_menger_and_cascade.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "u1_arxiv"
BG = "#faf8f5"
INK = "#1a1a1a"
ACCENT = "#8b3a2a"
MUTED = "#5a534c"
BLUE = "#3d5a80"
GREEN = "#2f6b4f"
GOLD = "#b08d3a"
LIGHT_BLUE = "#d6e4f0"
LIGHT_ACCENT = "#edd6cf"
LIGHT_GREEN = "#d5e8dc"
LIGHT_GOLD = "#efe4c6"


def _style(ax):
    ax.set_facecolor(BG)
    ax.set_aspect("equal")
    ax.axis("off")


def _save(fig, stem: str):
    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{stem}.png"
    svg = OUT / f"{stem}.svg"
    fig.savefig(png, dpi=180, facecolor=BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png}")


# ---------------------------------------------------------------------------
# Fig 1 — Coherent Covering Lifts, Cantor Fiber Shrinkage, and Closed Slice s_inf
# ---------------------------------------------------------------------------

def draw_fig1():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(13.8, 6.0), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Panel A: Coherent Section Tower ---
    axL.set_xlim(-0.4, 10.4)
    axL.set_ylim(-1.0, 6.0)
    axL.set_title("(A) Coherent lifts $s_k : U \\to Z_k$ & Cantor fiber intersection",
                  fontsize=10.3, color=INK, fontweight="bold", pad=8)

    # Top open manifold patch E = q^{-1}(U) subset M^N
    bE = FancyBboxPatch((0.3, 4.10), 9.4, 1.45, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.7)
    axL.add_patch(bE)
    axL.text(5.0, 5.15, r"Open manifold preimage $E = q^{-1}(U) \subset M^N$ ($\dim_{\mathbb{Z}}(E) = N$)",
             ha="center", fontsize=8.8, color=GREEN, fontweight="bold")
    # Nested cosets C_0(u) supset C_1(u) supset {s_inf(u)}
    c0 = Ellipse((2.3, 4.62), 1.9, 0.62, facecolor="#ffffff", edgecolor=MUTED, lw=1.1, ls="--")
    c1 = Ellipse((2.3, 4.62), 0.95, 0.38, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.2)
    axL.add_patch(c0)
    axL.add_patch(c1)
    axL.plot(2.3, 4.62, "o", color=ACCENT, markersize=6)
    axL.text(6.35, 4.62, r"$\bigcap_{k\geq 0} C_k(u) = \{s_\infty(u)\}$" + "\n(unique by freeness + $\\bigcap p^k\\mathbb{Z}_p = \\{0\\}$)",
             ha="center", va="center", fontsize=7.8, color=INK)

    # Middle stage Z_k = M^N / (p^k Z_p)
    bZ = FancyBboxPatch((0.3, 2.05), 9.4, 1.35, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.5)
    axL.add_patch(bZ)
    axL.text(5.0, 3.02, r"Finite covering stages $Z_k = M^N / (p^k\mathbb{Z}_p)$ ($p^k$-sheeted covers)",
             ha="center", fontsize=8.7, color=BLUE, fontweight="bold")
    axL.text(5.0, 2.45, r"If $\pi_1(U,y_0)\to\pi_1(V,y_0)$ is trivial, unique lifts satisfy $\pi_k \circ s_{k+1} = s_k$",
             ha="center", fontsize=7.8, color=INK)

    # Bottom orbit patch U subset V subset Y = M^N / Z_p
    bU = FancyBboxPatch((0.3, -0.35), 9.4, 1.65, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.6)
    axL.add_patch(bU)
    axL.text(5.0, 0.95, r"Orbit patch $y_0 \in U \subset V \subset Y = M^N/\mathbb{Z}_p$",
             ha="center", fontsize=8.8, color=INK, fontweight="bold")
    axL.text(5.0, 0.25, "Compactness of $p^k\\mathbb{Z}_p$ makes $q_k : E \\to Z_k$ closed ($\\mathtt{MulAction.isClosedMap\\_quotient}$),\n"
             "forcing $s_\\infty : U \\to E$ to be continuous!",
             ha="center", fontsize=7.6, color=INK)

    # Arrows
    axL.annotate("", xy=(1.35, 3.45), xytext=(1.35, 4.05), arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
    axL.text(1.55, 3.72, "$q_k$", fontsize=8.2, color=INK)
    axL.annotate("", xy=(1.35, 1.35), xytext=(1.35, 2.00), arrowprops=dict(arrowstyle="->", color=INK, lw=1.4))
    axL.text(1.55, 1.65, "$r_k$", fontsize=8.2, color=INK)
    axL.annotate("", xy=(8.65, 4.05), xytext=(8.65, 1.35),
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.8, connectionstyle="arc3,rad=-0.22"))
    axL.text(9.35, 2.70, "$s_\\infty$", fontsize=9.5, color=ACCENT, fontweight="bold")

    # --- Panel B: Closed Equalizer Slice & Walsh Comparison ---
    axR.set_xlim(-0.4, 10.4)
    axR.set_ylim(-1.0, 6.0)
    axR.set_title("(B) Closed slice embedding $s_\\infty(U) \\subset E$ vs Walsh Cantor maps",
                  fontsize=10.3, color=INK, fontweight="bold", pad=8)

    bEq = FancyBboxPatch((0.3, 2.35), 9.4, 3.20, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.7)
    axR.add_patch(bEq)
    axR.text(5.0, 5.12, "3-Line Hausdorff Equalizer Contradiction (Lean-Verified!):",
             ha="center", fontsize=9.0, color=ACCENT, fontweight="bold")
    # Draw slice curve inside E
    xs = np.linspace(1.2, 8.8, 80)
    ys = 3.95 + 0.25 * np.sin(0.9 * xs)
    axR.plot(xs, ys, color=ACCENT, lw=2.6)
    axR.text(5.0, 4.45, r"Closed slice $\mathrm{im}(s_\infty) = \{x \in E : s_\infty(q(x)) = x\} \cong U$",
             ha="center", fontsize=8.2, color=ACCENT, fontweight="bold")
    axR.text(5.0, 3.05,
             "1. Left inverse $q \\circ s_\\infty = \\mathrm{id}_U$ in Hausdorff $U, E \\Longrightarrow \\mathtt{IsClosedEmbedding}\\ s_\\infty$.\n"
             "2. Closed-subspace monotonicity: $\\dim_{\\mathbb{Z}}(U) \\leq \\dim_{\\mathbb{Z}}(E) = N$.\n"
             "3. C. T. Yang (1960): $\\dim_{\\mathbb{Z}}(U) = N + 2 \\Longrightarrow N + 2 \\leq N$ (Impossible!).",
             ha="center", va="center", fontsize=7.8, color=INK)

    bWalsh = FancyBboxPatch((0.3, -0.35), 9.4, 2.25, boxstyle="round,pad=0.08",
                            facecolor="#eee8df", edgecolor=MUTED, lw=1.4)
    axR.add_patch(bWalsh)
    axR.text(5.0, 1.48, "Contrast with Walsh (1976) Cantor Decompositions & Weak HS:",
             ha="center", fontsize=8.8, color=INK, fontweight="bold")
    axR.text(5.0, 0.45,
             "• Walsh's light-open Cantor map $f: M^N \\to \\mathbb{R}^N$ has $1$-LC target $\\mathbb{R}^N$, escaping ONLY\n"
             "  because $f$ lacks intermediate $p^k$-sheeted covers $Z_k$!\n"
             "• Unlike Weak Hilbert–Smith, Theorem 1 assumes NO bound $\\dim(M^N/\\mathbb{Z}_p) < \\infty$!",
             ha="center", va="center", fontsize=7.7, color=INK)

    fig.suptitle(
        "Fig 1 — Theorem 1 (Lean-verified): coherent covering sections embed $U$ as a closed slice of $M^N$, ruling out $1$-LC points",
        fontsize=11.6, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig1_u1_coherent_section_slice")


# ---------------------------------------------------------------------------
# Fig 2 — Every-Scale Broken Stage & Why U1 Alone Cannot Eliminate Non-1-LC Quotients
# ---------------------------------------------------------------------------

def draw_fig2():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(13.8, 6.0), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Panel A: Every-Scale Nontrivial C_p Cover ---
    axL.set_xlim(-0.4, 10.4)
    axL.set_ylim(-1.0, 6.0)
    axL.set_title("(A) Theorem 2: nontrivial $p$-sheeted covers on EVERY open $U \\subset Y$",
                  fontsize=10.2, color=INK, fontweight="bold", pad=8)

    bCasc = FancyBboxPatch((0.3, 0.10), 9.4, 5.45, boxstyle="round,pad=0.08",
                           facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    axL.add_patch(bCasc)
    axL.text(5.0, 5.05, "First Broken Stage $m \\geq 1$ over Any Connected Open $U \\subset M^N/\\mathbb{Z}_p$:",
             ha="center", fontsize=8.8, color=BLUE, fontweight="bold")
    axL.text(5.0, 3.55,
             "• Stage $0 \\dots m-1$: trivialize over $U$, so top sheet $U_{m-1} \\subset Z_{m-1}$\n"
             "  maps homeomorphically onto $U$ ($U_{m-1} \\cong U$).\n"
             "• Stage $m$: CANNOT admit a compatible continuous section\n"
             "  (by Lean theorem $\\mathtt{u1\\_exists\\_broken\\_stage}$)!\n"
             "• Restricting $Z_m \\to Z_{m-1}$ to $U_{m-1} \\cong U$ yields a NONTRIVIAL\n"
             "  unbranched $p$-sheeted regular covering $E_U \\to U$!",
             ha="center", va="center", fontsize=8.0, color=INK)

    bCor = FancyBboxPatch((0.8, 0.55), 8.4, 1.35, boxstyle="round,pad=0.06",
                          facecolor="#ffffff", edgecolor=ACCENT, lw=1.4)
    axL.add_patch(bCor)
    axL.text(5.0, 1.22,
             "Every-scale local cohomology & homology consequence:\n"
             "$\\check{H}^1(U;\\mathbb{F}_p) \\neq 0$  and  $H_1^{\\mathrm{sing}}(U;\\mathbb{F}_p) \\neq 0$  for EVERY connected open $U \\subset M^N/\\mathbb{Z}_p$!",
             ha="center", va="center", fontsize=8.0, color=ACCENT, fontweight="bold")

    # --- Panel B: Sharpness Barrier (Menger mu^N & Raymond's Shrinking U_k) ---
    axR.set_xlim(-0.4, 10.4)
    axR.set_ylim(-1.0, 6.0)
    axR.set_title("(B) Theorem 3: why U1 alone cannot exclude non-$1$-LC quotients ($N\\geq 6$)",
                  fontsize=10.0, color=INK, fontweight="bold", pad=8)

    bMenger = FancyBboxPatch((0.3, 2.95), 9.4, 2.60, boxstyle="round,pad=0.08",
                             facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    axR.add_patch(bMenger)
    axR.text(5.0, 5.12, "Barrier 1 — The $N$-Dimensional Menger Compactum $\\mu^N$ ($N \\geq 6$):",
             ha="center", fontsize=8.8, color=ACCENT, fontweight="bold")
    axR.text(5.0, 3.92,
             "• $\\mu^N$ is compact, connected, locally $(N-1)$-connected ($LC^{N-1}$, hence $1$-LC!),\n"
             "  and has $\\dim(\\mu^N) = \\dim_{\\mathbb{Z}}(\\mu^N) = N$.\n"
             "• $\\mu^N$ ADMITS free continuous $\\mathbb{Z}_p$-actions with $\\dim(\\mu^N/\\mathbb{Z}_p) = N + 2$!\n"
             "• Every hypothesis of U1 holds on $\\mu^N$ — only degree-$N$ Poincaré duality fails!",
             ha="center", va="center", fontsize=7.8, color=INK)

    bRay = FancyBboxPatch((0.3, 0.10), 9.4, 2.45, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.6)
    axR.add_patch(bRay)
    axR.text(5.0, 2.15, "Barrier 2 — Raymond's (1961) $clc^1_{\\mathbb{F}_p}$ Shrinking Cascade on $M^N/\\mathbb{Z}_p$:",
             ha="center", fontsize=8.7, color=INK, fontweight="bold")
    # Concentric shrinking circles U_1 supset U_2 supset U_3 -> {y_0}
    for r_rad, col in [(0.75, BLUE), (0.48, GREEN), (0.24, ACCENT)]:
        axR.add_patch(Circle((1.65, 1.02), r_rad, fill=False, edgecolor=col, lw=1.5))
    axR.plot(1.65, 1.02, "o", color=INK, markersize=4)
    axR.text(6.05, 1.02,
             "Trivializing $Z_1, Z_2, Z_3, \\dots$ one stage at a time\n"
             "forces $U_1 \\supsetneq U_2 \\supsetneq U_3 \\supsetneq \\cdots$ with $\\bigcap_k U_k = \\{y_0\\}$,\n"
             "where $\\dim_{\\mathbb{Z}}(\\{y_0\\}) = 0 \\leq N$ (no contradiction!).",
             ha="center", va="center", fontsize=7.8, color=INK)

    fig.suptitle(
        "Fig 2 — Exact scope of the U1 method: every-scale $C_p$-covers vs the $\\mu^N$ ($N\\geq 6$) and shrinking-$U_k$ barriers",
        fontsize=11.6, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig2_u1_sharpness_menger_and_cascade")


def main():
    draw_fig1()
    draw_fig2()


if __name__ == "__main__":
    main()
