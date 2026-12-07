#!/usr/bin/env python3
"""Render 4 deep explanatory diagrams of Spectral Sequences, Exact Sequences,
and the Geometric Meaning of Tail Invariants.

Outputs under docs/figures/tail_and_sequences/ (and copied to presentations/shared-figures/):
  1. fig_ss1_cech_mayer_vietoris_staircase.{png,svg}
  2. fig_ss2_smith_yang_vs_macro_excision.{png,svg}
  3. fig_es_three_exact_sequences.{png,svg}
  4. fig_geometric_tail_microscope.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

plt.rcParams.update({
    "mathtext.fontset": "stix",
    "font.family": "DejaVu Sans",
    "axes.unicode_minus": False,
})

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "figures" / "tail_and_sequences"
SHARED = ROOT / "presentations" / "shared-figures"

BG = "#fcfbf7"
INK = "#1e242b"
ACCENT = "#a62626"
MUTED = "#59626d"
BLUE = "#1d4e89"
GREEN = "#1f6f50"
GOLD = "#9c6b19"
LIGHT_BLUE = "#eaf2fb"
LIGHT_ACCENT = "#fbeaea"
LIGHT_GREEN = "#e8f5ee"
LIGHT_GOLD = "#fdf5e2"


def _style(ax):
    ax.set_facecolor(BG)
    ax.axis("off")


def _save(fig, stem: str):
    OUT.mkdir(parents=True, exist_ok=True)
    SHARED.mkdir(parents=True, exist_ok=True)
    png = OUT / f"{stem}.png"
    svg = OUT / f"{stem}.svg"
    fig.savefig(png, dpi=300, facecolor=BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=BG, bbox_inches="tight")
    shutil.copy2(png, SHARED / f"{stem}.png")
    plt.close(fig)
    print(f"wrote {png}")


# ---------------------------------------------------------------------------
# 1. Čech–Mayer–Vietoris E_1 Grid & Abutment Filtration Staircase
# ---------------------------------------------------------------------------

def draw_ss1():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(14.2, 6.2), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.09, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: E_1^{a,b} Grid with d_1, d_2 and Diagonal b - a = 4 ---
    axL.set_xlim(-0.8, 6.4)
    axL.set_ylim(-0.9, 6.2)
    axL.set_title("(A) Čech–MV Spectral Sequence $E_1^{a,b} \\Rightarrow L_{b-a}(\\mathcal{A}_{\\mathbf{G}}(T_k))$",
                  fontsize=10.3, color=INK, fontweight="bold", pad=8)

    # Draw 4 columns (a = 0..3 for s=4 ball cover of L^3(p^k)) and 5 rows (b = 4..8)
    for a in range(4):
        for b_idx in range(5):
            x = 0.6 + a * 1.32
            y = 0.65 + b_idx * 0.98
            on_diag = (a == b_idx)  # b - a = 4 diagonal!
            fc = LIGHT_GREEN if on_diag else "#f2ede4"
            ec = GREEN if on_diag else "#c9c1b6"
            lw = 1.8 if on_diag else 1.0
            rect = FancyBboxPatch((x, y), 1.08, 0.74, boxstyle="round,pad=0.04",
                                  facecolor=fc, edgecolor=ec, lw=lw)
            axL.add_patch(rect)
            b_val = 4 + b_idx
            lbl = f"$E_1^{{{a},{b_val}}}$"
            axL.text(x + 0.54, y + 0.48, lbl, ha="center", va="center",
                     fontsize=8.0, color=GREEN if on_diag else INK, fontweight="bold" if on_diag else "normal")
            axL.text(x + 0.54, y + 0.18, r"$\nu_k = 0$", ha="center", va="center",
                     fontsize=7.0, color=ACCENT)

    # d_1 horizontal arrows and one d_2 arrow (a -> a+2, b -> b+1)
    for a in range(3):
        x1 = 0.6 + a * 1.32 + 1.10
        x2 = 0.6 + (a + 1) * 1.32 - 0.02
        y_mid = 0.65 + a * 0.98 + 0.37
        axL.annotate("", xy=(x2, y_mid), xytext=(x1, y_mid),
                     arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.3))
    axL.annotate("", xy=(0.6 + 2 * 1.32, 0.65 + 2 * 0.98 + 0.37),
                 xytext=(0.6 + 0 * 1.32 + 1.08, 0.65 + 1 * 0.98 + 0.45),
                 arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.4, ls="--", connectionstyle="arc3,rad=-0.18"))
    axL.text(2.45, 2.55, "$d_2$", fontsize=8.5, color=ACCENT, fontweight="bold")

    axL.text(3.2, 5.75, r"Green diagonal $b - a = 4$ converges to $E_\infty^{a,4+a} = F^a / F^{a+1}$",
             ha="center", fontsize=8.2, color=GREEN, fontweight="bold")
    for a in range(4):
        axL.text(0.6 + a * 1.32 + 0.54, 0.25, f"$a={a}$\n($|\\sigma|={a+1}$)",
                 ha="center", va="center", fontsize=7.5, color=MUTED)
    axL.text(3.2, -0.52,
             "Over every nerve simplex $U_\\sigma \\subset L^{2M-1}(p^k)$, $T_{U_\\sigma} \\cong U_\\sigma \\times C_{p^k}$ has $p^k$ disjoint sheets,\n"
             "so $\\nu_k = p^k\\,\\mathrm{id} - \\tau_k$ vanishes identically on $E_1$, $E_2, \\dots, E_\\infty$!",
             ha="center", va="center", fontsize=7.6, color=INK)

    # --- Right: Abutment Filtration Staircase (nu_k^s = 0) ---
    axR.set_xlim(-0.5, 10.5)
    axR.set_ylim(-0.9, 6.2)
    axR.set_title("(B) Abutment Filtration Staircase: why $\\nu_k = 0$ on $E_\\infty$ forces $\\nu_k^s = 0$",
                  fontsize=10.3, color=INK, fontweight="bold", pad=8)

    steps = [
        (0.5, 4.45, r"$F^0 = L_4(\mathcal{A}_{\mathbf{G}}(T_k))$", r"quotient $F^0/F^1 = E_\infty^{0,4}$"),
        (2.4, 3.25, r"$F^1 \subset F^0$", r"quotient $F^1/F^2 = E_\infty^{1,5}$"),
        (4.3, 2.05, r"$F^2 \subset F^1$", r"quotient $F^2/F^3 = E_\infty^{2,6}$"),
        (6.2, 0.85, r"$F^s = 0$", "zero group!"),
    ]
    for idx, (sx, sy, main_lbl, sub_lbl) in enumerate(steps):
        fc = LIGHT_ACCENT if idx == 3 else LIGHT_BLUE
        ec = ACCENT if idx == 3 else BLUE
        box = FancyBboxPatch((sx, sy), 3.6, 0.92, boxstyle="round,pad=0.06",
                             facecolor=fc, edgecolor=ec, lw=1.6)
        axR.add_patch(box)
        axR.text(sx + 1.8, sy + 0.60, main_lbl, ha="center", va="center",
                 fontsize=8.6, color=INK, fontweight="bold")
        axR.text(sx + 1.8, sy + 0.24, sub_lbl, ha="center", va="center",
                 fontsize=7.4, color=MUTED)
        if idx < 3:
            axR.annotate("", xy=(steps[idx + 1][0] + 0.9, steps[idx + 1][1] + 0.96),
                         xytext=(sx + 2.7, sy - 0.04),
                         arrowprops=dict(arrowstyle="->", color=ACCENT, lw=1.8))
            axR.text(sx + 3.45, sy - 0.18, r"$\nu_k$", fontsize=9.0, color=ACCENT, fontweight="bold")

    bNote = FancyBboxPatch((0.4, -0.62), 9.6, 1.10, boxstyle="round,pad=0.06",
                           facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.4)
    axR.add_patch(bNote)
    axR.text(5.2, -0.07,
             "Lean-verified (SpectralFiltrationNilpotence.lean): $\\nu_k(F^a) \\subseteq F^{a+1}$ for $0 \\leq a < s$\n"
             "$\\Longrightarrow \\nu_k^s(F^0) \\subseteq F^s = 0 \\Longrightarrow (p^k - \\tau_{i,k})^s[V_i,b_i] = 0 \\Longrightarrow p^k \\mid \\sigma(V_i,b_i)$!",
             ha="center", va="center", fontsize=7.8, color=INK)

    fig.suptitle(
        "Spectral Sequence Diagram 1 — Microscopic Čech–Mayer–Vietoris grid and staircase nilpotence on $L^{2M-1}(p^k)$",
        fontsize=11.8, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig_ss1_cech_mayer_vietoris_staircase")


# ---------------------------------------------------------------------------
# 2. Smith–Yang Borel Spectral Sequence vs Macroscopic N-Fold Excision Cascade
# ---------------------------------------------------------------------------

def draw_ss2():
    fig, (axL, axR) = plt.subplots(1, 2, figsize=(14.2, 6.0), facecolor=BG)
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.08, top=0.84, wspace=0.14)
    for ax in (axL, axR):
        _style(ax)

    # --- Left: Classical Smith-Yang / Borel Spectral Sequence E_2^{r,s} ---
    axL.set_xlim(-0.6, 10.4)
    axL.set_ylim(-0.8, 6.0)
    axL.set_title("(A) Classical Borel / Smith–Yang Spectral Sequence $E_2^{r,s}$ on $(S^N, \\{\\infty\\})$",
                  fontsize=10.1, color=INK, fontweight="bold", pad=8)

    # Top row: Finite C_{p^k} periodic row
    bCpk = FancyBboxPatch((0.3, 3.35), 9.6, 2.05, boxstyle="round,pad=0.08",
                          facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6)
    axL.add_patch(bCpk)
    axL.text(5.1, 4.98, r"Finite group $C_{p^k}$ ($s = N$ row over $\mathbb{F}_p$): infinite periodic tail!",
             ha="center", fontsize=8.6, color=BLUE, fontweight="bold")
    for r in range(6):
        cx = 1.1 + r * 1.45
        axL.add_patch(Circle((cx, 4.15), 0.36, facecolor="#ffffff", edgecolor=BLUE, lw=1.4))
        axL.text(cx, 4.15, r"$\mathbb{F}_p$", ha="center", va="center", fontsize=8.2, color=BLUE, fontweight="bold")
        axL.text(cx, 3.60, f"$N+{r}$", ha="center", fontsize=7.2, color=MUTED)
    axL.text(9.35, 4.15, r"$\cdots \to \infty$", ha="center", va="center", fontsize=9, color=ACCENT, fontweight="bold")

    # Bottom row: p-adic Z_p terminates at N+2
    bZp = FancyBboxPatch((0.3, 0.25), 9.6, 2.65, boxstyle="round,pad=0.08",
                         facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    axL.add_patch(bZp)
    axL.text(5.1, 2.50, r"$p$-Adic group $\mathbb{Z}_p = \lim_{\leftarrow} C_{p^k}$ ($s = N$ row over $\mathbb{Z}$): halts at $N+2$!",
             ha="center", fontsize=8.6, color=ACCENT, fontweight="bold")
    cells_zp = [
        (1.4, r"$\mathbb{Z}$", "$r=0$ ($N$)", LIGHT_GREEN, GREEN),
        (3.5, "$0$", "$r=1$ ($N+1$)", "#f2ede4", MUTED),
        (5.8, r"$\mathbb{Z}[1/p]/\mathbb{Z}$", "$r=2$ ($N+2$ Prüfer)", "#ffffff", ACCENT),
        (8.3, "$0\\ (r\\geq 3)$", "terminates!", "#f2ede4", MUTED),
    ]
    for cx, val, sub, fc, ec in cells_zp:
        box = FancyBboxPatch((cx - 0.92, 1.15), 1.84, 0.85, boxstyle="round,pad=0.05",
                             facecolor=fc, edgecolor=ec, lw=1.4)
        axL.add_patch(box)
        axL.text(cx, 1.58, val, ha="center", va="center", fontsize=8.2, color=ec, fontweight="bold")
        axL.text(cx, 0.82, sub, ha="center", fontsize=7.2, color=INK)
    axL.text(5.1, -0.35,
             "Lesson: Borel cohomology alone stops at $N+2$ (realized on $\\mu^N$ & Raymond–Williams), so Part II adds $L$-duality!",
             ha="center", fontsize=7.5, color=INK)

    # --- Right: Macroscopic N-Fold Equatorial Excision Cascade ---
    axR.set_xlim(-0.6, 10.4)
    axR.set_ylim(-0.8, 6.0)
    axR.set_title("(B) Macroscopic $N$-Fold Equatorial Excision Cascade on $S^N \\times \\mathbb{CP}^2$",
                  fontsize=10.1, color=INK, fontweight="bold", pad=8)

    stages = [
        (0.4, 4.35, r"$L_{N+4}(\mathcal{B}_{\mathbf{G},Z}(T_k \times S^N))$", r"Karoubi-free reflection $\widetilde{\mathfrak{d}} = [\mathcal{C},\Phi/2] + [\mathcal{C},\Phi_{\mathrm{refl}}/2]$"),
        (0.4, 2.85, r"$L_{N+3}(\mathcal{A}_{\mathbf{G}}(T_k \times S^{N-1}))$", r"$\partial_1$: cut first equator $\{x_1 = 0\} \subset B(y_\star, r)$"),
        (0.4, 1.45, r"$L_4(\mathcal{A}_{\mathbf{G}}(T_k \times S^0))$", r"$\partial_N \circ \cdots \circ \partial_2$: slice remaining $N-1$ equators"),
        (0.4, -0.05, r"$L_4(\mathcal{A}_{\mathbf{G}}(T_k))$", r"project $S^0 \to \{+\}$: scalar image $= \pm 2[\mathbb{CP}^2]$, $\sigma = +2$!"),
    ]
    for idx, (sx, sy, top_t, bot_t) in enumerate(stages):
        fc = LIGHT_GREEN if idx in (0, 3) else "#f0ebe3"
        ec = GREEN if idx in (0, 3) else BLUE
        box = FancyBboxPatch((sx, sy), 9.4, 0.98, boxstyle="round,pad=0.06",
                             facecolor=fc, edgecolor=ec, lw=1.6)
        axR.add_patch(box)
        axR.text(sx + 4.7, sy + 0.66, top_t, ha="center", va="center", fontsize=8.5, color=ec, fontweight="bold")
        axR.text(sx + 4.7, sy + 0.26, bot_t, ha="center", va="center", fontsize=7.6, color=INK)
        if idx < 3:
            axR.annotate("", xy=(5.1, stages[idx + 1][1] + 1.02), xytext=(5.1, sy - 0.03),
                         arrowprops=dict(arrowstyle="->", color=INK, lw=1.6))

    fig.suptitle(
        "Spectral Sequence Diagram 2 — Why Borel cohomology halts at $N+2$ while $N$-fold Poincaré excision lands at $\\sigma = +2$",
        fontsize=11.8, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig_ss2_smith_yang_vs_macro_excision")


# ---------------------------------------------------------------------------
# 3. The Three Exact Sequences Driving Part II
# ---------------------------------------------------------------------------

def draw_es():
    fig, ax = plt.subplots(figsize=(14.2, 6.5), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14.2)
    ax.set_ylim(0, 6.6)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.90)

    seqs = [
        (4.45, "(ES-1) Support / Exterior Karoubi Localization Exact Sequence (Carlsson–Pedersen [CP95, Thm 4.2])",
         LIGHT_BLUE, BLUE,
         r"$\cdots \longrightarrow L_d(\mathcal{A}_Y) \longrightarrow L_d(\mathcal{A}_A / \mathcal{A}_Z) \longrightarrow L_d(\mathcal{Q} / \mathcal{A}_B) \overset{\partial_{A,B}}{\longrightarrow} L_{d-1}(\mathcal{A}_Y) \longrightarrow \cdots$",
         "Geometric role: excises the exterior collar $Z$ where $h_g$ transitions to $\\mathrm{id}$, and steps down one sphere dimension $S^m \\to S^{m-1}$ along each equator $Y = A \\cap B$."),
        (2.35, "(ES-2) Sequence-Corona (Tail Extraction) Exact Sequence at Scale $0^+$",
         LIGHT_GREEN, GREEN,
         r"$0 \longrightarrow \bigoplus_{i=1}^\infty L_4^p(\mathbb{Q}[G_i]) \longrightarrow \prod_{i=1}^\infty L_4^p(\mathbb{Q}[G_i]) \longrightarrow L_4(\mathcal{V}_{\mathbf{G}}) \overset{\partial = 0}{\longrightarrow} L_3\!\left(\bigoplus_i\right) \hookrightarrow L_3\!\left(\prod_i\right)$",
         "Geometric role: quotients out finitely many coarse initial meshes $\\bigoplus_i$ (where sheets collide) and lifts $\\alpha \\in L_4(\\mathcal{V}_{\\mathbf{G}})$ to an honest sequence of forms $((V_i,b_i))_{i\\geq 1}$ because $L_3(\\bigoplus) \\hookrightarrow L_3(\\prod)$ is injective!"),
        (0.25, "(ES-3) Rothenberg Decoration Exact Sequence & Semisimple Negative-$K$ Vanishing (Weibel [Wei13])",
         LIGHT_GOLD, GOLD,
         r"$\cdots \longrightarrow \widehat{H}^{m+1}(C_2;\,K_{-r}(\mathbb{Q}[G_i])) \longrightarrow L_m^{\langle 1-r\rangle}(\mathbb{Q}[G_i]) \overset{\cong}{\longrightarrow} L_m^{\langle -r\rangle}(\mathbb{Q}[G_i]) \longrightarrow \widehat{H}^m(C_2;\,K_{-r}(\mathbb{Q}[G_i])) \longrightarrow \cdots$",
         "Geometric role: each equatorial cut drops $L$-decoration by $-1$; because $\\mathbb{Q}[C_{p^{a_i}}]$ is a product of cyclotomic fields, $K_{-r}(\\mathbb{Q}[G_i]) = 0$ ($r \\geq 1$), identifying $L_4^{\\langle -\\infty\\rangle}(\\mathbb{Q}[G_i]) \\cong L_4^p(\\mathbb{Q}[G_i])$ (ordinary invariant rational symmetric forms!)."),
    ]

    for y0, header, fc, ec, formula, note in seqs:
        box = FancyBboxPatch((0.3, y0), 13.6, 1.82, boxstyle="round,pad=0.08",
                             facecolor=fc, edgecolor=ec, lw=1.7)
        ax.add_patch(box)
        ax.text(7.1, y0 + 1.50, header, ha="center", va="center", fontsize=9.3, color=ec, fontweight="bold")
        fbox = FancyBboxPatch((0.7, y0 + 0.72), 12.8, 0.54, boxstyle="round,pad=0.04",
                              facecolor="#ffffff", edgecolor=ec, lw=1.0)
        ax.add_patch(fbox)
        ax.text(7.1, y0 + 0.99, formula, ha="center", va="center", fontsize=8.8, color=INK)
        ax.text(7.1, y0 + 0.34, note, ha="center", va="center", fontsize=7.6, color=INK)

    fig.suptitle(
        "Exact Sequence Diagram 3 — The three exact sequences connecting manifold cuts to finite-dimensional forms $(V_i, b_i)$",
        fontsize=12.0, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig_es_three_exact_sequences")


# ---------------------------------------------------------------------------
# 4. Where Tail Invariants Live Geometrically: The Optical Magnification Ray
# ---------------------------------------------------------------------------

def draw_tail_microscope():
    fig, ax = plt.subplots(figsize=(14.2, 6.4), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14.2)
    ax.set_ylim(0, 6.5)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.89)

    # Horizontal Magnification Ray arrow at top
    ax.annotate("", xy=(13.7, 5.35), xytext=(0.5, 5.35),
                arrowprops=dict(arrowstyle="->", color=INK, lw=2.4))
    ax.text(7.1, 5.75,
            r"Optical Magnification Ray $i = 1, 2, 3, \dots \longrightarrow \infty$   (triangulation mesh $\eta_i \downarrow 0$, subgroup blur $\beta_i \downarrow 0$)",
            ha="center", fontsize=9.5, color=INK, fontweight="bold")

    # Left Zone: Coarse Scales i < i_0 (Direct Sum = Finite Noise)
    bCoarse = FancyBboxPatch((0.4, 1.45), 4.5, 3.55, boxstyle="round,pad=0.08",
                             facecolor=LIGHT_ACCENT, edgecolor=ACCENT, lw=1.6)
    ax.add_patch(bCoarse)
    ax.text(2.65, 4.62, r"Coarse Scales $1 \leq i < i_0$", ha="center", fontsize=9.2, color=ACCENT, fontweight="bold")
    ax.text(2.65, 4.25, r"(Mesh $\eta_i > \Delta_k$: sheets blur together!)", ha="center", fontsize=7.8, color=INK)
    # Overlapping blurry circles
    for cx in [1.95, 2.65, 3.35]:
        ax.add_patch(Circle((cx, 3.25), 0.68, facecolor="#ffffff", edgecolor=ACCENT, lw=1.3, ls="--", alpha=0.75))
    ax.text(2.65, 3.25, "overlapping\ncoset clouds", ha="center", va="center", fontsize=7.6, color=ACCENT, fontweight="bold")
    ax.text(2.65, 1.98,
            "Finitely many noisy initial terms\n"
            r"live in $\bigoplus_{i=1}^\infty \mathbb{Z}$ — killed to $0$" + "\n"
            r"in the tail quotient $\mathbb{Z}^{\mathbb{N}} / \mathbb{Z}^{(\mathbb{N})}$!",
            ha="center", va="center", fontsize=7.7, color=INK)

    # Middle Threshold Wall: i = i_0
    ax.plot([5.25, 5.25], [1.35, 5.55], color=GOLD, lw=3.0, ls="--")
    bThresh = FancyBboxPatch((4.45, 5.02), 1.60, 0.55, boxstyle="round,pad=0.04",
                             facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=1.5)
    ax.add_patch(bThresh)
    ax.text(5.25, 5.30, r"Threshold $i = i_0$" + "\n" + r"$\eta_{i_0}+\beta_{i_0} < \Delta_k$",
            ha="center", va="center", fontsize=7.3, color=INK, fontweight="bold")

    # Right Zone: Asymptotic Germ Corona i >= i_0
    bGerm = FancyBboxPatch((5.60, 1.45), 8.20, 3.55, boxstyle="round,pad=0.08",
                           facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=1.8)
    ax.add_patch(bGerm)
    ax.text(9.70, 4.62, r"Asymptotic Germ Corona $i \geq i_0$   (Scale $\eta_i \to 0^+$ along Cantor Orbit)",
            ha="center", fontsize=9.2, color=GREEN, fontweight="bold")
    ax.text(9.70, 4.25, r"Every magnification $i \geq i_0$ resolves all $p^k$ sheets cleanly and sees the SAME local germ!",
            ha="center", fontsize=7.8, color=INK)

    # Draw 3 resolved stages i_0, i_0+1, i_0+2
    for idx, (sx, slbl) in enumerate([(6.8, "$i = i_0$"), (9.7, "$i = i_0+1$"), (12.6, "$i \\to \\infty$")]):
        sbox = FancyBboxPatch((sx - 1.05, 2.45), 2.10, 1.45, boxstyle="round,pad=0.05",
                              facecolor="#ffffff", edgecolor=GREEN, lw=1.3)
        ax.add_patch(sbox)
        ax.text(sx, 3.65, slbl, ha="center", fontsize=8.2, color=GREEN, fontweight="bold")
        for dx, col in [(-0.55, BLUE), (0.0, GREEN), (0.55, GOLD)]:
            ax.add_patch(Circle((sx + dx, 3.18), 0.20, facecolor=LIGHT_BLUE, edgecolor=col, lw=1.2))
        ax.text(sx, 2.70, r"$\sigma_i = 2$  &  $p^k \mid \sigma_i$", ha="center", fontsize=7.6, color=ACCENT, fontweight="bold")

    ax.text(9.70, 1.90,
            r"Tail invariant $\sigma_{\mathrm{tail}}(\alpha) = [(\sigma_1, \sigma_2, \dots)] = [(2, 2, 2, \dots)] \in \mathbb{Z}^{\mathbb{N}} / \mathbb{Z}^{(\mathbb{N})}$:" + "\n"
            "Not an abstract algebraic artifact — it is the stabilized optical germ of the manifold signature as mesh $\\eta_i \\to 0^+$!",
            ha="center", va="center", fontsize=7.9, color=INK, fontweight="bold")

    # Bottom Synthesis Box
    bBot = FancyBboxPatch((0.4, 0.15), 13.4, 1.02, boxstyle="round,pad=0.06",
                          facecolor="#eee8df", edgecolor=INK, lw=1.3)
    ax.add_patch(bBot)
    ax.text(7.1, 0.66,
            "Why an infinite tail instead of one mesh? At any single finite mesh $\\eta_i > 0$, $K_i = p^{\\ell_i}H$ still blurs points by $\\beta_i > 0$ "
            "(and $\\|u\\|_2 = \\sqrt{|G_i|}$ grows),\nso $E_i^2 - E_i$ is zero ONLY in the germ limit $\\eta_i, \\beta_i \\to 0^+$ — where Higson–Roe / Carlsson–Pedersen corona algebra lives!",
            ha="center", va="center", fontsize=7.8, color=INK)

    fig.suptitle(
        "Geometric Meaning of Tail Invariants — The scale-$0^+$ corona germ along the zooming Cantor-orbit microscope",
        fontsize=12.0, color=INK, fontweight="bold", y=0.96,
    )
    _save(fig, "fig_geometric_tail_microscope")


def main():
    draw_ss1()
    draw_ss2()
    draw_es()
    draw_tail_microscope()


if __name__ == "__main__":
    main()
