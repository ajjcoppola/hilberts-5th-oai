#!/usr/bin/env python3
"""Render the 16:9 Launch Hero Whiteboard (wb00_hilberts5th_launch) and
export social-optimized 1600x900 JPG/PNG whiteboards for Substack, X,
LinkedIn, Medium, and the v1.0-free-hs-launch GitHub Pages summary portal.

Matches the warm seminar whiteboard aesthetic of `free-hs/seminars/figures/wb01..wb08`
(#fcfbf7 grid canvas, rounded frame, rich marker palette).

Author: Alan J. Coppola (with AI assistance via Grok Build).
"""

from __future__ import annotations

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyArrowPatch, FancyBboxPatch
from PIL import Image

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

ROOT = Path(__file__).resolve().parents[1]
SEMINAR_FIGS = ROOT / "free-hs" / "seminars" / "figures"
DIST_WB = ROOT / "blog" / "distribution" / "whiteboards"

# Warm seminar whiteboard palette (matches wb01..wb08)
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


def _box(ax, x, y, w, h, fc=CARD_BG, ec="#cbd5e1", lw=1.4, r=0.14, zorder=2):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.04,rounding_size={r}",
        facecolor=fc, edgecolor=ec, lw=lw, zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def _arrow(ax, p1, p2, col=INK, lw=1.8, rad=0.0, ms=12, zorder=6):
    arr = FancyArrowPatch(
        p1, p2,
        arrowstyle="-|>",
        mutation_scale=ms,
        lw=lw,
        color=col,
        connectionstyle=f"arc3,rad={rad}",
        zorder=zorder,
    )
    ax.add_patch(arr)


