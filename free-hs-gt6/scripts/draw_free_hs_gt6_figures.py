#!/usr/bin/env python3
"""Render 4 high-DPI free-hs-gt6 geometric whiteboard figures (PNG+SVG).

  1. fig1_covering_tower_and_yang_slice
  2. fig2_union_filtration_without_spectral_sequences
  3. fig3_4x2_free_lagrangian_cancellation
  4. fig4_750_loc_spine_vs_100k_hsformal_bridge

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle, Wedge

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "free-hs-gt6" / "figures"

WB_BG = "#fcfbf7"
CARD_BG = "#ffffff"
GRID_COL = "#ece7dc"
INK = "#1e242b"
MUTED = "#59626d"
MARKER_BLUE = "#1d4e89"
MARKER_RED = "#a62626"
MARKER_GREEN = "#1f6f50"
MARKER_GOLD = "#9c6b19"
MARKER_PURPLE = "#5b3e85"
TINT_BLUE = "#eaf2fb"
TINT_RED = "#fbeaea"
TINT_GREEN = "#e8f5ee"
TINT_GOLD = "#fdf5e2"
TINT_PURPLE = "#f1ecf9"


def _whiteboard_canvas(figsize=(15.6, 8.2)):
    fig, ax = plt.subplots(figsize=figsize, facecolor=WB_BG)
    ax.set_facecolor(WB_BG)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 8.6)
    ax.axis("off")
    fig.subplots_adjust(left=0.015, right=0.985, bottom=0.02, top=0.965)
    for gx in np.arange(0.4, 15.8, 0.4):
        ax.plot([gx, gx], [0.15, 8.45], color=GRID_COL, lw=0.35, zorder=0)
    for gy in np.arange(0.2, 8.5, 0.4):
        ax.plot([0.2, 15.8], [gy, gy], color=GRID_COL, lw=0.35, zorder=0)
    frame = FancyBboxPatch(
        (0.12, 0.10), 15.76, 8.40,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="none", edgecolor="#cbbba0", lw=2.2, zorder=1,
    )
    ax.add_patch(frame)
    return fig, ax


def _card(ax, x, y, w, h, fc=CARD_BG, ec=MARKER_BLUE, lw=1.9, z=2):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.06,rounding_size=0.12",
        facecolor=fc, edgecolor=ec, lw=lw, zorder=z,
    )
    ax.add_patch(p)
    return p


def _arrow(ax, p1, p2, color=INK, lw=2.1, rad=0.0, mutation=16, z=5, ls="-"):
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


def fig1_covering_tower_and_yang_slice():
    fig, ax = _whiteboard_canvas()
    ax.text(8.0, 8.15, r"Fig. 1  —  Covering tower, Cantor slice $s_\infty$, Yang $N{+}2$, Menger barrier",
            ha="center", va="top", fontsize=13.5, color=INK, fontweight="bold", zorder=6)

    # Left: covering tower
    _card(ax, 0.45, 0.55, 5.0, 7.1, fc=TINT_BLUE, ec=MARKER_BLUE)
    ax.text(2.95, 7.35, r"Unbranched $C_{p^k}$-covering tower", ha="center", fontsize=11,
            color=MARKER_BLUE, fontweight="bold", zorder=6)
    levels = [
        (6.55, r"$M = E_0$", MARKER_GREEN),
        (5.55, r"$E_1 = M/(p\mathbb{Z}_p)$", MARKER_BLUE),
        (4.55, r"$E_2 = M/(p^2\mathbb{Z}_p)$", MARKER_BLUE),
        (3.55, r"$\vdots$", MUTED),
        (2.55, r"$E_k = M/(p^k\mathbb{Z}_p)$", MARKER_BLUE),
        (1.45, r"$Y = M/\mathbb{Z}_p$", MARKER_RED),
    ]
    for y, lab, col in levels:
        _card(ax, 1.0, y - 0.32, 3.9, 0.64, fc=CARD_BG, ec=col, lw=1.5)
        ax.text(2.95, y, lab, ha="center", va="center", fontsize=10.5, color=col, zorder=6)
    for y0, y1 in [(6.23, 5.87), (5.23, 4.87), (4.23, 3.87), (3.23, 2.87), (2.23, 1.77)]:
        _arrow(ax, (2.95, y0), (2.95, y1), color=MARKER_BLUE, lw=1.6, mutation=12)

    # Middle: Cantor slice
    _card(ax, 5.7, 0.55, 4.7, 7.1, fc=TINT_GOLD, ec=MARKER_GOLD)
    ax.text(8.05, 7.35, r"If $Y$ were $1$-LC at $y$", ha="center", fontsize=11,
            color=MARKER_GOLD, fontweight="bold", zorder=6)
    ax.text(8.05, 6.85, r"coherent sections of the tower", ha="center", fontsize=9.5, color=MUTED, zorder=6)
    # nested neighborhoods
    for i, (r, col) in enumerate([(1.55, "#d9c9a0"), (1.15, "#c9b888"), (0.75, "#b8a670")]):
        c = Circle((8.05, 4.4), r, facecolor="none", edgecolor=col, lw=1.8, zorder=4)
        ax.add_patch(c)
    ax.plot(8.05, 4.4, "o", color=MARKER_RED, ms=8, zorder=6)
    ax.text(8.05, 4.4 - 0.35, r"$s_\infty(U)$", ha="center", fontsize=10, color=MARKER_RED, zorder=6)
    ax.text(8.05, 2.55, r"$s_\infty : U \hookrightarrow E$", ha="center", fontsize=11,
            color=INK, fontweight="bold", zorder=6)
    ax.text(8.05, 1.95, r"closed Euclidean $N$-slice", ha="center", fontsize=9.5, color=MUTED, zorder=6)
    ax.text(8.05, 1.35, r"$\Rightarrow\ \dim_{\mathbb{Z}}(U)\leq N$", ha="center", fontsize=11,
            color=MARKER_GREEN, zorder=6)

    # Right: Yang + Menger
    _card(ax, 10.65, 4.35, 4.85, 3.3, fc=TINT_RED, ec=MARKER_RED)
    ax.text(13.05, 7.3, r"Yang contradiction", ha="center", fontsize=11,
            color=MARKER_RED, fontweight="bold", zorder=6)
    ax.text(13.05, 6.55, r"$\dim_{\mathbb{Z}}(Y)=N{+}2$", ha="center", fontsize=13,
            color=MARKER_RED, zorder=6)
    ax.text(13.05, 5.85, r"but slice forces $\leq N$", ha="center", fontsize=10.5, color=INK, zorder=6)
    ax.text(13.05, 5.15, r"$\Rightarrow$ nowhere $1$-LC", ha="center", fontsize=12,
            color=MARKER_RED, fontweight="bold", zorder=6)
    ax.text(13.05, 4.6, r"(Lean: YangManifoldPatchSpec)", ha="center", fontsize=8.5, color=MUTED, zorder=6)

    _card(ax, 10.65, 0.55, 4.85, 3.5, fc=TINT_PURPLE, ec=MARKER_PURPLE)
    ax.text(13.05, 3.7, r"Menger sharpness", ha="center", fontsize=11,
            color=MARKER_PURPLE, fontweight="bold", zorder=6)
    ax.text(13.05, 3.0, r"$\mu^N$ ($N\geq 6$) is $1$-LC", ha="center", fontsize=11, color=INK, zorder=6)
    ax.text(13.05, 2.4, r"but not a manifold", ha="center", fontsize=10.5, color=MUTED, zorder=6)
    ax.text(13.05, 1.7, r"Manifold needs local", ha="center", fontsize=10.5, color=INK, zorder=6)
    ax.text(13.05, 1.15, r"Poincaré self-duality", ha="center", fontsize=11,
            color=MARKER_PURPLE, fontweight="bold", zorder=6)

    _save(fig, "fig1_covering_tower_and_yang_slice")


def fig2_union_filtration_without_spectral_sequences():
    fig, ax = _whiteboard_canvas()
    ax.text(8.0, 8.15, r"Fig. 2  —  $s$-step ball-union filtration (no $E_r$ spectral-sequence pages)",
            ha="center", va="top", fontsize=13.5, color=INK, fontweight="bold", zorder=6)

    # Left: dropped spectral sequence
    _card(ax, 0.4, 4.6, 5.3, 3.15, fc=TINT_RED, ec=MARKER_RED)
    ax.text(3.05, 7.4, r"What we drop (free case)", ha="center", fontsize=11,
            color=MARKER_RED, fontweight="bold", zorder=6)
    ax.text(3.05, 6.7, r"$E_r^{a,b}$ page differentials", ha="center", fontsize=10.5, color=INK, zorder=6)
    ax.text(3.05, 6.15, r"Karoubi completion corners", ha="center", fontsize=10.5, color=INK, zorder=6)
    ax.text(3.05, 5.6, r"Balmer–Schlichting splitting", ha="center", fontsize=10.5, color=INK, zorder=6)
    ax.text(3.05, 5.05, r"Roberts fixed-point inductors", ha="center", fontsize=10.5, color=INK, zorder=6)

    # Right top: lens cover by balls
    _card(ax, 5.95, 4.6, 9.55, 3.15, fc=TINT_BLUE, ec=MARKER_BLUE)
    ax.text(10.7, 7.4, r"Cover $L^{2M-1}(p^k)$ by $s$ balls with free $p^k$ sheets",
            ha="center", fontsize=11, color=MARKER_BLUE, fontweight="bold", zorder=6)
    # draw overlapping balls
    centers = [(7.4, 5.85), (9.0, 6.15), (10.6, 5.75), (12.2, 6.05), (13.7, 5.85)]
    colors = [MARKER_BLUE, MARKER_GREEN, MARKER_GOLD, MARKER_PURPLE, MARKER_RED]
    for (cx, cy), col, lab in zip(centers, colors, ["$U_1$", "$U_2$", "$U_3$", r"$\cdots$", "$U_s$"]):
        c = Circle((cx, cy), 0.72, facecolor=CARD_BG, edgecolor=col, lw=2.0, alpha=0.95, zorder=4)
        ax.add_patch(c)
        ax.text(cx, cy, lab, ha="center", va="center", fontsize=10, color=col, zorder=6)
        # tiny sheet dots
        for dx in (-0.28, 0.0, 0.28):
            ax.plot(cx + dx, cy - 0.35, "o", color=col, ms=3.2, zorder=6)

    # Bottom: staircase filtration
    _card(ax, 0.4, 0.4, 15.1, 3.95, fc=TINT_GREEN, ec=MARKER_GREEN)
    ax.text(8.0, 4.05, r"Elementary union staircase  $W_1\subset W_2\subset\cdots\subset W_s=L^{2M-1}(p^k)$",
            ha="center", fontsize=11.5, color=MARKER_GREEN, fontweight="bold", zorder=6)

    # staircase bars
    for i in range(5):
        x0 = 1.0 + i * 2.7
        h = 0.55 + i * 0.35
        rect = FancyBboxPatch(
            (x0, 1.1), 2.2, h,
            boxstyle="round,pad=0.04,rounding_size=0.08",
            facecolor=CARD_BG, edgecolor=MARKER_GREEN, lw=1.7, zorder=4,
        )
        ax.add_patch(rect)
        ax.text(x0 + 1.1, 1.1 + h / 2, rf"$W_{{{i+1 if i < 4 else 's'}}}$",
                ha="center", va="center", fontsize=11, color=MARKER_GREEN, zorder=6)
        if i < 4:
            _arrow(ax, (x0 + 2.25, 1.1 + h / 2), (x0 + 2.65, 1.1 + h / 2 + 0.15),
                   color=MARKER_GREEN, lw=1.5, mutation=11)

    ax.text(8.0, 0.75,
            r"On each graded piece, free sheets $\Rightarrow$ $\nu=p^k\mathrm{id}-\mathbb{Q}[C_{p^k}]\otimes(-)$ vanishes "
            r"$\Rightarrow$ $\nu^s=0$  (Lean: spectral_filtration_nilpotent)",
            ha="center", fontsize=9.8, color=INK, zorder=6)

    _save(fig, "fig2_union_filtration_without_spectral_sequences")


def fig3_4x2_free_lagrangian_cancellation():
    fig, ax = _whiteboard_canvas()
    ax.text(8.0, 8.15, r"Fig. 3  —  Karoubi-free $4\times 2$ Lagrangian $\iota$ and signature $+2$",
            ha="center", va="top", fontsize=13.5, color=INK, fontweight="bold", zorder=6)

    # Formula card
    _card(ax, 0.4, 5.55, 15.1, 2.2, fc=TINT_BLUE, ec=MARKER_BLUE)
    ax.text(8.0, 7.35, r"$\iota(z,w)=(z,\ z-Ez+vw,\ uz,\ w)$   with   $E=v\circ u$,   $u\circ v=\mathrm{id}$",
            ha="center", fontsize=13, color=INK, fontweight="bold", zorder=6)
    ax.text(8.0, 6.55, r"Cancels the $(1-E)z$ summand without Karoubi completion or Balmer–Schlichting",
            ha="center", fontsize=11, color=MUTED, zorder=6)
    ax.text(8.0, 5.9, r"Lean: KaroubiFreeLagrangian.iota   /   piLeft_comp_iota   /   B_tot_iota_zero",
            ha="center", fontsize=9.5, color=MARKER_BLUE, zorder=6)

    # Four blocks
    labels = [
        (1.2, 3.6, "block 1", r"$z$", TINT_GREEN, MARKER_GREEN),
        (5.0, 3.6, "block 2", r"$z-Ez+vw$", TINT_GOLD, MARKER_GOLD),
        (8.8, 3.6, "block 3", r"$uz$", TINT_PURPLE, MARKER_PURPLE),
        (12.6, 3.6, "block 4", r"$w$", TINT_RED, MARKER_RED),
    ]
    for x, y, title, body, fc, ec in labels:
        _card(ax, x, y, 3.2, 1.55, fc=fc, ec=ec)
        ax.text(x + 1.6, y + 1.15, title, ha="center", fontsize=9.5, color=ec, fontweight="bold", zorder=6)
        ax.text(x + 1.6, y + 0.55, body, ha="center", fontsize=12, color=INK, zorder=6)

    # Bottom outcome
    _card(ax, 0.4, 0.45, 7.3, 2.85, fc=TINT_GREEN, ec=MARKER_GREEN)
    ax.text(4.05, 2.9, r"Metabolic Lagrangian", ha="center", fontsize=11,
            color=MARKER_GREEN, fontweight="bold", zorder=6)
    ax.text(4.05, 2.2, r"$\pi_{\mathrm{left}}\circ\iota=\mathrm{id}$", ha="center", fontsize=12, color=INK, zorder=6)
    ax.text(4.05, 1.55, r"$B_{\mathrm{tot}}(\iota p,\iota q)=0$", ha="center", fontsize=12, color=INK, zorder=6)
    ax.text(4.05, 0.9, r"$(\mathrm{im}\,\iota)^\perp=\mathrm{im}\,\iota$", ha="center", fontsize=12, color=INK, zorder=6)

    _card(ax, 8.0, 0.45, 7.5, 2.85, fc=TINT_GOLD, ec=MARKER_GOLD)
    ax.text(11.75, 2.9, r"Ordinary signature after $\mathbb{CP}^2$ excision",
            ha="center", fontsize=11, color=MARKER_GOLD, fontweight="bold", zorder=6)
    ax.text(11.75, 2.05, r"$\sigma=+2=F(1)$", ha="center", fontsize=16, color=MARKER_RED, fontweight="bold", zorder=6)
    ax.text(11.75, 1.25, r"Collides with $p^k\mid F(1)$ at minimal $k$",
            ha="center", fontsize=11, color=INK, zorder=6)
    ax.text(11.75, 0.75, r"($k=1$ odd $p$; $k=2$ for $p=2$)",
            ha="center", fontsize=10, color=MUTED, zorder=6)

    _save(fig, "fig3_4x2_free_lagrangian_cancellation")


def fig4_750_loc_spine_vs_100k_hsformal_bridge():
    fig, ax = _whiteboard_canvas()
    ax.text(8.0, 8.15, r"Fig. 4  —  CoppolaHS (~750 LOC) vs Dabrowski HSFormal (~100k LOC) bridge",
            ha="center", va="top", fontsize=13.2, color=INK, fontweight="bold", zorder=6)

    # Left column CoppolaHS
    _card(ax, 0.35, 0.4, 7.4, 7.35, fc=TINT_BLUE, ec=MARKER_BLUE, lw=2.2)
    ax.text(4.05, 7.4, r"CoppolaHS  (~750 LOC, 5 modules)", ha="center", fontsize=11.5,
            color=MARKER_BLUE, fontweight="bold", zorder=6)
    modules = [
        (6.7, "U1Nowhere1LC", "Part I: covering tower / Yang"),
        (5.7, "SpectralFiltrationNilpotence", r"$\nu^s=0$ union filtration"),
        (4.7, "CyclotomicTower", r"$p^k\mid F(1)$"),
        (3.7, "KaroubiFreeLagrangian", r"$4\times 2$ $\iota$, $\sigma=+2$"),
        (2.7, "SingleLensFullExclusion", "master collision"),
    ]
    for y, name, note in modules:
        _card(ax, 0.7, y - 0.35, 6.7, 0.85, fc=CARD_BG, ec=MARKER_BLUE, lw=1.3)
        ax.text(4.05, y + 0.15, name, ha="center", fontsize=10, color=MARKER_BLUE, fontweight="bold", zorder=6)
        ax.text(4.05, y - 0.2, note, ha="center", fontsize=9, color=MUTED, zorder=6)

    ax.text(4.05, 1.55, r"Interface kept explicit:", ha="center", fontsize=10, color=INK, zorder=6)
    ax.text(4.05, 1.05, r"SingleLensPoincareTailSpec", ha="center", fontsize=11,
            color=MARKER_RED, fontweight="bold", zorder=6)
    ax.text(4.05, 0.6, r"(shrinking meshes $\eta_i \downarrow 0$ / scale-$0^+$ germ)",
            ha="center", fontsize=9, color=MUTED, zorder=6)

    # Right column HSFormal
    _card(ax, 8.15, 0.4, 7.4, 7.35, fc=TINT_PURPLE, ec=MARKER_PURPLE, lw=2.2)
    ax.text(11.85, 7.4, r"HSFormal  (~100k LOC, 239 modules)", ha="center", fontsize=11.5,
            color=MARKER_PURPLE, fontweight="bold", zorder=6)
    right_items = [
        (6.55, "Full controlled $L$-theory stack"),
        (5.75, "Karoubi / Balmer–Schlichting corners"),
        (4.95, "Spectral-sequence page machinery"),
        (4.15, "Fixed-point inductors (non-free cases)"),
        (3.35, "Tail signatures expanded (49 pp PDF)"),
        (2.55, "General (not only free) actions"),
    ]
    for y, txt in right_items:
        _card(ax, 8.5, y - 0.28, 6.7, 0.65, fc=CARD_BG, ec=MARKER_PURPLE, lw=1.2)
        ax.text(11.85, y, txt, ha="center", fontsize=10, color=INK, zorder=6)

    ax.text(11.85, 1.55, r"Shared toolchain pin:", ha="center", fontsize=10, color=INK, zorder=6)
    ax.text(11.85, 1.05, r"Lean v4.35.0-rc3 + Mathlib 1a547d8",
            ha="center", fontsize=10.5, color=MARKER_PURPLE, fontweight="bold", zorder=6)
    ax.text(11.85, 0.6, r"github.com/adbrw/HS_proof", ha="center", fontsize=9.5, color=MUTED, zorder=6)

    # Bridge arrow across middle bottom of gap - draw over both
    _arrow(ax, (7.55, 1.05), (8.35, 1.05), color=MARKER_RED, lw=2.4, mutation=14)
    ax.text(8.0, 1.85, r"bridge", ha="center", fontsize=9, color=MARKER_RED, fontweight="bold", zorder=7)

    _save(fig, "fig4_750_loc_spine_vs_100k_hsformal_bridge")


def main():
    fig1_covering_tower_and_yang_slice()
    fig2_union_filtration_without_spectral_sequences()
    fig3_4x2_free_lagrangian_cancellation()
    fig4_750_loc_spine_vs_100k_hsformal_bridge()
    print(f"all figures in {OUT}")


if __name__ == "__main__":
    main()
