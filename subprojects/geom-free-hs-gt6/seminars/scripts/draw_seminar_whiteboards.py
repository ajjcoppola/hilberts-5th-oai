#!/usr/bin/env python3
"""Render 8 high-resolution Geometric Whiteboard Diagrams for the
`geom-free-hs-gt6` Seminar & YouTube Series.

Whiteboard aesthetic matches `scripts/draw_whiteboard_and_lens_figures.py`
(warm #fcfbf7 grid canvas, rounded seminar frame, rich marker palette)
upgraded with explicit geometric drawings inside every card:

  1. wb01_roadmap_comparing_paths.{png,svg}
     Five Paths to Hilbert-Smith (1960-2026) -- visual comparison & depth map.
  2. wb02_covering_tower_cantor_slice.{png,svg}
     Part I: Covering tower M^N = lim E_k, Cantor slice s_inf, Yang wall & Menger mu^N.
  3. wb03_fourier_haar_pullback_lens.{png,svg}
     The Pullback Hinge: Gaussian coset bumps -> unitary S^{2M-1} -> L^{2M-1}(p^k).
  4. wb04_sheet_peeling_vs_hirzebruch.{png,svg}
     Why 1-line Hirzebruch fails (torsion-free + cut-first smear) & ball-by-ball peeling.
  5. wb05_witt_cobordism_3cylinders.{png,svg}
     Witt as 5-manifold cobordism, Avg vs Osc wave, 3 diagonal cylinders of iota, Sigma^4.
  6. wb06_dual_inverse_limits_germ.{png,svg}
     Dual inverse limits: 2-tier covers (Q_i <| G_i) synced with shrinking meshes eta_i -> 0.
  7. wb07_three_line_qi_fourier_collision.{png,svg}
     3-line Q_i-subcover Fourier proof (C_9 -> C_3 & C_8 -> C_2 wheels) vs sigma = +2.
  8. wb08_six_gates_and_open_frontier.{png,svg}
     Master 6-Gate Adversarial Stress Test & Honest Frontier (HM-6 / Surgery).

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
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

OUT = Path(__file__).resolve().parents[1] / "figures"

# Warm seminar whiteboard palette (consistent with fig_wb1..4)
WB_BG = "#fcfbf7"
CARD_BG = "#ffffff"
GRID_COL = "#ece7dc"
INK = "#1e242b"
MUTED = "#555e68"
BLUE = "#1d4e89"
RED = "#a62626"
GREEN = "#1f6f50"
GOLD = "#9c6b19"
PURPLE = "#5b3e85"
TEAL = "#176d79"

TINT_BLUE = "#eaf2fb"
TINT_RED = "#fbeaea"
TINT_GREEN = "#e8f5ee"
TINT_GOLD = "#fdf5e2"
TINT_PURPLE = "#f1ecf9"
TINT_TEAL = "#e6f5f7"
TINT_GRAY = "#f4f2ec"


def _canvas(figsize=(16.0, 9.0)):
    fig, ax = plt.subplots(figsize=figsize, facecolor=WB_BG)
    ax.set_facecolor(WB_BG)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 9.0)
    ax.axis("off")
    fig.subplots_adjust(left=0.012, right=0.988, bottom=0.015, top=0.975)
    for gx in np.arange(0.4, 15.8, 0.4):
        ax.plot([gx, gx], [0.15, 8.85], color=GRID_COL, lw=0.35, zorder=0)
    for gy in np.arange(0.2, 8.9, 0.4):
        ax.plot([0.2, 15.8], [gy, gy], color=GRID_COL, lw=0.35, zorder=0)
    frame = FancyBboxPatch(
        (0.12, 0.12), 15.76, 8.76,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="none", edgecolor="#cbbba0", lw=2.2, zorder=1,
    )
    ax.add_patch(frame)
    return fig, ax


def _card(ax, x, y, w, h, fc=CARD_BG, ec=BLUE, lw=1.8, z=2, ls="-"):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.05,rounding_size=0.11",
        facecolor=fc, edgecolor=ec, lw=lw, linestyle=ls, zorder=z,
    )
    ax.add_patch(p)
    return p


def _arrow(ax, p1, p2, color=INK, lw=2.0, rad=0.0, ls="-", mutation=15, z=6, style="-|>"):
    arr = FancyArrowPatch(
        p1, p2,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=f"{style},head_length=0.45,head_width=0.28",
        mutation_scale=mutation,
        lw=lw, linestyle=ls, color=color, zorder=z,
    )
    ax.add_patch(arr)
    return arr


def _header(ax, title: str, subtitle: str):
    ax.text(8.0, 8.54, title, ha="center", va="center",
            fontsize=13.8, color=INK, fontweight="bold", zorder=8)
    ax.text(8.0, 8.15, subtitle, ha="center", va="center",
            fontsize=9.6, color=MUTED, zorder=8)


def _save(fig, stem: str):
    OUT.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{stem}.png"
    svg = OUT / f"{stem}.svg"
    fig.savefig(png, dpi=300, facecolor=WB_BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=WB_BG, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png}")


def _draw_menger_face(ax, x0, y0, size, depth=2, ec=RED, fc="#f6d5d5", z=4):
    """Draw a Menger carpet square (2D slice of mu^N) recursively."""
    ax.add_patch(Rectangle((x0, y0), size, size, facecolor=fc, edgecolor=ec, lw=1.0, zorder=z))

    def punch(x, y, s, d):
        if d == 0:
            return
        sub = s / 3.0
        ax.add_patch(Rectangle((x + sub, y + sub), sub, sub,
                               facecolor=WB_BG, edgecolor=ec, lw=0.65, zorder=z + 1))
        for i in range(3):
            for j in range(3):
                if i == 1 and j == 1:
                    continue
                punch(x + i * sub, y + j * sub, sub, d - 1)

    punch(x0, y0, size, depth)


def _draw_triangulated_patch(ax, cx, cy, rw, rh, n_div, col_mesh="#7b8a97", col_cycle=RED, z=4):
    x0, y0 = cx - rw / 2, cy - rh / 2
    xs = np.linspace(x0, x0 + rw, n_div + 1)
    ys = np.linspace(y0, y0 + rh, n_div + 1)
    ax.add_patch(Rectangle((x0, y0), rw, rh, facecolor="#faf9f4", edgecolor=col_mesh, lw=1.2, zorder=z))
    for i in range(n_div + 1):
        ax.plot([xs[i], xs[i]], [y0, y0 + rh], color=col_mesh, lw=0.6, alpha=0.65, zorder=z)
        ax.plot([x0, x0 + rw], [ys[i], ys[i]], color=col_mesh, lw=0.6, alpha=0.65, zorder=z)
    for i in range(n_div):
        for j in range(n_div):
            ax.plot([xs[i], xs[i + 1]], [ys[j], ys[j + 1]], color=col_mesh, lw=0.5, alpha=0.45, zorder=z)
    t = np.linspace(-0.42 * rw, 0.42 * rw, 80)
    ax.plot(cx + t, cy + 0.25 * rh * np.sin(2.5 * t / rw), color=col_cycle, lw=2.0, zorder=z + 1)
    ax.plot(cx + t, cy - 0.25 * rh * np.sin(2.5 * t / rw), color=BLUE, lw=1.8, ls="--", zorder=z + 1)
    ax.scatter([cx], [cy], s=42, facecolor="#ffffff", edgecolor=RED, lw=1.8, zorder=z + 2)
    ax.text(cx + 0.14, cy + 0.20, "$+1$", fontsize=8.5, color=RED, fontweight="bold", zorder=z + 3)


# ===========================================================================
# WB 01: Five Paths to Hilbert-Smith (1960-2026)
# ===========================================================================

def draw_wb01():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 1 — Five Paths to Hilbert–Smith (1960–2026): Why Depth-5 Geometry Cuts Straight Through",
        "Comparing Pardon (3D), OpenAI (Sep 2026), Dabrowski (Oct 2026), Scoped Spine Beta, and geom-free-hs-gt6 (Depth 5)",
    )

    cols = [
        {
            "x": 0.35, "title": "1. Pardon (2013)", "sub": "3-Manifolds Only",
            "col": GOLD, "tint": TINT_GOLD,
            "scope": "Dim $N = 3$ (faithful)",
            "engine": "Minimal surface $F^2$\n+ mapping class group",
            "algebra": "Zero $L$-theory\n(pure 3D geometry)",
            "gate": "BREAKS at $N \\geq 4$:\nsmooth $\\Sigma^4$ has 3 fixed pts",
            "icon": "surface",
        },
        {
            "x": 3.43, "title": "2. OpenAI (Sep 2026)", "sub": "All Finite Dim (Preprint)",
            "col": PURPLE, "tint": TINT_PURPLE,
            "scope": "All $N$ (faithful)",
            "engine": "Odd sphere $S^d$ Witt\nlattice; equal parts $4/p^k$",
            "algebra": "Heavy: Balmer–Walter,\nsheaf Witt, dense doubling",
            "gate": "Passes $p=2$ & ENR\n(no Lean; unrefereed)",
            "icon": "lattice",
        },
        {
            "x": 6.51, "title": "3. Dabrowski (Oct 2026)", "sub": "All Finite Dim + Lean",
            "col": BLUE, "tint": TINT_BLUE,
            "scope": "All $N$ (faithful)",
            "engine": "Controlled $L_4(A_G(T))$\n$\\Phi_{p^a}(1)=p$ vs $\\sigma=1$",
            "algebra": "238 Lean modules;\nKaroubi, NegK, $\\Phi_{p^a}$",
            "gate": "Single-$p$ misses $p\\mid I(X)$\non non-resolvable ENR",
            "icon": "monolith",
        },
        {
            "x": 9.59, "title": "4. Scoped Spine Beta", "sub": "free-padic-manifold (Dec 7)",
            "col": TEAL, "tint": TINT_TEAL,
            "scope": "Free $\\mathbb{Z}_p$, $N \\geq 6$",
            "engine": "Single lens $L^{2M-1}(p^k)$,\nČech–MV SS, $4\\times 2$ $\\iota$",
            "algebra": "No Karoubi / B–S;\n750-LOC Lean (0 sorry)",
            "gate": "Fixes $p=2$ ($k=2$)\n& ENR $p^k\\mid 2I(X)$",
            "icon": "staircase",
        },
        {
            "x": 12.67, "title": "5. Depth-5 Geometry", "sub": "geom-free-hs-gt6 (Dec 10)",
            "col": GREEN, "tint": TINT_GREEN,
            "scope": "Free $\\mathbb{Z}_p$, $N \\geq 6$",
            "engine": "Pullback + sheet-peeling\n+ 3-cyl $\\iota$ + 3-line $Q_i$",
            "algebra": "NO SS, NO cyclotomics,\nNO Karoubi (3-sent. Witt)",
            "gate": "Passes ALL 6 gates;\nhonest $\\eta_i\\downarrow 0$ boundary",
            "icon": "depth5",
        },
    ]

    w = 2.93
    for c in cols:
        x = c["x"]
        col = c["col"]
        _card(ax, x, 2.05, w, 5.75, fc=CARD_BG, ec=col, lw=2.2 if c["icon"] == "depth5" else 1.7)
        # Header banner inside column
        _card(ax, x + 0.12, 7.00, w - 0.24, 0.68, fc=c["tint"], ec=col, lw=1.2, z=3)
        ax.text(x + w / 2, 7.45, c["title"], ha="center", va="center",
                fontsize=10.2, color=col, fontweight="bold", zorder=4)
        ax.text(x + w / 2, 7.16, c["sub"], ha="center", va="center",
                fontsize=8.0, color=MUTED, zorder=4)

        # Geometric mini-diagram box
        ix, iy, iw, ih = x + 0.18, 5.38, w - 0.36, 1.46
        _card(ax, ix, iy, iw, ih, fc="#faf9f4", ec="#d5cec2", lw=1.0, z=3)
        cx, cy = ix + iw / 2, iy + ih / 2

        if c["icon"] == "surface":
            # Minimal surface with genus 2 holes + curve
            ax.add_patch(Ellipse((cx, cy), 1.9, 0.92, facecolor=TINT_GOLD, edgecolor=GOLD, lw=1.8, zorder=4))
            ax.add_patch(Ellipse((cx - 0.42, cy), 0.36, 0.22, facecolor=WB_BG, edgecolor=GOLD, lw=1.4, zorder=5))
            ax.add_patch(Ellipse((cx + 0.42, cy), 0.36, 0.22, facecolor=WB_BG, edgecolor=GOLD, lw=1.4, zorder=5))
            ax.add_patch(Arc((cx - 0.42, cy), 0.62, 0.50, theta1=200, theta2=340, color=RED, lw=1.6, zorder=6))
            ax.text(cx, iy + 0.14, r"Minimal $F^2 \subset M^3$", ha="center", va="center", fontsize=7.6, color=INK, zorder=6)
        elif c["icon"] == "lattice":
            # Grid lattice + 4/p^k equal wedges
            for k in range(4):
                ang = k * 90
                ax.add_patch(Wedge((cx - 0.55, cy + 0.06), 0.44, ang, ang + 85,
                                   facecolor=TINT_PURPLE, edgecolor=PURPLE, lw=1.2, zorder=4))
            for gx in np.linspace(cx + 0.15, cx + 1.05, 4):
                for gy in np.linspace(cy - 0.32, cy + 0.42, 3):
                    ax.scatter([gx], [gy], s=18, color=PURPLE, zorder=5)
            ax.text(cx, iy + 0.14, r"$4/p^k$ equal parts vs lattice", ha="center", va="center", fontsize=7.4, color=INK, zorder=6)
        elif c["icon"] == "monolith":
            # Tall stacked bars representing 238 Lean modules
            for idx_b, h_b in enumerate([0.35, 0.55, 0.72, 0.88, 0.96, 0.64, 0.48]):
                bx = ix + 0.32 + idx_b * 0.28
                ax.add_patch(Rectangle((bx, iy + 0.30), 0.20, h_b,
                                       facecolor=TINT_BLUE, edgecolor=BLUE, lw=1.0, zorder=4))
            ax.text(cx, iy + 0.14, r"238 Lean modules + $L_4$", ha="center", va="center", fontsize=7.4, color=INK, zorder=6)
        elif c["icon"] == "staircase":
            # Spectral sequence staircase F^0 > F^1 > F^2 > 0
            for st in range(4):
                sx = ix + 0.24 + st * 0.48
                sy = iy + 0.96 - st * 0.22
                ax.add_patch(Rectangle((sx, sy), 0.46, 0.24,
                                       facecolor=TINT_TEAL if st < 3 else TINT_RED,
                                       edgecolor=TEAL if st < 3 else RED, lw=1.1, zorder=4))
            ax.text(cx, iy + 0.14, r"Čech–MV $F^0 \supset \dots \supset 0$", ha="center", va="center", fontsize=7.4, color=INK, zorder=6)
        elif c["icon"] == "depth5":
            # Stacked sheets + 3 cylinders + character wheel icon
            for dy in [-0.18, 0.0, 0.18]:
                ax.add_patch(Ellipse((cx - 0.65, cy + 0.12 + dy), 0.78, 0.16,
                                     facecolor=TINT_GREEN, edgecolor=GREEN, lw=1.2, zorder=4))
            # Character wheel on right
            ax.add_patch(Circle((cx + 0.52, cy + 0.12), 0.36, facecolor=TINT_GOLD, edgecolor=GOLD, lw=1.4, zorder=4))
            for a_i in range(6):
                th = 2 * np.pi * a_i / 6
                ax.scatter([cx + 0.52 + 0.36 * np.cos(th)], [cy + 0.12 + 0.36 * np.sin(th)],
                           s=22, color=GREEN if a_i % 2 == 0 else BLUE, zorder=5)
            _arrow(ax, (cx - 0.20, cy + 0.12), (cx + 0.12, cy + 0.12), color=GREEN, lw=1.6, mutation=11)
            ax.text(cx, iy + 0.14, r"Sheets $\to$ 3-cyl $\to$ $Q_i$-wheel", ha="center", va="center", fontsize=7.4, color=GREEN, fontweight="bold", zorder=6)

        # Structured comparison rows
        rows_info = [
            ("Scope", c["scope"], 4.82),
            ("Core Engine", c["engine"], 4.02),
            ("Algebra Load", c["algebra"], 3.16),
            ("Key Gate", c["gate"], 2.38),
        ]
        for label, txt, ry in rows_info:
            ax.text(x + 0.16, ry + 0.26, label.upper(), ha="left", va="center",
                    fontsize=7.0, color=col, fontweight="bold", zorder=4)
            ax.text(x + 0.16, ry - 0.04, txt, ha="left", va="center",
                    fontsize=8.0, color=INK, linespacing=1.25, zorder=4)
            if ry > 2.5:
                ax.plot([x + 0.14, x + w - 0.14], [ry - 0.36, ry - 0.36],
                        color="#e4dfd5", lw=0.8, zorder=3)

    # Progression arrows between columns 3 -> 4 -> 5
    _arrow(ax, (9.46, 6.10), (9.62, 6.10), color=TEAL, lw=2.2, mutation=14)
    _arrow(ax, (12.54, 6.10), (12.70, 6.10), color=GREEN, lw=2.5, mutation=15)

    # Bottom synthesis strip
    _card(ax, 0.35, 0.35, 15.30, 1.45, fc=TINT_GOLD, ec=GOLD, lw=1.7)
    ax.text(8.0, 1.48,
            "The Pedagogical Payoff — Why Comparing All Five Paths Gives Depth",
            ha="center", va="center", fontsize=10.8, color=GOLD, fontweight="bold", zorder=4)
    ax.text(8.0, 0.90,
            "Every layer of machinery in OpenAI & Dabrowski exists to defeat a SPECIFIC geometric trap: "
            "Menger $\\mu^N$ (needs Poincaré duality), smooth $\\Sigma^4$ (needs free action),\n"
            "cut-first smearing (needs shrinking meshes $\\eta_i \\downarrow 0$), and $p=2$ parity (needs $k=2$). "
            "Once you see the traps, Depth-5 geometry trims the algebra to the bone.",
            ha="center", va="center", fontsize=9.0, color=INK, linespacing=1.42, zorder=4)

    _save(fig, "wb01_roadmap_comparing_paths")


# ===========================================================================
# WB 02: Part I — Covering Tower, Cantor Slice s_inf, & Menger mu^N Barrier
# ===========================================================================

def draw_wb02():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 2 — Part I: Covering Tower $M^N = \\lim_{\\leftarrow} E_k$, Cantor Slice $s_\\infty$, and the Menger Wall",
        "If the orbit space $Y = M^N/\\mathbb{Z}_p$ were $1$-LC anywhere, coherent lifts embed $U$ into $\\mathbb{R}^N$, crashing $\\dim_\\mathbb{Z}(U)=N+2$ into $N$",
    )

    # Panel A: Stacked Covering Tower with actual curved sheet layers
    _card(ax, 0.35, 1.75, 4.95, 6.05, fc=TINT_BLUE, ec=BLUE, lw=1.9)
    ax.text(2.82, 7.48, "A. Tower of Unbranched $p^k$-Covers", ha="center", va="center",
            fontsize=10.8, color=BLUE, fontweight="bold", zorder=4)

    levels = [
        (6.65, "$M^N = \\lim_{\\leftarrow} E_k$", "Cantor fiber $\\mathbb{Z}_p$", GREEN, 5),
        (5.45, "$E_k = M^N/(p^k\\mathbb{Z}_p)$", "$p^k$ free sheets", BLUE, 4),
        (4.25, "$E_2 = M^N/(p^2\\mathbb{Z}_p)$", "$p^2$ sheets", BLUE, 3),
        (3.15, "$E_1 = M^N/(p\\mathbb{Z}_p)$", "$p$ sheets", BLUE, 2),
        (2.15, "$Y = M^N/\\mathbb{Z}_p$", "Orbit base (assume $1$-LC)", RED, 1),
    ]
    for ly, lbl, sub, col, n_sh in levels:
        # Draw stacked undulating sheets
        xs = np.linspace(0.75, 3.35, 60)
        for s_i in range(n_sh):
            off = (s_i - (n_sh - 1) / 2.0) * 0.11
            ys = ly + off + 0.05 * np.sin(3.0 * (xs - 0.75))
            is_pick = (s_i == n_sh // 2)
            ax.plot(xs, ys, color=RED if is_pick else col,
                    lw=2.3 if is_pick else 1.2, alpha=0.95 if is_pick else 0.55, zorder=5)
            # Small dot at fiber x=2.05
            if n_sh == 5:
                ax.scatter([2.05], [ly + off + 0.05 * np.sin(3.0 * 1.3)], s=16, color=GREEN, zorder=6)
        ax.text(3.52, ly + 0.08, lbl, ha="left", va="center", fontsize=8.6, color=col, fontweight="bold", zorder=5)
        ax.text(3.52, ly - 0.16, sub, ha="left", va="center", fontsize=7.6, color=MUTED, zorder=5)

    # Downward covering projections (left) & upward coherent sections (right of sheets)
    for y_top, y_bot, p_lbl, s_lbl in [
        (6.28, 5.82, "$q_k$", "$s_\\infty$"),
        (5.08, 4.62, "$p^{k-2}:1$", "$s_k$"),
        (3.88, 3.45, "$p:1$", "$s_2$"),
        (2.82, 2.38, "$p:1$", "$s_1$"),
    ]:
        _arrow(ax, (1.10, y_top), (1.10, y_bot), color=BLUE, lw=1.7, mutation=12)
        ax.text(0.86, (y_top + y_bot) / 2, p_lbl, ha="right", va="center", fontsize=7.5, color=BLUE)
        _arrow(ax, (3.00, y_bot), (3.00, y_top), color=GOLD, lw=1.8, rad=-0.22, mutation=12)
        ax.text(3.22, (y_top + y_bot) / 2, s_lbl, ha="left", va="center", fontsize=7.8, color=GOLD, fontweight="bold")

    # Panel B: Euclidean Chart B^N subset R^N with Cantor Slice Embedding
    _card(ax, 5.55, 1.75, 5.10, 6.05, fc=TINT_GOLD, ec=GOLD, lw=1.9)
    ax.text(8.10, 7.48, "B. Closed Cantor Slice Inside $\\mathbb{R}^N \\subset M^N$", ha="center", va="center",
            fontsize=10.8, color=GOLD, fontweight="bold", zorder=4)
    ax.text(8.10, 7.12, "(Fixes 9d15 bug: chart is $\\mathbb{R}^N$, NOT $\\mathbb{R}^{N+2}$!)",
            ha="center", va="center", fontsize=8.2, color=RED, zorder=4)

    # Drawn Euclidean ball B^N containing stacked Cantor product U x Z_p
    _card(ax, 5.95, 4.45, 4.30, 2.42, fc=CARD_BG, ec=GREEN, lw=1.8, z=3)
    ax.text(8.10, 6.62, "Open Euclidean Chart $B^N \\subset \\mathbb{R}^N \\subset M^N$",
            ha="center", va="center", fontsize=9.0, color=GREEN, fontweight="bold", zorder=4)

    # Draw Cantor-spaced ellipses representing U x Z_p
    cantor_y = [4.76, 4.88, 5.06, 5.18, 5.58, 5.70, 5.88, 6.00]
    for idx_c, cy in enumerate(cantor_y):
        is_slice = (idx_c == 4)
        ax.add_patch(Ellipse((8.10, cy), 3.35, 0.24,
                             facecolor=TINT_RED if is_slice else TINT_BLUE,
                             edgecolor=RED if is_slice else BLUE,
                             lw=2.2 if is_slice else 0.9, alpha=0.95 if is_slice else 0.45, zorder=5 if is_slice else 4))
    ax.text(8.10, 5.58, "$s_\\infty(U) \\cong U \\times \\{0\\}$", ha="center", va="center",
            fontsize=8.8, color=RED, fontweight="bold", zorder=7)
    ax.text(9.88, 5.38, "$\\mathbb{Z}_p$\nfiber", ha="center", va="center", fontsize=7.6, color=BLUE, zorder=6)

    # Open patch U subset V in Y below
    _card(ax, 6.25, 2.50, 3.70, 1.18, fc=CARD_BG, ec=RED, lw=1.6, z=3)
    ax.add_patch(Ellipse((8.10, 3.22), 2.85, 0.68, facecolor=TINT_RED, edgecolor=RED, lw=1.1, ls="--", zorder=4))
    ax.add_patch(Ellipse((8.10, 3.22), 1.80, 0.42, facecolor="#ffffff", edgecolor=RED, lw=1.7, zorder=5))
    ax.text(8.10, 3.22, "$U \\subset V \\subset Y$", ha="center", va="center", fontsize=8.8, color=RED, fontweight="bold", zorder=6)
    ax.text(8.10, 2.66, "Assume $\\pi_1(U) \\to \\pi_1(V)$ trivial ($1$-LC)", ha="center", va="center", fontsize=7.6, color=MUTED, zorder=6)

    _arrow(ax, (8.10, 3.70), (8.10, 4.42), color=GREEN, lw=2.3, mutation=16)
    ax.text(8.24, 4.06, "$s_\\infty = \\lim_{\\leftarrow} s_k$\nclosed embedding!", ha="left", va="center",
            fontsize=8.2, color=GREEN, fontweight="bold", zorder=6)

    # Yang contradiction box inside Panel B
    _card(ax, 5.95, 1.92, 4.30, 0.46, fc=TINT_RED, ec=RED, lw=1.4, z=4)
    ax.text(8.10, 2.15, "Yang (1960): $N+2 = \\dim_\\mathbb{Z}(U) \\leq \\dim_\\mathbb{Z}(\\mathbb{R}^N) = N \\;\\Rightarrow\\; \\bot$!",
            ha="center", va="center", fontsize=8.8, color=RED, fontweight="bold", zorder=5)

    # Panel C: Sharpness Barrier — Menger mu^N vs Manifold M^N
    _card(ax, 10.90, 1.75, 4.75, 6.05, fc=TINT_PURPLE, ec=PURPLE, lw=1.9)
    ax.text(13.27, 7.48, "C. Why Part I Stops: Menger $\\mu^N$ Gate", ha="center", va="center",
            fontsize=10.8, color=PURPLE, fontweight="bold", zorder=4)

    # Drawn Menger sponge face on left, smooth ball with Poincaré dual cell on right
    _draw_menger_face(ax, 11.22, 5.25, 1.75, depth=2, ec=RED, fc="#f4d5d5", z=4)
    ax.text(12.10, 5.02, "Menger $\\mu^N$ ($N\\geq 6$)", ha="center", va="center",
            fontsize=8.4, color=RED, fontweight="bold", zorder=5)
    ax.text(12.10, 4.76, "$LC^{N-1}$, $\\dim_\\mathbb{Z}=N$\nADMITS free $\\mathbb{Z}_p$!",
            ha="center", va="center", fontsize=7.5, color=INK, zorder=5)

    # Manifold local Poincaré ball
    ax.add_patch(Circle((14.42, 6.12), 0.86, facecolor=TINT_GREEN, edgecolor=GREEN, lw=1.9, zorder=4))
    ax.add_patch(Arc((14.42, 6.12), 1.72, 0.56, theta1=180, theta2=360, color=GREEN, lw=1.3, zorder=5))
    ax.add_patch(Arc((14.42, 6.12), 1.72, 0.56, theta1=0, theta2=180, color=GREEN, lw=1.1, ls="--", zorder=5))
    ax.text(14.42, 6.12, "$H_N(M,M\\!-\\!x)\\!\\cong\\!\\mathbb{Z}$", ha="center", va="center",
            fontsize=7.6, color=GREEN, fontweight="bold", zorder=6)
    ax.text(14.42, 5.02, "Manifold $M^N$", ha="center", va="center",
            fontsize=8.4, color=GREEN, fontweight="bold", zorder=5)
    ax.text(14.42, 4.76, "Local degree-$N$\nPoincaré self-duality!",
            ha="center", va="center", fontsize=7.5, color=INK, zorder=5)

    # Raymond clc^1 shrinking balls vs Walsh Cantor map
    _card(ax, 11.12, 3.05, 4.30, 1.32, fc=CARD_BG, ec=PURPLE, lw=1.3, z=3)
    ax.text(13.27, 4.12, "Two Classical Subtle Traps Cleared Here:", ha="center", va="center",
            fontsize=8.6, color=PURPLE, fontweight="bold", zorder=4)
    ax.text(13.27, 3.55,
            "1. Walsh (1976) light-open Cantor map $M^N \\to \\mathbb{R}^N$: target IS $1$-LC\n"
            "   $\\Rightarrow$ nowhere-$1$-LC sharply separates $\\mathbb{Z}_p$-orbits from Walsh!\n"
            "2. Raymond $clc^1_{\\mathbb{F}_p}$: trivializes only on shrinking $U_1\\supset U_2\\supset\\cdots\\to\\{y_0\\}$.",
            ha="center", va="center", fontsize=7.5, color=INK, linespacing=1.32, zorder=4)

    _card(ax, 11.12, 1.95, 4.30, 0.92, fc=TINT_GREEN, ec=GREEN, lw=1.5, z=3)
    ax.text(13.27, 2.58, "Verdict of Part I (Unconditional, Lean 0 sorry):", ha="center", va="center",
            fontsize=8.5, color=GREEN, fontweight="bold", zorder=4)
    ax.text(13.27, 2.22, "$Y$ is nowhere $1$-LC; covering lifts alone CANNOT kill $\\mu^N$.\nPart II MUST invoke local Poincaré duality $\\Rightarrow$ Signature!",
            ha="center", va="center", fontsize=7.9, color=INK, zorder=4)

    # Bottom Pólya takeaway
    _card(ax, 0.35, 0.32, 15.30, 1.22, fc=CARD_BG, ec=INK, lw=1.5)
    ax.text(8.0, 1.20,
            "Pólya Heuristic — What Part I Buys Us for Part II",
            ha="center", va="center", fontsize=10.2, color=INK, fontweight="bold")
    ax.text(8.0, 0.68,
            "Part I proves $M^N/\\mathbb{Z}_p$ is wild everywhere (nowhere $1$-LC), so we NEVER try to build ball covers or excision directly on $Y$. "
            "Instead, in Seminar 2 we export\nthe mod-$p^k$ covering structure off wild $Y$ onto a SMOOTH compact lens space $L^{2M-1}(p^k)$ via a strict pullback square.",
            ha="center", va="center", fontsize=8.8, color=MUTED, linespacing=1.35)

    _save(fig, "wb02_covering_tower_cantor_slice")


# ===========================================================================
# WB 03: Pullback Hinge — Fourier-Haar Bumps -> Unitary S^{2M-1} -> L^{2M-1}(p^k)
# ===========================================================================

def draw_wb03():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 3 — The Pullback Hinge: Exporting Wild $Z^+/H$ onto Smooth $L^{2M-1}(p^k)$",
        "Gaussian coset bumps + Haar character averaging turn wild topological homeomorphisms into rigid unitary rotations on $S^{2M-1}$",
    )

    # Panel 1: Separated Cosets in R^N + Smooth Gaussian Bump Functions
    _card(ax, 0.35, 2.05, 4.95, 5.75, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(2.82, 7.48, "1. Free Action Separates $p^k$ Cosets in $\\mathbb{R}^N$", ha="center", va="center",
            fontsize=10.3, color=RED, fontweight="bold", zorder=4)

    # Plot 4 disjoint coset clusters with smooth Gaussian bump bell over coset a=0
    _card(ax, 0.62, 4.78, 4.42, 2.40, fc=CARD_BG, ec=RED, lw=1.2, z=3)
    xs_b = np.linspace(0.85, 4.82, 240)
    coset_x = [1.45, 2.38, 3.30, 4.22]
    coset_cols = [BLUE, GREEN, RED, PURPLE]
    # Baseline
    ax.plot([0.85, 4.82], [5.22, 5.22], color="#8a8279", lw=1.0, zorder=4)
    # Gaussian bump supported ONLY on coset a=0
    bump = 5.22 + 1.35 * np.exp(-((xs_b - coset_x[0]) / 0.24) ** 2)
    ax.fill_between(xs_b, 5.22, bump, color=TINT_BLUE, alpha=0.85, zorder=4)
    ax.plot(xs_b, bump, color=BLUE, lw=2.2, zorder=5)
    ax.text(1.45, 6.76, "$\\phi_{x_0} \\equiv 1$ on $a=0$\n$0$ on $a=1,\\dots,p^k-1$",
            ha="center", va="center", fontsize=7.6, color=BLUE, fontweight="bold", zorder=6)

    rng = np.random.default_rng(7)
    for a_i, (cx_c, ccol) in enumerate(zip(coset_x, coset_cols)):
        pts_x = cx_c + rng.normal(0, 0.08, 12)
        pts_y = 5.22 + rng.normal(0, 0.07, 12)
        ax.scatter(pts_x, pts_y, s=16, color=ccol, alpha=0.85, zorder=6)
        ax.add_patch(Circle((cx_c, 5.22), 0.24, facecolor="none", edgecolor=ccol, lw=1.2, ls="--", zorder=5))
        ax.text(cx_c, 4.92, f"$a={a_i}$", ha="center", va="center", fontsize=7.8, color=ccol, fontweight="bold", zorder=6)

    # Gap brace
    _arrow(ax, (1.72, 5.55), (2.12, 5.55), color=GOLD, lw=1.6, style="<->", mutation=10)
    ax.text(1.92, 5.75, "$\\Delta_0>0$", ha="center", va="center", fontsize=7.6, color=GOLD, fontweight="bold", zorder=6)

    ax.text(2.82, 4.28,
            "Two-Mode Fourier–Haar Map $\\mathcal{F}_k = (F_0,\\, \\widetilde{\\rho}_k)$:",
            ha="center", va="center", fontsize=8.8, color=INK, fontweight="bold", zorder=4)
    ax.text(2.82, 3.45,
            "$F_0(x) = \\int_H h x\\,d\\mu_H(h)$  (mode $0$: Brouwer deg $1$ on $S^N$)\n\n"
            "$F_{\\chi_k}(x) = \\int_H \\overline{\\chi_k(h)}\\,\\Phi(hx)\\,d\\mu_H(h) \\in \\mathbb{C}^M\\!\\setminus\\!\\{0\\}$",
            ha="center", va="center", fontsize=8.2, color=INK, zorder=4)
    ax.text(2.82, 2.48,
            "At $x_0$: $\\phi_{x_0}$ sees ONLY coset $a=0$ $\\Rightarrow$ integral $= p^{-k} > 0$!\n"
            "Compact $Z^+$ needs only $M$ bumps so $\\|F_{\\chi_k}\\| > (2p^k)^{-1} > 0$.",
            ha="center", va="center", fontsize=7.8, color=MUTED, zorder=4)

    # Panel 2: Unitary Phase Wheel S^{2M-1}
    _card(ax, 5.55, 2.05, 4.65, 5.75, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(7.87, 7.48, "2. Rigid Unitary Rotation on $S^{2M-1}$", ha="center", va="center",
            fontsize=10.3, color=GOLD, fontweight="bold", zorder=4)

    # Circle with 4 rotated coset sectors (for p^k = 4, illustrating p=2, k=2!)
    wcx, wcy, wr = 7.87, 5.55, 1.28
    ax.add_patch(Circle((wcx, wcy), wr, facecolor=CARD_BG, edgecolor=GOLD, lw=2.4, zorder=3))
    angles_deg = [0, 90, 180, 270]
    for a_i, (ang, ccol) in enumerate(zip(angles_deg, coset_cols)):
        rad = np.deg2rad(ang)
        px = wcx + wr * np.cos(rad)
        py = wcy + wr * np.sin(rad)
        ax.add_patch(Circle((px, py), 0.25, facecolor=ccol, edgecolor="#ffffff", lw=1.8, zorder=5))
        ax.text(px, py, f"${a_i}$", ha="center", va="center", fontsize=9.2, color="#ffffff", fontweight="bold", zorder=6)
        # Rotation arrow along arc
        a_next = np.deg2rad(ang + 74)
        a_start = np.deg2rad(ang + 16)
        _arrow(ax,
               (wcx + (wr + 0.16) * np.cos(a_start), wcy + (wr + 0.16) * np.sin(a_start)),
               (wcx + (wr + 0.16) * np.cos(a_next), wcy + (wr + 0.16) * np.sin(a_next)),
               color=GOLD, lw=1.5, rad=0.28, mutation=11)

    ax.text(wcx, wcy + 0.14, "$\\widetilde{\\rho}_k(gx) = \\chi_k(g)\\widetilde{\\rho}_k(x)$",
            ha="center", va="center", fontsize=8.8, color=INK, fontweight="bold", zorder=5)
    ax.text(wcx, wcy - 0.18, "Exact rotation by $e^{2\\pi i / p^k}$!", ha="center", va="center",
            fontsize=8.2, color=GOLD, zorder=5)

    # Strict pullback square below wheel
    _card(ax, 5.88, 2.25, 3.98, 1.72, fc=CARD_BG, ec=GOLD, lw=1.4, z=3)
    ax.text(7.87, 3.74, "Strict Pullback Square of $C_{p^k}$-Covers:", ha="center", va="center",
            fontsize=8.6, color=GOLD, fontweight="bold", zorder=4)
    ax.text(6.62, 3.30, "$Z^+/(p^k H)$", ha="center", va="center", fontsize=9.2, color=BLUE, fontweight="bold", zorder=4)
    ax.text(9.12, 3.30, "$S^{2M-1}$", ha="center", va="center", fontsize=9.2, color=GREEN, fontweight="bold", zorder=4)
    ax.text(6.62, 2.52, "$Z^+/H$", ha="center", va="center", fontsize=9.2, color=RED, fontweight="bold", zorder=4)
    ax.text(9.12, 2.52, "$L^{2M-1}(p^k)$", ha="center", va="center", fontsize=9.2, color=GREEN, fontweight="bold", zorder=4)
    _arrow(ax, (7.30, 3.30), (8.60, 3.30), color=INK, lw=1.6, mutation=12)
    ax.text(7.95, 3.46, "$\\widetilde{\\rho}_k$", ha="center", va="center", fontsize=8.3, color=INK)
    _arrow(ax, (7.12, 2.52), (8.42, 2.52), color=INK, lw=1.6, mutation=12)
    ax.text(7.78, 2.68, "$\\bar{\\rho}_k$", ha="center", va="center", fontsize=8.3, color=INK)
    _arrow(ax, (6.62, 3.12), (6.62, 2.70), color=BLUE, lw=1.6, mutation=12)
    _arrow(ax, (9.12, 3.12), (9.12, 2.70), color=GREEN, lw=1.6, mutation=12)
    ax.text(6.32, 2.91, "$C_{p^k}$", ha="center", va="center", fontsize=7.6, color=BLUE)
    ax.text(9.45, 2.91, "$C_{p^k}$", ha="center", va="center", fontsize=7.6, color=GREEN)
    # Pullback corner marker
    ax.plot([6.86, 7.04, 7.04], [3.08, 3.08, 2.90], color=INK, lw=1.2, zorder=5)

    # Panel 3: Smooth Lens Base & Separated Spherical Caps
    _card(ax, 10.45, 2.05, 5.20, 5.75, fc=TINT_GREEN, ec=GREEN, lw=1.8)
    ax.text(13.05, 7.48, "3. Smooth Lens Surrogate $L^{2M-1}(p^k)$", ha="center", va="center",
            fontsize=10.3, color=GREEN, fontweight="bold", zorder=4)

    # Stacked disjoint spherical caps over ball U_alpha
    _card(ax, 10.72, 4.48, 4.66, 2.72, fc=CARD_BG, ec=GREEN, lw=1.3, z=3)
    cap_ys = [6.75, 6.32, 5.89, 5.46]
    for c_i, (cy_c, ccol) in enumerate(zip(cap_ys, coset_cols)):
        ax.add_patch(Ellipse((12.78, cy_c), 2.55, 0.25, facecolor=WB_BG, edgecolor=ccol, lw=2.0, zorder=5))
        ax.text(14.32, cy_c, f"cap $a={c_i}$", ha="left", va="center", fontsize=7.5, color=ccol, fontweight="bold", zorder=5)
    # Uniform gap indicator
    _arrow(ax, (11.28, 6.32), (11.28, 5.89), color=RED, lw=1.7, style="<->", mutation=9)
    ax.text(11.18, 6.10, "$\\Delta_{\\mathrm{lens}}>0$", ha="right", va="center", fontsize=7.8, color=RED, fontweight="bold", zorder=6)

    # Downward projection onto geodesic ball U_alpha
    _arrow(ax, (12.78, 5.30), (12.78, 4.98), color=INK, lw=1.8, mutation=13)
    ax.add_patch(Ellipse((12.78, 4.74), 2.70, 0.34, facecolor=TINT_GREEN, edgecolor=GREEN, lw=2.0, zorder=5))
    ax.text(12.78, 4.74, "Geodesic ball $U_\\alpha \\subset L^{2M-1}(p^k)$", ha="center", va="center",
            fontsize=8.2, color=GREEN, fontweight="bold", zorder=6)

    ax.text(13.05, 3.88, "Three Geometric Miracles:", ha="center", va="center",
            fontsize=9.2, color=GREEN, fontweight="bold", zorder=4)
    ax.text(10.80, 3.00,
            "• Finite cover $L^{2M-1}(p^k) = U_1 \\cup \\dots \\cup U_s$ ($s < \\infty$!)\n"
            "  even if $\\dim(M^N/\\mathbb{Z}_p) = \\infty$!\n"
            "• Uniform gap $\\Delta_{\\mathrm{lens}} > 0$ kills cross-sheet mixing\n"
            "  as soon as mesh + holonomy $\\eta_i + \\beta_i < \\Delta_{\\mathrm{lens}}$.\n"
            "• $p=2$ fixed at $k=2$: $L^{2M-1}(4)$ separates $4$ sheets (4 ∤ 2).",
            ha="left", va="center", fontsize=8.0, color=INK, linespacing=1.35, zorder=4)

    # Connecting arrows between panels
    _arrow(ax, (5.33, 5.55), (5.54, 5.55), color=GOLD, lw=2.4, mutation=15)
    _arrow(ax, (10.22, 5.55), (10.44, 5.55), color=GREEN, lw=2.4, mutation=15)

    # Bottom takeaway
    _card(ax, 0.35, 0.32, 15.30, 1.48, fc=TINT_BLUE, ec=BLUE, lw=1.6)
    ax.text(8.0, 1.45,
            "Why 9d15's Lens Diagram Was Broken — and How the Pullback Square Fixes It",
            ha="center", va="center", fontsize=10.3, color=BLUE, fontweight="bold")
    ax.text(8.0, 0.85,
            "Deck group $C_{p^k}$ NEVER acts on the base $L^{2M-1}(p^k)$ — it acts freely UPSTAIRS on $S^{2M-1}$ by $z \\mapsto e^{2\\pi i a/p^k}z$.\n"
            "By pulling back along $\\bar{\\rho}_k$, every wild $p$-adic orbit inherits the smooth finite ball cover $U_1,\\dots,U_s$ and rigid gap $\\Delta_{\\mathrm{lens}} > 0$.",
            ha="center", va="center", fontsize=8.8, color=INK, linespacing=1.38)

    _save(fig, "wb03_fourier_haar_pullback_lens")


# ===========================================================================
# WB 04: Why 1-Line Hirzebruch Fails & Ball-by-Ball Sheet-Peeling (nu_k^s = 0)
# ===========================================================================

def draw_wb04():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 4 — Why 1-Line Hirzebruch Fails & How Iterated Sheet-Peeling Replaces Spectral Sequences",
        "The operator $\\nu_k([X]) = p^k[X] - [\\widetilde{X}]$ peels off one trivializing ball of $L^{2M-1}(p^k)$ per step, forcing $\\mathrm{Sign}_{G_i}(g)=0$ off $Q_i$",
    )

    # Top-Left: Smooth Ideal (Hirzebruch 1-line)
    _card(ax, 0.35, 4.95, 7.45, 2.85, fc=TINT_GREEN, ec=GREEN, lw=1.8)
    ax.text(4.07, 7.48, "A. Smooth Ideal: Genuine Free $C_{p^k}$-Manifold (1-Line Proof)", ha="center", va="center",
            fontsize=10.2, color=GREEN, fontweight="bold", zorder=4)

    # Draw 3-sheeted torus cover upstairs -> 1 torus downstairs
    for dy, alpha in [(0.35, 0.55), (0.0, 0.80), (-0.35, 1.0)]:
        ax.add_patch(Ellipse((2.15, 6.20 + dy), 2.15, 0.42, facecolor=TINT_BLUE, edgecolor=BLUE, lw=1.4, alpha=alpha, zorder=4))
        ax.add_patch(Ellipse((2.15, 6.20 + dy), 0.72, 0.14, facecolor=WB_BG, edgecolor=BLUE, lw=1.0, alpha=alpha, zorder=5))
    ax.text(2.15, 5.42, "$\\widetilde{X}^4$ ($p^k$ smooth sheets)", ha="center", va="center", fontsize=8.3, color=BLUE, fontweight="bold")

    _arrow(ax, (3.40, 6.20), (4.65, 6.20), color=GREEN, lw=2.3, mutation=15)
    ax.text(4.02, 6.46, "$p^k:1$ smooth\nquotient", ha="center", va="center", fontsize=8.0, color=GREEN, fontweight="bold")

    ax.add_patch(Ellipse((5.95, 6.20), 2.10, 0.54, facecolor="#ffffff", edgecolor=GREEN, lw=2.0, zorder=4))
    ax.add_patch(Ellipse((5.95, 6.20), 0.70, 0.18, facecolor=TINT_GREEN, edgecolor=GREEN, lw=1.3, zorder=5))
    ax.text(5.95, 5.42, "$X^4 = \\widetilde{X}^4/C_{p^k}$", ha="center", va="center", fontsize=8.3, color=GREEN, fontweight="bold")
    ax.text(4.07, 5.10, "Hirzebruch multiplicativity: $\\sigma(\\widetilde{X}) = p^k\\sigma(X) \\Leftrightarrow \\mathrm{Sign}_{C_{p^k}}(g)=0\\;(\\forall g\\neq 1)$",
            ha="center", va="center", fontsize=8.4, color=INK, fontweight="bold")

    # Top-Right: Why Z_p Blocks 1-Line Hirzebruch (drawn cut-first smearing!)
    _card(ax, 8.10, 4.95, 7.55, 2.85, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(11.87, 7.48, "B. Two Obstructions Blocking 1-Line Hirzebruch for $\\mathbb{Z}_p$", ha="center", va="center",
            fontsize=10.2, color=RED, fontweight="bold", zorder=4)

    # Drawn smearing loop across S^{2M-1}
    scx, scy = 9.75, 6.18
    ax.add_patch(Circle((scx, scy), 0.85, facecolor=CARD_BG, edgecolor=MUTED, lw=1.5, zorder=3))
    # 3 phase points on circle connected by a red smearing arc
    pts = []
    for k_i in range(3):
        th = np.deg2rad(90 + k_i * 120)
        px, py = scx + 0.85 * np.cos(th), scy + 0.85 * np.sin(th)
        pts.append((px, py))
        ax.scatter([px], [py], s=48, color=BLUE, zorder=6)
    ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color=RED, lw=2.4, ls="--", zorder=5)
    ax.add_patch(Arc((scx, scy), 1.70, 1.70, theta1=90, theta2=210, color=RED, lw=3.0, zorder=5))
    ax.text(scx, scy - 0.10, "chord $\\geq$\n$\\sin(\\pi/p^k)$", ha="center", va="center",
            fontsize=7.6, color=RED, fontweight="bold", zorder=6)
    ax.text(scx, 5.14, "Cut-first orbit smearing!", ha="center", va="center", fontsize=8.0, color=RED, fontweight="bold")

    ax.text(11.10, 6.72, "1. $\\mathbb{Z}_p$ is torsion-free:", ha="left", va="center", fontsize=8.6, color=RED, fontweight="bold")
    ax.text(11.10, 6.32, "No subgroup $C_{p^k}\\subset\\mathbb{Z}_p$; finite quotients\n$G_i=H/K_i$ have Edwards–Kirby blur $\\beta_i\\downarrow 0$.",
            ha="left", va="center", fontsize=7.9, color=INK, linespacing=1.28)
    ax.text(11.10, 5.72, "2. Cut-first transversality trap:", ha="left", va="center", fontsize=8.6, color=GOLD, fontweight="bold")
    ax.text(11.10, 5.30, "Slicing $Q_0^4 = \\widetilde{F}_0^{-1}(0)$ first lets cobordisms\nwalk along $H$-orbits, smearing $\\widetilde{\\rho}_k$ across $S^{2M-1}$!",
            ha="left", va="center", fontsize=7.9, color=INK, linespacing=1.28)

    # Bottom Panel: Visual Ball-by-Ball Sheet Peeling (W_s -> W_{s-1} -> ... -> empty)
    _card(ax, 0.35, 0.35, 15.30, 4.35, fc=TINT_BLUE, ec=BLUE, lw=1.9)
    ax.text(8.0, 4.38, "C. The Geometric Substitute: Iterated Sheet-Peeling $\\nu_k([X]) = p^k[X] - [\\widetilde{X}]$ Over $s$ Balls (No Spectral Sequences!)",
            ha="center", va="center", fontsize=10.6, color=BLUE, fontweight="bold", zorder=4)

    # Draw 4 progressive stages of a 4-ball cover of L^{2M-1}(p^k) getting peeled one ball at a time
    stage_xs = [2.15, 5.95, 9.75, 13.55]
    stage_titles = [
        "$W_4 = U_1 \\cup U_2 \\cup U_3 \\cup U_4$",
        "$W_3 = U_1 \\cup U_2 \\cup U_3$ (peeled $U_4$)",
        "$W_2 = U_1 \\cup U_2$ (peeled $U_3$)",
        "$W_0 = \\varnothing$  ($\\nu_k^s = 0$!)",
    ]
    ball_offsets = [(-0.50, 0.24, BLUE, "$U_1$"), (0.50, 0.24, GREEN, "$U_2$"),
                    (-0.48, -0.22, GOLD, "$U_3$"), (0.48, -0.22, PURPLE, "$U_4$")]
    alive_counts = [4, 3, 2, 0]

    for s_idx, (sx, stitle, n_alive) in enumerate(zip(stage_xs, stage_titles, alive_counts)):
        _card(ax, sx - 1.52, 2.08, 3.04, 2.02, fc=CARD_BG, ec=RED if n_alive == 0 else BLUE, lw=1.5, z=3)
        ax.text(sx, 3.90, stitle, ha="center", va="center", fontsize=8.3,
                color=RED if n_alive == 0 else BLUE, fontweight="bold", zorder=5)
        for b_i, (dx, dy, bcol, blbl) in enumerate(ball_offsets):
            alive = (b_i < n_alive)
            ax.add_patch(Circle((sx + dx, 3.08 + dy), 0.48,
                                facecolor=TINT_BLUE if (alive and b_i == 0) else (
                                    TINT_GREEN if (alive and b_i == 1) else (
                                    TINT_GOLD if (alive and b_i == 2) else (
                                    TINT_PURPLE if alive else "none"))),
                                edgecolor=bcol if alive else "#c8c2b8",
                                lw=1.8 if alive else 1.1,
                                ls="-" if alive else ":",
                                alpha=0.80 if alive else 0.55, zorder=4))
            ax.text(sx + dx, 3.08 + dy, blbl if alive else "$\\times$",
                    ha="center", va="center", fontsize=8.4,
                    color=bcol if alive else "#b0a99e", fontweight="bold", zorder=6)
        if n_alive == 0:
            ax.text(sx, 2.22, "All $s$ balls peeled off!", ha="center", va="center",
                    fontsize=8.0, color=RED, fontweight="bold", zorder=6)
        else:
            ax.text(sx, 2.22, f"Support $\\subseteq W_{n_alive}$", ha="center", va="center",
                    fontsize=7.7, color=MUTED, zorder=6)

        if s_idx < 3:
            _arrow(ax, (sx + 1.56, 3.05), (stage_xs[s_idx + 1] - 1.56, 3.05),
                   color=RED, lw=2.2, mutation=14)
            lbl_arr = "$\\nu_k$" if s_idx < 2 else "$\\nu_k^2$"
            ax.text((sx + stage_xs[s_idx + 1]) / 2, 3.30, lbl_arr, ha="center", va="center",
                    fontsize=9.2, color=RED, fontweight="bold")

    # Punchline strip inside bottom panel
    _card(ax, 0.62, 0.55, 14.76, 1.32, fc=CARD_BG, ec=PURPLE, lw=1.5, z=3)
    ax.text(8.0, 1.54,
            "Why $\\nu_k = 0$ on Each Ball $U_\\alpha$ $\\Longrightarrow$ Controlled Lefschetz $G$-Signature Vanishing",
            ha="center", va="center", fontsize=9.6, color=PURPLE, fontweight="bold", zorder=4)
    ax.text(8.0, 0.96,
            "Over any single ball $U_\\alpha$, $\\pi_k^{-1}(U_\\alpha) \\cong U_\\alpha \\times C_{p^k}$ splits into $p^k$ disjoint caps $\\Rightarrow$ $[\\widetilde{X}|_{U_\\alpha}] = p^k[X|_{U_\\alpha}]$ $\\Rightarrow$ $\\nu_k|_{U_\\alpha} = 0$.\n"
            "Character trace: $\\chi_{\\nu_k}(g) = p^k$ for EVERY sheet-moving $g \\in G_i \\setminus Q_i$ $\\Longrightarrow$ $(p^k)^s \\cdot \\mathrm{Sign}_{G_i}(g) = 0$ $\\Longrightarrow$ $\\mathbf{Sign_{G_i}(g) = 0\\;(\\forall g \\notin Q_i)}$!",
            ha="center", va="center", fontsize=8.5, color=INK, linespacing=1.40, zorder=4)

    _save(fig, "wb04_sheet_peeling_vs_hirzebruch")


# ===========================================================================
# WB 05: Witt as 5D Cobordism, Avg vs Osc Wave, 3 Cylinders of iota, & Sigma^4
# ===========================================================================

def draw_wb05():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 5 — Witt Theory in 3 Sentences, the 3-Cylinder Lagrangian $\\iota$, and the Smooth $\\Sigma^4$ Gate",
        "No Karoubi completion, no Balmer–Schlichting: reflection $J=2E-1$ kills sheet-oscillation via a cylinder and doubles the average to $2[\\mathbb{CP}^2]$",
    )

    # Top-Left: 5-Manifold Cobordism Tube W^5 connecting X_1^4 and -X_2^4
    _card(ax, 0.35, 4.72, 5.45, 3.08, fc=TINT_PURPLE, ec=PURPLE, lw=1.8)
    ax.text(3.07, 7.50, "A. Witt = Oriented $5$-Manifold Cobordism", ha="center", va="center",
            fontsize=10.2, color=PURPLE, fontweight="bold", zorder=4)

    # Draw actual 3D-style cobordism tube W^5
    tx = np.linspace(1.35, 4.75, 80)
    y_top = 6.72 + 0.14 * np.cos(np.pi * (tx - 1.35) / 1.70)
    y_bot = 5.76 - 0.14 * np.cos(np.pi * (tx - 1.35) / 1.70)
    ax.fill_between(tx, y_bot, y_top, color=TINT_GOLD, alpha=0.75, zorder=3)
    ax.plot(tx, y_top, color=GOLD, lw=2.0, zorder=4)
    ax.plot(tx, y_bot, color=GOLD, lw=2.0, zorder=4)
    # Left boundary X_1^4
    ax.add_patch(Ellipse((1.35, 6.24), 0.48, 1.24, facecolor=TINT_BLUE, edgecolor=BLUE, lw=2.1, zorder=5))
    ax.text(0.82, 6.24, "$X_1^4$\n$(+Q_1)$", ha="center", va="center", fontsize=8.2, color=BLUE, fontweight="bold")
    # Right boundary -X_2^4
    ax.add_patch(Ellipse((4.75, 6.24), 0.48, 1.24, facecolor=TINT_RED, edgecolor=RED, lw=2.1, zorder=5))
    ax.text(5.32, 6.24, "$-X_2^4$\n$(-Q_2)$", ha="center", va="center", fontsize=8.2, color=RED, fontweight="bold")
    # Interior label & bounding cycles
    ax.text(3.05, 6.32, "Compact $W^5$", ha="center", va="center", fontsize=9.5, color=GOLD, fontweight="bold", zorder=6)
    ax.text(3.05, 6.02, "$\\partial W^5 = X_1^4 \\sqcup (-X_2^4)$", ha="center", va="center", fontsize=8.0, color=INK, zorder=6)

    ax.text(3.07, 5.18,
            "Poincaré–Lefschetz $\\Rightarrow$ $L = \\ker(H_2(\\partial W^5)\\to H_2(W^5)) = L^\\perp$\n"
            "Half-dim Lagrangian $\\Rightarrow$ metabolic ($\\sigma=0$) $\\Rightarrow$ $\\mathbf{\\sigma(X_1)=\\sigma(X_2)}$!",
            ha="center", va="center", fontsize=8.0, color=INK, linespacing=1.35, zorder=5)

    # Top-Middle: Wave Split Avg (Ez) vs Oscillation ((1-E)z)
    _card(ax, 6.02, 4.72, 5.18, 3.08, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(8.61, 7.50, "B. Reflection $J = 2E - 1$: Average vs. Oscillation", ha="center", va="center",
            fontsize=10.1, color=GOLD, fontweight="bold", zorder=4)

    # Left mini-plot: Flat orbit average across sheets (+b0, +b0 -> +2)
    _card(ax, 6.25, 5.45, 2.28, 1.72, fc=CARD_BG, ec=GREEN, lw=1.3, z=3)
    sx = np.linspace(6.48, 8.30, 5)
    ax.plot([6.42, 8.36], [6.42, 6.42], color=GREEN, lw=2.5, zorder=5)
    ax.scatter(sx, [6.42]*5, s=30, color=GREEN, zorder=6)
    ax.text(7.39, 6.92, "Orbit-Average $Ez$", ha="center", va="center", fontsize=8.3, color=GREEN, fontweight="bold", zorder=5)
    ax.text(7.39, 5.90, "Copy 1: $+b_0$\nCopy 2: $+b_0$\n$\\Rightarrow \\mathbf{2[\\mathbb{CP}^2],\\;\\sigma=+2}$",
            ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.22, zorder=5)

    # Right mini-plot: Oscillating wave summing to 0 (+B, -B -> 0)
    _card(ax, 8.68, 5.45, 2.28, 1.72, fc=CARD_BG, ec=RED, lw=1.3, z=3)
    wx = np.linspace(8.84, 10.80, 60)
    wy1 = 6.42 + 0.24 * np.sin(2 * np.pi * (wx - 8.84) / 1.96)
    wy2 = 6.42 - 0.24 * np.sin(2 * np.pi * (wx - 8.84) / 1.96)
    ax.plot(wx, wy1, color=BLUE, lw=2.0, zorder=5)
    ax.plot(wx, wy2, color=RED, lw=2.0, ls="--", zorder=5)
    ax.text(9.82, 6.92, "Oscillation $(1-E)z$", ha="center", va="center", fontsize=8.3, color=RED, fontweight="bold", zorder=5)
    ax.text(9.82, 5.90, "Copy 1: $+B$\nCopy 2: $-B$ (flipped!)\n$\\Rightarrow \\mathbf{CANCELS\\;(\\sigma=0)}$",
            ha="center", va="center", fontsize=7.8, color=INK, linespacing=1.22, zorder=5)

    ax.text(8.61, 5.06, "$J = 2E - 1$ satisfies $J^2 = 1 + 4(E^2-E) \\simeq 1$ on free $M$ directly!",
            ha="center", va="center", fontsize=8.1, color=INK, fontweight="bold", zorder=5)

    # Top-Right: Smooth Sigma^4 Fixed-Point Gate (why free action is mandatory!)
    _card(ax, 11.42, 4.72, 4.23, 3.08, fc=TINT_RED, ec=RED, lw=1.8)
    ax.text(13.53, 7.50, "C. Smooth $\\Sigma^4$ Fixed-Point Trap", ha="center", va="center",
            fontsize=10.1, color=RED, fontweight="bold", zorder=4)

    # Draw CP^2 circle with 3 red fixed-point stars + p attached handles
    ax.add_patch(Circle((13.53, 6.22), 0.62, facecolor=CARD_BG, edgecolor=BLUE, lw=1.9, zorder=4))
    for ang_f in [90, 210, 330]:
        rf = np.deg2rad(ang_f)
        ax.scatter([13.53 + 0.36 * np.cos(rf)], [6.22 + 0.36 * np.sin(rf)],
                   s=52, marker="*", color=RED, zorder=6)
        # Small attached S^1 x S^3 loop outside
        hx = 13.53 + 0.80 * np.cos(rf)
        hy = 6.22 + 0.80 * np.sin(rf)
        ax.add_patch(Circle((hx, hy), 0.18, facecolor=TINT_GOLD, edgecolor=GOLD, lw=1.3, zorder=3))
    ax.text(13.53, 6.22, "$\\mathbb{CP}^2$\n3 fixed pts", ha="center", va="center", fontsize=7.2, color=BLUE, fontweight="bold", zorder=5)
    ax.text(13.53, 5.06,
            "$\\Sigma^4 = \\mathbb{CP}^2 \\#_{C_p} (S^1\\!\\times\\! S^3)^{\\# p}$:\n"
            "$\\sigma=+1 \\notin p\\mathbb{Z}$, balanced by 3 fixed pts!\n"
            "$\\Rightarrow$ Free action is MANDATORY in dim $\\geq 4$.",
            ha="center", va="center", fontsize=7.6, color=INK, linespacing=1.26, zorder=5)

    # Bottom Panel: The 3 Drawn Diagonal Cylinder Cobordisms Encoding iota
    _card(ax, 0.35, 0.35, 15.30, 4.12, fc=TINT_BLUE, ec=BLUE, lw=1.9)
    ax.text(8.0, 4.16, "D. The $4\\times 2$ Free-Module Lagrangian $\\iota(z,w) = (z,\\; (1-E)z+vw,\\; uz,\\; w)$ = Three Literal Cylinder Cobordisms",
            ha="center", va="center", fontsize=10.5, color=BLUE, fontweight="bold", zorder=4)

    # Draw 4 summand blocks along bottom-top and 3 curved cylinder tubes pairing them!
    cyl_specs = [
        (0.68, "Cylinder 1: Oscillation Pairing", RED, TINT_RED,
         "Copy 1 Osc\n$(+B)$", "Copy 2 Osc\n$(-B)$",
         "$\\iota((1-E)z, 0) = ((1-E)z,\\, (1-E)z,\\, 0,\\, 0)$",
         "Literally $\\partial(X_{\\mathrm{osc}} \\times [0,1])$ — cancels to $0$!"),
        (5.68, "Cylinder 2: Copy-1 Average", GREEN, TINT_GREEN,
         "Copy 1 Avg\n$(+b_0)$", "1st $-\\mathbb{CP}^2$\n$(-b_0)$",
         "$\\iota(vw_1, 0) = (vw_1,\\, 0,\\, w_1,\\, 0)$",
         "Pairs Copy-1 invariant slice with first $-\\mathbb{CP}^2$"),
        (10.68, "Cylinder 3: Copy-2 Average", PURPLE, TINT_PURPLE,
         "Copy 2 Avg\n$(+b_0)$", "2nd $-\\mathbb{CP}^2$\n$(-b_0)$",
         "$\\iota(0, w_2) = (0,\\, vw_2,\\, 0,\\, w_2)$",
         "Pairs Copy-2 invariant slice with second $-\\mathbb{CP}^2$"),
    ]
    for cx0, ctitle, ccol, ctint, left_lbl, right_lbl, eq_txt, desc_txt in cyl_specs:
        _card(ax, cx0, 1.25, 4.66, 2.62, fc=CARD_BG, ec=ccol, lw=1.6, z=3)
        ax.text(cx0 + 2.33, 3.60, ctitle, ha="center", va="center", fontsize=9.3, color=ccol, fontweight="bold", zorder=5)

        # Drawn horizontal cylinder tube connecting left oval to right oval
        lx, rx, ty = cx0 + 1.15, cx0 + 3.51, 2.84
        ax.add_patch(Rectangle((lx, ty - 0.34), rx - lx, 0.68, facecolor=ctint, edgecolor="none", zorder=4))
        ax.plot([lx, rx], [ty + 0.34, ty + 0.34], color=ccol, lw=1.7, zorder=5)
        ax.plot([lx, rx], [ty - 0.34, ty - 0.34], color=ccol, lw=1.7, zorder=5)
        ax.add_patch(Ellipse((lx, ty), 0.34, 0.68, facecolor="#ffffff", edgecolor=ccol, lw=1.8, zorder=6))
        ax.add_patch(Ellipse((rx, ty), 0.34, 0.68, facecolor="#ffffff", edgecolor=ccol, lw=1.8, zorder=6))
        ax.text(lx - 0.56, ty, left_lbl, ha="center", va="center", fontsize=7.6, color=INK, fontweight="bold", zorder=6)
        ax.text(rx + 0.56, ty, right_lbl, ha="center", va="center", fontsize=7.6, color=INK, fontweight="bold", zorder=6)
        ax.text((lx + rx) / 2, ty, "$\\times[0,1]$", ha="center", va="center", fontsize=8.4, color=ccol, fontweight="bold", zorder=6)

        ax.text(cx0 + 2.33, 2.02, eq_txt, ha="center", va="center", fontsize=8.1, color=INK, zorder=5)
        ax.text(cx0 + 2.33, 1.56, desc_txt, ha="center", va="center", fontsize=7.7, color=MUTED, zorder=5)

    # Bottom result bar inside Panel D
    _card(ax, 0.68, 0.52, 14.66, 0.54, fc=TINT_GREEN, ec=GREEN, lw=1.4, z=4)
    ax.text(8.0, 0.79,
            "Strict Left Inverse $\\pi_{\\mathrm{left}}(x_1, x_2, c_3, c_4) = (x_1, c_4)$ $\\Longrightarrow$ $[M, B] + [M, B\\circ J] = 2[C, b_0]$ (signature $+2$) WITHOUT splitting $M$!",
            ha="center", va="center", fontsize=8.9, color=GREEN, fontweight="bold", zorder=5)

    _save(fig, "wb05_witt_cobordism_3cylinders")


# ===========================================================================
# WB 06: Dual Inverse Limits — 2-Tier Covers + Shrinking Triangulations & Germ
# ===========================================================================

def draw_wb06():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 6 — Dual Inverse Limits: Synchronizing Covering Towers with Shrinking Triangulations",
        "Two inverse limits work in lockstep: 2-tier covers ($Q_i \\trianglelefteq G_i \\to C_{p^k}$) and refining meshes ($\\eta_i, \\beta_i \\downarrow 0$) past gate $i_0$",
    )

    # Top Band: Inverse Limit 1 — 2-Tier Covering Factorization E_{a_i} -> E_k -> Y
    _card(ax, 0.35, 5.10, 15.30, 2.75, fc=TINT_BLUE, ec=BLUE, lw=1.8)
    ax.text(8.0, 7.56, "Inverse Limit 1: Group & Covering Tower  ($H \\cong \\mathbb{Z}_p = \\lim_{\\leftarrow} G_i$,  $M^N = \\lim_{\\leftarrow} E_k$)",
            ha="center", va="center", fontsize=10.5, color=BLUE, fontweight="bold", zorder=4)

    # Draw 3 boxes with visual nested sheets: E_{a_i} (9 micro-sheets in 3 groups) -> E_k (3 macro-sheets) -> Y (1 base)
    _card(ax, 0.72, 5.34, 4.45, 1.94, fc=CARD_BG, ec=GREEN, lw=1.5, z=3)
    ax.text(2.94, 7.04, "$E_{a_i} = M^N/K_i$  ($p^{a_i}$ micro-sheets)", ha="center", va="center",
            fontsize=8.9, color=GREEN, fontweight="bold", zorder=5)
    # 3 groups of 3 mini sheets
    grp_cols = [BLUE, GREEN, PURPLE]
    for g_i, gcol in enumerate(grp_cols):
        y_base = 6.56 - g_i * 0.46
        for m_i in range(3):
            ym = y_base - m_i * 0.09
            ax.plot([1.05, 3.35], [ym, ym], color=gcol, lw=1.6, zorder=5)
        ax.text(3.55, y_base - 0.09, f"coset ${g_i}$ ($Q_i$-fiber)", ha="left", va="center",
                fontsize=7.3, color=gcol, fontweight="bold", zorder=5)

    _arrow(ax, (5.25, 6.28), (6.08, 6.28), color=GREEN, lw=2.3, mutation=15)
    ax.text(5.66, 6.60, "$Q_i = p^k G_i$\n(subcover)", ha="center", va="center", fontsize=7.9, color=GREEN, fontweight="bold")

    _card(ax, 6.16, 5.34, 4.15, 1.94, fc=CARD_BG, ec=BLUE, lw=1.5, z=3)
    ax.text(8.23, 7.04, "$E_k = M^N/(p^k H)$  ($p^k$ lens sheets)", ha="center", va="center",
            fontsize=8.9, color=BLUE, fontweight="bold", zorder=5)
    for g_i, gcol in enumerate(grp_cols):
        ym = 6.52 - g_i * 0.44
        ax.add_patch(Ellipse((7.75, ym), 2.35, 0.22, facecolor=WB_BG, edgecolor=gcol, lw=2.0, zorder=5))
        ax.text(9.10, ym, f"sheet ${g_i}$", ha="left", va="center", fontsize=7.6, color=gcol, fontweight="bold", zorder=5)

    _arrow(ax, (10.39, 6.28), (11.22, 6.28), color=RED, lw=2.3, mutation=15)
    ax.text(10.80, 6.60, "$C_{p^k} = G_i/Q_i$\n(pullback)", ha="center", va="center", fontsize=7.9, color=RED, fontweight="bold")

    _card(ax, 11.30, 5.34, 4.02, 1.94, fc=CARD_BG, ec=RED, lw=1.5, z=3)
    ax.text(13.31, 7.04, "$Y = M^N/H$  (via $L^{2M-1}(p^k)$)", ha="center", va="center",
            fontsize=8.9, color=RED, fontweight="bold", zorder=5)
    ax.add_patch(Ellipse((13.31, 6.22), 2.85, 0.56, facecolor=TINT_RED, edgecolor=RED, lw=1.9, zorder=5))
    ax.text(13.31, 6.22, "Exact seq: $1 \\to Q_i \\to G_i \\to C_{p^k} \\to 1$",
            ha="center", va="center", fontsize=8.0, color=INK, fontweight="bold", zorder=6)
    ax.text(13.31, 5.62, "Index $[G_i : Q_i] = p^k$ at EVERY $i \\geq k$",
            ha="center", va="center", fontsize=7.7, color=MUTED, zorder=6)

    # Bottom Band: Inverse Limit 2 — Optical Microscope & Scale-0+ Germ (prod / oplus)
    _card(ax, 0.35, 0.35, 15.30, 4.48, fc=TINT_GOLD, ec=GOLD, lw=1.8)
    ax.text(8.0, 4.54, "Inverse Limit 2: Refining Triangulations $Y_1 \\leftarrow Y_2 \\leftarrow \\cdots$ ($\\eta_i, \\beta_i \\downarrow 0$) & Scale-$0^+$ Germ $\\prod\\mathbb{Z}/\\bigoplus\\mathbb{Z}$",
            ha="center", va="center", fontsize=10.4, color=GOLD, fontweight="bold", zorder=4)

    # Left: Blurry Coarse Regime (i < i_0) with overlapping dashed clouds + coarse mesh
    _card(ax, 0.65, 1.38, 5.35, 2.86, fc=TINT_RED, ec=RED, lw=1.5, ls="--", z=3)
    ax.text(3.32, 3.98, "Coarse Scales $i < i_0$  ($\\eta_i + \\beta_i \\geq \\Delta_{\\mathrm{lens}}$)",
            ha="center", va="center", fontsize=9.0, color=RED, fontweight="bold", zorder=5)
    _draw_triangulated_patch(ax, 1.85, 2.90, 1.75, 1.18, 3, col_mesh="#9b7b7b", col_cycle=RED, z=4)
    # Overlapping blurred coset circles
    for ox in [3.70, 4.25, 4.80]:
        ax.add_patch(Circle((ox, 2.90), 0.56, facecolor="none", edgecolor=RED, lw=1.6, ls="--", zorder=5))
    ax.text(4.25, 2.90, "sheets\nblur!", ha="center", va="center", fontsize=8.2, color=RED, fontweight="bold", zorder=6)
    ax.text(3.32, 1.82,
            "Noisy values: $(-7,\\; 13,\\; 0,\\; 5)$ — discarded in $\\bigoplus_{i=1}^\\infty \\mathbb{Z}$!",
            ha="center", va="center", fontsize=8.2, color=INK, fontweight="bold", zorder=5)

    # Vertical Golden Resolution Gate i = i_0
    ax.plot([6.35, 6.35], [1.28, 4.30], color=GOLD, lw=3.0, ls="--", zorder=6)
    _card(ax, 5.55, 3.85, 1.60, 0.42, fc="#fff9eb", ec=GOLD, lw=1.5, z=7)
    ax.text(6.35, 4.06, "Gate $i = i_0$", ha="center", va="center", fontsize=8.5, color=GOLD, fontweight="bold", zorder=8)

    # Right: Resolved Tail Regime (i >= i_0) with fine mesh + crisp separated caps + flat sigma_i = +2 line
    _card(ax, 6.68, 1.38, 8.66, 2.86, fc=TINT_GREEN, ec=GREEN, lw=1.7, z=3)
    ax.text(11.01, 3.98, "Resolved Tail $i \\geq i_0$  ($\\eta_i + \\beta_i < \\Delta_{\\mathrm{lens}}$): Every Cap Crisp, $\\sigma_i = +2$ Locked In!",
            ha="center", va="center", fontsize=9.0, color=GREEN, fontweight="bold", zorder=5)

    # Fine triangulated mesh on left of resolved box
    _draw_triangulated_patch(ax, 7.95, 2.90, 1.90, 1.18, 9, col_mesh="#5f8672", col_cycle=RED, z=4)
    ax.text(7.95, 2.12, "Fine mesh $Y_i$: $\\sigma(\\mathbb{CP}^2)=+1$\n(subdivision invariant!)",
            ha="center", va="center", fontsize=7.4, color=GREEN, fontweight="bold", zorder=5)

    # Three stabilized magnification frames i_0, i_0+1, i_0+2 with separated colored circles
    for f_i, (fx, flbl) in enumerate([(10.15, "$i = i_0$"), (12.15, "$i = i_0+1$"), (14.15, "$i \\to \\infty$")]):
        _card(ax, fx - 0.85, 2.25, 1.70, 1.35, fc=CARD_BG, ec=GREEN, lw=1.2, z=4)
        ax.text(fx, 3.42, flbl, ha="center", va="center", fontsize=8.1, color=GREEN, fontweight="bold", zorder=5)
        for c_i, (dx, ccol) in enumerate([(-0.46, BLUE), (0.0, GREEN), (0.46, PURPLE)]):
            ax.add_patch(Circle((fx + dx, 2.92), 0.19, facecolor=TINT_BLUE, edgecolor=ccol, lw=1.6, zorder=5))
        ax.text(fx, 2.48, "$\\sigma_i=+2$ & $p^k\\mid\\sigma_i$", ha="center", va="center",
                fontsize=7.6, color=RED, fontweight="bold", zorder=5)

    ax.text(11.80, 1.76,
            "In $\\prod\\mathbb{Z}/\\bigoplus\\mathbb{Z}$: $(-7, 13, 0, 5 \\mid 2, 2, 2, \\dots) \\equiv (0,0,0,0 \\mid 2, 2, 2, \\dots)$ — pure finite integer collision at ANY $i \\geq i_0$!",
            ha="center", va="center", fontsize=8.2, color=INK, fontweight="bold", zorder=5)

    # Bottom honesty reminder
    _card(ax, 0.65, 0.52, 14.70, 0.66, fc=CARD_BG, ec=INK, lw=1.3, z=4)
    ax.text(8.0, 0.85,
            "Nothing mystical happens at $\\infty$: quotienting by $\\bigoplus\\mathbb{Z}$ just says 'zoom past the finitely many coarse scales where triangulation blur exceeds $\\Delta_{\\mathrm{lens}}$.' "
            "At ANY single $i \\geq \\max(i_0,k)$, $\\sigma_i$ is an ordinary integer!",
            ha="center", va="center", fontsize=8.3, color=INK, zorder=5)

    _save(fig, "wb06_dual_inverse_limits_germ")


# ===========================================================================
# WB 07: 3-Line Q_i-Subcover Fourier Proof (No Cyclotomics!) + Head-On Collision
# ===========================================================================

def draw_wb07():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 7 — The 3-Line $Q_i$-Subcover Fourier Miracle (Zero Cyclotomics!) & Head-On Collision",
        "Restriction $\\widehat{G_i} \\to \\widehat{Q_i}$ is $p^k$-to-$1$, grouping integer eigenspace signatures into equal $p^k$-tuples so $p^k \\mid \\sigma_i$",
    )

    # Panel A: Visual Character Wheel C_9 -> C_3 (p=3, k=1) + inset C_8 -> C_2 (p=2, k=2)
    _card(ax, 0.35, 1.95, 5.45, 5.85, fc=TINT_PURPLE, ec=PURPLE, lw=1.9)
    ax.text(3.07, 7.48, "A. $p^k$-to-$1$ Character Wheel $\\widehat{G_i} \\to \\widehat{Q_i}$",
            ha="center", va="center", fontsize=10.3, color=PURPLE, fontweight="bold", zorder=4)

    # Main wheel: G_i = C_9 (p=3, a_i=2, k=1), Q_i = C_3 -> 3 fiber colors of 3 characters each!
    wcx, wcy, wr = 2.45, 5.42, 1.42
    ax.add_patch(Circle((wcx, wcy), wr, facecolor=CARD_BG, edgecolor=PURPLE, lw=2.0, zorder=3))
    fiber_cols = [BLUE, GREEN, RED]
    for j in range(9):
        th = np.deg2rad(90 - j * 40)
        px, py = wcx + wr * np.cos(th), wcy + wr * np.sin(th)
        fcol = fiber_cols[j % 3]
        ax.add_patch(Circle((px, py), 0.22, facecolor=fcol, edgecolor="#ffffff", lw=1.6, zorder=6))
        ax.text(px, py, f"$\\chi_{j}$", ha="center", va="center", fontsize=7.6, color="#ffffff", fontweight="bold", zorder=7)
        # Connect equal-fiber triangles subtly
        if j < 3:
            pts_tri = []
            for c_s in range(3):
                t2 = np.deg2rad(90 - (j + 3 * c_s) * 40)
                pts_tri.append((wcx + (wr - 0.22) * np.cos(t2), wcy + (wr - 0.22) * np.sin(t2)))
            ax.add_patch(Polygon(pts_tri, closed=True, facecolor="none", edgecolor=fcol, lw=1.1, ls="--", alpha=0.7, zorder=4))

    ax.text(wcx, wcy + 0.14, "$\\widehat{G_i} = \\widehat{C_9}$", ha="center", va="center", fontsize=9.2, color=INK, fontweight="bold", zorder=5)
    ax.text(wcx, wcy - 0.18, "3 equal triples:\n$m_j=m_{j+3}=m_{j+6}$", ha="center", va="center", fontsize=7.4, color=MUTED, zorder=5)

    # Projection arrow to Q_i = C_3 on right
    _arrow(ax, (4.05, 5.42), (4.60, 5.42), color=PURPLE, lw=2.2, mutation=14)
    ax.text(4.32, 5.72, "$3:1$", ha="center", va="center", fontsize=8.2, color=PURPLE, fontweight="bold")
    qcx, qcy = 5.12, 5.42
    ax.add_patch(Circle((qcx, qcy), 0.48, facecolor=CARD_BG, edgecolor=PURPLE, lw=1.6, zorder=3))
    for j in range(3):
        th = np.deg2rad(90 - j * 120)
        ax.add_patch(Circle((qcx + 0.48 * np.cos(th), qcy + 0.48 * np.sin(th)), 0.16,
                            facecolor=fiber_cols[j], edgecolor="#ffffff", lw=1.2, zorder=6))
    ax.text(qcx, qcy, "$\\widehat{Q_i}$", ha="center", va="center", fontsize=8.5, color=PURPLE, fontweight="bold", zorder=5)

    # Inset for p=2, k=2 (C_8 -> C_2, 4-to-1!)
    _card(ax, 0.62, 2.18, 4.90, 1.56, fc=CARD_BG, ec=GOLD, lw=1.4, z=3)
    ax.text(3.07, 3.48, "Even Prime $p=2$ Parity Fix ($k=2$: $\\widehat{C_8} \\to \\widehat{C_2}$ is $4$-to-$1$!)",
            ha="center", va="center", fontsize=8.3, color=GOLD, fontweight="bold", zorder=5)
    # 8 dots in 2 alternating colors (4 blue even, 4 red odd)
    for j in range(8):
        dx = 1.05 + j * 0.56
        fcol = BLUE if j % 2 == 0 else RED
        ax.add_patch(Circle((dx, 2.94), 0.18, facecolor=fcol, edgecolor="#ffffff", lw=1.3, zorder=5))
        ax.text(dx, 2.94, f"$m_{j}$", ha="center", va="center", fontsize=7.5, color="#ffffff", fontweight="bold", zorder=6)
    ax.text(3.07, 2.46, "$m_0=m_2=m_4=m_6$ (4 blues),  $m_1=m_3=m_5=m_7$ (4 reds) $\\Rightarrow \\sigma = 4(m_0+m_1) \\in 4\\mathbb{Z}$!",
            ha="center", va="center", fontsize=7.8, color=INK, fontweight="bold", zorder=5)

    # Panel B: The Complete 3-Line Proof & Cyclotomic Bridge
    _card(ax, 6.02, 1.95, 5.38, 5.85, fc=TINT_BLUE, ec=BLUE, lw=1.9)
    ax.text(8.71, 7.48, "B. The 3-Line Proof (Zero Cyclotomic Polynomials!)", ha="center", va="center",
            fontsize=10.3, color=BLUE, fontweight="bold", zorder=4)

    lines = [
        ("Line 1 — Sheet-Peeling Kills Off-$Q_i$ Traces",
         "By Whiteboard 4, $\\mathrm{Sign}_{G_i}(g) = 0$ for EVERY $g \\in G_i \\setminus Q_i$.\n"
         "Also $V_i \\otimes \\mathbb{C} = \\bigoplus_j V_i(\\chi_j)$ has INTEGER eigenspace signatures $m_j \\in \\mathbb{Z}$.",
         6.46, 1.08, GREEN),
        ("Line 2 — Fourier Inversion Depends ONLY on $\\chi_j|_{Q_i}$",
         "$m_j = \\frac{1}{|G_i|} \\sum_{g \\in G_i} \\mathrm{Sign}_{G_i}(g)\\overline{\\chi_j(g)} = \\frac{1}{|G_i|} \\sum_{g \\in Q_i} \\mathrm{Sign}_{G_i}(g)\\overline{\\chi_j(g)}$\n"
         "Since $[G_i : Q_i] = p^k$, $\\widehat{G_i} \\to \\widehat{Q_i}$ is $p^k$-to-$1$ $\\Rightarrow$ $m_{j + c p^{a_i-k}} = m_j \\in \\mathbb{Z}$!",
         5.12, 1.16, BLUE),
        ("Line 3 — Sum All $p^{a_i}$ Characters",
         "$\\sigma(V_i, b_i) = \\sum_{j=0}^{p^{a_i}-1} m_j = p^k \\sum_{j=0}^{p^{a_i-k}-1} m_j \\;\\in\\; p^k\\mathbb{Z}$!  ■",
         3.78, 1.04, RED),
    ]
    for ltitle, lbody, ly, lh, lcol in lines:
        _card(ax, 6.26, ly - lh / 2, 4.90, lh, fc=CARD_BG, ec=lcol, lw=1.5, z=3)
        ax.text(8.71, ly + lh / 2 - 0.22, ltitle, ha="center", va="center", fontsize=8.8, color=lcol, fontweight="bold", zorder=5)
        ax.text(8.71, ly - 0.14, lbody, ha="center", va="center", fontsize=8.0, color=INK, linespacing=1.30, zorder=5)

    # Telescoping bridge to Lean CyclotomicTower
    _card(ax, 6.26, 2.15, 4.90, 0.88, fc=TINT_GOLD, ec=GOLD, lw=1.3, z=3)
    ax.text(8.71, 2.82, "Bridge to Lean CyclotomicTower (Telescoping Identity):", ha="center", va="center",
            fontsize=8.0, color=GOLD, fontweight="bold", zorder=5)
    ax.text(8.71, 2.42, "$\\prod_{r=0}^{k-1} \\Phi_{p^{a_i-r}}(t) = \\frac{t^{p^{a_i}}-1}{t^{p^{a_i-k}}-1} = \\sum_{c=0}^{p^k-1} t^{c\\cdot p^{a_i-k}}$",
            ha="center", va="center", fontsize=8.6, color=INK, zorder=5)

    # Panel C: Head-On Collision Panel
    _card(ax, 11.62, 1.95, 4.03, 5.85, fc=TINT_RED, ec=RED, lw=2.1)
    ax.text(13.63, 7.48, "C. Head-On Collision in $\\mathbb{Z}$", ha="center", va="center",
            fontsize=10.5, color=RED, fontweight="bold", zorder=4)

    # Upper track box: Persistent sigma = +2
    _card(ax, 11.90, 5.75, 3.48, 1.38, fc=TINT_GREEN, ec=GREEN, lw=1.6, z=3)
    ax.text(13.64, 6.84, "Macroscopic Persistent Class", ha="center", va="center", fontsize=8.8, color=GREEN, fontweight="bold", zorder=5)
    ax.text(13.64, 6.24, "$F_0: S^N\\to S^N$ deg $1$\n+ $N$ equatorial cuts + 3-cyl $\\iota$\n$\\Longrightarrow \\mathbf{\\sigma_i = +2}$",
            ha="center", va="center", fontsize=8.1, color=INK, linespacing=1.28, zorder=5)

    # Lower track box: Microscopic p^k | sigma_i
    _card(ax, 11.90, 4.08, 3.48, 1.15, fc=TINT_BLUE, ec=BLUE, lw=1.6, z=3)
    ax.text(13.64, 4.94, "Microscopic $Q_i$-Fiber Track", ha="center", va="center", fontsize=8.8, color=BLUE, fontweight="bold", zorder=5)
    ax.text(13.64, 4.46, "3-line Fourier restriction\n$\\Longrightarrow \\mathbf{p^k \\mid \\sigma_i}$",
            ha="center", va="center", fontsize=8.1, color=INK, linespacing=1.28, zorder=5)

    # Collision arrows into Verdict box
    _arrow(ax, (13.64, 5.72), (13.64, 5.26), color=RED, lw=2.2, style="<->", mutation=13)
    _arrow(ax, (13.64, 4.04), (13.64, 3.68), color=RED, lw=2.4, mutation=15)

    _card(ax, 11.90, 2.18, 3.48, 1.46, fc="#ffffff", ec=RED, lw=2.2, z=4)
    ax.text(13.64, 3.34, "$\\sigma_i = +2$  AND  $p^k \\mid \\sigma_i$", ha="center", va="center",
            fontsize=10.2, color=RED, fontweight="bold", zorder=5)
    ax.text(13.64, 2.66,
            "Odd $p \\geq 3$ ($k=1$):  $p \\mid 2 \\Rightarrow \\bot$\n"
            "Even $p = 2$ ($k=2$):  $4 \\mid 2 \\Rightarrow \\bot$",
            ha="center", va="center", fontsize=8.8, color=INK, fontweight="bold", linespacing=1.42, zorder=5)

    # Bottom takeaway
    _card(ax, 0.35, 0.32, 15.30, 1.38, fc=CARD_BG, ec=INK, lw=1.5)
    ax.text(8.0, 1.36,
            "Why Comparing All 4 Divisibility Engines Matters in a Seminar",
            ha="center", va="center", fontsize=10.0, color=INK, fontweight="bold")
    ax.text(8.0, 0.78,
            "Dabrowski's single-$p$ $\\Phi_{p^a}(1)=p$ misses ENR $p\\mid I(X)$; OpenAI's $4/p^k$ needs sheaf Witt lattices; Lean's CyclotomicTower needs Gauss's lemma;\n"
            "Depth-5's 3-line $Q_i$-subcover Fourier restriction proves $p^k \\mid \\sigma_i$ in ONE breath — and telescopes back to CyclotomicTower!",
            ha="center", va="center", fontsize=8.6, color=MUTED, linespacing=1.38)

    _save(fig, "wb07_three_line_qi_fourier_collision")


# ===========================================================================
# WB 08: Master 6-Gate Adversarial Stress Test & Honest Open Frontier
# ===========================================================================

def draw_wb08():
    fig, ax = _canvas()
    _header(
        ax,
        "Whiteboard 8 — The 6-Gate Adversarial Stress Test & Honest Frontier (What Is Proved vs. Open)",
        "Every theorem in our seminar series must clear all 6 classical traps — and we mark the controlled-surgery interface and HM-6 frontier openly",
    )

    gates = [
        (0.35, 5.12, "Gate 1: Menger $\\mu^N$ ($N\\geq 6$)", RED, TINT_RED,
         "Kills: Part I / $\\check{H}^*$ alone",
         "Cleared by: Local degree-$N$\nPoincaré duality on $S^N\\!\\times\\!\\mathbb{CP}^2$", "menger"),
        (5.52, 5.12, "Gate 2: Walsh Cantor Maps", GOLD, TINT_GOLD,
         "Kills: Naive dim-raising only",
         "Cleared by: Nowhere-$1$-LC\n(Walsh target $\\mathbb{R}^N$ IS $1$-LC)", "walsh"),
        (10.69, 5.12, "Gate 3: $S^3 \\times \\mathbb{R}^{N-3}$ Cylinder", BLUE, TINT_BLUE,
         "Kills: Unlocalized $C_{p^k}$ exclusion",
         "Cleared by: Euclidean chart $B^N$\n+ Brouwer deg $1$ of $F_0$ on $S^N$", "cyl"),
        (0.35, 2.38, "Gate 4: Smooth $\\Sigma^4$ (3 Fixed Pts)", PURPLE, TINT_PURPLE,
         "Kills: Non-free 4D signature",
         "Cleared by: Free action excises\nfixed points (no AS defects)", "sigma4"),
        (5.52, 2.38, "Gate 5: Cut-First Smearing Trap", TEAL, TINT_TEAL,
         "Kills: Early transversality slice",
         "Cleared by: Keep $S^N\\!\\times\\!\\mathbb{CP}^2$\n+ Edwards–Kirby $\\beta_i\\downarrow 0$", "smear"),
        (10.69, 2.38, "Gate 6: Prime $p = 2$ Parity", GREEN, TINT_GREEN,
         "Kills: $k=1$ ($2\\mid 2$ no clash!)",
         "Cleared by: $k=2$ ($L^{2M-1}(4)$)\n$4$-to-$1$ wheel $\\Rightarrow 4\\mid 2\\;\\bot$", "p2"),
    ]

    gw, gh = 4.95, 2.52
    for gx, gy, gtitle, gcol, gtint, kills, cleared, gkind in gates:
        _card(ax, gx, gy, gw, gh, fc=CARD_BG, ec=gcol, lw=1.7)
        _card(ax, gx + 0.12, gy + 2.02, gw - 0.24, 0.38, fc=gtint, ec=gcol, lw=1.1, z=3)
        ax.text(gx + gw / 2, gy + 2.21, gtitle, ha="center", va="center",
                fontsize=9.2, color=gcol, fontweight="bold", zorder=4)

        # Mini geometric sketch on left of card
        sx, sy = gx + 0.85, gy + 1.08
        if gkind == "menger":
            _draw_menger_face(ax, gx + 0.30, gy + 0.50, 1.12, depth=2, ec=RED, fc="#f6d5d5", z=4)
        elif gkind == "walsh":
            ax.add_patch(Circle((sx, sy), 0.54, facecolor=TINT_GOLD, edgecolor=GOLD, lw=1.6, zorder=4))
            ax.add_patch(Arc((sx, sy), 0.56, 0.56, theta1=0, theta2=300, color=GREEN, lw=1.8, zorder=5))
            ax.text(sx, sy, "$1$-LC", ha="center", va="center", fontsize=7.6, color=GREEN, fontweight="bold", zorder=6)
        elif gkind == "cyl":
            ax.add_patch(Rectangle((sx - 0.48, sy - 0.30), 0.96, 0.60, facecolor=TINT_BLUE, edgecolor=BLUE, lw=1.4, zorder=4))
            ax.add_patch(Ellipse((sx - 0.48, sy), 0.22, 0.60, facecolor="#fff", edgecolor=BLUE, lw=1.5, zorder=5))
            ax.add_patch(Ellipse((sx + 0.48, sy), 0.22, 0.60, facecolor="#fff", edgecolor=BLUE, lw=1.5, zorder=5))
            ax.text(sx, sy, "$S^3\\!\\times\\!\\mathbb{R}$", ha="center", va="center", fontsize=7.3, color=BLUE, fontweight="bold", zorder=6)
        elif gkind == "sigma4":
            ax.add_patch(Circle((sx, sy), 0.50, facecolor=TINT_PURPLE, edgecolor=PURPLE, lw=1.6, zorder=4))
            for a_f in [90, 210, 330]:
                rf = np.deg2rad(a_f)
                ax.scatter([sx + 0.28 * np.cos(rf)], [sy + 0.28 * np.sin(rf)], s=40, marker="*", color=RED, zorder=6)
        elif gkind == "smear":
            ax.add_patch(Circle((sx, sy), 0.50, facecolor="#fff", edgecolor=TEAL, lw=1.4, zorder=4))
            ax.add_patch(Arc((sx, sy), 1.0, 1.0, theta1=45, theta2=195, color=RED, lw=2.6, zorder=5))
            ax.text(sx, sy, "smear", ha="center", va="center", fontsize=7.2, color=RED, fontweight="bold", zorder=6)
        elif gkind == "p2":
            ax.add_patch(Circle((sx, sy), 0.50, facecolor=TINT_GREEN, edgecolor=GREEN, lw=1.6, zorder=4))
            for q_i in range(4):
                th = np.deg2rad(q_i * 90)
                ax.scatter([sx + 0.50 * np.cos(th)], [sy + 0.50 * np.sin(th)], s=34, color=BLUE if q_i % 2 == 0 else RED, zorder=6)
            ax.text(sx, sy, "4 ∤ 2", ha="center", va="center", fontsize=8.4, color=RED, fontweight="bold", zorder=6)

        # Text on right of card
        ax.text(gx + 1.62, gy + 1.54, kills, ha="left", va="center", fontsize=8.0, color=RED, fontweight="bold", zorder=5)
        ax.text(gx + 1.62, gy + 0.88, cleared, ha="left", va="center", fontsize=8.0, color=INK, linespacing=1.30, zorder=5)
        _card(ax, gx + 3.85, gy + 0.20, 0.92, 0.34, fc=TINT_GREEN, ec=GREEN, lw=1.1, z=4)
        ax.text(gx + 4.31, gy + 0.37, "PASS", ha="center", va="center", fontsize=7.8, color=GREEN, fontweight="bold", zorder=5)

    # Bottom Honest Boundary & Open Frontiers Strip
    _card(ax, 0.35, 0.30, 15.30, 1.84, fc="#fff9eb", ec=GOLD, lw=1.9)
    ax.text(8.0, 1.84, "Honesty Boundary — Three Strict Buckets (Keep This Visible in Every Live Talk & YouTube Video!)",
            ha="center", va="center", fontsize=10.2, color=GOLD, fontweight="bold", zorder=4)

    buckets = [
        (0.60, 4.78, GREEN, TINT_GREEN, "1. PROVED & VERIFIED (0 sorry)",
         "Covering tower + nowhere-$1$-LC; Fourier–Haar pullback;\nsheet-peeling $\\nu_k^s=0$; 3-cyl $\\iota$ ($\\sigma=+2$); 3-line $Q_i$ ($p^k\\mid\\sigma$)."),
        (5.60, 4.82, BLUE, TINT_BLUE, "2. EXPLICIT CLASSICAL INTERFACE",
         "Controlled chain forms along shrinking meshes $\\eta_i\\downarrow 0$\n& tail extraction (SingleLensPoincareTailSpec / Ranicki / HSFormal)."),
        (10.64, 4.76, RED, TINT_RED, "3. OPEN FRONTIERS (CO-AUTHORS!)",
         "O1: HM-6 ($\\dim_\\mathbb{Z}=n$, $\\dim=\\infty$) $clc_\\mathbb{Z}$ glue.\nO2: Pure dim$\\geq 14$ surgery replacing sequence-tail extraction."),
    ]
    for bx, bw, bcol, btint, btitle, btxt in buckets:
        _card(ax, bx, 0.48, bw, 1.14, fc=btint, ec=bcol, lw=1.3, z=4)
        ax.text(bx + bw / 2, 1.38, btitle, ha="center", va="center", fontsize=8.3, color=bcol, fontweight="bold", zorder=5)
        ax.text(bx + bw / 2, 0.86, btxt, ha="center", va="center", fontsize=7.6, color=INK, linespacing=1.28, zorder=5)

    _save(fig, "wb08_six_gates_and_open_frontier")


def main():
    draw_wb01()
    draw_wb02()
    draw_wb03()
    draw_wb04()
    draw_wb05()
    draw_wb06()
    draw_wb07()
    draw_wb08()
    print("All 8 seminar whiteboards rendered cleanly.")


if __name__ == "__main__":
    main()
