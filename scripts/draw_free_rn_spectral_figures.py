#!/usr/bin/env python3
"""Render 3 multi-panel geometric-spectral figures for Free Z_p on R^N (N >= 6).

Outputs under docs/figures/free_rn_spectral/:
  fig1_free_rn_tower_and_walsh.{png,svg}
  fig2_ahss_spheres_vs_cut_first_trap.{png,svg}
  fig3_edwards_kirby_cech_spectral_crux.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "free_rn_spectral"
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
    print(f"wrote {svg}")


# ---------------------------------------------------------------------------
# Fig 1 — Global Principal Tower on R^N (N>=6) & Theorem B (Nowhere 1-LC vs Walsh)
# ---------------------------------------------------------------------------

def draw_fig1():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(13.8, 6.1), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: Borel SS at infinity & M5-cyl sanity gate ---
    axL.set_xlim(-0.5, 10.5)
    axL.set_ylim(-1.2, 6.2)
    axL.set_title("(A) Free $\\mathbb{Z}_p$ on $\\mathbb{R}^N$ ($N\\geq 6$): Borel tail & $\\pi_j(\\mathbb{R}^N)=0$ gate",
                  fontsize=10.2, color=INK, fontweight="bold", pad=8)

    bTop = FancyBboxPatch((0.25, 4.15), 9.5, 1.45, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    axL.add_patch(bTop)
    axL.text(5.0, 5.18, r"$S^N = \mathbb{R}^N \cup \{\infty\}$ with single fixed point $\mathrm{Fix} = \{\infty\}$",
             ha="center", fontsize=9.2, color=INK, fontweight="bold")
    axL.text(5.0, 4.55,
             "• Finite $C_{p^k}$: Borel row $H^r(C_{p^k};\\mathbb{F}_p)$ is periodic to $\\infty \\Rightarrow$ impossible!\n"
             "• $p$-adic $\\mathbb{Z}_p$: $H^2_{\\mathrm{cont}}(\\mathbb{Z}_p;\\mathbb{Z})=\\mathbb{Z}[1/p]/\\mathbb{Z}$, $H^{\\geq 3}=0 \\Rightarrow$ stops at $N+2$!",
             ha="center", fontsize=7.7, color=INK)

    bMid = FancyBboxPatch((0.25, 1.95), 9.5, 1.75, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.5)
    axL.add_patch(bMid)
    axL.text(5.0, 3.32, "Global unbranched principal tower on $\\mathbb{R}^N$ ($\\mathrm{Fix}(p^\\ell\\mathbb{Z}_p)=\\varnothing$):",
             ha="center", fontsize=8.8, color=GREEN, fontweight="bold")
    axL.text(5.0, 2.52,
             r"$\mathbb{R}^N \longrightarrow Z_k = \mathbb{R}^N/(p^k\mathbb{Z}_p) \longrightarrow Y^\circ = \mathbb{R}^N/\mathbb{Z}_p$"
             "\nEvery $r_k:Z_k\\to Y^\\circ$ is an unbranched $p^k$-sheeted cover; unit ball $Z^+$ never shrinks!",
             ha="center", fontsize=7.8, color=INK)

    bBot = FancyBboxPatch((0.25, -0.75), 9.5, 2.2, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.5)
    axL.add_patch(bBot)
    axL.text(5.0, 1.02, "Sanity Gate M5-cyl ($S^3 \\times \\mathbb{R}^3$, $N=6$): why $\\pi_*(\\mathbb{R}^N)=0$ matters",
             ha="center", fontsize=8.8, color=INK, fontweight="bold")
    axL.text(5.0, 0.05,
             "$S^3\\times\\mathbb{R}^3$ is smooth, open, $1$-LC at $\\infty$, and DOES admit free $C_{p^k}$-actions!\n"
             "Siebenmann (1968): fails to be $\\mathbb{R}^6$ solely because $\\pi_3(S^3\\times\\mathbb{R}^3)=\\mathbb{Z}\\neq 0$.\n"
             "On $\\mathbb{R}^6$, small $H=p^j\\mathbb{Z}_p$ contracts inside a Euclidean ball where $\\pi_*=0$.",
             ha="center", fontsize=7.6, color=INK)

    # --- Right: Theorem B (Walsh Cantor vs Nowhere 1-LC of R^N / Z_p) ---
    axR.set_xlim(-0.5, 10.5)
    axR.set_ylim(-1.2, 6.2)
    axR.set_title("(B) Theorem B: Walsh Cantor maps vs nowhere $1$-LC of $\\mathbb{R}^N/\\mathbb{Z}_p$",
                  fontsize=10.2, color=INK, fontweight="bold", pad=8)

    # Walsh box
    bW = FancyBboxPatch((0.3, 3.85), 9.4, 1.75, boxstyle="round,pad=0.08",
                        facecolor="#eee8df", edgecolor=MUTED, lw=1.4)
    axR.add_patch(bW)
    axR.text(5.0, 5.20, "Walsh (1976) light-open Cantor map $f: M^N \\to \\mathbb{R}^N$ (Gate T1):",
             ha="center", fontsize=8.8, color=INK, fontweight="bold")
    axR.text(5.0, 4.42,
             "• Point preimages $f^{-1}(y)$ are Cantor sets, YET target $\\mathbb{R}^N$ IS $1$-LC everywhere!\n"
             "• Possible only because $f$ has NO intermediate $p^k$-sheeted coverings $Z_k \\to \\mathbb{R}^N$.",
             ha="center", fontsize=7.7, color=MUTED)

    # Proof of Nowhere 1-LC box
    bP = FancyBboxPatch((0.3, -0.75), 9.4, 4.15, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    axR.add_patch(bP)
    axR.text(5.0, 2.95, "Theorem B (Unconditional): $Y^\\circ = \\mathbb{R}^N/\\mathbb{Z}_p$ is NOWHERE $1$-LC!",
             ha="center", fontsize=9.0, color=ACCENT, fontweight="bold")

    # Visual nested open sets U subset V in Y^0
    v_ell = Ellipse((2.3, 1.25), 3.1, 1.9, facecolor="#faf8f5", edgecolor=INK, lw=1.3, ls="--")
    u_ell = Ellipse((2.3, 1.25), 1.6, 1.0, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.5)
    axR.add_patch(v_ell)
    axR.add_patch(u_ell)
    axR.text(2.3, 1.25, "$U$", ha="center", va="center", fontsize=9.5, color=BLUE, fontweight="bold")
    axR.text(3.35, 1.85, "$V$", ha="center", va="center", fontsize=9, color=INK)
    axR.text(2.3, -0.05, "If loops in $U$\ncontract in $V$...", ha="center", fontsize=7.8, color=INK)

    axR.annotate("", xy=(4.55, 1.25), xytext=(3.95, 1.25),
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.8))

    axR.text(7.1, 1.25,
             "1. Every $p^k$-cover $Z_k \\to Y^\\circ$\n"
             "   trivializes over $U$: $r_k^{-1}(U)\\cong U\\times C_{p^k}$.\n"
             "2. Inverse limit: $q^{-1}(U) \\cong U \\times \\mathbb{Z}_p$.\n"
             "3. Closed slice $U\\times\\{0\\} \\subset q^{-1}(U) \\subset \\mathbb{R}^N$\n"
             "   forces $\\dim_{\\mathbb{Z}}(U) \\leq N$.\n"
             "4. Contradicts Yang $\\dim_{\\mathbb{Z}}(U) = N+2$!",
             ha="center", va="center", fontsize=7.7, color=INK)

    fig.suptitle(
        "Fig 1 — Free $\\mathbb{Z}_p$-actions on $\\mathbb{R}^N$ ($N\\geq 6$): Borel escape, $\\pi_*(\\mathbb{R}^N)=0$, and Walsh nowhere-$1$-LC theorem",
        fontsize=11.8, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig1_free_rn_tower_and_walsh")


# ---------------------------------------------------------------------------
# Fig 2 — Route 1 (Framed Submanifolds / AHSS) vs Route 2 (Cut-First Trap & Edwards-Kirby)
# ---------------------------------------------------------------------------

def draw_fig2():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(14.0, 6.1), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: Pontryagin-Thom Framed Submanifolds & AHSS ---
    axL.set_xlim(-0.5, 10.5)
    axL.set_ylim(-1.2, 6.2)
    axL.set_title("(A) Route 1: Framed submanifolds $\\pi_N(S^{N-q})$ & Cohomotopy AHSS",
                  fontsize=10.2, color=INK, fontweight="bold", pad=8)

    # AHSS grid sketch
    gx0, gy0 = 1.1, 2.1
    for r in range(6):
        axL.plot([gx0 + r * 1.15, gx0 + r * 1.15], [gy0, gy0 + 3.2], color="#d5cec4", lw=0.9)
    for q in range(4):
        axL.plot([gx0, gx0 + 5 * 1.15], [gy0 + q * 0.95, gy0 + q * 0.95], color="#d5cec4", lw=0.9)

    row_labels = [
        (0, r"$q=0:\ \pi_0^s = \mathbb{Z}$ (degree / signature)", BLUE),
        (1, r"$q=1:\ \pi_1^s = \mathbb{Z}/2$ (Hopf $\eta$)", MUTED),
        (2, r"$q=3:\ \pi_3^s = \mathbb{Z}/24$ (quat. $\nu$)", GREEN),
        (3, r"$q=2p-3:\ \alpha_1 \in \mathbb{Z}/p$", ACCENT),
    ]
    for q_idx, rlab, col in row_labels:
        y_pos = gy0 + q_idx * 0.95 + 0.35
        axL.text(gx0 + 5.95, y_pos, rlab, fontsize=7.6, color=col, va="center", fontweight="bold")
        for r_idx in range(5):
            axL.plot(gx0 + r_idx * 1.15 + 0.55, y_pos, "o", color=col, markersize=5, alpha=0.75)

    axL.text(3.9, 5.55, r"AHSS $E_2^{r,-q}(P_m) = H^r(P_m;\,\pi_q^s(S^0))$",
             ha="center", fontsize=8.8, color=INK, fontweight="bold")

    bR1 = FancyBboxPatch((0.3, -0.80), 9.5, 2.55, boxstyle="round,pad=0.08",
                         facecolor="#f3ece4", edgecolor=BLUE, lw=1.4)
    axL.add_patch(bR1)
    axL.text(5.05, 0.48,
             "• Theorem C.1 (Positive): Every framed submanifold $K^q \\subset \\mathbb{R}^N$ ($\\theta \\in \\pi_N(S^{N-q})$)\n"
             "  descends through Haar averaging to $[Y, S^{N-q}]$.\n"
             "• Theorem C.2 (Trap): Crossing Yang's $p$-torsion on $Y\\setminus V$ multiplies by $s$ ($p^k \\mid s$),\n"
             "  which annihilates pure torsion stems ($s\\cdot\\alpha_1 = 0$ for $q > 0$)!\n"
             "• Essential Role: Serre finiteness of $\\pi_{d+q}(S^d)$ ($q\\geq 1$, $d$ odd) kills nerve obstructions\n"
             "  up to ANY finite dimension $\\dim P_m$, defeating $\\dim(Y)=\\infty$!",
             ha="center", va="center", fontsize=7.5, color=INK)

    # --- Right: Cut-First Trap vs Edwards-Kirby Ambient Holonomy ---
    axR.set_xlim(-0.5, 10.5)
    axR.set_ylim(-1.2, 6.2)
    axR.set_title("(B) Route 2: Cut-first transversality trap vs Edwards–Kirby isotopy",
                  fontsize=10.2, color=INK, fontweight="bold", pad=8)

    # Top box: Cut-first trap
    bTrap = FancyBboxPatch((0.3, 2.65), 9.4, 2.9, boxstyle="round,pad=0.08",
                           facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.5)
    axR.add_patch(bTrap)
    axR.text(5.0, 5.15, "TRAP (Theorem D.1): Kirby–Siebenmann transversality BEFORE gluing",
             ha="center", fontsize=8.6, color=ACCENT, fontweight="bold")
    axR.text(5.0, 3.82,
             "Perturbing $F_0 \\leadsto \\widetilde{F}_0$ ($\\|\\widetilde{F}_0 - F_0\\|<\\delta$) gives an $8$-manifold $Q_0^8 = \\widetilde{F}_0^{-1}(0) \\subset \\mathbb{R}^N\\times\\mathbb{CP}^4$,\n"
             "but $(h_g\\times\\mathrm{id})(Q_0^8) \\neq Q_0^8$! Any cobordism $V_g^9 \\subset F_0^{-1}(B(0,2\\delta))\\times\\mathbb{CP}^4\\times I$\n"
             "spans full $H$-orbits of width $2D$ in $\\mathbb{R}^N$, rotating $\\widetilde{\\rho}_k$ all the way around $C_{p^k} \\subset S^{2M-1}$!",
             ha="center", va="center", fontsize=7.6, color=INK)

    # Bottom box: Edwards-Kirby Ambient-First Solution
    bEK = FancyBboxPatch((0.3, -0.80), 9.4, 3.05, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.6)
    axR.add_patch(bEK)
    axR.text(5.0, 1.82, "FIX (Theorem D.2): Keep cube $[-\\epsilon,\\epsilon]^N\\times\\mathbb{CP}^4$ FIRST + Edwards–Kirby (1971)",
             ha="center", fontsize=8.5, color=GREEN, fontweight="bold")
    axR.text(5.0, 0.42,
             "1. Fix $k$ first ($L^{2M-1}(p^k)$ and coset gap $\\Delta_k > 0$ fixed); choose $\\ell \\gg k$ so $\\beta_\\ell \\ll \\Delta_k$.\n"
             "2. On ambient $\\mathbb{R}^N$, $h_g h_{g'} h_{gg'}^{-1} \\in p^\\ell H$ moves points by $\\leq \\beta_\\ell$: Edwards–Kirby (1971)\n"
             "   gives a CANONICAL ambient topological isotopy $\\Psi_t$ of width $O(\\beta_\\ell) \\to 0$ on $S^{2M-1}$!\n"
             "3. Slice along the $N$ coordinate hyperplanes ONLY AFTER forming the reflection class!",
             ha="center", va="center", fontsize=7.6, color=INK)

    fig.suptitle(
        "Fig 2 — Head-to-head Sherlock findings: sphere homotopy in AHSS vs topological transversality order",
        fontsize=11.8, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig2_ahss_spheres_vs_cut_first_trap")


# ---------------------------------------------------------------------------
# Fig 3 — The Binghamton Two-Spectral-Sequence Synthesis
# ---------------------------------------------------------------------------

def draw_fig3():
    fig = plt.figure(figsize=(13.6, 6.2), facecolor=BG)
    ax = fig.add_subplot(111)
    _style(ax)
    ax.set_xlim(-0.5, 13.5)
    ax.set_ylim(-1.2, 6.0)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.06, top=0.86)

    # Center top: Fourier-Haar Bridge
    bBridge = FancyBboxPatch((3.3, 4.15), 6.9, 1.35, boxstyle="round,pad=0.08",
                             facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.7)
    ax.add_patch(bBridge)
    ax.text(6.75, 5.08, r"Two-Mode Fourier–Haar Bridge $\mathcal{F}_k = (F_0,\,\widetilde{\rho}_k) : Z^+ \to B^N \times S^{2M-1}$",
            ha="center", fontsize=9.5, color=INK, fontweight="bold")
    ax.text(6.75, 4.50, r"Free $\mathbb{Z}_p$ on $\mathbb{R}^N$ ($N\geq 6$): unit ball $Z^+$ never shrinks; $S^{2M-1} \to L^{2M-1}(p^k)$ is unbranched $C_{p^k}$-cover",
            ha="center", fontsize=8.0, color=INK)

    # Arrows down-left and down-right
    ax.annotate("", xy=(3.1, 3.45), xytext=(5.0, 4.10),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=2.0))
    ax.annotate("", xy=(10.4, 3.45), xytext=(8.5, 4.10),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=2.0))

    # Left: SS-1 (Microscopic Cech-MV Spectral Sequence on L^{2M-1}(p^k))
    bSS1 = FancyBboxPatch((0.2, 0.95), 6.0, 2.45, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    ax.add_patch(bSS1)
    ax.text(3.2, 3.05, "(SS-1) Microscopic Čech–MV Spectral Sequence",
            ha="center", fontsize=9.2, color=BLUE, fontweight="bold")
    ax.text(3.2, 2.00,
            "Cover $L^{2M-1}(p^k)$ by $s$ trivializing balls $U_1,\\ldots,U_s$:\n"
            r"$E_1^{a,b} = \bigoplus_{|\sigma|=a+1} L_b(\mathcal{A}_{\mathbf{G}}(T_{U_\sigma})) \Longrightarrow L_{b-a}(\mathcal{A}_{\mathbf{G}}(T_k))$" + "\n"
            "• Over each $U_\\sigma$, $p^k$ disjoint sheets give $\\nu_k = p^k\\mathrm{id} - \\tau_k = 0$ on $E_1$ & $E_\\infty$!\n"
            "• Length-$s$ filtration forces $\\nu_k^s = 0 \\Longrightarrow \\prod_{r=0}^{k-1}\\Phi_{p^{a-r}}(1) = p^k \\mid \\sigma$!",
            ha="center", va="center", fontsize=7.7, color=INK)

    # Right: SS-2 (Macroscopic Cube Excision / Gysin Collapse + 4x2 Reflection)
    bSS2 = FancyBboxPatch((7.3, 0.95), 6.0, 2.45, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.6)
    ax.add_patch(bSS2)
    ax.text(10.3, 3.05, "(SS-2) Macroscopic Cube Gysin Collapse + $4\\times 2$ $\\iota$",
            ha="center", fontsize=9.2, color=GREEN, fontweight="bold")
    ax.text(10.3, 2.00,
            "On $[-\\epsilon,\\epsilon]^N \\times \\mathbb{CP}^4$ with Karoubi-free reflection $\\widetilde{\\mathfrak{d}}$:\n"
            "• Explicit $4\\times 2$ free-module Lagrangian $\\iota$ cancels $(1-E)$ sheets;\n"
            "• $N$-fold equatorial excision collapses $H_N(B^N,\\partial B^N; L_4) \\cong L_4$;\n"
            "• Positive scalar $q_i^{-1} > 0$ preserves real signs $\\Longrightarrow \\sigma = +2$!",
            ha="center", va="center", fontsize=7.7, color=INK)

    # Converging arrows to bottom contradiction box
    ax.annotate("", xy=(5.5, 0.35), xytext=(3.5, 0.90),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))
    ax.annotate("", xy=(8.0, 0.35), xytext=(10.0, 0.90),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=2.0))

    bCon = FancyBboxPatch((2.6, -0.95), 8.3, 1.25, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.8)
    ax.add_patch(bCon)
    ax.text(6.75, -0.32,
            "ARITHMETIC COLLISION ON ONE LENS SPACE $L^{2M-1}(p^k)$:\n"
            "Odd primes $p \\geq 3$ ($k=1$): $p \\mid 2$ (impossible!)     |     "
            "Even prime $p = 2$ ($k=2$): $4 \\mid 2$ (impossible!)",
            ha="center", va="center", fontsize=8.6, color=ACCENT, fontweight="bold")

    fig.suptitle(
        "Fig 3 — Binghamton two-spectral-sequence architecture excluding free $\\mathbb{Z}_p$-actions on $\\mathbb{R}^N$ ($N\\geq 6$)",
        fontsize=12.0, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig3_edwards_kirby_cech_spectral_crux")


def main():
    draw_fig1()
    draw_fig2()
    draw_fig3()


if __name__ == "__main__":
    main()
