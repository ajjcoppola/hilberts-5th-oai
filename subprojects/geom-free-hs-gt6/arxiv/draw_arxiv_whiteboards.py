#!/usr/bin/env python3
"""Render 10 high-readability, large-font diagrammatic Whiteboard Figures
for the formal arXiv preprint (`subprojects/geom-free-hs-gt6/arxiv/main.tex`).

Design rules for arXiv print/screen legibility:
  - Canvas sized to 10.6 x 4.6..5.2 in at 300 DPI so printed scale (~0.61x)
    keeps every label at crisp 8.5-11pt equivalent -- zero microscopic text!
  - Warm seminar whiteboard aesthetic (#fcfbf7 grid canvas, #cbbba0 frame,
    high-contrast marker palette).
  - At most 2 spacious, truly diagrammatic panels per figure (1-2 big ideas
    per image, doubling from 5 dense panels to 10 clean figures).
"""

from __future__ import annotations

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (
    Arc,
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
    Rectangle,
    Wedge,
)

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)

# Warm whiteboard palette
WB_BG = "#fcfbf7"
CARD_BG = "#ffffff"
GRID_COL = "#ece7dc"
FRAME_COL = "#cbbba0"
INK = "#1a2028"
MUTED = "#4a5562"

BLUE = "#1d4e89"
RED = "#a62626"
GREEN = "#1b6b4a"
GOLD = "#9c6615"
PURPLE = "#5a3b86"
TEAL = "#146c78"

TINT_BLUE = "#eaf2fb"
TINT_RED = "#fbeaea"
TINT_GREEN = "#e7f5ee"
TINT_GOLD = "#fdf4df"
TINT_PURPLE = "#f1ebf9"
TINT_TEAL = "#e5f4f6"
TINT_GRAY = "#f3f1ea"


def _canvas(w: float = 10.6, h: float = 4.9):
    fig, ax = plt.subplots(figsize=(w, h), facecolor=WB_BG)
    ax.set_facecolor(WB_BG)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    fig.subplots_adjust(left=0.008, right=0.992, bottom=0.012, top=0.985)
    for gx in np.arange(0.35, w - 0.15, 0.35):
        ax.plot([gx, gx], [0.12, h - 0.12], color=GRID_COL, lw=0.45, zorder=0)
    for gy in np.arange(0.35, h - 0.15, 0.35):
        ax.plot([0.12, w - 0.12], [gy, gy], color=GRID_COL, lw=0.45, zorder=0)
    frame = FancyBboxPatch(
        (0.08, 0.08), w - 0.16, h - 0.16,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        facecolor="none", edgecolor=FRAME_COL, lw=2.0, zorder=1,
    )
    ax.add_patch(frame)
    return fig, ax


def _card(ax, x, y, w, h, fc=CARD_BG, ec=BLUE, lw=1.8, z=2, ls="-"):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.03,rounding_size=0.10",
        facecolor=fc, edgecolor=ec, lw=lw, linestyle=ls, zorder=z,
    )
    ax.add_patch(p)
    return p


def _arrow(ax, p1, p2, color=INK, lw=2.1, rad=0.0, ls="-", mutation=16, z=6, style="-|>"):
    arr = FancyArrowPatch(
        p1, p2,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=f"{style},head_length=0.48,head_width=0.30",
        mutation_scale=mutation,
        lw=lw, linestyle=ls, color=color, zorder=z,
    )
    ax.add_patch(arr)
    return arr


def _title_bar(ax, w: float, h: float, title: str, subtitle: str = ""):
    ax.text(
        w / 2, h - 0.36, title,
        ha="center", va="center", fontsize=14.0, fontweight="bold", color=INK, zorder=10,
    )
    if subtitle:
        ax.text(
            w / 2, h - 0.66, subtitle,
            ha="center", va="center", fontsize=10.5, color=MUTED, zorder=10,
        )


def _save(fig, name: str):
    out_path = OUT / f"{name}.png"
    fig.savefig(out_path, dpi=300, facecolor=WB_BG)
    plt.close(fig)
    print(f"[rendered] {out_path.name}")


