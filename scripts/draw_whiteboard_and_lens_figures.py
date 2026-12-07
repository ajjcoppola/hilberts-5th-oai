#!/usr/bin/env python3
"""Render 4 high-resolution Geometric Whiteboard Diagrams explaining:
  1. fig_wb1_signature_at_decreasing_scale.{png,svg}
     What a topological/PL signature is at decreasing triangulation mesh scale eta_i -> 0.
  2. fig_wb2_germ_at_decreasing_scale.{png,svg}
     What an asymptotic/controlled "germ" is at decreasing scale eta_i -> 0.
  3. fig_wb3_infinite_signature_tail_argument.{png,svg}
     Whiteboard synthesis of the infinite signature tail collision (sigma = +2 vs p^k | sigma).
  4. fig_wb4_what_the_lens_space_cover_does.{png,svg}
     Why we map into a smooth Lens space cover S^{2M-1} -> L^{2M-1}(p^k) instead of working on M/Z_p.

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon, Wedge

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "figures" / "whiteboard_geoms"
SHARED = ROOT / "presentations" / "shared-figures"

# Warm seminar whiteboard palette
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
    # Subtle whiteboard dot/grid texture
    for gx in np.arange(0.4, 15.8, 0.4):
        ax.plot([gx, gx], [0.15, 8.45], color=GRID_COL, lw=0.35, zorder=0)
    for gy in np.arange(0.2, 8.5, 0.4):
        ax.plot([0.2, 15.8], [gy, gy], color=GRID_COL, lw=0.35, zorder=0)
    # Outer whiteboard frame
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


def _arrow(ax, p1, p2, color=INK, lw=2.1, rad=0.0, ls="-", mutation=16, z=5):
    arr = FancyArrowPatch(
        p1, p2,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle=f"-|>,head_length=0.45,head_width=0.28",
        mutation_scale=mutation,
        lw=lw, linestyle=ls, color=color, zorder=z,
    )
    ax.add_patch(arr)
    return arr


def _save(fig, stem: str):
    OUT.mkdir(parents=True, exist_ok=True)
    SHARED.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{stem}.png"
    svg = OUT / f"{stem}.svg"
    fig.savefig(png, dpi=300, facecolor=WB_BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=WB_BG, bbox_inches="tight")
    shutil.copy2(png, SHARED / f"{stem}.png")
    plt.close(fig)
    print(f"wrote {png}")


def _draw_triangulated_patch(ax, cx, cy, rw, rh, n_div, col_mesh, col_cycle):
    """Draw a triangulated rectangular patch representing CP^2 slice at mesh 1/n_div,
    plus a smooth middle-dimensional 2-cycle S^2 = CP^1 self-intersecting at +1."""
    x0, y0 = cx - rw / 2, cy - rh / 2
    xs = np.linspace(x0, x0 + rw, n_div + 1)
    ys = np.linspace(y0, y0 + rh, n_div + 1)
    rect = FancyBboxPatch((x0, y0), rw, rh, boxstyle="round,pad=0.01,rounding_size=0.05",
                          facecolor="#faf9f4", edgecolor=col_mesh, lw=1.4, zorder=3)
    ax.add_patch(rect)
    for i in range(n_div + 1):
        ax.plot([xs[i], xs[i]], [y0, y0 + rh], color=col_mesh, lw=0.75, alpha=0.65, zorder=3)
        ax.plot([x0, x0 + rw], [ys[i], ys[i]], color=col_mesh, lw=0.75, alpha=0.65, zorder=3)
    for i in range(n_div):
        for j in range(n_div):
            ax.plot([xs[i], xs[i + 1]], [ys[j], ys[j + 1]], color=col_mesh, lw=0.6, alpha=0.50, zorder=3)

    # Draw two perturbed copies of CP^1 intersecting transversely at +1
    t = np.linspace(-0.42 * rw, 0.42 * rw, 120)
    y_c1 = cy + 0.24 * rh * np.sin(2.4 * t / rw)
    y_c2 = cy - 0.24 * rh * np.sin(2.4 * t / rw)
    ax.plot(cx + t, y_c1, color=col_cycle, lw=2.3, zorder=4)
    ax.plot(cx + t, y_c2, color=MARKER_BLUE, lw=2.0, ls="--", zorder=4)
    ax.scatter([cx], [cy], s=58, facecolor="#ffffff", edgecolor=MARKER_RED, lw=2.2, zorder=5)
    ax.text(cx + 0.14, cy + 0.22, "$+1$", fontsize=9.5, color=MARKER_RED, fontweight="bold", zorder=6)


# ===========================================================================
# WHITEBOARD 1: What Is a Signature at Decreasing Scale eta_i -> 0?
# ===========================================================================

def draw_wb1_signature_scale():
    fig, ax = _whiteboard_canvas(figsize=(15.8, 8.5))

    ax.text(8.0, 8.12,
            "Geometric Whiteboard 1 — What Is a Signature at Decreasing Scale $\\eta_i \\downarrow 0$?",
            ha="center", va="center", fontsize=14.2, color=INK, fontweight="bold")
    ax.text(8.0, 7.72,
            "As a triangulation $Y_i$ of $\\mathbb{CP}^2$ refines ($\\eta_i \\downarrow 0$), the chain matrix explodes in size, "
            "yet every subdivision adds canceling $(+1,-1)$ pairs — keeping net signature $\\sigma$ constant!",
            ha="center", va="center", fontsize=10.0, color=MUTED)

    stages = [
        (0.45, "Coarse Mesh $Y_1$  ($\\eta_1 = 1/3$)", 3,
         "Chain dimension: $\\dim C_2(Y_1) \\approx 18$",
         "$\\langle +1 \\rangle \\oplus \\bigoplus_{r=1}^{8} H_{\\mathrm{hyp}}(+1, -1)$",
         "$n_+ = 9,\\; n_- = 8 \\;\\Longrightarrow\\; \\sigma = 9 - 8 = +1$"),
        (5.55, "Medium Mesh $Y_2$  ($\\eta_2 = 1/6$)", 6,
         "Chain dimension: $\\dim C_2(Y_2) \\approx 72$",
         "$\\langle +1 \\rangle \\oplus \\bigoplus_{r=1}^{35} H_{\\mathrm{hyp}}(+1, -1)$",
         "$n_+ = 36,\\; n_- = 35 \\;\\Longrightarrow\\; \\sigma = 36 - 35 = +1$"),
        (10.65, "Fine Mesh $Y_i$  ($\\eta_i \\downarrow 0$)", 12,
         "Chain dimension: $\\dim C_2(Y_i) \\to \\infty$",
         "$\\langle +1 \\rangle \\oplus \\bigoplus_{r=1}^{N_i} H_{\\mathrm{hyp}}(+1, -1)$",
         "$n_+ - n_- = (N_i+1) - N_i = +1$  (invariant!)"),
    ]

    for idx, (x0, title, ndiv, dim_txt, mat_txt, sig_txt) in enumerate(stages):
        _card(ax, x0, 2.55, 4.85, 4.85, fc=CARD_BG, ec=MARKER_BLUE if idx < 2 else MARKER_GREEN, lw=1.9)
        ax.text(x0 + 2.425, 7.08, title, ha="center", va="center",
                fontsize=10.8, color=MARKER_BLUE if idx < 2 else MARKER_GREEN, fontweight="bold")

        _draw_triangulated_patch(ax, x0 + 2.425, 5.72, 3.65, 1.85, ndiv, "#7b8a97", MARKER_RED)
        ax.text(x0 + 2.425, 4.55,
                r"$\Sigma = \mathbb{CP}^1$ meets pushed-off $\Sigma'$ at $+1$",
                ha="center", va="center", fontsize=8.8, color=INK)

        # Metabolic matrix box inside card
        _card(ax, x0 + 0.22, 3.30, 4.41, 1.05, fc=TINT_BLUE if idx < 2 else TINT_GREEN,
              ec=MARKER_BLUE if idx < 2 else MARKER_GREEN, lw=1.2, z=3)
        ax.text(x0 + 2.425, 4.07, dim_txt, ha="center", va="center", fontsize=8.7, color=MUTED, fontweight="bold")
        ax.text(x0 + 2.425, 3.62, mat_txt, ha="center", va="center", fontsize=9.6, color=INK)

        ax.text(x0 + 2.425, 2.90, sig_txt, ha="center", va="center",
                fontsize=9.2, color=MARKER_RED if idx == 2 else INK, fontweight="bold")

        if idx < 2:
            _arrow(ax, (x0 + 4.90, 5.10), (x0 + 5.50, 5.10), color=MARKER_GOLD, lw=2.4)
            ax.text(x0 + 5.20, 5.42, "barycentric\nsubdivision", ha="center", va="center",
                    fontsize=7.9, color=MARKER_GOLD, fontweight="bold")

    # Bottom explanation strip: Why we MUST go to decreasing scale eta_i -> 0 when Z_p acts!
    _card(ax, 0.45, 0.35, 15.10, 1.95, fc=TINT_GOLD, ec=MARKER_GOLD, lw=2.0)
    ax.text(8.0, 2.00,
            "Why Must We Pass to Decreasing Scale $\\eta_i \\downarrow 0$ Instead of Using One Coarse Triangulation $Y_1$?",
            ha="center", va="center", fontsize=11.0, color=MARKER_GOLD, fontweight="bold")
    ax.text(8.0, 1.42,
            "1. Without a group action, one triangulation $Y_1$ already computes $\\sigma(\\mathbb{CP}^2) = +1$ (and $\\sigma(2[\\mathbb{CP}^2]) = +2$ after cutting $S^N \\times \\mathbb{CP}^2$ along $N$ equators).",
            ha="center", va="center", fontsize=9.4, color=INK)
    ax.text(8.0, 0.96,
            "2. With a topological $\\mathbb{Z}_p$-action, the homeomorphisms $h_g$ DO NOT preserve any triangulation! At stage $i$, simplicial approximation $A_{g,i}$ on mesh $\\eta_i$ "
            "has holonomy error $\\beta_i + O(\\eta_i)$.",
            ha="center", va="center", fontsize=9.4, color=INK)
    ax.text(8.0, 0.54,
            "3. Only as $\\eta_i, \\beta_i \\downarrow 0$ do the dual-cell Poincaré duality error $\\mathrm{prop}(\\Phi_i) = O(\\eta_i)$ AND the group-averaging defect $E_i^2 - E_i$ shrink below the lens-sheet gap $\\Delta_{\\mathrm{lens}} > 0$!",
            ha="center", va="center", fontsize=9.4, color=MARKER_RED, fontweight="bold")

    _save(fig, "fig_wb1_signature_at_decreasing_scale")


# ===========================================================================
# WHITEBOARD 2: What Is a "Germ" at Decreasing Scale eta_i -> 0?
# ===========================================================================

def draw_wb2_germ_scale():
    fig, ax = _whiteboard_canvas(figsize=(15.8, 8.5))

    ax.text(8.0, 8.12,
            "Geometric Whiteboard 2 — What Is a \"Germ\" at Decreasing Scale $\\eta_i \\downarrow 0$?",
            ha="center", va="center", fontsize=14.2, color=INK, fontweight="bold")
    ax.text(8.0, 7.72,
            "Just as a function germ at $x_0$ ignores behavior outside small balls $B(x_0,\\varepsilon)$, "
            "an asymptotic scale-$0^+$ germ ignores finitely many coarse meshes $\\eta_1,\\dots,\\eta_{i_0-1}$!",
            ha="center", va="center", fontsize=10.0, color=MUTED)

    # Left Card: Classical Point-Germ Analogy
    _card(ax, 0.45, 3.05, 5.05, 4.35, fc=CARD_BG, ec=MARKER_PURPLE, lw=1.9)
    ax.text(2.975, 7.08, "(A) Familiar Idea: Function Germ at $x_0$",
            ha="center", va="center", fontsize=10.8, color=MARKER_PURPLE, fontweight="bold")

    # Plot two curves agreeing inside [-0.45, 0.45]
    xs = np.linspace(-1.8, 1.8, 300)
    ys1 = 0.22 * xs**2
    ys2 = 0.22 * xs**2 + 0.55 * (np.maximum(np.abs(xs) - 0.65, 0.0) ** 1.6) * np.sign(xs)
    px = 2.975 + xs * 1.15
    py1 = 5.05 + ys1 * 1.15
    py2 = 5.05 + ys2 * 1.15

    # Highlight tiny neighborhood ball
    ball_patch = FancyBboxPatch((2.975 - 0.75, 4.55), 1.50, 1.45,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                facecolor=TINT_GREEN, edgecolor=MARKER_GREEN, lw=1.4, ls="--", zorder=3)
    ax.add_patch(ball_patch)
    ax.plot(px, py1, color=MARKER_BLUE, lw=2.5, zorder=4, label="$f(x)$")
    ax.plot(px, py2, color=MARKER_RED, lw=2.2, ls="--", zorder=4, label="$g(x)$")
    ax.scatter([2.975], [5.05], s=50, color=INK, zorder=5)
    ax.text(2.975, 4.75, "$x_0$", ha="center", fontsize=9.5, color=INK, fontweight="bold")
    ax.text(2.975, 6.22, "Exact match inside\n$|x - x_0| < \\varepsilon$",
            ha="center", va="center", fontsize=8.8, color=MARKER_GREEN, fontweight="bold")
    ax.text(1.25, 6.10, "$f \\neq g$\nfar away", ha="center", fontsize=8.4, color=MARKER_RED)

    _card(ax, 0.72, 3.25, 4.51, 1.10, fc=TINT_PURPLE, ec=MARKER_PURPLE, lw=1.2, z=3)
    ax.text(2.975, 3.80,
            "$[f]_{x_0} = [g]_{x_0} \\Longleftrightarrow \\exists\\,\\varepsilon > 0$ such that\n"
            "$f(x) = g(x)$ for all $|x - x_0| < \\varepsilon$.\n"
            "(Coarse behavior outside $B(x_0,\\varepsilon)$ is modded out!)",
            ha="center", va="center", fontsize=8.6, color=INK)

    # Right Card: Scale-0^+ Germ Along Decreasing Mesh eta_i -> 0
    _card(ax, 5.80, 3.05, 9.75, 4.35, fc=CARD_BG, ec=MARKER_GREEN, lw=1.9)
    ax.text(10.675, 7.08,
            "(B) Controlled Topology Idea: Scale-$0^+$ Germ as Mesh $\\eta_i \\downarrow 0$",
            ha="center", va="center", fontsize=10.8, color=MARKER_GREEN, fontweight="bold")

    # Coarse zone shading vs Fine germ zone shading
    coarse_box = FancyBboxPatch((6.10, 4.45), 3.35, 2.25,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                facecolor=TINT_RED, edgecolor=MARKER_RED, lw=1.4, ls="--", zorder=3)
    fine_box = FancyBboxPatch((9.75, 4.45), 5.50, 2.25,
                              boxstyle="round,pad=0.02,rounding_size=0.08",
                              facecolor=TINT_GREEN, edgecolor=MARKER_GREEN, lw=1.6, zorder=3)
    ax.add_patch(coarse_box)
    ax.add_patch(fine_box)

    ax.plot([9.60, 9.60], [4.35, 6.82], color=MARKER_GOLD, lw=2.8, ls="--", zorder=5)
    ax.text(9.60, 6.90, "Resolution gate $i = i_0$  ($\\eta_{i_0} + \\beta_{i_0} < \\Delta_{\\mathrm{lens}}$)",
            ha="center", va="bottom", fontsize=8.6, color=MARKER_GOLD, fontweight="bold")

    # Discrete stages i = 1..8
    stage_x = np.linspace(6.45, 14.85, 8)
    y_base = 5.30
    vals_A = [6.35, 4.75, 5.95, 5.30, 5.30, 5.30, 5.30, 5.30]
    vals_B = [4.80, 6.15, 4.90, 5.30, 5.30, 5.30, 5.30, 5.30]

    ax.plot(stage_x, vals_A, "-o", color=MARKER_BLUE, lw=2.3, ms=7, zorder=5)
    ax.plot(stage_x, vals_B, "--s", color=MARKER_RED, lw=2.0, ms=6.5, zorder=5)

    for idx_s, sx in enumerate(stage_x):
        lbl = f"$i={idx_s+1}$" if idx_s < 3 else (f"$i_0$" if idx_s == 3 else f"$i_0+{idx_s-3}$")
        ax.text(sx, 4.58, lbl, ha="center", fontsize=8.0, color=INK, fontweight="bold")

    ax.text(7.75, 6.45, "Coarse scales $i < i_0$:\ncosets collide, $E_i^2 \\neq E_i$",
            ha="center", va="center", fontsize=8.6, color=MARKER_RED, fontweight="bold")
    ax.text(12.50, 6.35, "Stabilized Germ Zone $i \\geq i_0$:\nall $p^k$ sheets separated; $\\sigma_i = +2$ locked in!",
            ha="center", va="center", fontsize=8.8, color=MARKER_GREEN, fontweight="bold")
    ax.text(12.50, 5.62, "Two sequences agree for ALL $i \\geq i_0$  $\\Longrightarrow$  SAME GERM!",
            ha="center", va="center", fontsize=8.7, color=MARKER_BLUE, fontweight="bold")

    _card(ax, 6.10, 3.25, 9.15, 1.00, fc=TINT_GREEN, ec=MARKER_GREEN, lw=1.3, z=3)
    ax.text(10.675, 3.75,
            r"Algebraic Dictionary:   $\mathrm{Germ}((\sigma_i)_{i\geq 1}) \;=\; [(\sigma_1, \sigma_2, \sigma_3, \dots)] \;\in\; \left(\prod_{i=1}^{\infty} \mathbb{Z}\right) \,/\, \left(\bigoplus_{i=1}^{\infty} \mathbb{Z}\right)$"
            "\n"
            r"Changing finitely many coarse stages $i < i_0$ adds a vector in $\bigoplus_{i=1}^{\infty}\mathbb{Z}$, leaving the scale-$0^+$ germ untouched!",
            ha="center", va="center", fontsize=8.9, color=INK)

    # Bottom Synthesis Strip: Concrete Numeric Example
    _card(ax, 0.45, 0.35, 15.10, 2.40, fc=TINT_BLUE, ec=MARKER_BLUE, lw=2.0)
    ax.text(8.0, 2.40,
            "Concrete Example on One Line — How Quotienting by $\\bigoplus_{i=1}^\\infty \\mathbb{Z}$ Extracts the Pure Geometric Germ",
            ha="center", va="center", fontsize=11.0, color=MARKER_BLUE, fontweight="bold")
    ax.text(8.0, 1.68,
            r"Raw stage sequence:   $(\,-7,\; 13,\; 0,\; 5\;\;|\;\; 2,\; 2,\; 2,\; 2,\; 2,\; \dots\,)$"
            r"   $\equiv$   $(0,\; 0,\; 0,\; 0\;\;|\;\; 2,\; 2,\; 2,\; 2,\; 2,\; \dots)$   in  $\prod_{i=1}^{\infty}\mathbb{Z} \,/\, \bigoplus_{i=1}^{\infty}\mathbb{Z}$"
            "\n"
            "(Left of bar $|$: coarse blur $i < i_0$ where sheets overlap;   Right of bar $|$: resolved scales $i \\geq i_0$ where $\\eta_i + \\beta_i < \\Delta_{\\mathrm{lens}}$)",
            ha="center", va="center", fontsize=9.5, color=INK)
    ax.text(8.0, 0.82,
            "Key takeaway: Nothing \"mystical\" happens at $\\infty$. Every term $i \\geq i_0$ is an ordinary finite-dimensional rational symmetric form $(V_i, b_i)$!\n"
            "The quotient $\\prod / \\bigoplus$ is simply mathematical shorthand for: \"Zoom the microscope past the finite resolution threshold $i_0$, and read the stabilized invariant.\"",
            ha="center", va="center", fontsize=9.3, color=INK)

    _save(fig, "fig_wb2_germ_at_decreasing_scale")


# ===========================================================================
# WHITEBOARD 3: The Infinite Signature Tail Argument on One Whiteboard
# ===========================================================================

def draw_wb3_infinite_tail_whiteboard():
    fig, ax = _whiteboard_canvas(figsize=(15.8, 8.6))

    ax.text(8.0, 8.16,
            "Geometric Whiteboard 3 — The Infinite Signature Tail Contradiction on One Board",
            ha="center", va="center", fontsize=14.2, color=INK, fontweight="bold")
    ax.text(8.0, 7.75,
            "One asymptotic Poincaré class $\\widetilde{\\mathfrak{d}}$ on $S^N \\times \\mathbb{CP}^2$ is read in two ways for all $i \\geq i_0$: "
            "macroscopically ($\\sigma_i = +2$) vs. microscopically ($p^k \\mid \\sigma_i$).",
            ha="center", va="center", fontsize=10.0, color=MUTED)

    # Left Source Box: The Common Starting Object
    _card(ax, 0.40, 2.65, 3.55, 4.65, fc=TINT_PURPLE, ec=MARKER_PURPLE, lw=2.0)
    ax.text(2.175, 6.92, "Common Source\n($W = S^N \\times \\mathbb{CP}^2$)",
            ha="center", va="center", fontsize=10.8, color=MARKER_PURPLE, fontweight="bold")

    # Sketch S^N x CP^2 sphere with equators
    ax.add_patch(Circle((2.175, 5.55), 0.78, facecolor="#ffffff", edgecolor=MARKER_PURPLE, lw=2.0, zorder=3))
    ax.add_patch(Ellipse((2.175, 5.55), 1.56, 0.48, facecolor="none", edgecolor=MARKER_GREEN, lw=1.6, ls="--", zorder=4))
    ax.plot([2.175, 2.175], [4.77, 6.33], color=MARKER_GREEN, lw=1.5, ls="--", zorder=4)
    ax.text(2.175, 5.55, "$S^N \\times \\mathbb{CP}^2$", ha="center", va="center", fontsize=8.8, color=INK, fontweight="bold", zorder=5)

    ax.text(2.175, 4.25,
            "Shrinking meshes $Y_i$ ($\\eta_i \\downarrow 0$)\n"
            "Free sheets $\\mathcal{C}_i = C_i \\otimes \\mathbb{Q}[G_i]$\n\n"
            "Karoubi-free reflection class:\n"
            r"$\widetilde{\mathfrak{d}} = [\mathcal{C}, \Phi/2] + [\mathcal{C}, \Phi_{\mathrm{refl}}/2]$"
            "\n\nCut $N$ equators $\\Delta_{T_k}$:\n"
            r"$\alpha = \pm\Delta_{T_k}\widetilde{\mathfrak{d}} \in L_4(\mathcal{A}_{\mathbf{G}}(T_k))$",
            ha="center", va="center", fontsize=8.7, color=INK)

    # TOP TRACK: Macroscopic Track (sigma_i = +2)
    _card(ax, 4.45, 5.15, 7.25, 2.25, fc=TINT_GREEN, ec=MARKER_GREEN, lw=2.0)
    ax.text(8.075, 7.10,
            "UPPER TRACK (Macroscopic Geometry): Forget $G_i$ & $T_k$, Keep Sphere Degree $1$",
            ha="center", va="center", fontsize=10.1, color=MARKER_GREEN, fontweight="bold")
    ax.text(8.075, 6.30,
            r"1. Explicit $4\times 2$ free-module Lagrangian $\iota$ ($\mathrm{KaroubiFreeLagrangian.lean}$):" + "\n"
            r"$U_*\widetilde{\mathfrak{d}} = 2\,[C_*(S^N\times\mathbb{CP}^2),\, q_i^{-1}\widehat{\phi}/2]$   (no $1/2$-idempotent splitting!)",
            ha="center", va="center", fontsize=9.0, color=INK)
    ax.text(8.075, 5.52,
            r"2. $N$ equatorial cuts slice $S^N \to S^{N-1} \to \cdots \to S^0 \to \{+\}$, leaving $2\,[\mathbb{CP}^2]$:" + "\n"
            r"Sylvester inertia ($q_i^{-1} = p^{-a_i} > 0$)  $\Longrightarrow$  $\sigma(V_i, b_i) = 1 + 1 = +2$  for ALL $i \geq i_0$!",
            ha="center", va="center", fontsize=9.0, color=MARKER_GREEN, fontweight="bold")

    # BOTTOM TRACK: Microscopic Track (p^k | sigma_i)
    _card(ax, 4.45, 2.55, 7.25, 2.35, fc=TINT_BLUE, ec=MARKER_BLUE, lw=2.0)
    ax.text(8.075, 4.60,
            "LOWER TRACK (Microscopic Lens Geometry): Keep $C_{p^k}$-Cover $T_k = S^{2M-1} \\to L^{2M-1}(p^k)$",
            ha="center", va="center", fontsize=10.0, color=MARKER_BLUE, fontweight="bold")
    ax.text(8.075, 3.82,
            r"1. Cover $L^{2M-1}(p^k)$ by $s$ balls $U_1,\dots,U_s$: over each $U_\sigma$, $T_{U_\sigma} \cong U_\sigma \times C_{p^k}$ ($p^k$ disjoint sheets)" + "\n"
            r"$\Longrightarrow$ $\nu_k = p^k\,\mathrm{id} - \tau_k = 0$ on $E_1^{a,b}$ $\Longrightarrow$ $\nu_k^s(\alpha) = 0$ ($\mathrm{SpectralFiltrationNilpotence.lean}$).",
            ha="center", va="center", fontsize=8.9, color=INK)
    ax.text(8.075, 2.98,
            r"2. Extract tail forms $(V_i,b_i) \in L_4^p(\mathbb{Q}[G_i])$ ($K_{-r}(\mathbb{Q}[G_i])=0$): for $0 \leq r < k$, $g_i^{p^r}$ acts freely on $C_{p^k}$" + "\n"
            r"$\Longrightarrow$ $\prod_{r=0}^{k-1}\Phi_{p^{a_i-r}}(t) \mid F_i(t)$ in $\mathbb{Z}[t]$ $\Longrightarrow$ $p^k \mid F_i(1) = \sigma(V_i,b_i)$  for ALL $i \geq i_0$!",
            ha="center", va="center", fontsize=8.9, color=MARKER_BLUE, fontweight="bold")

    # Arrows from Source to Upper & Lower Tracks
    _arrow(ax, (3.98, 5.95), (4.42, 6.25), color=MARKER_GREEN, lw=2.4)
    _arrow(ax, (3.98, 4.15), (4.42, 3.85), color=MARKER_BLUE, lw=2.4)

    # Right Collision Box
    _card(ax, 12.15, 2.55, 3.45, 4.85, fc=TINT_RED, ec=MARKER_RED, lw=2.3)
    ax.text(13.875, 7.00, "TAIL COLLISION\n($\\forall\\, i \\geq i_0$)",
            ha="center", va="center", fontsize=11.2, color=MARKER_RED, fontweight="bold")

    _card(ax, 12.40, 5.35, 2.95, 1.15, fc="#ffffff", ec=MARKER_RED, lw=1.4, z=3)
    ax.text(13.875, 5.92,
            r"$\sigma_i = +2$" + "\n" + r"AND   $p^k \mid \sigma_i$",
            ha="center", va="center", fontsize=10.8, color=MARKER_RED, fontweight="bold")

    ax.text(13.875, 4.35,
            "Odd primes $p \\geq 3$ ($k=1$):\n"
            "$p \\mid 2 \\;\\Longrightarrow\\; \\mathbf{Contradiction!}$\n\n"
            "Even prime $p = 2$ ($k=2$):\n"
            "$L^{2M-1}(4)$ gives $2^2 = 4 \\mid 2$\n"
            "$\\Longrightarrow\\; \\mathbf{Contradiction!}$",
            ha="center", va="center", fontsize=9.2, color=INK)

    ax.text(13.875, 2.92,
            "Lean-checked:\nno_free_padic_manifold_\naction_of_poincare_tail",
            ha="center", va="center", fontsize=8.1, family="monospace", color=MARKER_PURPLE, fontweight="bold")

    _arrow(ax, (11.73, 6.20), (12.12, 6.00), color=MARKER_GREEN, lw=2.4)
    _arrow(ax, (11.73, 3.75), (12.12, 5.65), color=MARKER_BLUE, lw=2.4)

    # Bottom Summary Strip: Why Tail Quotient Makes Both Valid Simultaneously
    _card(ax, 0.40, 0.35, 15.20, 1.90, fc=TINT_GOLD, ec=MARKER_GOLD, lw=1.9)
    ax.text(8.0, 1.92,
            "Why Both Equations Hold on the SAME Integer $\\sigma_i$ Once $i \\geq i_0$",
            ha="center", va="center", fontsize=10.8, color=MARKER_GOLD, fontweight="bold")
    ax.text(8.0, 1.15,
            "In the sequence-corona exact sequence  $0 \\to \\bigoplus_i L_4^p(\\mathbb{Q}[G_i]) \\to \\prod_i L_4^p(\\mathbb{Q}[G_i]) \\to L_4(\\mathcal{V}_{\\mathbf{G}}) \\to 0$, "
            "vanishing in the tail quotient means:\n"
            "there exists a finite stage $i_0$ such that for EVERY $i \\geq i_0$, BOTH $[V_i,b_i]_{\\mathrm{scalar}} = 2[\\mathbb{CP}^2]$ AND $(p^k - \\tau_{i,k})^s[V_i,b_i] = 0$ hold literally in $L_4^p(\\mathbb{Q}[G_i])$!\n"
            "Pick ANY single integer $i \\geq \\max(i_0, k)$: at that finite $i$, $\\sigma(V_i,b_i) = 2$ and $p^k \\mid \\sigma(V_i,b_i)$ collide head-on in $\\mathbb{Z}$.",
            ha="center", va="center", fontsize=9.1, color=INK)

    _save(fig, "fig_wb3_infinite_signature_tail_argument")


# ===========================================================================
# WHITEBOARD 4: What Is the Lens Space Cover Doing for Us?
# ===========================================================================

def draw_wb4_lens_space_cover():
    fig, ax = _whiteboard_canvas(figsize=(15.8, 8.6))

    ax.text(8.0, 8.16,
            "Geometric Whiteboard 4 — What Is the Lens Space Cover $S^{2M-1} \\to L^{2M-1}(p^k)$ Doing for Us?",
            ha="center", va="center", fontsize=14.0, color=INK, fontweight="bold")
    ax.text(8.0, 7.75,
            "Because $M^N/\\mathbb{Z}_p$ is wild and nowhere $1$-LC, the Fourier–Haar map exports mod-$p^k$ phase onto a "
            "SMOOTH manifold $L^{2M-1}(p^k)$ with finite cover nerve & rigid sheet separation!",
            ha="center", va="center", fontsize=9.9, color=MUTED)

    # PANEL 1 (Left): Why We CANNOT Work Directly on M/Z_p
    _card(ax, 0.40, 2.75, 4.65, 4.65, fc=TINT_RED, ec=MARKER_RED, lw=2.0)
    ax.text(2.725, 7.05, "1. The Problem on $Y = M^N / \\mathbb{Z}_p$\n(\"Wild Orbit Quotient\")",
            ha="center", va="center", fontsize=10.5, color=MARKER_RED, fontweight="bold")

    # Draw wild nested Cantor dust / shrinking open sets
    rng = np.random.default_rng(42)
    pts_x = 2.725 + rng.normal(0, 0.85, 95)
    pts_y = 5.55 + rng.normal(0, 0.48, 95)
    ax.scatter(pts_x, pts_y, s=14, color=MARKER_RED, alpha=0.55, zorder=4)
    for rad, ls in [(1.35, "--"), (0.88, "--"), (0.42, ":")]:
        ax.add_patch(Ellipse((2.725, 5.55), rad * 1.9, rad * 1.05,
                             facecolor="none", edgecolor=MARKER_RED, lw=1.4, ls=ls, zorder=4))
    ax.text(2.725, 5.55, "$U_1 \\supsetneq U_2 \\supsetneq \\cdots$\n$\\bigcap U_m = \\{y_0\\}$",
            ha="center", va="center", fontsize=8.6, color=INK, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#ffffff", edgecolor=MARKER_RED, alpha=0.92), zorder=5)

    ax.text(2.725, 3.68,
            "Why Čech excision FAILS directly on $Y$:\n"
            "• Nowhere $1$-LC (Part I, Theorem U1)!\n"
            "• Covering dim $\\dim(Y) \\in \\{N+2,\\, \\infty\\}$:\n"
            "  nerve dimension can be UNBOUNDED!\n"
            "• Trivializing neighborhoods $U_m$ shrink\n"
            "  to points as $m \\to \\infty$ (Raymond 1961).",
            ha="center", va="center", fontsize=8.7, color=INK)

    # PANEL 2 (Center): The Fourier-Haar Bridge F_{chi_k}
    _card(ax, 5.45, 2.75, 4.55, 4.65, fc=TINT_GOLD, ec=MARKER_GOLD, lw=2.0)
    ax.text(7.725, 7.05, "2. The Fourier–Haar Escape Bridge\n($\\widetilde{\\rho}_k : Z^+ \\to S^{2M-1}$)",
            ha="center", va="center", fontsize=10.5, color=MARKER_GOLD, fontweight="bold")

    # Draw p^k = 4 disjoint compact coset clouds in Z^+ mapped to 4 rigid phases on S^1 subset S^{2M-1}
    ax.add_patch(Circle((7.725, 5.50), 0.92, facecolor="#ffffff", edgecolor=MARKER_GOLD, lw=1.8, zorder=3))
    angles = [0, np.pi / 2, np.pi, 3 * np.pi / 2]
    cols_4 = [MARKER_BLUE, MARKER_GREEN, MARKER_RED, MARKER_PURPLE]
    lbls_4 = ["$a=0$", "$a=1$", "$a=2$", "$a=3$"]
    for ang, c4, lb in zip(angles, cols_4, lbls_4):
        cx = 7.725 + 0.92 * np.cos(ang)
        cy = 5.50 + 0.92 * np.sin(ang)
        ax.add_patch(Circle((cx, cy), 0.19, facecolor=c4, edgecolor="#ffffff", lw=1.5, zorder=5))
        ax.text(7.725 + 1.28 * np.cos(ang), 5.50 + 1.18 * np.sin(ang), lb,
                ha="center", va="center", fontsize=8.3, color=c4, fontweight="bold", zorder=6)
    ax.text(7.725, 5.50, "Rigid phase\n$e^{2\\pi i a / p^k}$\non $S^{2M-1}$",
            ha="center", va="center", fontsize=8.4, color=INK, fontweight="bold", zorder=5)

    ax.text(7.725, 3.55,
            r"$F_{\chi_k}(x) = \int_H \overline{\chi_k(h)}\,\Phi(hx)\,d\mu_H(h) \neq 0$" + "\n\n"
            "• Freeness of $H$ separates the $p^k$ cosets\n"
            "  $(a + p^k H)x_0$ in $\\mathbb{R}^N$ by $\\Delta_k > 0$.\n"
            "• $M$ smooth bumps $\\Phi$ ensure $\\|F_{\\chi_k}\\| > 0$.\n"
            "• Converts wild homeomorphisms into\n"
            "  RIGID unitary rotations $\\widetilde{\\rho}_k(gx) = \\chi_k(g)\\widetilde{\\rho}_k(x)$!",
            ha="center", va="center", fontsize=8.5, color=INK)

    # PANEL 3 (Right): The 3 Geometric Miracles on L^{2M-1}(p^k)
    _card(ax, 10.40, 2.75, 5.20, 4.65, fc=TINT_GREEN, ec=MARKER_GREEN, lw=2.0)
    ax.text(13.00, 7.05, "3. Three Miracles of $S^{2M-1} \\to L^{2M-1}(p^k)$\n(\"Smooth Surrogate Base\")",
            ha="center", va="center", fontsize=10.5, color=MARKER_GREEN, fontweight="bold")

    # Draw base ball U_alpha in L^{2M-1}(p^k) and 4 disjoint lifted caps above it in S^{2M-1}
    # Base ball at bottom of illustration
    ax.add_patch(Ellipse((13.00, 4.88), 2.30, 0.46, facecolor=TINT_BLUE, edgecolor=MARKER_BLUE, lw=1.8, zorder=4))
    ax.text(13.00, 4.88, "Small ball $U_\\alpha \\subset L^{2M-1}(p^k)$",
            ha="center", va="center", fontsize=8.3, color=MARKER_BLUE, fontweight="bold", zorder=5)

    # 4 separated sheets stacked cleanly above U_alpha
    for idx_sh, (sy, c4) in enumerate(zip([5.48, 5.82, 6.16, 6.50], cols_4)):
        ax.add_patch(Ellipse((13.00, sy), 2.10, 0.22, facecolor="#ffffff", edgecolor=c4, lw=1.7, zorder=4))
    ax.text(14.52, 6.00, "$p^k$ disjoint\nsheets\n$U_\\alpha \\times C_{p^k}$\n(gap $\\Delta_{\\mathrm{lens}} > 0$)",
            ha="center", va="center", fontsize=8.0, color=MARKER_GREEN, fontweight="bold")
    _arrow(ax, (11.75, 6.35), (11.75, 5.05), color=INK, lw=1.6)
    ax.text(11.30, 5.70, "$\\pi_{\\mathrm{lens}}$", ha="center", va="center", fontsize=9.2, color=INK, fontweight="bold")

    ax.text(13.00, 3.65,
            "Miracle A (Finite Nerve $s < \\infty$): $L^{2M-1}(p^k)$ is a\n"
            "  compact smooth $(2M{-}1)$-manifold $\\Rightarrow$ finite $s$-ball cover!\n"
            "Miracle B (Zero Sheet Cross-Talk): Once $\\mathrm{prop} < \\Delta_{\\mathrm{lens}}$,\n"
            "  chains cannot jump sheets $\\Rightarrow$ $\\nu_k = 0$ on $E_1 \\Rightarrow \\nu_k^s = 0$!\n"
            "Miracle C ($p=2$ Solved at $k=2$): On $L^{2M-1}(4)$, BOTH\n"
            "  $g_i$ and $g_i^2$ act freely $\\Rightarrow$ $2^2 = 4 \\mid 2$!",
            ha="center", va="center", fontsize=8.45, color=INK)

    _arrow(ax, (5.08, 5.20), (5.42, 5.20), color=MARKER_GOLD, lw=2.5)
    _arrow(ax, (10.03, 5.20), (10.37, 5.20), color=MARKER_GREEN, lw=2.5)

    # Bottom Summary Strip: Pólya Heuristic Summary
    _card(ax, 0.40, 0.35, 15.20, 2.05, fc=TINT_BLUE, ec=MARKER_BLUE, lw=2.0)
    ax.text(8.0, 2.05,
            "Pólya Heuristic Summary — Why Introducing the Auxiliary Lens Space Solves the Wild Quotient Bottleneck",
            ha="center", va="center", fontsize=10.9, color=MARKER_BLUE, fontweight="bold")
    ax.text(8.0, 1.18,
            "We NEVER need $M^N/\\mathbb{Z}_p$ itself to have finite covering dimension or nice local topology! "
            "Instead, $\\widetilde{\\rho}_k : Z^+ \\to S^{2M-1}$ pushes the controlled Poincaré class forward\n"
            "from the wild $p$-adic chart onto the smooth sphere $T_k = S^{2M-1}$ over $L^{2M-1}(p^k)$. "
            "All Čech nerve excision happens on the tame, smooth manifold $L^{2M-1}(p^k)$,\n"
            "where $C_{p^k}$ acts by honest unitary rotations $z \\mapsto e^{2\\pi i / p^k} z$ with fixed positive sheet separation $\\Delta_{\\mathrm{lens}} > 0$ and finite ball count $s < \\infty$.",
            ha="center", va="center", fontsize=9.2, color=INK)

    _save(fig, "fig_wb4_what_the_lens_space_cover_does")


def main():
    draw_wb1_signature_scale()
    draw_wb2_germ_scale()
    draw_wb3_infinite_tail_whiteboard()
    draw_wb4_lens_space_cover()


if __name__ == "__main__":
    main()