def draw_wb00(out_png: Path, out_svg: Path) -> None:
    fig, ax = plt.subplots(figsize=(16.0, 9.0), facecolor=WB_BG)
    ax.set_facecolor(WB_BG)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 9.0)
    ax.axis("off")
    fig.subplots_adjust(left=0.012, right=0.988, bottom=0.015, top=0.975)

    # Subtle whiteboard grid
    for gx in np.arange(0.4, 15.8, 0.4):
        ax.plot([gx, gx], [0.15, 8.85], color=GRID_COL, lw=0.35, zorder=0)
    for gy in np.arange(0.2, 8.9, 0.4):
        ax.plot([0.2, 15.8], [gy, gy], color=GRID_COL, lw=0.35, zorder=0)

    # Outer seminar frame
    ax.add_patch(FancyBboxPatch(
        (0.12, 0.12), 15.76, 8.76,
        boxstyle="round,pad=0.06,rounding_size=0.14",
        facecolor="none", edgecolor="#cbbba0", lw=2.2, zorder=1,
    ))

    # Header
    ax.text(
        8.0, 8.53,
        "Hilbert–Smith Conjecture (2026): A Geometric Topologist's Reading (Free Actions, $N \\geq 6$)",
        ha="center", va="center", fontsize=15.0, fontweight="bold", color=INK, zorder=5,
    )
    ax.text(
        8.0, 8.13,
        "Open Repository: github.com/ajjcoppola/hilberts-5th-oai  ·  Release v1.0-free-hs-launch  ·  Part I Today: Pillar 1 + Blog + Docs  ·  Part II Next: Audits & 2027 Series",
        ha="center", va="center", fontsize=9.2, color=MUTED, zorder=5,
    )

    # =========================================================================
    # TOP STRIP: Five Geometric Moves (y = 4.65 .. 7.78)
    # =========================================================================
    moves = [
        (0.38, "1. Covering Tower", BLUE, TINT_BLUE,
         r"$M^N = \lim_{\leftarrow}\, E_k$",
         "Yang dim $N+2$ forces\nnowhere 1-LC; Menger $\\mu^N$\nshows duality is needed"),
        (3.48, "2. Lens Pullback", TEAL, TINT_TEAL,
         r"$S^{2M-1} \to L^{2M-1}(p^k)$",
         "2-mode Fourier–Haar\nbump maps wild $Y$\nto smooth lens bundle"),
        (6.58, "3. Sheet-Peeling", PURPLE, TINT_PURPLE,
         r"$\nu_k^s = 0$ (no SS)",
         "Peel $s$ geodesic balls\non $L^{2M-1}(p^k)$;\nkills off-$Q_i$ traces"),
        (9.68, "4. Three Cylinders", GREEN, TINT_GREEN,
         r"$J = 2E - 1,\;\sigma = +2$",
         "Explicit $4\\times 2$ free $\\iota$\nskips Karoubi completion\n& Balmer–Schlichting"),
        (12.78, "5. 3-Line Fourier", RED, TINT_RED,
         "$p^k \\mid \\sigma_i \\;\\Rightarrow\\; 4 \\nmid 2$",
         "$\\widehat{G_i} \\to \\widehat{Q_i}$ is $p^k$-to-1;\nno cyclotomics needed\n($k=2$ fixes $p=2$)"),
    ]

    cw, ch = 2.84, 3.12
    cy = 4.66
    for idx, (x0, title, col, tint, formula, desc) in enumerate(moves):
        _box(ax, x0, cy, cw, ch, fc=CARD_BG, ec=col, lw=1.7, r=0.12, zorder=2)
        _box(ax, x0 + 0.08, cy + ch - 0.56, cw - 0.16, 0.46, fc=tint, ec=col, lw=0.9, r=0.08, zorder=3)
        ax.text(x0 + cw / 2, cy + ch - 0.33, title, ha="center", va="center",
                fontsize=10.2, fontweight="bold", color=col, zorder=5)

        # Mini geometric drawing panel inside each move card
        mx, my, mw, mh = x0 + 0.14, cy + 1.40, cw - 0.28, 1.05
        _box(ax, mx, my, mw, mh, fc=TINT_GRAY, ec="#ddd6c7", lw=0.8, r=0.08, zorder=3)
        cx, cy_m = mx + mw / 2, my + mh / 2

        if idx == 0:
            # Stacked covering sheets E_3 -> E_2 -> E_1 -> Y
            for k, dy in enumerate([-0.28, -0.06, 0.16, 0.35]):
                c_col = BLUE if k > 0 else MUTED
                ax.add_patch(Ellipse((cx, cy_m + dy), 1.65, 0.22, fc=TINT_BLUE if k > 0 else "#eae6dd",
                                     ec=c_col, lw=1.1, zorder=4))
            ax.plot([cx - 0.22, cx - 0.22], [cy_m - 0.28, cy_m + 0.35], color=RED, lw=1.4, ls="--", zorder=5)
            ax.scatter([cx - 0.22] * 4, [cy_m - 0.28, cy_m - 0.06, cy_m + 0.16, cy_m + 0.35],
                       color=RED, s=16, zorder=6)
        elif idx == 1:
            # Sphere S^{2M-1} with 4 rotated points -> lens base
            ax.add_patch(Circle((cx - 0.45, cy_m + 0.05), 0.36, fc=TINT_TEAL, ec=TEAL, lw=1.4, zorder=4))
            ang = np.linspace(0, 2 * np.pi, 5)[:-1]
            ax.scatter(cx - 0.45 + 0.36 * np.cos(ang), cy_m + 0.05 + 0.36 * np.sin(ang),
                       color=RED, s=22, zorder=5)
            _arrow(ax, (cx - 0.02, cy_m + 0.05), (cx + 0.38, cy_m + 0.05), col=TEAL, lw=1.5, ms=10)
            ax.add_patch(Ellipse((cx + 0.72, cy_m + 0.05), 0.56, 0.40, fc="#fff", ec=TEAL, lw=1.4, zorder=4))
            ax.text(cx + 0.72, cy_m + 0.05, "$L$", ha="center", va="center",
                    fontsize=9.5, fontweight="bold", color=TEAL, zorder=5)
        elif idx == 2:
            # Overlapping peeling balls U_1, U_2, U_3, U_4
            ball_cols = [BLUE, TEAL, PURPLE, RED]
            for b_i, bx in enumerate([-0.66, -0.22, 0.22, 0.66]):
                alpha = 0.22 if b_i < 3 else 0.35
                ls = "-" if b_i < 3 else "--"
                ax.add_patch(Circle((cx + bx, cy_m), 0.34, fc=ball_cols[b_i], alpha=alpha,
                                    ec=ball_cols[b_i], lw=1.3, ls=ls, zorder=4))
                ax.text(cx + bx, cy_m, f"$U_{b_i+1}$", ha="center", va="center",
                        fontsize=8.2, fontweight="bold", color=ball_cols[b_i], zorder=5)
        elif idx == 3:
            # 3 horizontal cylinder cobordisms
            cyl_specs = [
                (0.28, RED, "Osc: $(+1,-1)\\to 0$"),
                (0.00, GREEN, "Avg$_1$: $\\mathbb{CP}^2$"),
                (-0.28, GREEN, "Avg$_2$: $\\mathbb{CP}^2$"),
            ]
            for dy, cc, lbl in cyl_specs:
                _box(ax, cx - 1.05, cy_m + dy - 0.10, 2.10, 0.20, fc="#fff", ec=cc, lw=1.2, r=0.06, zorder=4)
                ax.text(cx, cy_m + dy, lbl, ha="center", va="center", fontsize=7.6,
                        fontweight="bold", color=cc, zorder=5)
        elif idx == 4:
            # 8-dot character wheel collapsing 4-to-1 -> 4 nmid 2
            r_w = 0.36
            ax.add_patch(Circle((cx - 0.42, cy_m), r_w, fc="none", ec=MUTED, lw=1.0, zorder=4))
            for j in range(8):
                th = 2 * np.pi * j / 8
                c_dot = BLUE if j % 2 == 0 else RED
                ax.scatter([cx - 0.42 + r_w * np.cos(th)], [cy_m + r_w * np.sin(th)],
                           color=c_dot, s=22, zorder=5)
            _arrow(ax, (cx + 0.02, cy_m), (cx + 0.36, cy_m), col=RED, lw=1.5, ms=10)
            ax.text(cx + 0.78, cy_m + 0.12, "$4 \\mid 2$", ha="center", va="center",
                    fontsize=10.5, fontweight="bold", color=RED, zorder=5)
            ax.text(cx + 0.78, cy_m - 0.18, "CONTRADICTION", ha="center", va="center",
                    fontsize=6.8, fontweight="bold", color=RED, zorder=5)

        ax.text(x0 + cw / 2, cy + 1.12, formula, ha="center", va="center",
                fontsize=9.6, fontweight="bold", color=INK, zorder=5)
        ax.text(x0 + cw / 2, cy + 0.50, desc, ha="center", va="center",
                fontsize=8.2, color=MUTED, linespacing=1.30, zorder=5)

        if idx < 4:
            _arrow(ax, (x0 + cw + 0.03, cy + ch / 2), (x0 + cw + 0.25, cy + ch / 2),
                   col=INK, lw=1.7, ms=11, zorder=6)

    # =========================================================================
    # MIDDLE STRIP: Part I (Today) vs Part II (Following Next) (y = 1.38 .. 4.34)
    # =========================================================================
    # Part I Left Card
    _box(ax, 0.38, 1.38, 7.62, 2.94, fc=CARD_BG, ec=GREEN, lw=1.9, r=0.14, zorder=2)
    _box(ax, 0.52, 3.74, 7.34, 0.46, fc=TINT_GREEN, ec=GREEN, lw=1.0, r=0.08, zorder=3)
    ax.text(4.19, 3.97, "PART I — RELEASING TODAY (v1.0-free-hs-launch): Pillar 1 + Blog + Docs",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=GREEN, zorder=5)

    p1_items = [
        ("1. Pillar 1 (free-hs/):", "18-pp formal preprint (10 whiteboards) + comparative monograph & 6 gates"),
        ("2. Lean 4 + Python:", "6-module lean-spine (0 sorry, ~2s) + lean-study workbook + 3 checks"),
        ("3. Blog & Seminars:", "Launch announcement + Part 1 + 4 Reveal/PDF talks + 6 Manim clips"),
        ("4. Static HTML Site:", "9 thirty-second summaries + Roll-Up Index on GitHub Pages"),
    ]
    for i, (k, v) in enumerate(p1_items):
        yy = 3.36 - i * 0.50
        ax.text(0.58, yy, k, ha="left", va="center", fontsize=8.4, fontweight="bold", color=INK, zorder=5)
        ax.text(2.42, yy, v, ha="left", va="center", fontsize=8.1, color=MUTED, zorder=5)

    # Part II Right Card
    _box(ax, 8.24, 1.38, 7.38, 2.94, fc="#fffdf6", ec=GOLD, lw=1.9, r=0.14, zorder=2)
    _box(ax, 8.38, 3.74, 7.10, 0.46, fc=TINT_GOLD, ec=GOLD, lw=1.0, r=0.08, zorder=3)
    ax.text(11.93, 3.97, "PART II — FOLLOWING NEXT: Pillar 2 Audits & 2027 Series",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=GOLD, zorder=5)

    p2_items = [
        ("Wave 1 (Next):", "Pillar 2 Audits — OpenAI (2026-09) & Dabrowski (2026-10 + 49-pp)"),
        ("Wave 2 (2027):", "Substack/Medium Parts 2–6 + YouTube Ep 1–8 + Zenodo & arXiv"),
        ("Wave 3 (Open):", "O1: direct geometric cobordism (Interface 7.1) · O2: Mathlib"),
        ("Collaborate:", "Critique Interface 7.1, try lean-study, or audit (ajjcoppola@gmail.com)"),
    ]
    for i, (k, v) in enumerate(p2_items):
        yy = 3.36 - i * 0.50
        ax.text(8.44, yy, k, ha="left", va="center", fontsize=8.4, fontweight="bold", color=GOLD, zorder=5)
        ax.text(9.88, yy, v, ha="left", va="center", fontsize=8.1, color=INK, zorder=5)

    # =========================================================================
    # BOTTOM STRIP: Strict Three-Bucket Honesty Boundary (y = 0.34 .. 1.12)
    # =========================================================================
    _box(ax, 0.38, 0.34, 15.24, 0.78, fc=TINT_BLUE, ec=BLUE, lw=1.4, r=0.10, zorder=2)
    ax.text(
        8.0, 0.87,
        "HONESTY BOUNDARY (THREE STRICT BUCKETS) — Sole Author: Alan J. Coppola (AI drafting/code/Lean-skeleton assistance disclosed)",
        ha="center", va="center", fontsize=8.9, fontweight="bold", color=BLUE, zorder=5,
    )
    ax.text(
        8.0, 0.54,
        "[1] Proved & Lean-checked (0 sorry): Steps 1–5 algebraic skeleton   ·   [2] Explicit Classical Interface 7.1 (GeomPoincareTailSpec): shrinking-mesh controlled surgery (not formalized here)   ·   [3] Open: O1–O2",
        ha="center", va="center", fontsize=8.2, color=INK, zorder=5,
    )

    out_png.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_png, dpi=200, facecolor=WB_BG)
    fig.savefig(out_svg, facecolor=WB_BG)
    plt.close(fig)