# ==============================================================================
# FIG 01: Covering Tower M^N = lim E_k & Conditional Closed Cantor Slice Trap
# ==============================================================================
def draw_fig01():
    W, H = 10.6, 5.2
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Covering Tower $M^N = \lim_{\leftarrow\,k} E_k$ and the Conditional Closed-Slice Trap",
        r"Coherent sections over $U \subset Y$ would split $q^{-1}(U) \cong U \times \mathbb{Z}_p$ inside $M^N$ — doubly impossible!",
    )

    # Panel A (left): Covering tower
    _card(ax, 0.25, 0.25, 4.75, 4.05, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(2.62, 4.06, r"A. Unbranched $p^k$-Covering Tower", ha="center", va="center",
            fontsize=11.8, fontweight="bold", color=BLUE)

    xs = np.linspace(0.65, 2.95, 100)
    wave = 0.055 * np.sin(2.6 * (xs - 0.65))

    # M^N (Cantor stack at top)
    y_top = 3.45
    for dy, col, lw in [(-0.12, TEAL, 1.0), (-0.05, TEAL, 1.0), (0.01, RED, 2.2), (0.08, TEAL, 1.0), (0.14, TEAL, 1.0)]:
        ax.plot(xs, y_top + dy + wave, color=col, lw=lw, zorder=4)
    for dy in [-0.12, -0.05, 0.01, 0.08, 0.14]:
        ax.plot(1.80, y_top + dy + 0.055 * np.sin(2.6 * 1.15), "o", ms=3.5, color=GREEN, zorder=5)
    ax.text(3.10, y_top + 0.06, r"$M^N = \lim_{\leftarrow\,k} E_k$", ha="left", va="center", fontsize=11.0, fontweight="bold", color=GREEN)
    ax.text(3.10, y_top - 0.16, r"Cantor fiber $\mathbb{Z}_p$", ha="left", va="center", fontsize=9.5, color=MUTED)

    # E_k
    y_ek = 2.48
    for dy, col, lw in [(-0.08, BLUE, 1.1), (0.0, RED, 2.2), (0.08, BLUE, 1.1)]:
        ax.plot(xs, y_ek + dy + wave, color=col, lw=lw, zorder=4)
    ax.text(3.10, y_ek + 0.05, r"$E_k = M^N/(p^k\mathbb{Z}_p)$", ha="left", va="center", fontsize=10.5, fontweight="bold", color=BLUE)
    ax.text(3.10, y_ek - 0.16, r"$p^k$ free sheets", ha="left", va="center", fontsize=9.5, color=MUTED)

    # E_1
    y_e1 = 1.50
    for dy, col, lw in [(-0.05, BLUE, 1.1), (0.04, RED, 2.2)]:
        ax.plot(xs, y_e1 + dy + wave, color=col, lw=lw, zorder=4)
    ax.text(3.10, y_e1 + 0.05, r"$E_1 = M^N/(p\mathbb{Z}_p)$", ha="left", va="center", fontsize=10.5, fontweight="bold", color=BLUE)
    ax.text(3.10, y_e1 - 0.16, r"$p$ free sheets", ha="left", va="center", fontsize=9.5, color=MUTED)

    # Base Y
    y_base = 0.62
    ax.plot(xs, y_base + wave, color=RED, lw=2.6, zorder=4)
    ax.text(3.10, y_base + 0.05, r"$Y = M^N / \mathbb{Z}_p$", ha="left", va="center", fontsize=11.0, fontweight="bold", color=RED)
    ax.text(3.10, y_base - 0.16, r"open patch $U \subset Y$", ha="left", va="center", fontsize=9.5, color=MUTED)

    # Vertical projections & coherent section lifts
    for (ya, yb, lbl_d, lbl_u) in [
        (3.22, 2.68, r"$q_k$", r"$s_\infty$"),
        (2.28, 1.68, r"$p^{k-1}:1$", r"$s_k$"),
        (1.34, 0.78, r"$p:1$", r"$s_1$"),
    ]:
        _arrow(ax, (1.15, ya), (1.15, yb), color=BLUE, lw=1.9, mutation=14)
        ax.text(1.03, (ya + yb) / 2, lbl_d, ha="right", va="center", fontsize=9.5, color=BLUE, fontweight="bold")
        _arrow(ax, (2.48, yb), (2.48, ya), color=GOLD, lw=1.9, mutation=14)
        ax.text(2.60, (ya + yb) / 2, lbl_u, ha="left", va="center", fontsize=9.8, color=GOLD, fontweight="bold")

    # Panel B (right): Conditional Cantor slice inside Euclidean chart R^N
    _card(ax, 5.20, 0.25, 5.15, 4.05, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(7.78, 4.06, r"B. Conditional Slice in Chart $\mathbb{R}^N \subset M^N$", ha="center", va="center",
            fontsize=11.8, fontweight="bold", color=GOLD)

    # Open Euclidean chart box
    _card(ax, 5.45, 2.02, 4.65, 1.82, fc=CARD_BG, ec=GREEN, lw=1.8, z=3)
    ax.text(7.78, 3.64, r"Open Euclidean Chart $B^N \subset \mathbb{R}^N \subset M^N$",
            ha="center", va="center", fontsize=10.5, fontweight="bold", color=GREEN, zorder=5)

    # Cantor-indexed stack of ovals inside chart
    for dy, col, lw in [(-0.46, BLUE, 1.0), (-0.34, BLUE, 1.0), (-0.18, BLUE, 1.0),
                        (0.0, RED, 2.5), (0.18, BLUE, 1.0), (0.34, BLUE, 1.0), (0.46, BLUE, 1.0)]:
        ell = Ellipse((7.34, 2.78 + dy), width=2.75, height=0.22,
                      facecolor=TINT_RED if col == RED else "none",
                      edgecolor=col, lw=lw, zorder=4 if col != RED else 6)
        ax.add_patch(ell)
    ax.text(7.34, 2.78, r"$s_\infty(U) \cong U \times \{0\}$", ha="center", va="center",
            fontsize=9.8, fontweight="bold", color=RED, zorder=7)
    ax.text(9.42, 2.78, r"$\mathbb{Z}_p$" + "\n" + "Cantor\nfiber", ha="center", va="center",
            fontsize=9.5, color=BLUE, fontweight="bold", zorder=6)

    # Upward closed embedding arrow
    _arrow(ax, (7.78, 1.48), (7.78, 2.00), color=GREEN, lw=2.3, mutation=16)
    ax.text(7.92, 1.74, r"$s_\infty = \lim_{\leftarrow} s_k$ (closed embedding)",
            ha="left", va="center", fontsize=9.6, fontweight="bold", color=GREEN)

    # Two independent contradictions box
    _card(ax, 5.45, 0.38, 4.65, 1.08, fc=TINT_RED, ec=RED, lw=1.8, z=3)
    ax.text(7.78, 1.24, r"Two Immediate Contradictions on $M^N$:", ha="center", va="center",
            fontsize=10.3, fontweight="bold", color=RED, zorder=5)
    ax.text(5.62, 0.90, r"1. Local connectedness: $q^{-1}(U)\cong U\times\mathbb{Z}_p$ is open in $M^N$ but $\mathbb{Z}_p$ is Cantor!",
            ha="left", va="center", fontsize=9.0, color=INK, zorder=5)
    ax.text(5.62, 0.58, r"2. Yang (1960): $N+2 = \dim_{\mathbb{Z}}(U) \leq \dim_{\mathbb{Z}}(\mathbb{R}^N) = N \;\Rightarrow\; \bot$!",
            ha="left", va="center", fontsize=9.3, fontweight="bold", color=RED, zorder=5)

    _save(fig, "fig01_covering_tower_slice")


# ==============================================================================
# FIG 02: The Menger Wall (mu^N vs M^N) and Raymond's Shrinking Cascade
# ==============================================================================
def draw_fig02():
    W, H = 10.6, 4.8
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Sharpness of Part I: The Menger $\mu^N$ Wall and Raymond's Shrinking Cascade",
        r"Covering-tower lifting alone cannot distinguish $M^N$ from $\mu^N$; Part II must invoke local Poincaré duality.",
    )

    # Panel A: Menger mu^N vs Manifold M^N
    _card(ax, 0.25, 0.25, 5.30, 3.65, fc=TINT_PURPLE, ec=PURPLE, lw=1.8)
    ax.text(2.90, 3.66, r"A. Why Covering Lifts Stop at the Menger Wall", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=PURPLE)

    # Draw Menger carpet square on left
    mx, my, ms = 0.65, 1.55, 1.75
    ax.add_patch(Rectangle((mx, my), ms, ms, facecolor=TINT_RED, edgecolor=RED, lw=2.0, zorder=3))
    # level-1 center hole
    ax.add_patch(Rectangle((mx + ms / 3, my + ms / 3), ms / 3, ms / 3, facecolor=WB_BG, edgecolor=RED, lw=1.4, zorder=4))
    # level-2 holes
    for ix in range(3):
        for iy in range(3):
            if ix == 1 and iy == 1:
                continue
            bx = mx + ix * (ms / 3) + ms / 9
            by = my + iy * (ms / 3) + ms / 9
            ax.add_patch(Rectangle((bx, by), ms / 9, ms / 9, facecolor=WB_BG, edgecolor=RED, lw=1.0, zorder=4))
    ax.text(mx + ms / 2, 1.24, r"Menger $\mu^N$ ($N \geq 6$)", ha="center", va="center", fontsize=10.8, fontweight="bold", color=RED)
    ax.text(mx + ms / 2, 0.88, r"$LC^{N-1}$, $\dim_{\mathbb{Z}}(\mu^N) = N$", ha="center", va="center", fontsize=9.5, color=INK)
    ax.text(mx + ms / 2, 0.54, r"ADMITS free $\mathbb{Z}_p$-actions!", ha="center", va="center", fontsize=9.6, fontweight="bold", color=RED)

    # vs badge
    ax.text(2.90, 2.42, "vs.", ha="center", va="center", fontsize=12.5, fontweight="bold", color=MUTED)

    # Draw Manifold sphere M^N on right
    cx, cy, r = 4.18, 2.42, 0.86
    ax.add_patch(Circle((cx, cy), r, facecolor=TINT_GREEN, edgecolor=GREEN, lw=2.2, zorder=3))
    ax.add_patch(Arc((cx, cy), 2 * r, 0.56, theta1=180, theta2=360, color=GREEN, lw=1.6, zorder=4))
    ax.add_patch(Arc((cx, cy), 2 * r, 0.56, theta1=0, theta2=180, color=GREEN, lw=1.3, ls="--", zorder=4))
    ax.text(cx, cy + 0.05, r"$H_N(M, M\!\setminus\!x) \cong \mathbb{Z}$", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color=GREEN, zorder=5)
    ax.text(cx, 1.24, r"Manifold $M^N$ ($N \geq 6$)", ha="center", va="center", fontsize=10.6, fontweight="bold", color=GREEN)
    ax.text(cx, 0.88, r"Local degree-$N$ orientation", ha="center", va="center", fontsize=9.3, color=INK)
    ax.text(cx, 0.54, r"Poincaré self-duality $\Rightarrow$ Signature!", ha="center", va="center", fontsize=9.0, fontweight="bold", color=GREEN)

    # Panel B: Raymond's shrinking cascade U_0 > U_1 > ... -> {y_0}
    _card(ax, 5.75, 0.25, 4.60, 3.65, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(8.05, 3.66, r"B. Why Raymond $clc^1_{\mathbb{F}_p}$ Doesn't Contradict", ha="center", va="center",
            fontsize=11.3, fontweight="bold", color=BLUE)

    # Nested shrinking ellipses around y_0
    ex, ey = 8.05, 2.38
    for (ew, eh, col, lbl, lx) in [
        (3.80, 1.90, BLUE, r"$U_0$", 9.62),
        (2.85, 1.42, TEAL, r"$U_1$", 9.15),
        (1.90, 0.96, GREEN, r"$U_2$", 8.70),
        (1.02, 0.54, GOLD, r"$U_3$", 8.38),
    ]:
        ax.add_patch(Ellipse((ex, ey), ew, eh, facecolor=CARD_BG, alpha=0.65, edgecolor=col, lw=1.9, zorder=3))
        ax.text(lx, ey + eh * 0.26, lbl, ha="center", va="center", fontsize=10.2, fontweight="bold", color=col, zorder=6)
    ax.plot(ex, ey, "o", ms=7.0, color=RED, zorder=7)
    ax.text(ex, ey - 0.14, r"$y_0$", ha="center", va="top", fontsize=10.5, fontweight="bold", color=RED, zorder=7)

    _card(ax, 6.00, 0.42, 4.10, 0.88, fc=CARD_BG, ec=BLUE, lw=1.4, z=4)
    ax.text(8.05, 1.02, r"$p$-covers trivialize only on shrinking $U_0 \supset U_1 \supset \cdots$",
            ha="center", va="center", fontsize=9.6, color=INK, zorder=5)
    ax.text(8.05, 0.66, r"Intersection $\bigcap_k U_k = \{y_0\}$ has $\dim_{\mathbb{Z}}(\{y_0\}) = 0 \leq N$ (no crash!)",
            ha="center", va="center", fontsize=9.5, fontweight="bold", color=BLUE, zorder=5)

    _save(fig, "fig02_menger_wall")


# ==============================================================================
# FIG 03: Two-Mode Fourier-Haar Map: Coset Bumps -> Unitary Sphere S^{2M-1}
# ==============================================================================
def draw_fig03():
    W, H = 10.6, 5.0
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Two-Mode Fourier–Haar Averaging: From Coset Bumps to Rigid Unitary Rotations",
        r"Mode $0$ preserves Brouwer degree $1$; Mode $\chi_k$ turns wild $H$-orbits into free $C_{p^k}$-rotations on $S^{2M-1}$.",
    )

    # Panel A: Compact ball with p^k disjoint cosets & bump function
    _card(ax, 0.25, 0.25, 4.65, 3.85, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(2.58, 3.86, r"A. Disjoint $p^k H$-Cosets in Chart $Z^+$", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=GOLD)

    # Chart disk
    cx, cy = 2.58, 2.38
    ax.add_patch(Circle((cx, cy), 1.18, facecolor=CARD_BG, edgecolor=MUTED, lw=1.6, ls="--", zorder=3))
    ax.text(1.62, 3.40, r"$\overline{B(0,2)} \subset \mathbb{R}^N$", ha="center", va="center", fontsize=9.8, color=MUTED)

    # 3 coset clusters (illustrating p^k = 3)
    angles = [np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3]
    colors = [RED, BLUE, GREEN]
    labels = [r"$(p^k H)\cdot x_0$", r"$g(p^k H)\cdot x_0$", r"$g^2(p^k H)\cdot x_0$"]
    bump_lbls = [r"$\phi_{x_0} \equiv 1$", r"$\phi_{x_0} \equiv 0$", r"$\phi_{x_0} \equiv 0$"]
    for ang, col, lbl, bl in zip(angles, colors, labels, bump_lbls):
        px = cx + 0.62 * np.cos(ang)
        py = cy + 0.56 * np.sin(ang)
        ax.add_patch(Ellipse((px, py), 0.72, 0.40, facecolor=TINT_RED if col == RED else TINT_GRAY,
                             edgecolor=col, lw=2.0, zorder=4))
        # Cantor points inside coset
        for d in [-0.20, -0.10, 0.0, 0.10, 0.20]:
            ax.plot(px + d, py, "o", ms=3.2, color=col, zorder=5)
        tx = cx + 1.48 * np.cos(ang) if abs(np.cos(ang)) > 0.2 else cx
        ty = py + (0.42 if np.sin(ang) > 0.5 else -0.38)
        ax.text(px, ty, f"{lbl}\n{bl}", ha="center", va="center", fontsize=9.0, fontweight="bold", color=col, zorder=6)

    # Formula bar at bottom of A
    _card(ax, 0.45, 0.42, 4.25, 0.66, fc=CARD_BG, ec=GOLD, lw=1.4, z=4)
    ax.text(2.58, 0.75, r"$f_{x_0}(x) := \int_H \overline{\chi_k(h)}\,\phi_{x_0}(h\cdot x)\,d\mu_H(h) \in \mathbb{C}$",
            ha="center", va="center", fontsize=10.6, color=INK, zorder=5)

    # Big arrow between A and B
    _arrow(ax, (4.94, 2.38), (5.56, 2.38), color=BLUE, lw=2.6, mutation=18)
    ax.text(5.25, 2.72, r"$\mathcal{F}_k$", ha="center", va="center", fontsize=12.0, fontweight="bold", color=BLUE)

    # Panel B: Two-mode target S^N x S^{2M-1}
    _card(ax, 5.62, 0.25, 4.73, 3.85, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(7.98, 3.86, r"B. Equivariant Phase on $S^{2M-1} \subset \mathbb{C}^M$", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=BLUE)

    # Mode 0 pill
    _card(ax, 5.88, 3.06, 4.20, 0.56, fc=TINT_GREEN, ec=GREEN, lw=1.5, z=3)
    ax.text(7.98, 3.34, r"Mode $0$: $F_0(x) = \int_H h\cdot x\,d\mu_H$ ($H$-invariant, $\deg = 1$)",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=GREEN, zorder=5)

    # Unitary circle / sphere S^{2M-1} with 3 rotated dots and gap Delta_lens
    sx, sy, sr = 7.25, 1.88, 0.88
    ax.add_patch(Circle((sx, sy), sr, facecolor=CARD_BG, edgecolor=BLUE, lw=2.2, zorder=3))
    pts = []
    for j, (ang, col) in enumerate(zip([np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3], colors)):
        px, py = sx + sr * np.cos(ang), sy + sr * np.sin(ang)
        pts.append((px, py))
        ax.plot(px, py, "o", ms=9.0, color=col, zorder=6)
    ax.text(sx, sy + 0.06, r"$S^{2M-1}$", ha="center", va="center", fontsize=11.5, fontweight="bold", color=BLUE, zorder=5)
    ax.text(sx, sy - 0.22, r"$\zeta = e^{2\pi i / p^k}$", ha="center", va="center", fontsize=9.5, color=MUTED, zorder=5)

    # Curved rotation arrow + chord Delta_lens
    ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color=RED, lw=1.8, ls="--", zorder=5)
    ax.text((pts[0][0] + pts[1][0]) / 2 - 0.24, (pts[0][1] + pts[1][1]) / 2 + 0.12,
            r"$\Delta_{\mathrm{lens}}$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=RED)

    # Parity-safe exponent box on right of B
    _card(ax, 8.42, 1.18, 1.72, 1.50, fc=TINT_RED, ec=RED, lw=1.6, z=3)
    ax.text(9.28, 2.44, r"Minimal $k(p)$", ha="center", va="center", fontsize=10.2, fontweight="bold", color=RED, zorder=5)
    ax.text(9.28, 2.02, r"$p \geq 3 \Rightarrow k=1$" + "\n" + r"($p > 2$)", ha="center", va="center", fontsize=9.4, color=INK, zorder=5)
    ax.text(9.28, 1.48, r"$p = 2 \Rightarrow k=2$" + "\n" + r"($2^2 = 4 > 2$)", ha="center", va="center", fontsize=9.4, fontweight="bold", color=RED, zorder=5)

    # Bottom equivariance law
    ax.text(7.98, 0.56, r"$\widetilde{\rho}_k(g\cdot x) = e^{2\pi i/p^k}\,\widetilde{\rho}_k(x)$  (strict free $C_{p^k}$-action!)",
            ha="center", va="center", fontsize=10.2, fontweight="bold", color=BLUE)

    _save(fig, "fig03_coset_bump_fourier")


# ==============================================================================
# FIG 04: Strict Pullback Square onto Smooth Lens Space L^{2M-1}(p^k)
# ==============================================================================
def draw_fig04():
    W, H = 10.6, 5.0
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"The Pullback Classifying Hinge onto the Smooth Lens Space $L^{2M-1}(p^k)$",
        r"Exporting the mod-$p^k$ cover off the wild nowhere-$1$-LC base $Z^+/H$ onto a smooth compact manifold with ball excision.",
    )

    # Panel A: Strict pullback square
    _card(ax, 0.25, 0.25, 5.05, 3.85, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(2.78, 3.86, r"A. Strict Pullback of $p^k$-Sheeted Covers", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=BLUE)

    # 4 nodes of pullback square
    _card(ax, 0.55, 2.65, 1.85, 0.85, fc=CARD_BG, ec=BLUE, lw=1.8, z=4)
    ax.text(1.48, 3.20, r"$Z^+/(p^k H)$", ha="center", va="center", fontsize=11.2, fontweight="bold", color=BLUE, zorder=5)
    ax.text(1.48, 2.86, r"($p^k$ cosets)", ha="center", va="center", fontsize=9.2, color=MUTED, zorder=5)

    _card(ax, 3.25, 2.65, 1.80, 0.85, fc=CARD_BG, ec=GREEN, lw=1.8, z=4)
    ax.text(4.15, 3.20, r"$S^{2M-1}$", ha="center", va="center", fontsize=11.5, fontweight="bold", color=GREEN, zorder=5)
    ax.text(4.15, 2.86, r"(free rotation)", ha="center", va="center", fontsize=9.2, color=MUTED, zorder=5)

    _card(ax, 0.55, 0.82, 1.85, 0.88, fc=TINT_RED, ec=RED, lw=1.8, z=4)
    ax.text(1.48, 1.40, r"$Z^+/H \subset Y$", ha="center", va="center", fontsize=11.0, fontweight="bold", color=RED, zorder=5)
    ax.text(1.48, 1.04, r"(wild, nowhere $1$-LC)", ha="center", va="center", fontsize=9.0, color=RED, zorder=5)

    _card(ax, 3.25, 0.82, 1.80, 0.88, fc=TINT_GREEN, ec=GREEN, lw=2.0, z=4)
    ax.text(4.15, 1.40, r"$L^{2M-1}(p^k)$", ha="center", va="center", fontsize=11.2, fontweight="bold", color=GREEN, zorder=5)
    ax.text(4.15, 1.04, r"(smooth compact!)", ha="center", va="center", fontsize=9.2, color=GREEN, zorder=5)

    # Pullback corner symbol cleanly inside the commutative square
    ax.plot([1.70, 1.98, 1.98], [2.26, 2.26, 2.52], color=INK, lw=1.6, zorder=5)

    # Arrows
    _arrow(ax, (2.44, 3.08), (3.21, 3.08), color=BLUE, lw=2.2)
    ax.text(2.82, 3.30, r"$\widetilde{\rho}_k$", ha="center", va="center", fontsize=11.2, fontweight="bold", color=BLUE)
    _arrow(ax, (2.44, 1.26), (3.21, 1.26), color=GREEN, lw=2.2)
    ax.text(2.82, 1.50, r"$\bar{\rho}_k$", ha="center", va="center", fontsize=11.2, fontweight="bold", color=GREEN)
    _arrow(ax, (1.48, 2.62), (1.48, 1.74), color=INK, lw=2.1)
    ax.text(1.22, 2.18, r"$C_{p^k}$", ha="right", va="center", fontsize=10.5, fontweight="bold", color=INK)
    _arrow(ax, (4.15, 2.62), (4.15, 1.74), color=GREEN, lw=2.1)
    ax.text(4.32, 2.18, r"$\pi_k$" + "\n" + r"($C_{p^k}$)", ha="left", va="center", fontsize=10.0, fontweight="bold", color=GREEN)

    ax.text(2.78, 0.46, r"Compact Hausdorff bijection $\Rightarrow$ strict pullback homeomorphism",
            ha="center", va="center", fontsize=9.4, fontweight="bold", color=BLUE)

    # Panel B: Geodesic ball cover downstairs & separated spherical caps upstairs
    _card(ax, 5.50, 0.25, 4.85, 3.85, fc=TINT_GREEN, ec=GREEN, lw=1.8)
    ax.text(7.92, 3.86, r"B. Trivial Caps Upstairs, Ball Cover Downstairs", ha="center", va="center",
            fontsize=11.3, fontweight="bold", color=GREEN)

    # Upstairs S^{2M-1}: p^k separated spherical caps
    _card(ax, 5.75, 2.34, 4.35, 1.25, fc=CARD_BG, ec=BLUE, lw=1.6, z=3)
    ax.text(7.92, 3.40, r"Upstairs in $S^{2M-1}$: $C_{p^k}$ permutes $p^k$ isometric caps",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=BLUE, zorder=5)
    cap_xs = [6.35, 7.35, 8.35, 9.48]
    cap_lbls = [r"$g^0\widetilde{U}_\alpha$", r"$g^1\widetilde{U}_\alpha$", r"$g^2\widetilde{U}_\alpha$", r"$g^{p^k-1}\widetilde{U}_\alpha$"]
    for i, (cx, cl) in enumerate(zip(cap_xs, cap_lbls)):
        ax.add_patch(Circle((cx, 2.82), 0.34, facecolor=TINT_BLUE, edgecolor=BLUE, lw=1.8, zorder=4))
        ax.text(cx, 2.82, cl, ha="center", va="center", fontsize=8.8, fontweight="bold", color=BLUE, zorder=5)
    # Gap annotation between cap 0 and cap 1
    _arrow(ax, (6.72, 2.82), (6.98, 2.82), color=RED, lw=1.7, mutation=10, style="<|-|>")
    ax.text(6.85, 2.52, r"$\Delta_{\mathrm{lens}}>0$", ha="center", va="center", fontsize=8.6, fontweight="bold", color=RED, zorder=6)
    ax.text(8.92, 2.82, r"$\cdots$", ha="center", va="center", fontsize=14.0, color=MUTED, zorder=5)

    # Projection arrow pi_k
    _arrow(ax, (7.92, 2.30), (7.92, 1.84), color=GREEN, lw=2.3, mutation=16)
    ax.text(8.08, 2.07, r"$\pi_k$ ($p^k:1$ unbranched cover)", ha="left", va="center", fontsize=9.5, fontweight="bold", color=GREEN)

    # Downstairs L^{2M-1}(p^k): overlapping geodesic balls U_1 .. U_s
    _card(ax, 5.75, 0.42, 4.35, 1.38, fc=CARD_BG, ec=GREEN, lw=1.6, z=3)
    ax.text(7.92, 1.58, r"Downstairs $L^{2M-1}(p^k) = U_1 \cup U_2 \cup \cdots \cup U_s$ (smooth!)",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=GREEN, zorder=5)
    ball_spec = [(6.35, BLUE, r"$U_1$"), (7.05, TEAL, r"$U_2$"), (7.75, GOLD, r"$U_3$"), (9.45, RED, r"$U_s$")]
    for bx, bc, bl in ball_spec:
        ax.add_patch(Circle((bx, 0.96), 0.42, facecolor=TINT_GRAY, alpha=0.80, edgecolor=bc, lw=2.0, zorder=4))
        ax.text(bx, 0.96, bl, ha="center", va="center", fontsize=10.5, fontweight="bold", color=bc, zorder=5)
    ax.text(8.60, 0.96, r"$\cdots$", ha="center", va="center", fontsize=14.0, color=MUTED, zorder=5)

    _save(fig, "fig04_pullback_lens_square")


# ==============================================================================
# FIG 05: Iterated Sheet-Peeling (nu_k^s = 0) & Off-Q_i Trace Vanishing
# ==============================================================================
def draw_fig05():
    W, H = 10.6, 5.1
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Iterated Sheet-Peeling ($\nu_k^s = 0$) and Off-$Q_i$ Signature Trace Vanishing",
        r"Peeling one contractible geodesic ball per application of $\nu_k = p^k\mathrm{id} - \tau_k$ replaces spectral sequences.",
    )

    # Top panel: Visual ball-peeling cascade
    _card(ax, 0.25, 2.28, 10.10, 1.92, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(5.30, 3.96, r"A. Ball-by-Ball Peeling on $L^{2M-1}(p^k) = U_1 \cup \cdots \cup U_s$  (on each $U_\alpha$, $\pi_k^{-1}(U_\alpha) \cong U_\alpha \times C_{p^k} \Rightarrow \nu_k|_{U_\alpha}=0$)",
            ha="center", va="center", fontsize=10.4, fontweight="bold", color=BLUE)

    stages = [
        (1.30, 4, r"$W_s$ (all $s$ balls)", BLUE),
        (3.85, 3, r"$W_{s-1}$ (peel $U_s$)", TEAL),
        (6.40, 2, r"$W_{s-2}$ (peel $U_{s-1}$)", GOLD),
        (9.10, 0, r"$W_0 = \varnothing \Rightarrow 0$", RED),
    ]
    ball_cols = [BLUE, TEAL, GOLD, RED]
    for sx, n_left, lbl, col in stages:
        _card(ax, sx - 0.92, 2.48, 1.84, 1.24, fc=CARD_BG, ec=col, lw=1.7, z=3)
        ax.text(sx, 2.66, lbl, ha="center", va="center", fontsize=9.4, fontweight="bold", color=col, zorder=5)
        if n_left > 0:
            xs_b = np.linspace(sx - 0.50, sx + 0.50, 4)
            for idx in range(4):
                alive = idx < n_left
                ax.add_patch(Circle((xs_b[idx], 3.24), 0.22,
                                    facecolor=TINT_BLUE if alive else "none",
                                    edgecolor=ball_cols[idx] if alive else "#c9c4b8",
                                    lw=1.9 if alive else 1.2,
                                    ls="-" if alive else ":", zorder=4))
                if not alive:
                    ax.plot([xs_b[idx] - 0.14, xs_b[idx] + 0.14], [3.10, 3.38], color=RED, lw=1.4, zorder=5)
        else:
            ax.text(sx, 3.22, r"$\nu_k^s([X]) = 0$", ha="center", va="center",
                    fontsize=12.0, fontweight="bold", color=RED, zorder=5)

    for xa, xb in [(2.25, 2.90), (4.80, 5.45), (7.35, 8.15)]:
        _arrow(ax, (xa, 3.12), (xb, 3.12), color=RED, lw=2.3, mutation=16)
        ax.text((xa + xb) / 2, 3.36, r"$\nu_k$" if xa < 7.0 else r"$\cdots\nu_k$",
                ha="center", va="center", fontsize=10.5, fontweight="bold", color=RED)

    # Bottom Panel B: Sheet permutation trace test (g in Q_i vs g not in Q_i)
    _card(ax, 0.25, 0.25, 4.90, 1.85, fc=TINT_GREEN, ec=GREEN, lw=1.8)
    ax.text(2.70, 1.86, r"B1. Sheet-Fixing $g \in Q_i = p^k G_i$", ha="center", va="center",
            fontsize=11.0, fontweight="bold", color=GREEN)
    for j, cx in enumerate([1.15, 2.18, 3.21, 4.24]):
        ax.add_patch(Circle((cx, 1.18), 0.24, facecolor=CARD_BG, edgecolor=GREEN, lw=1.8, zorder=4))
        ax.text(cx, 1.18, f"S{j+1}", ha="center", va="center", fontsize=9.2, fontweight="bold", color=GREEN, zorder=5)
        # self-loop arrow
        ax.add_patch(Arc((cx, 1.48), 0.26, 0.20, theta1=-30, theta2=210, color=GREEN, lw=1.6, zorder=5))
    ax.text(2.70, 0.56, r"Fixes all $p^k$ sheets $\Rightarrow \mathrm{tr}_{\mathbb{Q}[C_{p^k}]}(g) = p^k \Rightarrow \nu_k$ kills nothing",
            ha="center", va="center", fontsize=9.3, color=INK)

    _card(ax, 5.45, 0.25, 4.90, 1.85, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(7.90, 1.86, r"B2. Sheet-Moving $g \in G_i \setminus Q_i$", ha="center", va="center",
            fontsize=11.0, fontweight="bold", color=RED)
    s_xs = [6.35, 7.38, 8.41, 9.44]
    for j, cx in enumerate(s_xs):
        ax.add_patch(Circle((cx, 1.18), 0.24, facecolor=CARD_BG, edgecolor=RED, lw=1.8, zorder=4))
        ax.text(cx, 1.18, f"S{j+1}", ha="center", va="center", fontsize=9.2, fontweight="bold", color=RED, zorder=5)
    for j in range(3):
        _arrow(ax, (s_xs[j] + 0.26, 1.26), (s_xs[j + 1] - 0.26, 1.26), color=RED, lw=1.8, rad=-0.25, mutation=12)
    _arrow(ax, (s_xs[3] - 0.14, 0.96), (s_xs[0] + 0.14, 0.96), color=RED, lw=1.6, rad=-0.16, ls="--", mutation=12)
    ax.text(7.90, 0.56, r"$0$ fixed sheets $\Rightarrow (p^k)^s\,\mathrm{Sign}_{G_i}(g) = 0 \;\Rightarrow\; \mathrm{Sign}_{G_i}(g) = 0$!",
            ha="center", va="center", fontsize=9.5, fontweight="bold", color=RED)

    _save(fig, "fig05_sheet_peeling_balls")


# ==============================================================================
# FIG 06: Witt Cobordism as 5-Manifold Tube & Reflection J = 2E - 1
# ==============================================================================
def draw_fig06():
    W, H = 10.6, 4.8
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Witt Equivalence as Oriented $5$-Manifold Cobordism and Reflection $J = 2E - 1$",
        r"Subdivision invariance comes from half-dimensional Lagrangians $L = L^\perp$; reflection flips oscillation and doubles the average.",
    )

    # Panel A: 5-manifold cobordism W^5
    _card(ax, 0.25, 0.25, 4.85, 3.65, fc=TINT_PURPLE, ec=PURPLE, lw=1.8)
    ax.text(2.68, 3.66, r"A. Witt Equivalence = $5$-Manifold Cobordism", ha="center", va="center",
            fontsize=11.3, fontweight="bold", color=PURPLE)

    # Draw cobordism tube W^5
    xs = np.linspace(1.25, 4.10, 80)
    y_up = 2.95 - 0.22 * np.sin(np.pi * (xs - 1.25) / 2.85)
    y_dn = 1.65 + 0.22 * np.sin(np.pi * (xs - 1.25) / 2.85)
    ax.fill_between(xs, y_dn, y_up, color=TINT_GOLD, zorder=3)
    ax.plot(xs, y_up, color=GOLD, lw=2.2, zorder=4)
    ax.plot(xs, y_dn, color=GOLD, lw=2.2, zorder=4)

    # Left boundary X_1^4
    ax.add_patch(Ellipse((1.25, 2.30), 0.44, 1.30, facecolor=TINT_BLUE, edgecolor=BLUE, lw=2.3, zorder=5))
    ax.text(0.68, 2.30, r"$X_1^4$" + "\n" + r"$(+B_1)$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=BLUE)

    # Right boundary -X_2^4
    ax.add_patch(Ellipse((4.10, 2.30), 0.44, 1.30, facecolor=TINT_RED, edgecolor=RED, lw=2.3, zorder=5))
    ax.text(4.68, 2.30, r"$-X_2^4$" + "\n" + r"$(-B_2)$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=RED)

    ax.text(2.68, 2.42, r"Compact $W^5$", ha="center", va="center", fontsize=11.5, fontweight="bold", color=GOLD, zorder=6)
    ax.text(2.68, 2.08, r"$\partial W^5 = X_1^4 \sqcup (-X_2^4)$", ha="center", va="center", fontsize=9.8, color=INK, zorder=6)

    _card(ax, 0.50, 0.42, 4.35, 0.96, fc=CARD_BG, ec=PURPLE, lw=1.5, z=4)
    ax.text(2.68, 1.06, r"Poincaré–Lefschetz: $L = \ker(H_2(\partial W^5)\to H_2(W^5)) = L^\perp$",
            ha="center", va="center", fontsize=9.6, color=INK, zorder=5)
    ax.text(2.68, 0.68, r"Metabolic ($\sigma = 0$) $\;\Rightarrow\; \sigma(X_1^4) = \sigma(X_2^4)$ under subdivision!",
            ha="center", va="center", fontsize=9.6, fontweight="bold", color=PURPLE, zorder=5)

    # Panel B: Reflection J = 2E - 1 on Avg vs Osc
    _card(ax, 5.30, 0.25, 5.05, 3.65, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(7.82, 3.66, r"B. Reflection $J = 2E - 1$: Average vs. Oscillation", ha="center", va="center",
            fontsize=11.3, fontweight="bold", color=GOLD)

    # Left sub-box: Orbit-Average Ez
    _card(ax, 5.52, 1.16, 2.22, 2.22, fc=CARD_BG, ec=GREEN, lw=1.8, z=3)
    ax.text(6.63, 3.16, r"Orbit-Average $Ez$", ha="center", va="center", fontsize=10.4, fontweight="bold", color=GREEN, zorder=5)
    ax.plot([5.76, 7.50], [2.56, 2.56], color=GREEN, lw=2.8, zorder=4)
    for px in np.linspace(5.86, 7.40, 4):
        ax.plot(px, 2.56, "o", ms=6.0, color=GREEN, zorder=5)
    ax.text(6.63, 2.16, r"$J(vw) = +vw$", ha="center", va="center", fontsize=10.2, fontweight="bold", color=GREEN, zorder=5)
    ax.text(6.63, 1.78, r"Copy 1: $+b_0$" + "\n" + r"Copy 2: $+b_0$", ha="center", va="center", fontsize=9.6, color=INK, zorder=5)
    ax.text(6.63, 1.36, r"DOUBLES to $2[\mathbb{CP}^2]$", ha="center", va="center", fontsize=9.6, fontweight="bold", color=GREEN, zorder=5)

    # Right sub-box: Sheet-Oscillation (1-E)z
    _card(ax, 7.90, 1.16, 2.22, 2.22, fc=CARD_BG, ec=RED, lw=1.8, z=3)
    ax.text(9.01, 3.16, r"Oscillation $(1-E)z$", ha="center", va="center", fontsize=10.4, fontweight="bold", color=RED, zorder=5)
    wx = np.linspace(8.12, 9.90, 80)
    wy = 0.24 * np.sin(2 * np.pi * (wx - 8.12) / 1.78)
    ax.plot(wx, 2.56 + wy, color=BLUE, lw=2.3, zorder=4)
    ax.plot(wx, 2.56 - wy, color=RED, lw=2.3, ls="--", zorder=4)
    ax.text(9.01, 2.16, r"$J((1\!-\!E)z) = -(1\!-\!E)z$", ha="center", va="center", fontsize=9.6, fontweight="bold", color=RED, zorder=5)
    ax.text(9.01, 1.78, r"Copy 1: $+B$" + "\n" + r"Copy 2: $-B$ (flipped)", ha="center", va="center", fontsize=9.6, color=INK, zorder=5)
    ax.text(9.01, 1.36, r"CANCELS ($\sigma = 0$)", ha="center", va="center", fontsize=9.6, fontweight="bold", color=RED, zorder=5)

    ax.text(7.82, 0.78, r"$J^2 = (2E - 1)^2 = \mathrm{id}_M$ directly on free module $M$",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=GOLD)
    ax.text(7.82, 0.48, r"(no Karoubi idempotent splitting required!)",
            ha="center", va="center", fontsize=9.3, color=MUTED)

    _save(fig, "fig06_witt_cobordism_reflection")


# ==============================================================================
# FIG 07: The 4x2 Free-Module Lagrangian iota = Three Diagonal Cylinders
# ==============================================================================
def draw_fig07():
    W, H = 10.6, 4.7
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"The $4\times 2$ Free-Module Lagrangian $\iota$: Three Literal Diagonal Cylinders",
        r"$\iota(z, w) = (z,\; (1-E)z + vw,\; uz,\; w)$ pairs $[M,B]\oplus[M,B\circ J]\oplus[-C,b_0]\oplus[-C,b_0]$ with zero Karoubi completion.",
    )

    cyl_specs = [
        (0.28, RED, TINT_RED, "Cylinder 1: Oscillation",
         "Copy 1\nOsc (+B)", "Copy 2\nOsc (-B)",
         r"$\iota((1-E)z, 0) = ((1-E)z, (1-E)z, 0, 0)$",
         r"Cancels $+B \oplus (-B)$ directly"),
        (3.68, GREEN, TINT_GREEN, "Cylinder 2: Copy-1 Avg",
         "Copy 1\nAvg (+b₀)", "1st -CP²\n(-b₀)",
         r"$\iota(vw_1, 0) = (vw_1, 0, w_1, 0)$",
         r"Pairs Copy-1 average with 1st $-b_0$"),
        (7.08, PURPLE, TINT_PURPLE, "Cylinder 3: Copy-2 Avg",
         "Copy 2\nAvg (+b₀)", "2nd -CP²\n(-b₀)",
         r"$\iota(0, w_2) = (0, vw_2, 0, w_2)$",
         r"Pairs Copy-2 average with 2nd $-b_0$"),
    ]

    for x0, col, tint, title, l_lbl, r_lbl, eq, desc in cyl_specs:
        _card(ax, x0, 1.05, 3.24, 2.82, fc=CARD_BG, ec=col, lw=1.9, z=2)
        ax.text(x0 + 1.62, 3.64, title, ha="center", va="center", fontsize=11.0, fontweight="bold", color=col, zorder=5)

        # Draw horizontal cylinder
        cy_c = 2.68
        lx, rx = x0 + 0.92, x0 + 2.32
        ax.add_patch(Rectangle((lx, cy_c - 0.36), rx - lx, 0.72, facecolor=tint, edgecolor="none", zorder=3))
        ax.plot([lx, rx], [cy_c + 0.36, cy_c + 0.36], color=col, lw=2.0, zorder=4)
        ax.plot([lx, rx], [cy_c - 0.36, cy_c - 0.36], color=col, lw=2.0, zorder=4)
        ax.add_patch(Ellipse((lx, cy_c), 0.28, 0.72, facecolor=CARD_BG, edgecolor=col, lw=2.0, zorder=5))
        ax.add_patch(Ellipse((rx, cy_c), 0.28, 0.72, facecolor=tint, edgecolor=col, lw=2.0, zorder=5))
        ax.text((lx + rx) / 2, cy_c, r"$\times [0,1]$", ha="center", va="center", fontsize=10.2, fontweight="bold", color=col, zorder=6)

        ax.text(x0 + 0.42, cy_c, l_lbl, ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK, zorder=6)
        ax.text(x0 + 2.82, cy_c, r_lbl, ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK, zorder=6)

        ax.text(x0 + 1.62, 1.82, eq, ha="center", va="center", fontsize=9.0, color=INK, zorder=5)
        ax.text(x0 + 1.62, 1.34, desc, ha="center", va="center", fontsize=9.3, fontweight="bold", color=col, zorder=5)

    # Bottom banner: strict left inverse & Witt conclusion
    _card(ax, 0.28, 0.22, 10.04, 0.66, fc=TINT_BLUE, ec=BLUE, lw=1.8, z=3)
    ax.text(5.30, 0.55,
            r"Strict left inverse $\pi_{\mathrm{left}}(x_1, x_2, c_3, c_4) = (x_1, c_4)$ gives $\pi_{\mathrm{left}}\circ\iota = \mathrm{id}$ and $(\mathrm{im}\,\iota)^\perp = \mathrm{im}\,\iota \;\Rightarrow\; [M,B]+[M,B\circ J] = 2[\mathbb{CP}^2]$ ($\sigma = +2$)",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=BLUE, zorder=5)

    _save(fig, "fig07_three_cylinder_iota")


# ==============================================================================
# FIG 08: Dual Inverse Limits (2-Tier Cover + Shrinking Triangulation Gate i_0)
# ==============================================================================
def draw_fig08():
    W, H = 10.6, 5.0
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Synchronized Dual Inverse Limits: Two-Tier Covers and the Microscope Gate $i_0$",
        r"For every stage $i \geq i_0$, mesh + Edwards–Kirby blur falls below $\Delta_{\mathrm{lens}}$, keeping simplices inside single balls $U_\alpha$.",
    )

    # Panel A: Two-tier covering factorization
    _card(ax, 0.25, 0.25, 4.45, 3.85, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(2.48, 3.86, r"A. Two-Tier Cover ($a_i \geq k$)", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=BLUE)

    # Vertical tower E_{a_i} -> E_k -> Y
    nodes = [
        (3.26, TINT_PURPLE, PURPLE, r"$E_{a_i} = M^N / K_i$", r"group $G_i = C_{p^{a_i}}$"),
        (2.06, TINT_TEAL, TEAL, r"$E_k = M^N / (p^k H)$", r"pullback $C_{p^k}$-cover"),
        (0.86, TINT_RED, RED, r"$Y = M^N / H$", r"orbit base"),
    ]
    for ny, fc, ec, title, sub in nodes:
        _card(ax, 0.72, ny - 0.36, 3.52, 0.72, fc=fc, ec=ec, lw=1.8, z=4)
        ax.text(2.48, ny + 0.10, title, ha="center", va="center", fontsize=11.0, fontweight="bold", color=ec, zorder=5)
        ax.text(2.48, ny - 0.18, sub, ha="center", va="center", fontsize=9.2, color=MUTED, zorder=5)

    _arrow(ax, (2.48, 2.88), (2.48, 2.44), color=PURPLE, lw=2.2)
    ax.text(2.62, 2.66, r"$Q_i = p^k G_i \cong C_{p^{a_i-k}}$", ha="left", va="center", fontsize=9.8, fontweight="bold", color=PURPLE)
    _arrow(ax, (2.48, 1.68), (2.48, 1.24), color=TEAL, lw=2.2)
    ax.text(2.62, 1.46, r"$G_i / Q_i \cong C_{p^k}$", ha="left", va="center", fontsize=9.8, fontweight="bold", color=TEAL)

    # Panel B: Microscope Gate i_0 (mesh eta_i + blur beta_i < Delta_lens)
    _card(ax, 4.92, 0.25, 5.43, 3.85, fc=TINT_GRAY, ec=INK, lw=1.8)
    ax.text(7.64, 3.86, r"B. Triangulation Refinement Past Gate $i = i_0$", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=INK)

    # Plot axes inside panel B
    ax_x0, ax_x1 = 5.55, 9.95
    ax_y0, ax_y1 = 1.05, 3.40
    # Red coarse zone & green resolved zone
    x_gate = 7.42
    ax.add_patch(Rectangle((ax_x0, ax_y0), x_gate - ax_x0, ax_y1 - ax_y0, facecolor=TINT_RED, alpha=0.65, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((x_gate, ax_y0), ax_x1 - x_gate, ax_y1 - ax_y0, facecolor=TINT_GREEN, alpha=0.65, edgecolor="none", zorder=3))

    # Axes lines
    _arrow(ax, (ax_x0, ax_y0), (ax_x1 + 0.12, ax_y0), color=INK, lw=1.8, mutation=14)
    _arrow(ax, (ax_x0, ax_y0), (ax_x0, ax_y1 + 0.10), color=INK, lw=1.8, mutation=14)
    ax.text(ax_x1, ax_y0 - 0.24, r"stage $i$", ha="right", va="center", fontsize=10.2, fontweight="bold", color=INK)
    ax.text(ax_x0 - 0.10, ax_y1 - 0.15, "scale", ha="right", va="center", fontsize=9.8, fontweight="bold", color=INK, rotation=90)

    # Horizontal threshold Delta_lens
    y_del = 2.02
    ax.plot([ax_x0, ax_x1], [y_del, y_del], color=GOLD, lw=2.2, ls="--", zorder=5)
    ax.text(ax_x1 - 0.06, y_del + 0.16, r"fixed lens gap $\Delta_{\mathrm{lens}} > 0$",
            ha="right", va="center", fontsize=9.6, fontweight="bold", color=GOLD, zorder=6)

    # Decaying curve eta_i + beta_i
    xs_c = np.linspace(ax_x0 + 0.12, ax_x1 - 0.08, 100)
    t = (xs_c - ax_x0) / (ax_x1 - ax_x0)
    ys_c = ax_y0 + 0.12 + 2.15 * np.exp(-2.85 * t)
    ax.plot(xs_c, ys_c, color=BLUE, lw=2.8, zorder=6)
    ax.text(6.35, 3.06, r"$\eta_i + \beta_i \downarrow 0$", ha="center", va="center", fontsize=10.8, fontweight="bold", color=BLUE, zorder=7)

    # Vertical gate line i = i_0
    ax.plot([x_gate, x_gate], [ax_y0, ax_y1], color=GREEN, lw=2.2, ls="-", zorder=6)
    ax.text(x_gate, ax_y0 - 0.24, r"$i = i_0$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=GREEN)

    # Zone labels
    ax.text((ax_x0 + x_gate) / 2, 1.38, "Coarse\n(discarded\nin germ)", ha="center", va="center", fontsize=9.4, fontweight="bold", color=RED, zorder=6)
    ax.text((x_gate + ax_x1) / 2, 2.75, r"Resolved Tail ($i \geq i_0$):" + "\n" + r"$\sigma_i = +2$ AND $p^k \mid \sigma_i$",
            ha="center", va="center", fontsize=10.0, fontweight="bold", color=GREEN, zorder=6)

    ax.text(7.64, 0.48, r"Germ group $\prod \mathbb{Z} / \bigoplus \mathbb{Z}$ discards only the finitely many coarse stages $i < i_0$.",
            ha="center", va="center", fontsize=9.4, fontweight="bold", color=INK)

    _save(fig, "fig08_dual_inverse_limits")


# ==============================================================================
# FIG 09: Three-Line Q_i-Subcover Fourier Restriction Wheels (p=3 & p=2)
# ==============================================================================
def draw_fig09():
    W, H = 10.6, 5.1
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Three-Line $Q_i$-Subcover Fourier Restriction: Zero Cyclotomic Polynomials!",
        r"$\mathrm{Sign}_{G_i}(g) = 0$ off $Q_i \;\Rightarrow\; m_j$ depends only on $\chi_j|_{Q_i} \;\Rightarrow\; \widehat{G_i} \to \widehat{Q_i}$ is $p^k$-to-$1 \;\Rightarrow\; p^k \mid \sigma_i$.",
    )

    # Panel A: Odd prime p = 3, k = 1 (C_9 -> C_3, 3-to-1)
    _card(ax, 0.25, 0.25, 4.95, 3.95, fc=TINT_PURPLE, ec=PURPLE, lw=1.8)
    ax.text(2.72, 3.96, r"A. Odd Prime $p = 3$, $k = 1$: $\widehat{C_9} \to \widehat{C_3}$ ($3$-to-$1$)",
            ha="center", va="center", fontsize=11.0, fontweight="bold", color=PURPLE)

    cx, cy, R = 2.02, 2.38, 1.12
    ax.add_patch(Circle((cx, cy), R, facecolor=CARD_BG, edgecolor=PURPLE, lw=1.8, zorder=3))
    tri_cols = [BLUE, GREEN, RED]
    pts9 = []
    for j in range(9):
        ang = np.pi / 2 - 2 * np.pi * j / 9
        px, py = cx + R * np.cos(ang), cy + R * np.sin(ang)
        pts9.append((px, py))
    # Inscribed triangles for each fiber mod 3
    for r_cls in range(3):
        tri = [pts9[r_cls], pts9[r_cls + 3], pts9[r_cls + 6]]
        ax.add_patch(Polygon(tri, closed=True, facecolor="none", edgecolor=tri_cols[r_cls], lw=1.7, ls="--", zorder=4))
    for j, (px, py) in enumerate(pts9):
        c = tri_cols[j % 3]
        ax.add_patch(Circle((px, py), 0.17, facecolor=c, edgecolor=CARD_BG, lw=1.3, zorder=6))
        ax.text(px, py, rf"$\chi_{j}$", ha="center", va="center", fontsize=8.8, fontweight="bold", color="white", zorder=7)
    ax.text(cx, cy, r"$\widehat{G_i}$", ha="center", va="center", fontsize=11.5, fontweight="bold", color=PURPLE, zorder=5)

    # Restriction arrow to small Q_i wheel
    _arrow(ax, (3.24, 2.38), (3.82, 2.38), color=PURPLE, lw=2.3, mutation=16)
    ax.text(3.53, 2.66, r"$3:1$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=PURPLE)

    qx, qy, qR = 4.46, 2.38, 0.46
    ax.add_patch(Circle((qx, qy), qR, facecolor=CARD_BG, edgecolor=PURPLE, lw=1.8, zorder=3))
    for j in range(3):
        ang = np.pi / 2 - 2 * np.pi * j / 3
        px, py = qx + qR * np.cos(ang), qy + qR * np.sin(ang)
        ax.add_patch(Circle((px, py), 0.15, facecolor=tri_cols[j], edgecolor=CARD_BG, lw=1.2, zorder=6))
    ax.text(qx, qy, r"$\widehat{Q_i}$", ha="center", va="center", fontsize=10.0, fontweight="bold", color=PURPLE, zorder=5)

    _card(ax, 0.48, 0.40, 4.50, 0.68, fc=CARD_BG, ec=PURPLE, lw=1.4, z=4)
    ax.text(2.73, 0.74, r"$m_r = m_{r+3} = m_{r+6} \in \mathbb{Z} \;\Rightarrow\; \sigma_i = 3(m_0 + m_1 + m_2) \in 3\mathbb{Z}$",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=PURPLE, zorder=5)

    # Panel B: Even prime p = 2, k = 2 (C_8 -> C_2, 4-to-1)
    _card(ax, 5.40, 0.25, 4.95, 3.95, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(7.88, 3.96, r"B. Even Prime $p = 2$, $k = 2$: $\widehat{C_8} \to \widehat{C_2}$ ($4$-to-$1$)",
            ha="center", va="center", fontsize=11.0, fontweight="bold", color=RED)

    cx2, cy2, R2 = 7.18, 2.38, 1.12
    ax.add_patch(Circle((cx2, cy2), R2, facecolor=CARD_BG, edgecolor=RED, lw=1.8, zorder=3))
    sq_cols = [BLUE, RED]
    pts8 = []
    for j in range(8):
        ang = np.pi / 2 - 2 * np.pi * j / 8
        pts8.append((cx2 + R2 * np.cos(ang), cy2 + R2 * np.sin(ang)))
    for r_cls in range(2):
        sq = [pts8[r_cls], pts8[r_cls + 2], pts8[r_cls + 4], pts8[r_cls + 6]]
        ax.add_patch(Polygon(sq, closed=True, facecolor="none", edgecolor=sq_cols[r_cls], lw=1.8, ls="--", zorder=4))
    for j, (px, py) in enumerate(pts8):
        c = sq_cols[j % 2]
        ax.add_patch(Circle((px, py), 0.17, facecolor=c, edgecolor=CARD_BG, lw=1.3, zorder=6))
        ax.text(px, py, rf"$\chi_{j}$", ha="center", va="center", fontsize=8.8, fontweight="bold", color="white", zorder=7)
    ax.text(cx2, cy2, r"$\widehat{G_i}$", ha="center", va="center", fontsize=11.5, fontweight="bold", color=RED, zorder=5)

    _arrow(ax, (8.54, 2.38), (9.08, 2.38), color=RED, lw=2.3, mutation=16)
    ax.text(8.81, 2.66, r"$4:1$", ha="center", va="center", fontsize=10.5, fontweight="bold", color=RED)

    qx2, qy2, qR2 = 9.62, 2.38, 0.44
    ax.add_patch(Circle((qx2, qy2), qR2, facecolor=CARD_BG, edgecolor=RED, lw=1.8, zorder=3))
    for j, ang in enumerate([np.pi / 2, -np.pi / 2]):
        px, py = qx2 + qR2 * np.cos(ang), qy2 + qR2 * np.sin(ang)
        ax.add_patch(Circle((px, py), 0.15, facecolor=sq_cols[j], edgecolor=CARD_BG, lw=1.2, zorder=6))
    ax.text(qx2, qy2, r"$\widehat{Q_i}$", ha="center", va="center", fontsize=10.0, fontweight="bold", color=RED, zorder=5)

    _card(ax, 5.62, 0.40, 4.50, 0.68, fc=CARD_BG, ec=RED, lw=1.4, z=4)
    ax.text(7.87, 0.74, r"$4$ equal blues + $4$ equal reds $\;\Rightarrow\; \sigma_i = 4(m_0 + m_1) \in 4\mathbb{Z}$",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=RED, zorder=5)

    _save(fig, "fig09_qi_character_wheel")


# ==============================================================================
# FIG 10: Finite-Stage Collision (p^k | 2 => False) & Smooth Sigma^4 Counterexample
# ==============================================================================
def draw_fig10():
    W, H = 10.6, 4.8
    fig, ax = _canvas(W, H)
    _title_bar(
        ax, W, H,
        r"Finite-Stage Contradiction in $\mathbb{Z}$ and Why Freeness Is Mandatory ($\Sigma^4$)",
        r"At a single resolved stage $i^* = \max(i_0, i_1)$, the two tracks collide in $\mathbb{Z}$; non-free actions evade via fixed points.",
    )

    # Panel A: Head-on collision at finite stage i*
    _card(ax, 0.25, 0.25, 5.60, 3.65, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(3.05, 3.66, r"A. Head-On Collision at Stage $i^* = \max(i_0, i_1)$",
            ha="center", va="center", fontsize=11.3, fontweight="bold", color=BLUE)

    # Two tracks entering collision box
    _card(ax, 0.50, 2.52, 2.35, 0.90, fc=TINT_GREEN, ec=GREEN, lw=1.7, z=3)
    ax.text(1.68, 3.12, "Macroscopic Track", ha="center", va="center", fontsize=10.2, fontweight="bold", color=GREEN, zorder=5)
    ax.text(1.68, 2.76, r"$\deg F_0 = 1$ + 3-cyl $\iota$" + "\n" + r"$\Rightarrow\; \sigma_{i^*} = +2$",
            ha="center", va="center", fontsize=9.4, color=INK, zorder=5)

    _card(ax, 0.50, 1.32, 2.35, 0.90, fc=TINT_PURPLE, ec=PURPLE, lw=1.7, z=3)
    ax.text(1.68, 1.92, "Microscopic Track", ha="center", va="center", fontsize=10.2, fontweight="bold", color=PURPLE, zorder=5)
    ax.text(1.68, 1.56, r"$\nu_k^s = 0$ + $Q_i$-Fourier" + "\n" + r"$\Rightarrow\; p^{k(p)} \mid \sigma_{i^*}$",
            ha="center", va="center", fontsize=9.4, color=INK, zorder=5)

    # Arrows into collision box
    _arrow(ax, (2.88, 2.96), (3.44, 2.52), color=GREEN, lw=2.3)
    _arrow(ax, (2.88, 1.78), (3.44, 2.22), color=PURPLE, lw=2.3)

    # Red contradiction card
    _card(ax, 3.48, 1.36, 2.15, 2.02, fc=TINT_RED, ec=RED, lw=2.2, z=4)
    ax.text(4.56, 3.12, r"$p^{k(p)} \mid 2$ in $\mathbb{Z}$!", ha="center", va="center",
            fontsize=11.5, fontweight="bold", color=RED, zorder=5)
    ax.text(4.56, 2.52, r"Odd $p \geq 3$ ($k=1$):" + "\n" + r"$p \mid 2 \;\Rightarrow\; \bot$",
            ha="center", va="center", fontsize=9.8, color=INK, zorder=5)
    ax.text(4.56, 1.78, r"Even $p = 2$ ($k=2$):" + "\n" + r"$4 \mid 2 \;\Rightarrow\; \bot$",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=RED, zorder=5)

    ax.text(3.05, 0.72, "Lean 4: GeomFreeHS.no_free_padic_manifold_action (0 sorry)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color=BLUE, family="DejaVu Sans Mono")

    # Panel B: Smooth Sigma^4 non-free fixed-point counterexample
    _card(ax, 6.08, 0.25, 4.27, 3.65, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(8.22, 3.66, r"B. Why Freeness Matters: Smooth $\Sigma^4$",
            ha="center", va="center", fontsize=11.2, fontweight="bold", color=RED)

    # Central CP^2 disk with 3 fixed stars and 3 permuted handles (S^1 x S^3)
    sx, sy = 8.22, 2.24
    ax.add_patch(Circle((sx, sy), 0.72, facecolor=CARD_BG, edgecolor=BLUE, lw=2.2, zorder=4))
    ax.text(sx, sy + 0.10, r"$\mathbb{CP}^2$", ha="center", va="center", fontsize=11.0, fontweight="bold", color=BLUE, zorder=5)
    ax.text(sx, sy - 0.14, r"3 fixed pts", ha="center", va="center", fontsize=8.2, fontweight="bold", color=RED, zorder=5)

    # 3 fixed-point stars well clear of center label
    for ang in [np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3]:
        ax.plot(sx + 0.52 * np.cos(ang), sy + 0.50 * np.sin(ang), "*", ms=9.5, color=RED, zorder=6)

    # 3 cyclically permuted handles (S^1 x S^3) around boundary
    for ang in [np.pi / 2, np.pi / 2 + 2 * np.pi / 3, np.pi / 2 + 4 * np.pi / 3]:
        hx, hy = sx + 0.98 * np.cos(ang), sy + 0.94 * np.sin(ang)
        ax.add_patch(Circle((hx, hy), 0.24, facecolor=TINT_GOLD, edgecolor=GOLD, lw=1.8, zorder=3))
        ax.text(hx, hy, r"$S^1\!\times\!S^3$", ha="center", va="center", fontsize=7.2, fontweight="bold", color=GOLD, zorder=5)

    _card(ax, 6.30, 0.40, 3.82, 0.84, fc=CARD_BG, ec=RED, lw=1.4, z=4)
    ax.text(8.21, 0.98, r"$\Sigma^4 = \mathbb{CP}^2 \#_{C_p} (S^1\!\times\!S^3)^{\# p}$ has $\sigma = +1 \notin p\mathbb{Z}$",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color=INK, zorder=5)
    ax.text(8.21, 0.62, r"Atiyah–Singer fixed-point defects evade $\nu_k^s = 0$!",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color=RED, zorder=5)

    _save(fig, "fig10_germ_collision_sigma4")


if __name__ == "__main__":
    draw_fig01()
    draw_fig02()
    draw_fig03()
    draw_fig04()
    draw_fig05()
    draw_fig06()
    draw_fig07()
    draw_fig08()
    draw_fig09()
    draw_fig10()
    print("All 10 high-readability arXiv whiteboard figures rendered cleanly!")
