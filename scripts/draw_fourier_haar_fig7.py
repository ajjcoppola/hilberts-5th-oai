#!/usr/bin/env python3
"""Render Fig 7 for the Fourier-Haar Geometric Research Note (PNG + SVG).

Outputs:
  docs/figures/pardon_blend/fig7_fourier_haar_and_4manifold_trap.{png,svg}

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

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "pardon_blend"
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


def main():
    fig, axes = plt.subplots(1, 3, figsize=(15.0, 6.2), facecolor=BG)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.10, top=0.83, wspace=0.12)

    # ------------------------------------------------------------------
    # Panel A: Multi-Mode Fourier-Haar Map (F_0, F_{chi_k}/||F_{chi_k}||)
    # ------------------------------------------------------------------
    ax = axes[0]
    _style(ax)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.7, 2.6)
    ax.set_title("(A) Multi-mode Fourier–Haar map $\\mathcal{F}_k$", fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Source region Z^+ subset R^n (free of Fix(p^{k-1}H))
    src = FancyBboxPatch((-2.25, 0.45), 4.5, 1.65, boxstyle="round,pad=0.08",
                         facecolor="#f0ebe3", edgecolor=INK, lw=1.4)
    ax.add_patch(src)
    ax.text(0, 1.82, r"$Z^+ \subset \mathbb{R}^n \setminus \mathrm{Fix}(p^{k-1}H)$",
            ha="center", fontsize=8.8, color=INK, fontweight="bold")

    # 3 coset clusters inside Z^+ with smooth bump on coset 0
    coset_centers = [(-1.25, 1.05, BLUE, "coset $0$"), (0.0, 1.05, GREEN, "coset $1$"), (1.25, 1.05, GOLD, "coset $2$")]
    bump = Circle((-1.25, 1.05), 0.52, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.3, ls="--")
    ax.add_patch(bump)
    ax.text(-1.25, 1.63, r"bump $\Phi$", ha="center", fontsize=7.5, color=BLUE)
    for cx, cy, col, lab in coset_centers:
        for a in range(5):
            ang = 2 * np.pi * a / 5.0
            ax.plot(cx + 0.18 * np.cos(ang), cy + 0.15 * np.sin(ang), "o", color=col, markersize=4)
        ax.text(cx, cy - 0.38, lab, ha="center", fontsize=7.5, color=col, fontweight="bold")

    # Two arrows down to Mode 0 (B^n) and Mode chi_k (S^{2M-1} -> L^{2M-1}(p^k))
    ax.annotate("", xy=(-1.25, -0.35), xytext=(-0.85, 0.42),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.6))
    ax.annotate("", xy=(1.25, -0.35), xytext=(0.85, 0.42),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.6))

    # Left target: B^n (Mode 0)
    b0 = Circle((-1.25, -1.25), 0.82, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    ax.add_patch(b0)
    ax.text(-1.25, -1.05, "Mode $0$:\n$F_0(x)$", ha="center", va="center", fontsize=8.5, color=INK, fontweight="bold")
    ax.text(-1.25, -1.58, r"$\deg = 1$ on $B^n$", ha="center", fontsize=7.6, color=BLUE)

    # Right target: S^{2M-1} -> L^{2M-1}(p^k) (Mode chi_k)
    bk = Circle((1.25, -1.25), 0.82, facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    ax.add_patch(bk)
    ax.text(1.25, -1.05, r"Mode $\chi_k$:" + "\n" + r"$F_{\chi_k}/\|F_{\chi_k}\|$",
            ha="center", va="center", fontsize=8.2, color=INK, fontweight="bold")
    ax.text(1.25, -1.58, r"free $C_{p^k}$ on $S^{2M-1}$", ha="center", fontsize=7.4, color=ACCENT)

    ax.text(0, -2.42,
            "Single lens space $L^{2M-1}(p^k)$ gives $\\prod_{r=0}^{k-1}\\Phi_{p^{a-r}}(1) = p^k \\mid \\sigma$!",
            ha="center", fontsize=7.9, color=INK, fontweight="bold")

    # ------------------------------------------------------------------
    # Panel B: Smooth 4-Manifold Counterexample to Naive Higher-Dim Pardon
    # ------------------------------------------------------------------
    ax = axes[1]
    _style(ax)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.7, 2.6)
    ax.set_title("(B) Why Pardon Step 5 fails in dim $\\geq 4$ without excising $\\mathrm{Fix}$",
                 fontsize=10.2, color=INK, fontweight="bold", pad=8)

    # Central CP^2 body
    cp2 = Ellipse((0, 0.55), 2.5, 1.65, facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.8)
    ax.add_patch(cp2)
    ax.text(0, 0.85, r"$\mathbb{CP}^2$: $[z_0:\zeta_p z_1:\zeta_p^2 z_2]$",
            ha="center", fontsize=8.5, color=INK, fontweight="bold")
    ax.text(0, 0.42, r"$H_2(\Sigma^4)^{C_p} = \langle +1 \rangle$ ($\sigma=1 \notin p\mathbb{Z}$!)",
            ha="center", fontsize=8.0, color=GREEN, fontweight="bold")

    # 3 isolated fixed points on CP^2
    for fx, fy, flab in [(-0.75, 0.02, "$m_0$"), (0.0, -0.08, "$m_1$"), (0.75, 0.02, "$m_2$")]:
        ax.plot(fx, fy, "*", color=ACCENT, markersize=10)
        ax.text(fx, fy + 0.18, flab, ha="center", fontsize=7.5, color=ACCENT, fontweight="bold")

    # p = 3 attached S^1 x S^3 handles permuted by C_p
    for ang_deg, hlab in [(145, "handle $0$"), (90, "handle $1$"), (35, "handle $2$")]:
        rad = np.deg2rad(ang_deg)
        hx, hy = 1.65 * np.cos(rad), 0.55 + 1.35 * np.sin(rad)
        hnd = Circle((hx, hy), 0.34, facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.5)
        ax.add_patch(hnd)
        ax.text(hx, hy, "$S^1\\!\\times\\!S^3$", ha="center", va="center", fontsize=6.8, color=INK)

    ax.text(0, 2.28, r"$\Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1\times S^3)^{\# p}$ ($C_p$ nontrivial on $H^1$!)",
            ha="center", fontsize=8.5, color=INK)

    boxB = FancyBboxPatch((-2.3, -2.45), 4.6, 1.85, boxstyle="round,pad=0.08",
                          facecolor="#f3ece4", edgecolor=ACCENT, lw=1.2)
    ax.add_patch(boxB)
    ax.text(0, -1.52,
            "Even for a SMOOTH $C_p$-action on a closed $4$-manifold:\n"
            "• $C_p$ acts nontrivially on $H^1(\\Sigma^4;\\mathbb{Z})$,\n"
            "• $H_2(\\Sigma^4;\\mathbb{Z})^{C_p}$ has unimodular form $\\langle+1\\rangle$ ($\\sigma=1$),\n"
            "• 3 isolated fixed points balance Atiyah–Singer ($-\\sum\\cot\\cdot\\cot = 1$)!\n"
            "Lesson: excising $\\mathrm{Fix}(p^{k-1}H)$ (Panel A) is geometrically mandatory.",
            ha="center", va="center", fontsize=7.6, color=INK)

    # ------------------------------------------------------------------
    # Panel C: Karoubi-Free Reflection & 4x2 Free-Module Lagrangian iota
    # ------------------------------------------------------------------
    ax = axes[2]
    _style(ax)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.7, 2.6)
    ax.set_title("(C) Karoubi-free reflection & $4\\times 2$ Lagrangian $\\iota$",
                 fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Top box: Replacement formula
    bTop = FancyBboxPatch((-2.25, 1.05), 4.5, 1.15, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.5)
    ax.add_patch(bTop)
    ax.text(0, 1.82, "No Karoubi completion / no Balmer–Schlichting:",
            ha="center", fontsize=8.5, color=BLUE, fontweight="bold")
    ax.text(0, 1.35, r"$\widetilde{\mathfrak{d}} = [\mathcal{C},\,\Phi/2] + [\mathcal{C},\,\Phi_{\mathrm{refl}}/2]$"
            "\non free module $\\mathcal{C} = C_*(Y_i;\\mathbb{Q})\\otimes\\mathbb{Q}[G_i]$",
            ha="center", fontsize=8.0, color=INK)

    # Middle box: Explicit 4x2 block matrix iota
    bMid = FancyBboxPatch((-2.25, -0.95), 4.5, 1.75, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.5)
    ax.add_patch(bMid)
    ax.text(0, 0.48, r"Explicit free-module Lagrangian $\iota : \mathcal{C}\oplus C \to \mathcal{C}^2\oplus C^2$:",
            ha="center", fontsize=8.1, color=GREEN, fontweight="bold")
    ax.text(0, -0.28,
            "Rows: $[\\,z,\\ (1-vu)z + vw,\\ uz,\\ w\\,]^T$\n"
            "• $(1-vu)z$ cancels $+\\Phi|_{1-E}$ against $-\\Phi|_{1-E}$,\n"
            "• $uz, w$ match $-q_i^{-1}\\widehat{\\phi} \\oplus -q_i^{-1}\\widehat{\\phi}$ ($\\sigma = +1 + 1 = +2$).",
            ha="center", va="center", fontsize=7.7, color=INK)

    # Bottom box: Arithmetic contradiction for ALL primes including p=2
    bBot = FancyBboxPatch((-2.25, -2.45), 4.5, 1.2, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.4)
    ax.add_patch(bBot)
    ax.text(0, -1.85,
            "Contradiction $p^k \\mid 2$ on one lens space $L^{2M-1}(p^k)$:\n"
            "• Odd $p \\geq 3$: take $k=1 \\Rightarrow p \\mid 2$ (impossible!)\n"
            "• Even $p = 2$: take $k=2 \\Rightarrow 4 \\mid 2$ (impossible!)",
            ha="center", va="center", fontsize=7.9, color=INK)

    fig.suptitle(
        "Fig 7 — New geometric crux note results: Fourier–Haar lens modes, 4D fixed-point obstruction, and Karoubi-free reflection",
        fontsize=11.8, color=INK, fontweight="bold", y=0.96,
    )

    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / "fig7_fourier_haar_and_4manifold_trap.png"
    svg = OUT / "fig7_fourier_haar_and_4manifold_trap.svg"
    fig.savefig(png, dpi=180, facecolor=BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png}")
    print(f"wrote {svg}")


if __name__ == "__main__":
    main()
