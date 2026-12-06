#!/usr/bin/env python3
"""Render Fig 3: Unifying Part I (U1 Covering Sections & Menger Barrier) with
Part II (Top-Dimensional Poincare-Lefschetz + Two Spectral Sequences + 4x2 iota).

Outputs:
  docs/figures/u1_arxiv/fig3_u1_to_poincare_completion.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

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


def main():
    fig, ax = plt.subplots(figsize=(14.2, 6.8), facecolor=BG)
    ax.set_facecolor(BG)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(0, 14.2)
    ax.set_ylim(0, 6.8)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.90)

    # --- Top Left: Part I (U1 Covering Sections) ---
    bP1 = FancyBboxPatch((0.25, 3.85), 6.45, 2.35, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.7)
    ax.add_patch(bP1)
    ax.text(3.48, 5.82, "PART I — Covering-Section Method (Lean: U1Nowhere1LC)",
            ha="center", fontsize=9.3, color=BLUE, fontweight="bold")
    ax.text(3.48, 4.78,
            "• Unbranched tower $r_k : Z_k = M^N/(p^k\\mathbb{Z}_p) \\to Y = M^N/\\mathbb{Z}_p$.\n"
            "• Any $1$-LC point $y_0 \\in Y$ gives coherent lifts $s_k \\Rightarrow$ closed slice\n"
            "  $s_\\infty : U \\hookrightarrow E \\subset M^N \\Rightarrow \\dim_{\\mathbb{Z}}(U) \\leq N < N+2$ (Killed!).\n"
            "• Every open $U \\subset Y$ carries a nontrivial $C_p$-cover ($\\check{H}^1(U;\\mathbb{F}_p)\\neq 0$).",
            ha="center", va="center", fontsize=7.8, color=INK)

    # --- Top Right: Exact Barrier Isolating Degree-N Poincare Duality ---
    bBar = FancyBboxPatch((7.30, 3.85), 6.65, 2.35, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.7)
    ax.add_patch(bBar)
    ax.text(10.62, 5.82, "WHY POINCARÉ DUALITY IS REQUIRED (Menger & Raymond)",
            ha="center", fontsize=9.1, color=ACCENT, fontweight="bold")
    ax.text(10.62, 4.78,
            "• Menger sponge $\\mu^N$ ($N\\geq 6$) is $LC^{N-1}$ ($1$-LC!) with $\\dim_{\\mathbb{Z}}(\\mu^N)=N$\n"
            "  and ADMITS free $\\mathbb{Z}_p$-actions ($\\mu^N/\\mathbb{Z}_p$ is genuinely nowhere $1$-LC!).\n"
            "• Raymond's $clc^1_{\\mathbb{F}_p}$ shrinks $U_1 \\supsetneq U_2 \\supsetneq \\cdots$ to $\\{y_0\\}$ ($\\dim=0\\leq N$).\n"
            "• Sole difference between $M^N$ and $\\mu^N$: degree-$N$ Poincaré self-duality!",
            ha="center", va="center", fontsize=7.8, color=INK)

    ax.annotate("", xy=(7.25, 5.02), xytext=(6.75, 5.02),
                arrowprops=dict(arrowstyle="->", color=INK, lw=1.8))

    # Downward arrow from Barrier into Part II
    ax.annotate("", xy=(7.10, 3.20), xytext=(10.20, 3.80),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))
    ax.text(9.35, 3.48, r"Add local $M^N$ Poincaré duality + Fourier–Haar $\mathcal{F}_k$",
            fontsize=8.1, color=ACCENT, fontweight="bold")

    # --- Bottom Left: Part II-A (Macroscopic Poincare-Lefschetz + 4x2 iota) ---
    bP2A = FancyBboxPatch((0.25, 1.25), 6.45, 1.90, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.7)
    ax.add_patch(bP2A)
    ax.text(3.48, 2.82, "PART II-A — Macroscopic Poincaré Excision + $4\\times 2$ $\\iota$",
            ha="center", fontsize=9.1, color=GREEN, fontweight="bold")
    ax.text(3.48, 1.98,
            "• Shrinking dual-cell carriers on $S^N \\times \\mathbb{CP}^2$ (fails on $\\mu^N$!).\n"
            "• Karoubi-free reflection $\\widetilde{\\mathfrak{d}} = [\\mathcal{C},\\Phi/2] + [\\mathcal{C},\\Phi_{\\mathrm{refl}}/2]$ on free modules.\n"
            "• Lean-verified $4\\times 2$ Lagrangian $\\iota$ + $N$ equatorial cuts $\\Longrightarrow \\sigma = +2$!",
            ha="center", va="center", fontsize=7.8, color=INK)

    # --- Bottom Right: Part II-B (Microscopic Cech-MV Spectral Sequence on L^{2M-1}(p^k)) ---
    bP2B = FancyBboxPatch((7.30, 1.25), 6.65, 1.90, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.7)
    ax.add_patch(bP2B)
    ax.text(10.62, 2.82, "PART II-B — Microscopic Čech–MV Spectral Sequence on $L^{2M-1}(p^k)$",
            ha="center", fontsize=9.0, color=GREEN, fontweight="bold")
    ax.text(10.62, 1.98,
            "• Fourier–Haar map $\\mathcal{F}_k : Z^+ \\to B^N \\times S^{2M-1}$ ($k=1$ odd $p$; $k=2$ at $p=2$).\n"
            "• On $s$-ball cover of $L^{2M-1}(p^k)$, $\\nu_k = p^k\\mathrm{id} - \\tau_k = 0$ on $E_1$ & $E_\\infty$.\n"
            "• Lean-verified $\\nu_k^s = 0$ + cyclotomic Gauss lemma $\\Longrightarrow p^k \\mid \\sigma$!",
            ha="center", va="center", fontsize=7.8, color=INK)

    # --- Final Collision Banner ---
    ax.annotate("", xy=(5.6, 0.95), xytext=(3.6, 1.22), arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.9))
    ax.annotate("", xy=(8.6, 0.95), xytext=(10.6, 1.22), arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.9))

    bFin = FancyBboxPatch((1.65, 0.12), 10.9, 0.80, boxstyle="round,pad=0.06",
                          facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.9)
    ax.add_patch(bFin)
    ax.text(7.10, 0.52,
            "COMPLETE EXCLUSION (Lean: no_free_padic_manifold_action_of_poincare_tail):\n"
            "Odd $p \\geq 3$ ($k=1$): $p \\mid 2$ (Impossible!)    |    Even $p = 2$ ($k=2$): $4 \\mid 2$ (Impossible!)",
            ha="center", va="center", fontsize=8.5, color=ACCENT, fontweight="bold")

    fig.suptitle(
        "From Coherent Covering Sections (Part I) to Poincaré Self-Duality & Spectral Completion (Part II)",
        fontsize=12.2, color=INK, fontweight="bold", y=0.96,
    )

    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / "fig3_u1_to_poincare_completion.png"
    svg = OUT / "fig3_u1_to_poincare_completion.svg"
    fig.savefig(png, dpi=180, facecolor=BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png}")


if __name__ == "__main__":
    main()