def export_social_jpgs() -> list[Path]:
    DIST_WB.mkdir(parents=True, exist_ok=True)
    mapping = [
        ("wb00_hilberts5th_launch.jpg", SEMINAR_FIGS / "wb00_hilberts5th_launch.png"),
        ("wb01_roadmap_comparing_paths.jpg", SEMINAR_FIGS / "wb01_roadmap_comparing_paths.png"),
        ("wb02_covering_tower_cantor_slice.jpg", SEMINAR_FIGS / "wb02_covering_tower_cantor_slice.png"),
        ("wb05_witt_cobordism_3cylinders.jpg", SEMINAR_FIGS / "wb05_witt_cobordism_3cylinders.png"),
        ("wb07_three_line_qi_fourier_collision.jpg", SEMINAR_FIGS / "wb07_three_line_qi_fourier_collision.png"),
        ("wb08_six_gates_and_open_frontier.jpg", SEMINAR_FIGS / "wb08_six_gates_and_open_frontier.png"),
    ]
    exported: list[Path] = []
    for dst_name, src_png in mapping:
        if not src_png.exists():
            raise FileNotFoundError(f"Missing source whiteboard PNG: {src_png}")
        dst_jpg = DIST_WB / dst_name
        with Image.open(src_png) as im:
            rgb = im.convert("RGB")
            rgb.thumbnail((1600, 900), Image.Resampling.LANCZOS)
            rgb.save(dst_jpg, format="JPEG", quality=92, optimize=True)
        exported.append(dst_jpg)
    return exported


def main() -> None:
    out_png = SEMINAR_FIGS / "wb00_hilberts5th_launch.png"
    out_svg = SEMINAR_FIGS / "wb00_hilberts5th_launch.svg"
    draw_wb00(out_png, out_svg)
    exported = export_social_jpgs()
    print(f"Rendered {out_png} + {out_svg}")
    for p in exported:
        print(f"Exported social JPG: {p.relative_to(ROOT)} ({p.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
