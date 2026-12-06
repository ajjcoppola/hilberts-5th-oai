#!/usr/bin/env python3
"""Copy shared geometric figures and render 4 widescreen presentation charts.

Outputs under presentations/shared-figures/:
  - Copies of pardon_blend/fig1..7.png and free_rn_spectral/fig1..3.png
  - chart1_results_status_map.{png,svg}
  - chart2_hm1_to_hm6_landscape.{png,svg}
  - chart3_binghamton_to_2026_timeline.{png,svg}
  - chart4_lean_tier_architecture.{png,svg}

AI-assisted / AI-generated with Cursor (Grok, Anthropic, OpenAI models).
Direction: Alan J. Coppola.
"""

from __future__ import annotations

import shutil
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT / "presentations" / "shared-figures"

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
    ax.axis("off")


def _save(fig, stem: str):
    SHARED.mkdir(parents=True, exist_ok=True)
    png = SHARED / f"{stem}.png"
    svg = SHARED / f"{stem}.svg"
    fig.savefig(png, dpi=180, facecolor=BG, bbox_inches="tight")
    fig.savefig(svg, facecolor=BG, bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {png}")


def copy_existing_figures():
    SHARED.mkdir(parents=True, exist_ok=True)
    for src in sorted((ROOT / "docs" / "figures" / "pardon_blend").glob("*.png")):
        shutil.copy2(src, SHARED / f"pb_{src.name}")
    for src in sorted((ROOT / "docs" / "figures" / "free_rn_spectral").glob("*.png")):
        shutil.copy2(src, SHARED / f"rn_{src.name}")
    for src in sorted((ROOT / "docs" / "figures").glob("*.png")):
        shutil.copy2(src, SHARED / f"blog_{src.name}")


# ---------------------------------------------------------------------------
# Chart 1 — Program Scoreboard: Unconditional (U1-U9), Relative (R1-R3), Open (O1-O2)
# ---------------------------------------------------------------------------

def draw_chart1():
    fig, ax = plt.subplots(figsize=(13.6, 6.4), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)

    # Column 1: Unconditional (U1-U9)
    bU = FancyBboxPatch((0.25, 0.35), 6.2, 5.9, boxstyle="round,pad=0.10",
                        facecolor=LIGHT_GREEN, edgecolor=GREEN, lw=2.0)
    ax.add_patch(bU)
    ax.text(3.35, 5.88, "UNCONDITIONAL THEOREMS (U1–U9)", ha="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(3.35, 5.50, "(Zero dependence on 2026 preprints; verified by scripts & Lean)", ha="center", fontsize=8.0, color=MUTED)
    u_items = [
        r"U1. Nowhere-$1$-LC: $\mathbb{R}^N/\mathbb{Z}_p$ fails $1$-LC at every point (vs Walsh T1)",
        r"U2. Pardon Urysohn shells ($N\geq 3$) + smooth $4$-manifold $\Sigma^4$ trap",
        r"U3. Multi-mode Fourier–Haar lens map $\mathcal{F}_k : Z^+ \to B^n \times S^{2M-1}$",
        r"U4. Single-lens $p^k \mid \sigma$ & Čech–MV spectral sequence nilpotence",
        r"U5. Karoubi-free reflection & explicit $4\times 2$ free-module Lagrangian $\iota$",
        r"U6. Haar cohomotopy surjectivity & Serre odd-sphere nerve engine",
        r"U7. Cut-first transversality trap vs Edwards–Kirby (1971) isotopies",
        r"U8. Borel single-point escape, $S^3\times\mathbb{R}^{N-3}$ gate, & McAuley (2001) break",
        r"U9. HM-1/HM-2 counterexamples, Quinn $I(X)$ gap, & simplicial no-go",
    ]
    for idx, line in enumerate(u_items):
        ax.text(0.46, 5.02 - idx * 0.50, line, fontsize=8.0, color=INK, va="center")

    # Column 2 Top: Relative Exclusion (R1-R3)
    bR = FancyBboxPatch((6.75, 3.25), 6.95, 3.0, boxstyle="round,pad=0.10",
                        facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=2.0)
    ax.add_patch(bR)
    ax.text(10.22, 5.88, "RELATIVE EXCLUSION THEOREMS (R1–R3)", ha="center", fontsize=11, color=BLUE, fontweight="bold")
    ax.text(10.22, 5.50, "(Conditional on named 2026 manifold / carrier-tail engines)", ha="center", fontsize=8.0, color=MUTED)
    r_items = [
        r"R1. Polyhedral $L$-hm (HM-3) & resolvable ENR $\mathbb{Z}$-hm (HM-4): excluded",
        "R2. Nowhere-Euclidean BFMW ENR $\\mathbb{Z}$-hm (HM-5, all $I(X)\\neq 0$): excluded\n"
        "    via ENR retract summand or single-lens $p^k \\mid 2 I(X)$",
        "R3. Free $\\mathbb{Z}_p$ on $\\mathbb{R}^N$ ($N\\geq 6$): excluded for ALL primes (incl. $p=2$, $4\\nmid 2$)\n"
        "    using Karoubi-free $\\iota$ + Čech–MV spectral sequence",
    ]
    y_r = [4.98, 4.35, 3.65]
    for y_pos, line in zip(y_r, r_items):
        ax.text(7.00, y_pos, line, fontsize=8.0, color=INK, va="center")

    # Column 2 Bottom: Open Co-Author Frontiers (O1-O2)
    bO = FancyBboxPatch((6.75, 0.35), 6.95, 2.6, boxstyle="round,pad=0.10",
                        facecolor=LIGHT_GOLD, edgecolor=GOLD, lw=2.0)
    ax.add_patch(bO)
    ax.text(10.22, 2.60, "OPEN FRONTIERS FOR CO-AUTHORS (O1–O2)", ha="center", fontsize=11, color=ACCENT, fontweight="bold")
    ax.text(7.00, 1.88,
            "O1. Class HM-6 ($\\dim_{\\mathbb{Z}} X = n < \\infty$, $\\dim X = \\infty$):\n"
            "    Continuous $clc_{\\mathbb{Z}}$ Poincaré glue on Borel-join Edwards–Walsh tower\n"
            "    (finite-stage gates G0–G4 & Lean DranishnikovHM6 already PASS).",
            fontsize=8.0, color=INK, va="center")
    ax.text(7.00, 0.90,
            "O2. Pure Geometric Surgery in $\\mathbb{R}^N \\times \\mathbb{CP}^4$ ($\\dim \\geq 14$):\n"
            "    Convert Edwards–Kirby ambient isotopies directly into topological\n"
            "    bordisms over $L^{2M-1}(p^k)$, removing rational chain-tail extraction.",
            fontsize=8.0, color=INK, va="center")

    ax.text(7.0, 6.62, "Program Scoreboard — Actual Results, Proof Status, and Open Collaborations",
            ha="center", fontsize=13, color=INK, fontweight="bold")
    _save(fig, "chart1_results_status_map")


# ---------------------------------------------------------------------------
# Chart 2 — Homology & Cohomology Manifold Landscape (HM-1 through HM-6)
# ---------------------------------------------------------------------------

def draw_chart2():
    fig, ax = plt.subplots(figsize=(13.6, 6.2), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.8)

    rows = [
        ("HM-1", r"Non-$clc_{\mathbb{Z}}$ $\mathbb{Q}$-cohomology manifolds", "COUNTEREXAMPLE EXISTS", r"Cantor $\mathbb{Z}_p$-fibers are $\mathbb{Q}$-acyclic (Coppola transfer)", LIGHT_ACCENT, ACCENT),
        ("HM-2", r"Shrinking-necklace / junction $\mathbb{Z}$-hm", "COUNTEREXAMPLE EXISTS", r"Bouquet of lens spheres $S^{2m-1}/C_{p^i}$; Newman fails at $x_\infty$", LIGHT_ACCENT, ACCENT),
        ("HM-3", r"Connected polyhedral $L$-hm", "EXCLUDED (Relative R1)", r"Dense invariant manifold stratum $X - |K^{(n-2)}|$", LIGHT_BLUE, BLUE),
        ("HM-4", r"Resolvable ENR $\mathbb{Z}$-hm ($I(X) = 1$)", "EXCLUDED (Relative R1)", r"Daverman + Edwards–Quinn: $X \times \mathbb{R}^2$ is a manifold!", LIGHT_BLUE, BLUE),
        ("HM-5", r"BFMW nowhere-Euclidean ENR ($I\neq 1$)", r"SINGLE-$p$ FAILS; $p^k$ WINS (R2)", r"$I(X)=9, p=3$ breaks $p\mid\sigma$; single-lens $p^k$ kills all $I\neq 0$", LIGHT_GREEN, GREEN),
        ("HM-6", r"Non-ENR $\mathbb{Z}$-cm ($\dim_{\mathbb{Z}}=n, \dim=\infty$)", "OPEN FRONTIER (O1)", r"Escapes ENR & Euler no-go; Borel-join EW gates G0–G4 PASS; $clc_{\mathbb{Z}}$ glue open", LIGHT_GOLD, GOLD),
    ]

    ax.text(7.0, 6.38, "The Six-Class Generalized Manifold Landscape (HM-1 through HM-6)",
            ha="center", fontsize=13, color=INK, fontweight="bold")

    for idx, (code, desc, verdict, mech, fc, ec) in enumerate(rows):
        y = 5.25 - idx * 0.92
        box = FancyBboxPatch((0.3, y), 13.4, 0.74, boxstyle="round,pad=0.05",
                             facecolor=fc, edgecolor=ec, lw=1.6)
        ax.add_patch(box)
        ax.text(0.55, y + 0.37, code, fontsize=10.5, color=ec, fontweight="bold", va="center")
        ax.text(1.75, y + 0.37, desc, fontsize=8.6, color=INK, fontweight="bold", va="center")
        ax.text(5.85, y + 0.37, verdict, fontsize=8.4, color=ec, fontweight="bold", va="center")
        ax.text(8.95, y + 0.37, mech, fontsize=7.9, color=INK, va="center")

    _save(fig, "chart2_hm1_to_hm6_landscape")


# ---------------------------------------------------------------------------
# Chart 3 — Historical & Conceptual Lineage (1931 -> Binghamton -> 2013 -> 2026)
# ---------------------------------------------------------------------------

def draw_chart3():
    fig, ax = plt.subplots(figsize=(13.8, 5.8), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.0)

    stages = [
        (0.3, "1931–1961\nClassical Base", LIGHT_BLUE, BLUE,
         "• Newman (1931): periodic\n  chart rigidity\n• Gleason–MZ–Yamabe:\n  reduces to $\\mathbb{Z}_p$\n• Yang (1960): $\\dim_{\\mathbb{Z}} = N+2$"),
        (3.05, "1973–1981\nSUNY Binghamton", LIGHT_GOLD, GOLD,
         "• Walsh ('73/'76): light-open\n  Cantor maps & $1$-LC\n• Fintushel ('75/'77): forms\n  from orbit Gysin bundles\n• Coppola ('80): $\\mathbb{Z}_p$ transfer\n  & spectral sequences"),
        (5.80, "1968–2013\nGeom. Topology", "#eee8df", MUTED,
         "• Siebenmann ('68): $\\mathbb{R}^N$\n• Edwards–Kirby ('71):\n  $\\mathrm{Homeo}(\\mathbb{R}^N)$ isotopies\n• Pardon (2013): 3D proof\n  via minimal $F^2$ + Nielsen"),
        (8.55, "Sept–Oct 2026\nSignature Preprints", LIGHT_ACCENT, ACCENT,
         "• OpenAI (Sept 23): sheaf\n  Witt $E_d(S^d)$, $4/p^k$ vs $2^{e_d}$\n• Dabrowski (Oct 8): Karoubi\n  corner $L_4$ tail, $1\\in p\\mathbb{Z}$\n• Heavy algebra, opaque crux"),
        (11.30, "Dec 2026\nOur Synthesis", LIGHT_GREEN, GREEN,
         "• 4D $\\Sigma^4$ fixed-pt trap\n• Fourier–Haar lens map $\\mathcal{F}_k$\n• Single-lens $p^k$ & Čech SS\n• Karoubi-free $4\\times 2$ $\\iota$\n• Nowhere-$1$-LC on $\\mathbb{R}^N/\\mathbb{Z}_p$"),
    ]

    ax.text(7.0, 5.55, "Conceptual Lineage: From Classical & Binghamton Orbit Topology to the 2026 Geometric Crux",
            ha="center", fontsize=12.4, color=INK, fontweight="bold")

    for idx, (x0, title, fc, ec, body) in enumerate(stages):
        box = FancyBboxPatch((x0, 0.55), 2.42, 4.45, boxstyle="round,pad=0.08",
                             facecolor=fc, edgecolor=ec, lw=1.7)
        ax.add_patch(box)
        ax.text(x0 + 1.21, 4.55, title, ha="center", va="center", fontsize=9.2, color=ec, fontweight="bold")
        ax.text(x0 + 0.14, 2.35, body, ha="left", va="center", fontsize=7.6, color=INK)
        if idx < len(stages) - 1:
            ax.annotate("", xy=(x0 + 2.72, 2.75), xytext=(x0 + 2.45, 2.75),
                        arrowprops=dict(arrowstyle="->", color=INK, lw=1.8))

    _save(fig, "chart3_binghamton_to_2026_timeline")


# ---------------------------------------------------------------------------
# Chart 4 — Lean 4 Validation Roadmap (lean/CoppolaHS v2)
# ---------------------------------------------------------------------------

def draw_chart4():
    fig, ax = plt.subplots(figsize=(13.6, 6.0), facecolor=BG)
    _style(ax)
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.4)

    ax.text(7.0, 5.95, "Lean 4 Formal Validation Architecture (lean/CoppolaHS v2 — Zero Custom Axioms Gate)",
            ha="center", fontsize=12.4, color=INK, fontweight="bold")

    tiers = [
        ("Compiled Baseline (LIVE)", LIGHT_GREEN, GREEN,
         "CyclotomicTower.lean  |  QuinnIndex.lean  |  PadicExclusionENR.lean  |  DranishnikovHM6.lean   [lake build SUCCESS]"),
        (r"Tier 1: Algebra & $4\times 2$ $\iota$", LIGHT_BLUE, BLUE,
         r"SingleLensDivisibility.lean (Thm U4)  +  KaroubiFreeLagrangian.lean (Thm U5)  +  SpectralFiltrationNilpotence.lean (~350 LOC)"),
        ("Tier 2: Cyclotomic 4D Defect", LIGHT_BLUE, BLUE,
         r"FourManifoldCounterexample.lean — exact proof in $\mathbb{Q}(\zeta_p)$ that Atiyah–Singer defect sum $= 1$ on $\Sigma^4$ (~120 LOC)"),
        ("Tier 3: Haar & Covering Top.", LIGHT_GOLD, GOLD,
         r"FourierHaarLensMap.lean (Mathlib haarMeasure)  +  WalshNowhere1LC.lean ($\lim_k U \times C_{p^k}$ closed slice) (~400 LOC)"),
        ("Tier 4 & 5: Shells + Gate", LIGHT_ACCENT, ACCENT,
         "FreeRnExclusionShell.lean + check_lean_axioms.sh (#print axioms = propext, Classical.choice, Quot.sound) + optional HSFormal Karoubi removal"),
    ]

    for idx, (label, fc, ec, detail) in enumerate(tiers):
        y = 4.75 - idx * 0.98
        box = FancyBboxPatch((0.35, y), 13.3, 0.78, boxstyle="round,pad=0.06",
                             facecolor=fc, edgecolor=ec, lw=1.6)
        ax.add_patch(box)
        ax.text(0.60, y + 0.39, label, fontsize=8.9, color=ec, fontweight="bold", va="center")
        ax.text(4.35, y + 0.39, detail, fontsize=7.8, color=INK, va="center")

    _save(fig, "chart4_lean_tier_architecture")


def main():
    copy_existing_figures()
    draw_chart1()
    draw_chart2()
    draw_chart3()
    draw_chart4()


if __name__ == "__main__":
    main()
