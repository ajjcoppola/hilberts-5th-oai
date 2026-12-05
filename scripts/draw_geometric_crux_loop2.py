#!/usr/bin/env python3
"""Render Loop 2 deep-dive figures (Fig 5 & Fig 6) into docs/figures/pardon_blend/.

Outputs:
  fig5_character_fourier_lens_vs_padic.{png,svg}
  fig6_orbit_tower_sheets_and_dim.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, Wedge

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
# Fig 5 — Why the Character + Quadratic Signature Argument Works
# ---------------------------------------------------------------------------

def draw_fig5():
    fig, axes = plt.subplots(1, 3, figsize=(14.4, 5.8), facecolor=BG)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.12, top=0.82, wspace=0.14)

    # --- Panel A: Severing the glue at infinity ---
    ax = axes[0]
    _style(ax)
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-2.6, 2.5)
    ax.set_title("(A) Severing the glue at $\\infty$", fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Target sphere S^d with south-pole disk U punched out
    sph = Circle((0, 0.1), 1.65, facecolor="#f3efe8", edgecolor=INK, lw=1.8)
    ax.add_patch(sph)
    # South pole disk U around b_a
    disk_u = Wedge((0, 0.1), 1.65, 240, 300, facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6, ls="--")
    ax.add_patch(disk_u)
    ax.plot(0, -1.55, "o", color=ACCENT, markersize=6)
    ax.text(0, -1.92, r"$U \ni b_a = a(y_\infty)$", ha="center", fontsize=8.5, color=ACCENT, fontweight="bold")
    ax.text(0, -2.28, "Glue at $\\infty$ kills $\\lambda\\neq 1$ in global $H^d$;\nremoving $U$ frees all characters!",
            ha="center", fontsize=7.8, color=MUTED)

    # Three orthogonal character summands over S^d \ U
    for y_off, col, lab in [(0.95, BLUE, r"$B_{D_0}$"), (0.45, GREEN, r"$B_{D_1}$"), (-0.05, GOLD, r"$B_{D_2}$")]:
        xs = np.linspace(-1.05, 1.05, 40)
        ys = y_off + 0.12 * np.cos(1.5 * xs)
        ax.plot(xs, ys, color=col, lw=2.2)
        ax.text(1.28, y_off, lab, fontsize=8.5, color=col, fontweight="bold", va="center")
    ax.text(0, 2.05, r"$E_d(S^d) \cong W_d(\mathcal{T}(S^d)/\mathcal{T}(U))$",
            ha="center", fontsize=9, color=INK)

    # --- Panel B: Why Quadratic Signature (Fold Cancellation) ---
    ax = axes[1]
    _style(ax)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.6, 2.5)
    ax.set_title("(B) Why signature beats sheet count", fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # S-shaped folding curve x -> y = x^3 - x
    ts = np.linspace(-1.35, 1.35, 120)
    xs = 1.15 * (ts**3 - 1.1 * ts)  # target coordinate horizontal? No: vertical = target, horizontal = source!
    # Make vertical = target y, horizontal = source w so horizontal slice hits 3 points!
    ys_fold = 1.15 * (ts**3 - 1.15 * ts) + 0.35
    xs_src = 1.25 * ts
    ax.plot(xs_src, ys_fold, color=BLUE, lw=2.5)
    # Horizontal slice line y = 0.35
    ax.plot([-2.1, 2.1], [0.35, 0.35], color=MUTED, lw=1.2, ls="--")
    # Intersection points at ts = -sqrt(1.15), 0, +sqrt(1.15)
    r0 = np.sqrt(1.15)
    pts_x = [-1.25 * r0, 0.0, 1.25 * r0]
    signs = [r"$+1$", r"$-1$", r"$+1$"]
    cols = [GREEN, ACCENT, GREEN]
    for px, sg, c in zip(pts_x, signs, cols):
        ax.plot(px, 0.35, "o", color=c, markersize=8)
        ax.text(px, 0.65, sg, ha="center", fontsize=9.5, color=c, fontweight="bold")

    # Bracket over (+1, -1) fold pair
    ax.annotate(
        r"fold pair $\langle+1\rangle\perp\langle-1\rangle = 0$",
        xy=(-0.65, 0.22), xytext=(-0.3, -0.85),
        ha="center", fontsize=8.5, color=ACCENT,
        arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2),
    )
    box = FancyBboxPatch((-2.25, -2.35), 4.5, 1.15, boxstyle="round,pad=0.06",
                         facecolor="#f3ece4", edgecolor=MUTED, lw=1.0)
    ax.add_patch(box)
    ax.text(0, -1.78,
            "Cardinality / Euler $= 3 \\neq 1$ (breaks under homotopy!)\n"
            "Quadratic signature $= (+1)+(-1)+(+1) = 1$ (invariant!)",
            ha="center", va="center", fontsize=8, color=INK)
    ax.text(0, 2.05, r"Deforming $D_s a \simeq h$ creates folds", ha="center", fontsize=9, color=INK)

    # --- Panel C: Fourier Coset Shift (OpenAI == Dabrowski) ---
    ax = axes[2]
    _style(ax)
    ax.set_xlim(-2.5, 2.5)
    ax.set_ylim(-2.6, 2.5)
    ax.set_title("(C) Fourier coset shift ($p^k=3$)", fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Unit circle of characters Lambda subset S^1 partitioned into 3 120-deg wedges
    w_specs = [
        (0, 120, LIGHT_BLUE, BLUE, r"$D_0$"),
        (120, 240, LIGHT_GREEN, GREEN, r"$D_1=\zeta D_0$"),
        (240, 360, LIGHT_GOLD, GOLD, r"$D_2=\zeta^2 D_0$"),
    ]
    for a1, a2, fc, ec, lab in w_specs:
        w = Wedge((0, 0.35), 1.45, a1, a2, width=0.55, facecolor=fc, edgecolor=ec, lw=1.5)
        ax.add_patch(w)
        mid = np.deg2rad(0.5 * (a1 + a2))
        ax.text(1.18 * np.cos(mid), 0.35 + 1.18 * np.sin(mid), lab,
                ha="center", va="center", fontsize=8, color=ec, fontweight="bold")

    # 9th roots of unity dots
    for r in range(9):
        ang = 2 * np.pi * (r + 0.35) / 9.0
        ax.plot(1.45 * np.cos(ang), 0.35 + 1.45 * np.sin(ang), "o", color=INK, markersize=4.5)

    # Rotation arrow inside circle
    ax.annotate("", xy=(-0.45, 0.92), xytext=(0.55, 0.85),
                arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.8, connectionstyle="arc3,rad=0.45"))
    ax.text(0, 0.32, r"$\times\beta(x)$" + "\nshifts $D_i$", ha="center", va="center",
            fontsize=8.2, color=ACCENT, fontweight="bold")

    ax.text(0, 2.05, r"$T M_\beta = \zeta^{-1} M_\beta T$ on chambers $W_0\sqcup\cdots\sqcup W_{p^k-1}$",
            ha="center", fontsize=8.5, color=INK)
    ax.text(0, -1.65,
            "OpenAI: $z_0=\\cdots=z_{p^k-1}=\\frac{4}{p^k}\\overline{u}_d \\notin L_d^{-1}\\mathbb{Z}$\n"
            "Dabrowski: $\\Phi_{p^a}(t)\\mid F(t) \\Longleftrightarrow m_r=m_{r+cp^{a-1}} \\Rightarrow p\\mid\\sigma$",
            ha="center", fontsize=7.8, color=INK)
    ax.text(0, -2.30, "Same Fourier coset-equality in both 2026 engines!",
            ha="center", fontsize=8, color=ACCENT, fontweight="bold")

    fig.suptitle(
        "Fig 5 — Why the character argument works: severing $\\infty$, fold-cancelling signature, and Fourier shift",
        fontsize=12, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig5_character_fourier_lens_vs_padic")


# ---------------------------------------------------------------------------
# Fig 6 — Why Z_k / Pardon Fail for Global Sheets & Orbit Dimension Map
# ---------------------------------------------------------------------------

def draw_fig6():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(13.8, 6.2), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: Quotient tower W -> Z_k -> Y and Pardon detour ---
    axL.set_xlim(-0.5, 10.5)
    axL.set_ylim(-1.2, 6.2)
    axL.set_title("(A) Why $Z_k = W/(p^k G)$ and Pardon don't give Euclidean $p^k$-sheets",
                  fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Top box: W subset R^d
    bW = FancyBboxPatch((0.2, 4.3), 6.2, 1.25, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    axL.add_patch(bW)
    axL.text(3.3, 5.12, r"Top chart $W \subset \mathbb{R}^d$ (connected Euclidean manifold)",
             ha="center", fontsize=9, color=INK, fontweight="bold")
    axL.text(3.3, 4.62, r"Has Poincaré duality; local chambers $W_0\sqcup\cdots\sqcup W_{p^k-1}$ ONLY over tiny $V$",
             ha="center", fontsize=7.8, color=BLUE)

    # Middle box: Z_k = W / (p^k G)
    bZ = FancyBboxPatch((0.2, 2.15), 6.2, 1.35, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    axL.add_patch(bZ)
    axL.text(3.3, 3.12, r"Intermediate $Z_k = W/(p^k G)$ ($p^k G \cong \mathbb{Z}_p$ moves $< \eta_k$)",
             ha="center", fontsize=9, color=ACCENT, fontweight="bold")
    axL.text(3.3, 2.52, "Scale $1$: looks Euclidean via Haar $\\overline{F}_k$\n"
             "Scale $0$: $\\dim_{\\mathbb{Z}}(Z_k)=n+2$ (Prüfer torsion, NO Poincaré duality!)",
             ha="center", fontsize=7.6, color=INK)

    # Bottom box: Y = W / G
    bY = FancyBboxPatch((0.2, 0.15), 6.2, 1.2, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.6)
    axL.add_patch(bY)
    axL.text(3.3, 0.95, r"Orbit space $Y = W/G$: global Haar map $a:Y\to S^d$ has $\deg(aq)=1$",
             ha="center", fontsize=8.8, color=GREEN, fontweight="bold")
    axL.text(3.3, 0.45, r"Any map $h$ supported in $V$ has $\deg(hq)=p^k m_0 \in p^k\mathbb{Z}$ (blocks naive slide!)",
             ha="center", fontsize=7.6, color=INK)

    # Vertical arrows
    axL.annotate("", xy=(3.3, 3.55), xytext=(3.3, 4.25),
                 arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
    axL.text(3.5, 3.85, r"$q_k$ ($p^k G$ quotient)", fontsize=8, color=MUTED)
    axL.annotate("", xy=(3.3, 1.40), xytext=(3.3, 2.10),
                 arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
    axL.text(3.5, 1.70, r"$r_k$ ($C_{p^k}$ cover over $V$)", fontsize=8, color=MUTED)

    # Right side callout: Pardon 3D vs Dabrowski T=S^{2m-1}
    bP = FancyBboxPatch((6.85, 2.15), 3.45, 3.4, boxstyle="round,pad=0.08",
                        facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.4)
    axL.add_patch(bP)
    axL.text(8.58, 5.15, "Pardon 3D detour:", ha="center", fontsize=8.8, color=INK, fontweight="bold")
    axL.text(8.58, 4.15, "Replaces wild $\\partial Z$\nby minimal $F^2 \\subset U$\n+ Nielsen realization\n$F^2 \\to F^2/(\\mathbb{Z}/p)$.\n"
             "FALSE for $n\\geq 4$!", ha="center", fontsize=7.7, color=ACCENT)
    axL.text(8.58, 2.65, "Dabrowski fix:\nmap $Z^+/H'\\to T=S^{2m-1}$\n(external lens sphere!)",
             ha="center", fontsize=7.8, color=GREEN, fontweight="bold")

    axL.text(5.0, -0.75,
             "Key lesson: $p^k$ Euclidean sheets live upstairs in $W$ over tiny $V$, never globally and never as manifolds in $Z_k$.",
             ha="center", fontsize=8.2, color=INK)

    # --- Right: Orbit Space Dimension Map (n+2 vs infinity) ---
    axR.set_xlim(-0.5, 10.5)
    axR.set_ylim(-1.2, 6.2)
    axR.set_title("(B) Orbit dimension $M/\\mathbb{Z}_p$: $n+2$ vs $\\infty$ resolved",
                  fontsize=10.5, color=INK, fontweight="bold", pad=8)

    # Exact cohomological banner
    bCoh = FancyBboxPatch((0.3, 4.35), 9.6, 1.2, boxstyle="round,pad=0.08",
                          facecolor="#eee8df", edgecolor=INK, lw=1.5)
    axR.add_patch(bCoh)
    axR.text(5.1, 5.15, r"Cohomological dimension is ALWAYS finite and exact:",
             ha="center", fontsize=9, color=INK, fontweight="bold")
    axR.text(5.1, 4.65,
             r"$\dim_{\mathbb{Q}}(M/\mathbb{Z}_p) = n$ (Coppola transfer)     |     "
             r"$\dim_{\mathbb{Z}}(M/\mathbb{Z}_p) = n + 2$ (Yang 1960, NEVER $\infty$!)",
             ha="center", fontsize=8.2, color=BLUE)

    # Fork into two Alexandroff branches
    axR.annotate("", xy=(2.6, 3.45), xytext=(4.5, 4.30),
                 arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
    axR.annotate("", xy=(7.6, 3.45), xytext=(5.7, 4.30),
                 arrowprops=dict(arrowstyle="->", color=INK, lw=1.5))
    axR.text(5.1, 3.85, "Alexandroff dichotomy\nfor covering $\\dim(M/\\mathbb{Z}_p)$",
             ha="center", fontsize=7.8, color=MUTED)

    # Branch 1: dim = n + 2
    bB1 = FancyBboxPatch((0.3, 1.55), 4.5, 1.85, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.5)
    axR.add_patch(bB1)
    axR.text(2.55, 3.05, r"Case 1: $\dim(M/\mathbb{Z}_p) = n + 2$",
             ha="center", fontsize=9, color=BLUE, fontweight="bold")
    axR.text(2.55, 2.22,
             "• Compacta: EXISTS (Raymond–Williams\n  1963; Levin 2019).\n"
             "• Manifolds: Weak HS target\n  (cell-like $K$-theory equivalence).",
             ha="center", fontsize=7.6, color=INK)

    # Branch 2: dim = infinity
    bB2 = FancyBboxPatch((5.4, 1.55), 4.5, 1.85, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.5)
    axR.add_patch(bB2)
    axR.text(7.65, 3.05, r"Case 2: $\dim(M/\mathbb{Z}_p) = \infty$",
             ha="center", fontsize=9, color=ACCENT, fontweight="bold")
    axR.text(7.65, 2.22,
             "• Compacta: OPEN for $\\mathbb{Z}_p$! (Dranishnikov\n  2016; known for $\\prod C_p$, DW 2003).\n"
             "• Manifolds: Edwards–Walsh threat;\n  breaks nerve-order & Borel $K$-proofs.",
             ha="center", fontsize=7.6, color=INK)

    # Bottom box: How 2026 engines kill BOTH simultaneously
    bKill = FancyBboxPatch((0.3, -0.85), 9.6, 2.0, boxstyle="round,pad=0.08",
                           facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.6)
    axR.add_patch(bKill)
    axR.text(5.1, 0.78, "How OpenAI & Dabrowski survive BOTH $n+2$ and $\\infty$ without assuming Weak HS:",
             ha="center", fontsize=8.8, color=GREEN, fontweight="bold")
    axR.text(5.1, -0.12,
             "• OpenAI: $a|_F$ factors through ONE finite nerve $P=|N\\mathcal{V}|$ (even if $\\dim P = 10^7$); "
             "odd sphere $S^d$ has finite $\\pi_j(S^d)$ for ALL $j>d$ (Serre), so $D_s$ kills all obstructions!\n"
             "• Dabrowski: $Z^+/H'\\to Z^+/H$ is a $p$-sheeted cover of a compactum, trivialized by ONE finite cover "
             "$U_1,\\ldots,U_s$, landing in finite-dimensional $T=S^{2m-1}$!",
             ha="center", fontsize=7.6, color=INK)

    fig.suptitle(
        "Fig 6 — Quotient-sheet geometry vs Pardon 3D, and the exact $n+2$ vs $\\infty$ orbit-dimension dichotomy",
        fontsize=12, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig6_orbit_tower_sheets_and_dim")


def main():
    draw_fig5()
    draw_fig6()


if __name__ == "__main__":
    main()
