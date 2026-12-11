#!/usr/bin/env python3
"""Programmatic geometric whiteboard figures for subprojects/geom-free-hs-gt6.

Replaces the mathematically flawed AI-generated JPGs from cursor/free-hs-gt6-figures-arxiv-9d15
with verified, crisp 300-DPI PNG + SVG geometric diagrams.

Depth 1:
  - fig1_covering_tower_inverse_limit
  - fig2_pullback_lens_sheets
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"

WB_BG = "#fcfbf7"
CARD_BG = "#ffffff"
GRID_COL = "#ede8dc"
INK = "#1d232a"
MUTED = "#55606d"
BLUE = "#1d4e89"
RED = "#a62626"
GREEN = "#1f6f50"
GOLD = "#9c6b19"
PURPLE = "#5b3e85"

TINT_BLUE = "#eaf2fb"
TINT_RED = "#fbeaea"
TINT_GREEN = "#e8f5ee"
TINT_GOLD = "#fdf5e2"
TINT_PURPLE = "#f1ecf9"


def _canvas(figsize=(15.6, 8.4)):
    fig, ax = plt.subplots(figsize=figsize, facecolor=WB_BG)
    ax.set_facecolor(WB_BG)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 8.8)
    ax.axis("off")
    fig.subplots_adjust(left=0.015, right=0.985, bottom=0.02, top=0.97)
    for gx in np.arange(0.4, 15.8, 0.4):
        ax.plot([gx, gx], [0.15, 8.65], color=GRID_COL, lw=0.35, zorder=0)
    for gy in np.arange(0.2, 8.7, 0.4):
        ax.plot([0.2, 15.8], [gy, gy], color=GRID_COL, lw=0.35, zorder=0)
    frame = FancyBboxPatch(
        (0.12, 0.10), 15.76, 8.60,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="none", edgecolor="#cbbba0", lw=2.2, zorder=1,
    )
    ax.add_patch(frame)
    return fig, ax


def _card(ax, x, y, w, h, fc=CARD_BG, ec=BLUE, lw=1.8, z=2):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.05,rounding_size=0.12",
        facecolor=fc, edgecolor=ec, lw=lw, zorder=z,
    )
    ax.add_patch(p)
    return p


def _arrow(ax, p1, p2, color=INK, lw=2.0, rad=0.0, mutation=15, z=5, ls="-"):
    arr = FancyArrowPatch(
        p1, p2,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=0.45,head_width=0.28",
        mutation_scale=mutation,
        lw=lw, linestyle=ls, color=color, zorder=z,
    )
    ax.add_patch(arr)
    return arr


def _save(fig, stem: str):
    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{stem}.png"
    svg = OUT / f"{stem}.svg"
    fig.savefig(png, dpi=300, facecolor=fig.get_facecolor(), bbox_inches="tight")
    fig.savefig(svg, facecolor=fig.get_facecolor(), bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png.name} + {svg.name}")


def fig1_covering_tower_inverse_limit():
    """Corrected covering tower + inverse limit slice (fixes 9d15 covering-tower.jpg)."""
    fig, ax = _canvas()
    ax.text(
        8.0, 8.42,
        r"Fig. 1  —  Free $\mathbb{Z}_p$-Covering Tower, Inverse-Limit Slice $s_\infty$, and Yang's $N{+}2 \leq N$ Wall",
        ha="center", va="top", fontsize=13.0, color=INK, fontweight="bold", zorder=6,
    )

    # Panel A: Inverse-limit covering tower
    _card(ax, 0.35, 0.45, 5.15, 7.55, fc=TINT_BLUE, ec=BLUE)
    ax.text(2.92, 7.72, r"A. Inverse Limit of $p^k$-Sheeted Covers", ha="center",
            fontsize=10.8, color=BLUE, fontweight="bold", zorder=6)
    ax.text(2.92, 7.28, r"$M^N = \lim_{\leftarrow}\, E_k$   (topological $N$-manifold)",
            ha="center", fontsize=9.5, color=MUTED, zorder=6)

    boxes = [
        (6.45, r"$E_0 = M^N$  (Cantor fiber $\mathbb{Z}_p$)", GREEN),
        (5.25, r"$E_k = M^N / (p^k \mathbb{Z}_p)$   ($p^k$ sheets)", BLUE),
        (4.05, r"$E_2 = M^N / (p^2 \mathbb{Z}_p)$   ($p^2$ sheets)", BLUE),
        (2.85, r"$E_1 = M^N / (p \mathbb{Z}_p)$   ($p$ sheets)", BLUE),
        (1.45, r"$Y = M^N / \mathbb{Z}_p$   (orbit space)", RED),
    ]
    for y, lbl, col in boxes:
        _card(ax, 0.65, y - 0.34, 4.55, 0.68, fc=CARD_BG, ec=col, lw=1.6)
        ax.text(2.92, y, lbl, ha="center", va="center", fontsize=9.8, color=col, zorder=6)

    # Downward covering maps
    _arrow(ax, (2.35, 6.10), (2.35, 5.60), color=BLUE, lw=1.7, ls="--")
    ax.text(1.65, 5.85, r"$q_k$", fontsize=9.5, color=BLUE, zorder=6)
    _arrow(ax, (2.35, 4.90), (2.35, 4.40), color=BLUE, lw=1.7, ls="--")
    ax.text(1.55, 4.65, r"$p^{k-2}:1$", fontsize=8.8, color=MUTED, zorder=6)
    _arrow(ax, (2.35, 3.70), (2.35, 3.20), color=BLUE, lw=1.7)
    ax.text(1.60, 3.45, r"$p:1$", fontsize=9.2, color=BLUE, zorder=6)
    _arrow(ax, (2.35, 2.50), (2.35, 1.80), color=RED, lw=1.8)
    ax.text(1.60, 2.15, r"$p:1$", fontsize=9.2, color=RED, zorder=6)

    # Upward coherent sections (hypothetical under 1-LC)
    _arrow(ax, (3.65, 1.80), (3.65, 2.50), color=GOLD, lw=1.8, rad=-0.25)
    ax.text(4.35, 2.15, r"$s_1$", fontsize=9.5, color=GOLD, fontweight="bold", zorder=6)
    _arrow(ax, (3.65, 3.20), (3.65, 3.70), color=GOLD, lw=1.8, rad=-0.25)
    ax.text(4.35, 3.45, r"$s_2$", fontsize=9.5, color=GOLD, fontweight="bold", zorder=6)
    _arrow(ax, (3.65, 4.40), (3.65, 4.90), color=GOLD, lw=1.8, rad=-0.25, ls="--")
    ax.text(4.35, 4.65, r"$s_k$", fontsize=9.5, color=GOLD, fontweight="bold", zorder=6)
    _arrow(ax, (3.65, 5.60), (3.65, 6.10), color=GREEN, lw=2.0, rad=-0.25)
    ax.text(4.55, 5.85, r"$s_\infty$", fontsize=10.5, color=GREEN, fontweight="bold", zorder=6)

    ax.text(2.92, 0.72, r"Every $r_k : E_k \to Y$ is an unbranched regular $C_{p^k}$-cover.",
            ha="center", fontsize=8.8, color=INK, zorder=6)

    # Panel B: Closed Euclidean N-chart slice (CORRECTED from 9d15!)
    _card(ax, 5.75, 0.45, 4.85, 7.55, fc=TINT_GOLD, ec=GOLD)
    ax.text(8.17, 7.72, r"B. Closed Slice into $\mathbb{R}^N \subset M^N$", ha="center",
            fontsize=10.8, color=GOLD, fontweight="bold", zorder=6)
    ax.text(8.17, 7.28, r"(Fixes 9d15 bug: chart is $\mathbb{R}^N$, NOT $\mathbb{R}^{N+2}$!)",
            ha="center", fontsize=8.8, color=RED, zorder=6)

    # Euclidean chart box
    _card(ax, 6.10, 4.35, 4.15, 2.55, fc=CARD_BG, ec=GREEN, lw=1.8)
    ax.text(8.17, 6.62, r"Open Euclidean chart $\mathbb{R}^N \subset M^N$",
            ha="center", fontsize=9.8, color=GREEN, fontweight="bold", zorder=6)
    # Cantor stack of copies of U inside R^N
    for dy, alpha, lbl in [(0.55, 0.25, ""), (0.25, 0.35, ""), (-0.05, 0.95, r"$s_\infty(U)$"), (-0.35, 0.35, ""), (-0.65, 0.25, "")]:
        el = Ellipse((8.17, 5.45 + dy), 3.1, 0.42, facecolor=TINT_RED if lbl else TINT_BLUE,
                     edgecolor=RED if lbl else BLUE, lw=2.0 if lbl else 1.0, alpha=alpha, zorder=4)
        ax.add_patch(el)
        if lbl:
            ax.text(8.17, 5.45 + dy, lbl, ha="center", va="center", fontsize=9.8, color=RED, fontweight="bold", zorder=6)
    ax.text(8.17, 4.52, r"$q^{-1}(U) \cong U \times \mathbb{Z}_p \subset \mathbb{R}^N$",
            ha="center", fontsize=9.5, color=INK, zorder=6)

    # Orbit patch U below
    _card(ax, 6.65, 2.15, 3.05, 1.25, fc=CARD_BG, ec=RED, lw=1.8)
    ax.text(8.17, 2.98, r"Open patch $U \subset Y$", ha="center", fontsize=10.0, color=RED, fontweight="bold", zorder=6)
    ax.text(8.17, 2.48, r"if $\pi_1(U) \to \pi_1(V)$ is trivial", ha="center", fontsize=8.8, color=MUTED, zorder=6)

    _arrow(ax, (8.17, 3.45), (8.17, 4.30), color=GREEN, lw=2.2)
    ax.text(9.35, 3.88, r"$s_\infty = \lim_{\leftarrow} s_k$", ha="center", fontsize=9.8, color=GREEN, fontweight="bold", zorder=6)

    ax.text(8.17, 1.55, r"Closed embedding $s_\infty : U \hookrightarrow \mathbb{R}^N$",
            ha="center", fontsize=9.8, color=INK, fontweight="bold", zorder=6)
    ax.text(8.17, 1.00, r"$\Rightarrow\ \dim_{\mathbb{Z}}(U) \leq \dim_{\mathbb{Z}}(\mathbb{R}^N) = N$",
            ha="center", fontsize=10.8, color=GREEN, fontweight="bold", zorder=6)

    # Panel C: Contradiction + Menger Sharpness
    _card(ax, 10.85, 4.45, 4.80, 3.55, fc=TINT_RED, ec=RED)
    ax.text(13.25, 7.72, r"C. Yang's $N{+}2$ Contradiction", ha="center",
            fontsize=10.8, color=RED, fontweight="bold", zorder=6)
    ax.text(13.25, 6.95, r"Yang (1960):  $\dim_{\mathbb{Z}}(U) = N + 2$",
            ha="center", fontsize=11.0, color=RED, fontweight="bold", zorder=6)
    ax.text(13.25, 6.25, r"Slice bound:  $\dim_{\mathbb{Z}}(U) \leq N$",
            ha="center", fontsize=10.5, color=GREEN, fontweight="bold", zorder=6)
    ax.text(13.25, 5.50, r"$N + 2 \leq N\ \Rightarrow\ \bot$",
            ha="center", fontsize=13.0, color=RED, fontweight="bold", zorder=6)
    ax.text(13.25, 4.80, r"$\therefore\ Y = M^N/\mathbb{Z}_p$ is nowhere $1$-LC",
            ha="center", fontsize=10.0, color=INK, fontweight="bold", zorder=6)

    _card(ax, 10.85, 0.45, 4.80, 3.70, fc=TINT_PURPLE, ec=PURPLE)
    ax.text(13.25, 3.85, r"D. Why Covering Towers Alone Stop Here", ha="center",
            fontsize=10.5, color=PURPLE, fontweight="bold", zorder=6)
    ax.text(13.25, 3.15, r"1. Menger $\mu^N$ ($N \geq 6$) is $LC^{N-1}$",
            ha="center", fontsize=9.5, color=INK, zorder=6)
    ax.text(13.25, 2.65, r"and admits free $\mathbb{Z}_p$ ($\dim_{\mathbb{Z}} \mu^N/\mathbb{Z}_p = N{+}2$).",
            ha="center", fontsize=8.8, color=MUTED, zorder=6)
    ax.text(13.25, 2.00, r"2. Raymond $clc^1_{\mathbb{F}_p}$ shrinks $U_k \to \{y_0\}$.",
            ha="center", fontsize=9.5, color=INK, zorder=6)
    ax.text(13.25, 1.30, r"Missing ingredient: local degree-$N$",
            ha="center", fontsize=9.5, color=PURPLE, fontweight="bold", zorder=6)
    ax.text(13.25, 0.80, r"Poincaré duality $\Rightarrow$ Part II (Signature).",
            ha="center", fontsize=9.8, color=PURPLE, fontweight="bold", zorder=6)

    _save(fig, "fig1_covering_tower_inverse_limit")


def fig2_pullback_lens_sheets():
    """Classifying pullback square S^{2M-1} -> L^{2M-1}(p^k) and rigid ball cover (fixes 9d15 lens-filtration.jpg)."""
    fig, ax = _canvas()
    ax.text(
        8.0, 8.42,
        r"Fig. 2  —  Pullback Covering Classification: Exporting Wild $Z^+/H$ onto Smooth $L^{2M-1}(p^k)$",
        ha="center", va="top", fontsize=12.8, color=INK, fontweight="bold", zorder=6,
    )

    # Top Left: Pullback Square of Principal C_{p^k}-Covers
    _card(ax, 0.35, 4.15, 7.55, 3.85, fc=TINT_BLUE, ec=BLUE)
    ax.text(4.12, 7.72, r"A. Strict Pullback Square of $p^k$-Sheeted Principal Covers",
            ha="center", fontsize=10.8, color=BLUE, fontweight="bold", zorder=6)

    # 4 nodes of pullback square
    _card(ax, 0.70, 6.20, 2.85, 0.95, fc=CARD_BG, ec=GREEN, lw=1.7)
    ax.text(2.12, 6.78, r"$Z^+ / (p^k H)$", ha="center", fontsize=11.0, color=GREEN, fontweight="bold", zorder=6)
    ax.text(2.12, 6.40, r"($p^k$ cosets in chart)", ha="center", fontsize=8.5, color=MUTED, zorder=6)

    _card(ax, 4.75, 6.20, 2.85, 0.95, fc=CARD_BG, ec=BLUE, lw=1.7)
    ax.text(6.17, 6.78, r"$S^{2M-1} \subset \mathbb{C}^M$", ha="center", fontsize=11.0, color=BLUE, fontweight="bold", zorder=6)
    ax.text(6.17, 6.40, r"free rotation $z \mapsto e^{2\pi i/p^k} z$", ha="center", fontsize=8.3, color=MUTED, zorder=6)

    _card(ax, 0.70, 4.50, 2.85, 0.95, fc=CARD_BG, ec=RED, lw=1.7)
    ax.text(2.12, 5.08, r"$Z^+ / H \subset Y$", ha="center", fontsize=11.0, color=RED, fontweight="bold", zorder=6)
    ax.text(2.12, 4.70, r"(wild, nowhere $1$-LC)", ha="center", fontsize=8.5, color=MUTED, zorder=6)

    _card(ax, 4.75, 4.50, 2.85, 0.95, fc=CARD_BG, ec=PURPLE, lw=1.7)
    ax.text(6.17, 5.08, r"$L^{2M-1}(p^k)$", ha="center", fontsize=11.0, color=PURPLE, fontweight="bold", zorder=6)
    ax.text(6.17, 4.70, r"smooth compact $(2M{-}1)$-mfld", ha="center", fontsize=8.3, color=MUTED, zorder=6)

    # Arrows of square
    _arrow(ax, (3.60, 6.67), (4.70, 6.67), color=BLUE, lw=2.0)
    ax.text(4.15, 6.95, r"$\widetilde{\rho}_k$", ha="center", fontsize=10.5, color=BLUE, fontweight="bold", zorder=6)
    _arrow(ax, (3.60, 4.97), (4.70, 4.97), color=PURPLE, lw=2.0)
    ax.text(4.15, 5.25, r"$\bar{\rho}_k$", ha="center", fontsize=10.5, color=PURPLE, fontweight="bold", zorder=6)
    _arrow(ax, (2.12, 6.15), (2.12, 5.50), color=GREEN, lw=1.9)
    ax.text(1.45, 5.82, r"$C_{p^k}$", ha="center", fontsize=9.5, color=GREEN, fontweight="bold", zorder=6)
    _arrow(ax, (6.17, 6.15), (6.17, 5.50), color=BLUE, lw=1.9)
    ax.text(6.85, 5.82, r"$C_{p^k}$", ha="center", fontsize=9.5, color=BLUE, fontweight="bold", zorder=6)

    # Pullback corner symbol inside inner top-left corner of square
    ax.plot([2.55, 2.85, 2.85], [5.85, 5.85, 6.12], color=INK, lw=1.4, zorder=6)

    # Top Right: Rigid Ball Cover on Base vs Disjoint Sheets Upstairs
    _card(ax, 8.15, 4.15, 7.50, 3.85, fc=TINT_GREEN, ec=GREEN)
    ax.text(11.90, 7.72, r"B. Why Smooth $L^{2M-1}(p^k)$ Rescues Excision",
            ha="center", fontsize=10.8, color=GREEN, fontweight="bold", zorder=6)
    ax.text(11.90, 7.30, r"(Fixes 9d15 bug: $C_{p^k}$ acts on $S^{2M-1}$ upstairs, NOT on base $L$!)",
            ha="center", fontsize=8.7, color=RED, zorder=6)

    # Upstairs S^{2M-1}: p^k disjoint caps over U_alpha
    _card(ax, 8.45, 5.85, 6.90, 1.25, fc=CARD_BG, ec=BLUE, lw=1.5)
    ax.text(10.05, 6.80, r"Upstairs in $S^{2M-1}$:", ha="left", fontsize=9.2, color=BLUE, fontweight="bold", zorder=6)
    cap_xs = [9.2, 10.6, 12.0, 13.7]
    cap_lbls = [r"$U_\alpha^{(0)}$", r"$g U_\alpha^{(0)}$", r"$g^2 U_\alpha^{(0)}$", r"$g^{p^k-1} U_\alpha^{(0)}$"]
    for cx, cl in zip(cap_xs, cap_lbls):
        c = Circle((cx, 6.32), 0.34, facecolor=TINT_BLUE, edgecolor=BLUE, lw=1.6, zorder=5)
        ax.add_patch(c)
        ax.text(cx, 6.32, cl, ha="center", va="center", fontsize=8.0, color=INK, zorder=6)
    ax.text(12.85, 6.32, r"$\cdots$", ha="center", va="center", fontsize=12, color=MUTED, zorder=6)
    ax.text(14.70, 6.32, r"gap $\Delta > 0$", ha="center", va="center", fontsize=8.8, color=RED, fontweight="bold", zorder=6)

    # Downstairs L^{2M-1}(p^k): finite cover by s geodesic balls
    _card(ax, 8.45, 4.35, 6.90, 1.15, fc=CARD_BG, ec=PURPLE, lw=1.5)
    ax.text(8.65, 5.20, r"Downstairs $L^{2M-1}(p^k) = U_1 \cup \cdots \cup U_s$:",
            ha="left", fontsize=9.2, color=PURPLE, fontweight="bold", zorder=6)
    for i, (cx, col, lbl) in enumerate([
        (9.35, BLUE, r"$U_1$"), (10.35, GREEN, r"$U_2$"),
        (11.35, GOLD, r"$U_3$"), (12.65, PURPLE, r"$\cdots$"), (13.95, RED, r"$U_s$")
    ]):
        c = Circle((cx, 4.75), 0.36, facecolor=WB_BG, edgecolor=col, lw=1.7, alpha=0.9, zorder=5)
        ax.add_patch(c)
        ax.text(cx, 4.75, lbl, ha="center", va="center", fontsize=9.0, color=col, fontweight="bold", zorder=6)

    _arrow(ax, (11.90, 5.82), (11.90, 5.52), color=INK, lw=1.7)

    # Bottom Full-Width: Fourier-Haar formula + Minimal k table
    _card(ax, 0.35, 0.45, 15.30, 3.40, fc=TINT_GOLD, ec=GOLD)
    ax.text(8.00, 3.55, r"C. Explicit Geometric Construction of the Classifying Map (Two-Mode Fourier--Haar)",
            ha="center", fontsize=10.8, color=GOLD, fontweight="bold", zorder=6)

    _card(ax, 0.65, 0.75, 9.25, 2.50, fc=CARD_BG, ec=GOLD, lw=1.5)
    ax.text(5.27, 2.88, r"$\mathcal{F}_k(x) = \left( F_0(x),\; \dfrac{F_{\chi_k}(x)}{\|F_{\chi_k}(x)\|} \right) : Z^+ \longrightarrow \overline{B(0,\rho_+)} \times S^{2M-1}$",
            ha="center", fontsize=11.0, color=INK, zorder=6)
    ax.text(5.27, 2.08, r"Mode 0 (Macroscopic):  $F_0(x) = \int_H h x\, d\mu_H(h)$  $\Rightarrow$  Brouwer degree $1$ on $S^N$ (persists at every scale!)",
            ha="center", fontsize=9.0, color=GREEN, zorder=6)
    ax.text(5.27, 1.48, r"Mode $\chi_k$ (Microscopic):  $F_{\chi_k}(x) = \int_H \overline{\chi_k(h)}\,\Phi(hx)\, d\mu_H(h) \neq 0$  $\Rightarrow$  free $C_{p^k}$-phase $\widetilde{\rho}_k$",
            ha="center", fontsize=9.0, color=BLUE, zorder=6)
    ax.text(5.27, 0.96, r"Because $H$ acts freely, the $p^k$ cosets $(a + p^k H)x$ are disjoint $\Rightarrow$ finite bumps $\Phi$ separate them.",
            ha="center", fontsize=8.6, color=MUTED, zorder=6)

    _card(ax, 10.15, 0.75, 5.20, 2.50, fc=CARD_BG, ec=RED, lw=1.5)
    ax.text(12.75, 2.92, r"Minimal Exponent $k$ (Target Collision)",
            ha="center", fontsize=9.8, color=RED, fontweight="bold", zorder=6)
    ax.text(12.75, 2.35, r"Odd prime $p \geq 3$:  $k = 1$, $L^{2M-1}(p)$",
            ha="center", fontsize=9.3, color=INK, zorder=6)
    ax.text(12.75, 1.92, r"$\Rightarrow\ p \mid 2$  (impossible)",
            ha="center", fontsize=9.3, color=RED, zorder=6)
    ax.text(12.75, 1.42, r"Prime $p = 2$:  $k = 2$, $L^{2M-1}(4)$",
            ha="center", fontsize=9.3, color=INK, zorder=6)
    ax.text(12.75, 0.98, r"$\Rightarrow\ 4 \mid 2$  (impossible; $k=1$ gives $2\mid 2$!)",
            ha="center", fontsize=9.0, color=RED, zorder=6)

    _save(fig, "fig2_pullback_lens_sheets")


def fig3_sheet_peeling_transfer():
    """Depth 2 figure: Smooth Hirzebruch multiplicativity vs. Iterated Sheet-Peeling (nu_k^s = 0)."""
    fig, ax = _canvas()
    ax.text(
        8.0, 8.42,
        r"Fig. 3  —  Geometrizing Nilpotence ($\nu_k^s = 0$): Covering Transfer & Iterated Sheet-Peeling",
        ha="center", va="top", fontsize=12.8, color=INK, fontweight="bold", zorder=6,
    )

    # Panel A (Top Left): Smooth Ideal
    _card(ax, 0.35, 4.55, 7.55, 3.45, fc=TINT_GREEN, ec=GREEN)
    ax.text(4.12, 7.72, r"A. Smooth Ideal: Genuine Free $C_{p^k}$-Cover (No Nilpotence!)",
            ha="center", fontsize=10.5, color=GREEN, fontweight="bold", zorder=6)
    _card(ax, 0.70, 6.20, 2.95, 1.05, fc=CARD_BG, ec=BLUE, lw=1.6)
    ax.text(2.17, 6.85, r"Closed $\widetilde{X}^4$ (upstairs)", ha="center", fontsize=9.8, color=BLUE, fontweight="bold", zorder=6)
    ax.text(2.17, 6.45, r"free $C_{p^k}$-action", ha="center", fontsize=8.8, color=MUTED, zorder=6)
    _card(ax, 4.65, 6.20, 2.95, 1.05, fc=CARD_BG, ec=GREEN, lw=1.6)
    ax.text(6.12, 6.85, r"Quotient $X^4 = \widetilde{X}/C_{p^k}$", ha="center", fontsize=9.8, color=GREEN, fontweight="bold", zorder=6)
    ax.text(6.12, 6.45, r"closed $4$-manifold", ha="center", fontsize=8.8, color=MUTED, zorder=6)
    _arrow(ax, (3.70, 6.72), (4.60, 6.72), color=GREEN, lw=2.0)
    ax.text(4.15, 7.02, r"$p^k : 1$", ha="center", fontsize=9.5, color=GREEN, fontweight="bold", zorder=6)

    ax.text(4.12, 5.55, r"Hirzebruch multiplicativity:   $\sigma(\widetilde{X}) = p^k \cdot \sigma(X) \;\Rightarrow\; p^k \mid \sigma(\widetilde{X})$",
            ha="center", fontsize=10.0, color=INK, fontweight="bold", zorder=6)
    ax.text(4.12, 4.92, r"Equivalently: $\mathrm{Sign}(g, \widetilde{X}) = 0$ for all $g \neq 1$ (no fixed points).",
            ha="center", fontsize=9.0, color=MUTED, zorder=6)

    # Panel B (Top Right): Why Z_p blocks 1-line Hirzebruch
    _card(ax, 8.15, 4.55, 7.50, 3.45, fc=TINT_RED, ec=RED)
    ax.text(11.90, 7.72, r"B. Why $\mathbb{Z}_p$ Blocks 1-Line Hirzebruch Multiplicativity",
            ha="center", fontsize=10.5, color=RED, fontweight="bold", zorder=6)
    _card(ax, 8.45, 6.18, 6.90, 1.15, fc=CARD_BG, ec=RED, lw=1.5)
    ax.text(11.90, 6.95, r"1. $\mathbb{Z}_p$ is torsion-free (no finite $C_{p^k} \subset \mathbb{Z}_p$!)",
            ha="center", fontsize=9.6, color=RED, fontweight="bold", zorder=6)
    ax.text(11.90, 6.48, r"Finite quotients $G_i = H/K_i$ act only up to Edwards--Kirby blur $\beta_i \downarrow 0$.",
            ha="center", fontsize=8.7, color=INK, zorder=6)
    _card(ax, 8.45, 4.82, 6.90, 1.15, fc=CARD_BG, ec=GOLD, lw=1.5)
    ax.text(11.90, 5.58, r"2. Cut-First Transversality Smearing Trap",
            ha="center", fontsize=9.6, color=GOLD, fontweight="bold", zorder=6)
    ax.text(11.90, 5.12, r"Slicing $Q_0^4 = \widetilde{F}_0^{-1}(0)$ first smears $\widetilde{\rho}_k$ across $\sin(\pi/p^k)$ on $S^{2M-1}$.",
            ha="center", fontsize=8.7, color=INK, zorder=6)

    # Panel C (Bottom Full Width): Iterated Sheet-Peeling
    _card(ax, 0.35, 0.45, 15.30, 3.80, fc=TINT_BLUE, ec=BLUE)
    ax.text(8.00, 3.95, r"C. Controlled Substitute: Iterated Sheet-Peeling  $\nu_k([X]) = p^k[X] - [\widetilde{X}]$  over $s$ Balls",
            ha="center", fontsize=10.8, color=BLUE, fontweight="bold", zorder=6)

    # Peel stages from right (W_s) to left (W_0 = empty)
    stages = [
        (0.75, r"$W_s = L^{2M-1}(p^k)$", r"all $s$ balls", BLUE),
        (3.85, r"$W_{s-1}$", r"peel $U_s$ off", GREEN),
        (6.95, r"$W_{s-2}$", r"peel $U_{s-1}$", GOLD),
        (10.05, r"$\cdots$", r"repeat", PURPLE),
        (12.65, r"$W_0 = \varnothing$", r"$\nu_k^s = 0$", RED),
    ]
    for i, (x0, top, sub, col) in enumerate(stages):
        w = 2.45 if i < 3 else (1.85 if i == 3 else 2.65)
        _card(ax, x0, 2.30, w, 1.25, fc=CARD_BG, ec=col, lw=1.8)
        ax.text(x0 + w / 2, 3.12, top, ha="center", va="center", fontsize=10.2, color=col, fontweight="bold", zorder=6)
        ax.text(x0 + w / 2, 2.62, sub, ha="center", va="center", fontsize=8.8, color=MUTED, zorder=6)
        if i < len(stages) - 1:
            nx = stages[i + 1][0]
            _arrow(ax, (x0 + w + 0.06, 2.92), (nx - 0.06, 2.92), color=INK, lw=1.8, mutation=13)
            ax.text((x0 + w + nx) / 2, 3.25, r"$\nu_k$", ha="center", fontsize=9.5, color=BLUE, fontweight="bold", zorder=6)

    # Bottom takeaway strip: character spectrum -> Sign_{G_i}(g) = 0
    _card(ax, 0.75, 0.72, 14.55, 1.30, fc=CARD_BG, ec=PURPLE, lw=1.6)
    ax.text(8.02, 1.68,
            r"On each ball $U_\alpha$: cover is trivial ($\widetilde{U}_\alpha \cong U_\alpha \times C_{p^k}$) $\;\Rightarrow\;$ $[\widetilde{X}] = p^k[X]$ $\;\Rightarrow\;$ $\nu_k|_{U_\alpha} = 0$.",
            ha="center", fontsize=9.3, color=INK, zorder=6)
    ax.text(8.02, 1.08,
            r"Character trace:  $\chi_{\nu_k}(g) = p^k$ for every sheet-moving $g \notin Q_i$  $\;\Rightarrow\;$  $(p^k)^s\,\mathrm{Sign}_{G_i}(g) = 0$  $\;\Rightarrow\;$  $\mathrm{Sign}_{G_i}(g) = 0$!",
            ha="center", fontsize=9.6, color=PURPLE, fontweight="bold", zorder=6)

    _save(fig, "fig3_sheet_peeling_transfer")


def fig4_witt_cobordism_reflection():
    """Depth 3 figure: Witt theory as 5-manifold cobordism & 3-line geometric meaning of iota (fixes 9d15 free-lagrangian.jpg)."""
    fig, ax = _canvas()
    ax.text(
        8.0, 8.42,
        r"Fig. 4  —  Witt Theory as $5$-Manifold Cobordism and the 3-Cylinder Meaning of the $4 \times 2$ Lagrangian $\iota$",
        ha="center", va="top", fontsize=12.4, color=INK, fontweight="bold", zorder=6,
    )

    # Panel A (Top Left): Witt Equivalence in 3 Sentences
    _card(ax, 0.35, 4.55, 7.55, 3.45, fc=TINT_PURPLE, ec=PURPLE)
    ax.text(4.12, 7.72, r"A. Witt Equivalence for Geometric Topologists (3 Sentences)",
            ha="center", fontsize=10.3, color=PURPLE, fontweight="bold", zorder=6)

    # 5-manifold cobordism cartoon W^5 with boundary X_1 (+) (-X_2)
    _card(ax, 0.70, 6.25, 1.85, 1.05, fc=CARD_BG, ec=BLUE, lw=1.6)
    ax.text(1.62, 6.92, r"$X_1^4$", ha="center", fontsize=10.8, color=BLUE, fontweight="bold", zorder=6)
    ax.text(1.62, 6.50, r"form $(V_1, Q_1)$", ha="center", fontsize=8.3, color=MUTED, zorder=6)

    _card(ax, 3.00, 6.18, 2.25, 1.20, fc=TINT_GOLD, ec=GOLD, lw=1.6)
    ax.text(4.12, 6.96, r"Cobordism $W^5$", ha="center", fontsize=10.2, color=GOLD, fontweight="bold", zorder=6)
    ax.text(4.12, 6.46, r"$\partial W^5 = X_1 \sqcup (-X_2)$", ha="center", fontsize=8.5, color=INK, zorder=6)

    _card(ax, 5.70, 6.25, 1.85, 1.05, fc=CARD_BG, ec=RED, lw=1.6)
    ax.text(6.62, 6.92, r"$-X_2^4$", ha="center", fontsize=10.8, color=RED, fontweight="bold", zorder=6)
    ax.text(6.62, 6.50, r"form $(V_2, -Q_2)$", ha="center", fontsize=8.3, color=MUTED, zorder=6)

    _arrow(ax, (2.58, 6.77), (2.97, 6.77), color=GOLD, lw=1.8, mutation=12)
    _arrow(ax, (5.67, 6.77), (5.28, 6.77), color=GOLD, lw=1.8, mutation=12)

    ax.text(4.12, 5.65, r"Lagrangian $L = \ker(H_2(\partial W^5) \to H_2(W^5))$ satisfies $L = L^\perp$ (half-dim!)",
            ha="center", fontsize=9.0, color=INK, fontweight="bold", zorder=6)
    ax.text(4.12, 5.15, r"$\Rightarrow\ (V_1, Q_1) \oplus (V_2, -Q_2)$ is metabolic ($\sigma = 0$):  $\sigma(X_1) = \sigma(X_2)$.",
            ha="center", fontsize=9.0, color=PURPLE, zorder=6)
    ax.text(4.12, 4.74, r"Subdividing simplices ($\eta_i \downarrow 0$) adds only canceling $\langle+1\rangle \oplus \langle-1\rangle$ pairs!",
            ha="center", fontsize=8.5, color=MUTED, zorder=6)

    # Panel B (Top Right): Average vs Oscillation under J = 2E - 1
    _card(ax, 8.15, 4.55, 7.50, 3.45, fc=TINT_GOLD, ec=GOLD)
    ax.text(11.90, 7.72, r"B. Reflection $J = 2E - 1$ on $M = \mathrm{Avg}(E M) \oplus \mathrm{Osc}((1{-}E)M)$",
            ha="center", fontsize=10.1, color=GOLD, fontweight="bold", zorder=6)

    # Two copies table-like cards
    _card(ax, 8.45, 6.20, 3.30, 1.15, fc=CARD_BG, ec=GREEN, lw=1.6)
    ax.text(10.10, 7.00, r"Orbit-Average  $E M \cong C$", ha="center", fontsize=9.5, color=GREEN, fontweight="bold", zorder=6)
    ax.text(10.10, 6.50, r"Copy 1: $+b_0$  |  Copy 2: $+b_0$", ha="center", fontsize=8.8, color=INK, zorder=6)

    _card(ax, 12.05, 6.20, 3.30, 1.15, fc=CARD_BG, ec=RED, lw=1.6)
    ax.text(13.70, 7.00, r"Sheet-Oscillation  $(1{-}E)M$", ha="center", fontsize=9.5, color=RED, fontweight="bold", zorder=6)
    ax.text(13.70, 6.50, r"Copy 1: $+B$  |  Copy 2: $-B$", ha="center", fontsize=8.8, color=INK, zorder=6)

    _card(ax, 8.45, 4.78, 3.30, 1.15, fc=TINT_GREEN, ec=GREEN, lw=1.6)
    ax.text(10.10, 5.55, r"DOUBLES to $2[C, b_0]$", ha="center", fontsize=9.8, color=GREEN, fontweight="bold", zorder=6)
    ax.text(10.10, 5.05, r"$\mathbb{CP}^2 \sqcup \mathbb{CP}^2 \;\Rightarrow\; \sigma = +2$", ha="center", fontsize=9.5, color=INK, zorder=6)

    _card(ax, 12.05, 4.78, 3.30, 1.15, fc=TINT_RED, ec=RED, lw=1.6)
    ax.text(13.70, 5.55, r"CANCELS ($\sigma = 0$)", ha="center", fontsize=9.8, color=RED, fontweight="bold", zorder=6)
    ax.text(13.70, 5.05, r"cylinder $\partial(X_{\mathrm{osc}} \times [0,1])$", ha="center", fontsize=9.0, color=INK, zorder=6)

    _arrow(ax, (10.10, 6.17), (10.10, 5.96), color=GREEN, lw=1.7, mutation=11)
    _arrow(ax, (13.70, 6.17), (13.70, 5.96), color=RED, lw=1.7, mutation=11)

    # Panel C (Bottom Full Width): 3-Line Cylinder Decomposition of the 4x2 Map iota
    _card(ax, 0.35, 0.45, 15.30, 3.80, fc=TINT_BLUE, ec=BLUE)
    ax.text(8.00, 3.95,
            r"C. Free-Module Map $\iota(z, w) = (z,\; (1{-}E)z + vw,\; uz,\; w)$ = Three Diagonal Cylinder Cobordisms (No Karoubi!)",
            ha="center", fontsize=10.3, color=BLUE, fontweight="bold", zorder=6)
    ax.text(8.00, 3.55,
            r"(Fixes 9d15 free-lagrangian.jpg bug: $\iota$ is $4 \times 2$, NOT $2 \times 4$, and $\mathrm{diag}(+1,-1)$ has signature $0$, NOT $+1$!)",
            ha="center", fontsize=8.8, color=RED, zorder=6)

    cyls = [
        (0.70, r"Cylinder 1: Oscillation", r"$\iota((1{-}E)z,\, 0) = ((1{-}E)z,\; (1{-}E)z,\; 0,\; 0)$",
         r"cancels Copy 1 $(+B)$ vs. Copy 2 $(-B)$", RED),
        (5.65, r"Cylinder 2: Copy-1 Average", r"$\iota(v w_1,\, 0) = (v w_1,\; 0,\; w_1,\; 0)$",
         r"cancels Copy 1 $(+b_0)$ vs. first $-\mathbb{CP}^2$", GREEN),
        (10.60, r"Cylinder 3: Copy-2 Average", r"$\iota(0,\, w_2) = (0,\; v w_2,\; 0,\; w_2)$",
         r"cancels Copy 2 $(+b_0)$ vs. second $-\mathbb{CP}^2$", PURPLE),
    ]
    for x0, title, eq, note, col in cyls:
        _card(ax, x0, 1.55, 4.70, 1.75, fc=CARD_BG, ec=col, lw=1.7)
        ax.text(x0 + 2.35, 2.98, title, ha="center", fontsize=9.8, color=col, fontweight="bold", zorder=6)
        ax.text(x0 + 2.35, 2.40, eq, ha="center", fontsize=9.3, color=INK, zorder=6)
        ax.text(x0 + 2.35, 1.85, note, ha="center", fontsize=8.5, color=MUTED, zorder=6)

    _card(ax, 0.70, 0.68, 14.60, 0.68, fc=CARD_BG, ec=BLUE, lw=1.4)
    ax.text(8.00, 1.02,
            r"Result:  $[M, B] + [M, B \circ (2E - 1)] = 2[C, b_0]$  with strict left inverse $\pi_{\mathrm{left}} \circ \iota = \mathrm{id}$  $\;\Rightarrow\;$  persistent signature $\sigma = +2$!",
            ha="center", va="center", fontsize=9.6, color=BLUE, fontweight="bold", zorder=6)

    _save(fig, "fig4_witt_cobordism_reflection")


def fig5_dual_inverse_limit_bridge():
    """Depth 4 figure: Dual inverse limits (covering tower + shrinking mesh) and 3-line Q_i-restriction proof."""
    fig, ax = _canvas()
    ax.text(
        8.0, 8.42,
        r"Fig. 5  —  Dual Inverse Limits and 3-Line $Q_i$-Subcover Fourier Proof of $p^k \mid \sigma_i = +2$",
        ha="center", va="top", fontsize=12.6, color=INK, fontweight="bold", zorder=6,
    )

    # Panel A (Left Column): Dual Inverse Limits
    _card(ax, 0.35, 0.45, 7.50, 7.55, fc=TINT_BLUE, ec=BLUE)
    ax.text(4.10, 7.72, r"A. Dual Inverse Limits Unifying the Entire Proof",
            ha="center", fontsize=10.6, color=BLUE, fontweight="bold", zorder=6)

    # Inverse Limit 1: Group & Covering Tower
    _card(ax, 0.65, 4.35, 6.90, 3.05, fc=CARD_BG, ec=GREEN, lw=1.7)
    ax.text(4.10, 7.12, r"Inverse Limit 1: Group & Covering Tower",
            ha="center", fontsize=9.8, color=GREEN, fontweight="bold", zorder=6)
    ax.text(4.10, 6.58, r"$H \cong \mathbb{Z}_p = \lim_{\leftarrow}\, G_i$   ($G_i = H/K_i \cong C_{p^{a_i}}$),     $M^N = \lim_{\leftarrow}\, E_k$",
            ha="center", fontsize=9.2, color=INK, zorder=6)
    # 2-tier subcover chain
    _card(ax, 0.95, 5.15, 1.85, 0.90, fc=TINT_GREEN, ec=GREEN, lw=1.4)
    ax.text(1.87, 5.72, r"$E_{a_i}$", ha="center", fontsize=10.5, color=GREEN, fontweight="bold", zorder=6)
    ax.text(1.87, 5.34, r"($p^{a_i}$ sheets)", ha="center", fontsize=8.0, color=MUTED, zorder=6)

    _card(ax, 3.20, 5.15, 1.85, 0.90, fc=TINT_BLUE, ec=BLUE, lw=1.4)
    ax.text(4.12, 5.72, r"$E_k$", ha="center", fontsize=10.5, color=BLUE, fontweight="bold", zorder=6)
    ax.text(4.12, 5.34, r"($p^k$ lens sheets)", ha="center", fontsize=8.0, color=MUTED, zorder=6)

    _card(ax, 5.45, 5.15, 1.85, 0.90, fc=TINT_RED, ec=RED, lw=1.4)
    ax.text(6.37, 5.72, r"$Y = M^N/H$", ha="center", fontsize=10.0, color=RED, fontweight="bold", zorder=6)
    ax.text(6.37, 5.34, r"(orbit base)", ha="center", fontsize=8.0, color=MUTED, zorder=6)

    _arrow(ax, (2.82, 5.60), (3.17, 5.60), color=GREEN, lw=1.8, mutation=12)
    ax.text(3.00, 6.18, r"$Q_i$", ha="center", fontsize=9.0, color=GREEN, fontweight="bold", zorder=6)
    _arrow(ax, (5.07, 5.60), (5.42, 5.60), color=BLUE, lw=1.8, mutation=12)
    ax.text(5.25, 6.18, r"$C_{p^k}$", ha="center", fontsize=9.0, color=BLUE, fontweight="bold", zorder=6)

    ax.text(4.10, 4.65, r"2-tier factorization:  $1 \to Q_i \to G_i \to C_{p^k} \to 1$   ($Q_i = p^k G_i$, index $p^k$)",
            ha="center", fontsize=8.8, color=INK, zorder=6)

    # Inverse Limit 2: Shrinking Meshes / Scale-0+ Germ
    _card(ax, 0.65, 0.75, 6.90, 3.25, fc=CARD_BG, ec=GOLD, lw=1.7)
    ax.text(4.10, 3.72, r"Inverse Limit 2: Shrinking Triangulations & Scale-$0^+$ Germ",
            ha="center", fontsize=9.8, color=GOLD, fontweight="bold", zorder=6)
    ax.text(4.10, 3.20, r"$W = S^N \times \mathbb{CP}^2$:  barycentric subdivisions $Y_1 \leftarrow Y_2 \leftarrow Y_3 \leftarrow \cdots$",
            ha="center", fontsize=9.0, color=INK, zorder=6)
    ax.text(4.10, 2.72, r"mesh $\eta_i \downarrow 0$   and   Edwards--Kirby holonomy blur $\beta_i \downarrow 0$",
            ha="center", fontsize=9.0, color=MUTED, zorder=6)

    # Ray diagram: blurry coarse stages -> threshold i_0 -> resolved tail
    ax.plot([1.05, 7.15], [1.90, 1.90], color=INK, lw=2.0, zorder=4)
    ax.plot([1.05, 3.55], [1.90, 1.90], color=RED, lw=4.5, alpha=0.55, zorder=5)
    ax.plot([3.55, 7.15], [1.90, 1.90], color=GREEN, lw=4.5, alpha=0.75, zorder=5)
    ax.plot(3.55, 1.90, "o", color=GOLD, ms=10, zorder=6)
    ax.text(2.30, 2.18, r"blurry coarse $i < i_0$", ha="center", fontsize=8.6, color=RED, fontweight="bold", zorder=6)
    ax.text(2.30, 1.50, r"discarded in $\bigoplus \mathbb{Z}$", ha="center", fontsize=8.3, color=MUTED, zorder=6)
    ax.text(3.55, 1.25, r"$i_0$: $\eta_i{+}\beta_i < \Delta_{\mathrm{lens}}$", ha="center", fontsize=8.3, color=GOLD, fontweight="bold", zorder=6)
    ax.text(5.45, 2.18, r"resolved tail $i \geq i_0$", ha="center", fontsize=8.6, color=GREEN, fontweight="bold", zorder=6)
    ax.text(5.45, 1.50, r"caps stay strictly disjoint", ha="center", fontsize=8.3, color=GREEN, zorder=6)
    ax.text(4.10, 0.90, r"Germ $\prod \mathbb{Z} / \bigoplus \mathbb{Z}$ = exact behavior on the resolved tail $i \geq i_0$.",
            ha="center", fontsize=8.6, color=INK, zorder=6)

    # Panel B (Top Right): Persistent Geometric Class (+2)
    _card(ax, 8.15, 4.95, 7.50, 3.05, fc=TINT_GREEN, ec=GREEN)
    ax.text(11.90, 7.72, r"B. Persistent Non-Zero Geometric Class ($\sigma_i = +2$)",
            ha="center", fontsize=10.5, color=GREEN, fontweight="bold", zorder=6)
    ax.text(11.90, 7.10, r"$F_0 : S^N \to S^N$ has Brouwer degree $1$ (homotopic to $\mathrm{id}$, independent of $\eta_i$!)",
            ha="center", fontsize=9.0, color=INK, zorder=6)
    ax.text(11.90, 6.50, r"$N$ equatorial cuts on $S^N \times \mathbb{CP}^2$ + 3-cylinder reflection $\iota$:",
            ha="center", fontsize=9.2, color=MUTED, zorder=6)
    _card(ax, 8.70, 5.20, 6.40, 1.00, fc=CARD_BG, ec=GREEN, lw=1.7)
    ax.text(11.90, 5.70, r"$\sigma(V_i, b_i) = +2$   for EVERY resolved stage $i \geq i_0$",
            ha="center", va="center", fontsize=11.0, color=GREEN, fontweight="bold", zorder=6)

    # Panel C (Bottom Right): 3-Line Q_i-Subcover Fourier Proof (No Cyclotomics!)
    _card(ax, 8.15, 0.45, 7.50, 4.20, fc=TINT_PURPLE, ec=PURPLE)
    ax.text(11.90, 4.38, r"C. 3-Line $Q_i$-Subcover Proof of $p^k \mid \sigma_i$ (No Cyclotomic Polynomials!)",
            ha="center", fontsize=10.2, color=PURPLE, fontweight="bold", zorder=6)

    steps = [
        (3.65, r"1. Sheet-peeling (Fig. 3):  $\mathrm{Sign}_{G_i}(g) = 0$ for ALL $g \notin Q_i$."),
        (3.02, r"2. Fourier inversion:  $m_j = \frac{1}{|G_i|} \sum_{g \in Q_i} \mathrm{Sign}_{G_i}(g)\,\overline{\chi_j(g)} \in \mathbb{Z}$"),
        (2.42, r"   depends ONLY on $\chi_j|_{Q_i}$!  Map $\widehat{G_i} \twoheadrightarrow \widehat{Q_i}$ is $p^k$-to-$1$"),
        (1.88, r"   $\Rightarrow$  all $p^k$ shifts $m_{j + c \cdot p^{a_i - k}} = m_j$ are EQUAL integers!"),
    ]
    for y, s in steps:
        ax.text(8.45, y, s, ha="left", fontsize=8.9, color=INK, zorder=6)

    _card(ax, 8.45, 0.72, 6.90, 0.95, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(11.90, 1.38, r"3. Sum:  $\sigma_i = \sum_j m_j = p^k \sum_{j < p^{a_i-k}} m_j \in p^k \mathbb{Z}$",
            ha="center", fontsize=9.8, color=INK, fontweight="bold", zorder=6)
    ax.text(11.90, 0.92, r"Collision at stage $i \geq \max(i_0, k)$:  $p^k \mid 2$  ($p\mid 2$ odd $p$; $4\mid 2$ at $p=2$) $\Rightarrow \bot$",
            ha="center", fontsize=9.3, color=RED, fontweight="bold", zorder=6)

    _save(fig, "fig5_dual_inverse_limit_bridge")


def main():
    fig1_covering_tower_inverse_limit()
    fig2_pullback_lens_sheets()
    fig3_sheet_peeling_transfer()
    fig4_witt_cobordism_reflection()
    fig5_dual_inverse_limit_bridge()


if __name__ == "__main__":
    main()
