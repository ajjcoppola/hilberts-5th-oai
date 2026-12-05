#!/usr/bin/env python3
"""Draw four geometric Pardon-blend crux figures (PNG + SVG).

Style matches scripts/draw_padic_solenoid.py (BG/INK/ACCENT palette).

Outputs under docs/figures/pardon_blend/:
  fig1_two_scale_pardon_vs_haar.{png,svg}
  fig2_pancake_chambers_concentration.{png,svg}
  fig3_yang_n_plus_2_nerve_wall.{png,svg}
  fig4_equatorial_collar_knife.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (
    Circle,
    Ellipse,
    FancyBboxPatch,
    Rectangle,
    Wedge,
)

OUT = Path(__file__).resolve().parents[1] / "docs" / "figures" / "pardon_blend"
BG = "#faf8f5"
INK = "#1a1a1a"
ACCENT = "#8b3a2a"
MUTED = "#5a534c"
BLUE = "#3d5a80"
GREEN = "#2f6b4f"
GOLD = "#b08d3a"
LIGHT_BLUE = "#a8c0d8"
LIGHT_ACCENT = "#d4a090"
LIGHT_GREEN = "#a8c9b5"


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
# Fig 1 — Two-scale Pardon vs Haar-stabilized Euclidean
# ---------------------------------------------------------------------------

def fig1_two_scale_pardon_vs_haar():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(12.4, 6.2), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.86, wspace=0.12)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: Pardon 3D ---
    axL.set_xlim(-1.2, 5.2)
    axL.set_ylim(-1.5, 4.2)
    # Chart ball
    chart = Circle((2.0, 1.4), 2.35, fill=False, ec=MUTED, lw=1.4, ls="--")
    axL.add_patch(chart)
    axL.text(2.0, 3.85, r"Pardon chart $B(3)\subset\mathbb{R}^3$", ha="center",
             fontsize=10, color=MUTED)

    # Genus-2 handlebody K0 (two lobes)
    for cx, cy, a, b in [(1.1, 1.5, 0.95, 0.72), (2.9, 1.5, 0.95, 0.72)]:
        e = Ellipse((cx, cy), 2 * a, 2 * b, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.8, alpha=0.85)
        axL.add_patch(e)
    # bridge
    bridge = FancyBboxPatch((1.7, 1.2), 0.6, 0.6, boxstyle="round,pad=0.02",
                            facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.2, alpha=0.9)
    axL.add_patch(bridge)
    axL.text(2.0, 1.5, r"$K_0$", ha="center", va="center", fontsize=12, color=INK, fontweight="bold")

    # η-fuzz shell
    for cx, cy, a, b in [(1.1, 1.5, 1.15, 0.92), (2.9, 1.5, 1.15, 0.92)]:
        e = Ellipse((cx, cy), 2 * a, 2 * b, fill=False, ec=ACCENT, lw=1.2, ls=":", alpha=0.9)
        axL.add_patch(e)
    axL.annotate(r"$\eta$-fuzz $Z=K\cup L$", xy=(3.9, 2.4), xytext=(4.2, 3.2),
                 fontsize=9, color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.0))

    # Minimal surface shell F^2
    shell = Ellipse((2.0, 1.5), 3.6, 2.6, fill=False, ec=GREEN, lw=2.0)
    axL.add_patch(shell)
    axL.text(2.0, -0.55, r"minimal surface $F^2$ (3D-only Step 5)",
             ha="center", fontsize=9, color=GREEN)

    axL.text(2.0, -1.25, "LEFT: Pardon 2013 — surface/MCG finish",
             ha="center", fontsize=10, color=INK, fontweight="bold")

    # --- Right: Haar-stabilized ---
    axR.set_xlim(-1.3, 5.4)
    axR.set_ylim(-1.5, 4.2)

    # Stabilized chart box
    box = FancyBboxPatch((-0.6, -0.3), 4.6, 3.6, boxstyle="round,pad=0.05",
                         facecolor="#f0ebe3", edgecolor=MUTED, lw=1.3, ls="--")
    axR.add_patch(box)
    axR.text(1.7, 3.55, r"$W=O\times\mathbb{CP}^2\subset\mathbb{R}^n\times\mathbb{CP}^2$",
             ha="center", fontsize=9, color=MUTED)

    # Macroscopic CP^2 fiber (motionless)
    cp = Circle((1.7, 1.6), 0.95, facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=2.0, alpha=0.9)
    axR.add_patch(cp)
    axR.text(1.7, 1.6, r"$\mathbb{CP}^2$", ha="center", va="center",
             fontsize=11, color=INK, fontweight="bold")
    axR.annotate(r"Haar $F_0$: motionless at scale $\sim 1$",
                 xy=(1.7, 2.55), xytext=(3.2, 3.15),
                 fontsize=8, color=GREEN,
                 arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.0))

    # n orthogonal Haar fuzzy hyperplanes
    for i, (ang, lab) in enumerate([(25, r"$F_0(x)_1=0$"), (70, r"$F_0(x)_2=0$"),
                                     (-20, r"$F_0(x)_n=0$")]):
        t = np.deg2rad(ang)
        dx, dy = 1.8 * np.cos(t), 1.8 * np.sin(t)
        axR.plot([1.7 - dx, 1.7 + dx], [1.6 - dy, 1.6 + dy],
                 color=BLUE, lw=1.4, alpha=0.75, ls="-")
        axR.text(1.7 + 1.05 * dx, 1.6 + 1.05 * dy, lab, fontsize=7, color=BLUE)

    # η-small motion arrow
    axR.annotate(r"$H$ moves $<\eta$", xy=(0.3, 0.4), xytext=(-0.9, -0.9),
                 fontsize=9, color=ACCENT,
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.2))

    axR.text(1.7, -1.25, "RIGHT: Haar-stabilized Euclidean finish",
             ha="center", fontsize=10, color=INK, fontweight="bold")

    fig.suptitle(
        "Fig 1 — Two-scale geometry: Pardon 3D surface vs Haar-stabilized Euclidean figures",
        fontsize=12, color=INK, fontweight="bold", y=0.97,
    )
    _save(fig, "fig1_two_scale_pardon_vs_haar")


# ---------------------------------------------------------------------------
# Fig 2 — Pancake chambers + concentration
# ---------------------------------------------------------------------------

def fig2_pancake_chambers():
    fig = plt.figure(figsize=(12.0, 6.4), facecolor=BG)
    ax = fig.add_subplot(111)
    _style(ax)
    ax.set_xlim(-1.0, 11.5)
    ax.set_ylim(-1.2, 5.8)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.06, top=0.88)

    # Connected chart W
    W = FancyBboxPatch((0.2, 0.6), 4.0, 3.6, boxstyle="round,pad=0.08",
                       facecolor="#eee8df", edgecolor=INK, lw=1.6)
    ax.add_patch(W)
    ax.text(2.2, 4.45, r"chart $W\subset\mathbb{R}^d$ (connected)",
            ha="center", fontsize=10, color=INK)

    # Tiny patch V in orbit space (shown as dashed oval on right of W)
    # Arrow from W to Y
    ax.annotate("", xy=(5.3, 2.4), xytext=(4.3, 2.4),
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.6))
    ax.text(4.8, 2.7, r"$q$", fontsize=10, color=MUTED)

    # Orbit space Y with tiny V
    Y = FancyBboxPatch((5.4, 0.6), 2.2, 3.6, boxstyle="round,pad=0.06",
                       facecolor="#e8efe8", edgecolor=GREEN, lw=1.5)
    ax.add_patch(Y)
    ax.text(6.5, 4.45, r"$Y=W/H$", ha="center", fontsize=10, color=GREEN)
    V = Ellipse((6.5, 2.2), 0.7, 0.55, facecolor=ACCENT, edgecolor=ACCENT, alpha=0.75)
    ax.add_patch(V)
    ax.text(6.5, 2.2, r"$V$", ha="center", va="center", fontsize=9, color="white", fontweight="bold")
    ax.text(6.5, 1.2, r"tiny open patch", ha="center", fontsize=8, color=MUTED)

    # Preimage: p^k = 3 chambers for illustration
    ax.annotate("", xy=(8.4, 2.4), xytext=(7.7, 2.4),
                arrowprops=dict(arrowstyle="->", color=MUTED, lw=1.6))
    ax.text(8.0, 2.75, r"$q^{-1}$", fontsize=9, color=MUTED)

    colors = [BLUE, ACCENT, GREEN]
    labels = [r"$W_0$", r"$W_1$", r"$W_2$"]
    centers = [(9.3, 3.6), (9.3, 2.3), (9.3, 1.0)]
    for (cx, cy), c, lab in zip(centers, colors, labels):
        pad = Ellipse((cx, cy), 1.6, 0.85, facecolor=c, edgecolor=INK, lw=1.3, alpha=0.55)
        ax.add_patch(pad)
        ax.text(cx, cy, lab, ha="center", va="center", fontsize=11, color=INK, fontweight="bold")

    # Cyclic permutation arrows
    ax.annotate("", xy=(10.3, 3.1), xytext=(10.3, 2.7),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.5))
    ax.annotate("", xy=(10.3, 1.8), xytext=(10.3, 1.4),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.5))
    ax.annotate("", xy=(8.3, 1.4), xytext=(8.3, 3.2),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=1.3,
                                connectionstyle="arc3,rad=0.6"))
    ax.text(10.7, 2.4, r"$g_1$", fontsize=11, color=GOLD, fontweight="bold")
    ax.text(9.3, 4.55, r"$p^k$ disjoint chambers", ha="center", fontsize=9, color=INK)

    # Concentration note
    note = FancyBboxPatch((0.3, -0.9), 10.8, 1.1, boxstyle="round,pad=0.05",
                          facecolor="#f3ece4", edgecolor=MUTED, lw=1.0)
    ax.add_patch(note)
    ax.text(
        5.7, -0.35,
        r"$h\simeq D_s\,a$ concentrates into chambers; character $\beta=\zeta^j$ equates "
        r"$p^k$ signature pieces (ordinary deg $=s$ is no contradiction)",
        ha="center", va="center", fontsize=9, color=INK,
    )

    fig.suptitle(
        r"Fig 2 — Pancake chambers: $q^{-1}(V)=W_0\sqcup\cdots\sqcup W_{p^k-1}$ and $D_s$-concentration",
        fontsize=12, color=INK, fontweight="bold", y=0.97,
    )
    _save(fig, "fig2_pancake_chambers_concentration")


# ---------------------------------------------------------------------------
# Fig 3 — Yang N+2 nerve wall
# ---------------------------------------------------------------------------

def fig3_yang_nerve():
    fig, axes = plt.subplots(1, 3, figsize=(12.6, 5.8), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.10, top=0.82, wspace=0.18)
    titles = [
        r"(A) $\dim M=N$",
        r"(B) $\dim_{\mathbb{Z}}(M/\mathbb{Z}_p)=N+2$",
        r"(C) $\dim_{\mathbb{Q}}=N$ flattens $p$-torsion",
    ]

    # Panel A: ordinary manifold cover of order N+1
    ax = axes[0]
    _style(ax)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4.2)
    # overlapping disks — order N+1 = 3 for sketch
    for (cx, cy, c) in [(1.5, 2.2, BLUE), (2.5, 2.2, GREEN), (2.0, 1.4, ACCENT)]:
        ax.add_patch(Circle((cx, cy), 1.05, facecolor=c, edgecolor=INK, alpha=0.35, lw=1.2))
    ax.text(2.0, 3.7, "ordinary cover\norder $N+1$", ha="center", fontsize=9, color=MUTED)
    ax.text(2.0, 0.35, "no forced $(N+3)$-fold", ha="center", fontsize=8, color=MUTED)

    # Panel B: Cantor orbits force (N+3)-fold
    ax = axes[1]
    _style(ax)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4.2)
    # many overlapping sets along a Cantor-ish line of orbits
    rng = np.random.default_rng(7)
    for i in range(7):
        cx = 0.7 + 0.45 * i
        cy = 2.0 + 0.15 * np.sin(i * 1.7)
        ax.add_patch(Circle((cx, cy), 0.85, facecolor=ACCENT if i % 2 else BLUE,
                            edgecolor=INK, alpha=0.28, lw=1.0))
    # Cantor dots
    for x in np.linspace(0.6, 3.4, 17):
        if rng.random() > 0.35:
            ax.plot(x, 2.0, "o", color=INK, markersize=3)
    ax.text(2.0, 3.7, "invariant cover\n$(N+3)$-fold overlaps", ha="center", fontsize=9, color=ACCENT)
    ax.text(2.0, 0.55, r"Yang: $\dim_{\mathbb{Z}}=N+2$", ha="center", fontsize=9, color=ACCENT)
    ax.text(2.0, 0.2, "McAuley leak: order-$(N+1)$ not invariant", ha="center", fontsize=7, color=MUTED)

    # Panel C: rational transfer flattens
    ax = axes[2]
    _style(ax)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4.2)
    # p-torsion tower (bars) then flattened
    for i, h in enumerate([3.2, 2.6, 2.0, 1.4]):
        ax.add_patch(Rectangle((0.6 + 0.55 * i, 0.8), 0.4, h - 0.8,
                               facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.1, alpha=0.85))
        ax.text(0.8 + 0.55 * i, h + 0.1, rf"$p^{{{i}}}$", ha="center", fontsize=8, color=ACCENT)
    ax.annotate("", xy=(3.5, 2.0), xytext=(2.9, 2.0),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.8))
    ax.add_patch(Rectangle((3.3, 0.8), 0.5, 1.4, facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.4))
    ax.text(3.55, 2.5, r"$\mathbb{Q}$", ha="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(2.0, 3.7, r"$D_s$ + Coppola transfer", ha="center", fontsize=9, color=GREEN)
    ax.text(2.0, 0.25, r"$\dim_{\mathbb{Q}}(Y)=N$ — slide possible", ha="center", fontsize=8, color=GREEN)

    for ax, t in zip(axes, titles):
        ax.set_title(t, fontsize=10, color=INK, pad=8)

    fig.suptitle(
        r"Fig 3 — Yang $N+2$ nerve wall: invariant overlaps vs rational flattening",
        fontsize=12, color=INK, fontweight="bold", y=0.96,
    )
    # Legend note
    fig.text(
        0.5, 0.03,
        r"Model M3 (Raymond–Williams): covering dim $=N+2$ without manifolds — $N+2$ alone is not the contradiction",
        ha="center", fontsize=8, color=MUTED,
    )
    _save(fig, "fig3_yang_n_plus_2_nerve_wall")


# ---------------------------------------------------------------------------
# Fig 4 — Equatorial collar knife
# ---------------------------------------------------------------------------

def fig4_collar_knife():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(12.2, 6.0), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.10, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # Left: wild point fibers
    axL.set_xlim(-2.2, 2.2)
    axL.set_ylim(-2.2, 2.4)
    circ = Circle((0, 0), 1.7, fill=False, ec=INK, lw=2.0)
    axL.add_patch(circ)
    axL.text(0, 2.05, r"$C^0$ map $f_a:S^d\to S^d$", ha="center", fontsize=10, color=INK)

    # wild continuum as jagged blob
    th = np.linspace(0, 2 * np.pi, 80)
    r = 0.55 + 0.18 * np.sin(7 * th) + 0.12 * np.cos(11 * th) + 0.08 * np.sin(3 * th)
    xs, ys = r * np.cos(th), r * np.sin(th)
    axL.fill(xs, ys, color=LIGHT_ACCENT, alpha=0.85)
    axL.plot(xs, ys, color=ACCENT, lw=1.5)
    axL.plot(0, 0, "o", color=ACCENT, markersize=5)
    axL.text(0, -0.95, r"wild $f_a^{-1}(y)$", ha="center", fontsize=9, color=ACCENT)
    axL.text(0, -1.9, "Sard fails for Haar $F_0$ (only $C^0$)",
             ha="center", fontsize=9, color=MUTED)

    # Right: nested collars
    axR.set_xlim(-2.4, 2.4)
    axR.set_ylim(-2.4, 2.6)
    radii = [1.9, 1.45, 1.0, 0.55]
    colors = [BLUE, GREEN, GOLD, ACCENT]
    labs = [r"$S^d$", r"$S^{d-1}$", r"$\cdots$", r"$S^0$"]
    for r, c, lab in zip(radii, colors, labs):
        axR.add_patch(Circle((0, 0), r, fill=False, ec=c, lw=2.2))
        # equatorial band
        band = Wedge((0, 0), r, -18, 18, width=0.12, facecolor=c, alpha=0.35, edgecolor=c)
        axR.add_patch(band)
        axR.text(r * 0.72, r * 0.72, lab, fontsize=9, color=c, fontweight="bold")

    axR.annotate(
        "",
        xy=(0.0, -0.2),
        xytext=(1.6, -1.6),
        arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.5),
    )
    axR.text(1.55, -1.85, "collar knife", fontsize=9, color=ACCENT)

    axR.text(0, 2.3, r"$d$ nested equatorial collars", ha="center", fontsize=10, color=INK)
    axR.text(
        0, -2.2,
        "signature up to $L_d=2^{e_d}$\n"
        r"$e_d=3(9^d-1)/4$",
        ha="center", fontsize=9, color=MUTED,
    )

    fig.suptitle(
        r"Fig 4 — Equatorial collar knife: replace wild point fibers by thick cuts",
        fontsize=12, color=INK, fontweight="bold", y=0.96,
    )
    fig.text(
        0.5, 0.03,
        r"Contradiction when $p^k>4L_d$: equal pieces $4/p^k$ fall off the $2$-power lattice",
        ha="center", fontsize=9, color=INK,
    )
    _save(fig, "fig4_equatorial_collar_knife")


def main():
    fig1_two_scale_pardon_vs_haar()
    fig2_pancake_chambers()
    fig3_yang_nerve()
    fig4_collar_knife()
    print(f"all figures → {OUT}")


if __name__ == "__main__":
    main()
