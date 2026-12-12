"""Manim Community animation: Part I — Covering Tower, Cantor Slice & Menger Gate.

Scene: CantorSliceLift
Illustrates Proposition 2.1 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb02_covering_tower_cantor_slice.png`):
  1. Tower of unbranched p^k-covers M^N = lim<- E_k over Y = M^N / Z_p.
  2. Assuming Y is 1-LC anywhere, a small loop in U subset V subset Y contracts,
     lifting coherent sections s_1, s_2, s_k, s_infty into a closed Cantor slice
     U x Z_p inside an open Euclidean chart B^N subset R^N subset M^N.
  3. Yang (1960) contradiction: N + 2 = dim_Z(U) <= dim_Z(R^N) = N => contradiction!
  4. Sharpness barrier: Menger universal compactum mu^N (admits free Z_p) vs.
     manifold M^N (local degree-N Poincare duality => Part II Signature).

Render commands:
  Low-res preview:  manim -ql cantor_slice_lift.py CantorSliceLift
  1080p60 final:    manim -qh cantor_slice_lift.py CantorSliceLift

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    PI,
    RIGHT,
    UP,
    Arc,
    Arrow,
    Circle,
    Create,
    DashedVMobject,
    Dot,
    Ellipse,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    Rectangle,
    RoundedRectangle,
    Scene,
    Square,
    Tex,
    VGroup,
    VMobject,
    Write,
)

# Warm seminar whiteboard palette
WB_BG = "#fcfbf7"
GRID_COL = "#ece7dc"
FRAME_COL = "#cbbba0"
INK = "#1e242b"
MUTED = "#555e68"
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


def make_whiteboard_bg() -> VGroup:
    lines = VGroup()
    for x in np.arange(-6.8, 6.9, 0.45):
        lines.add(Line([x, -3.85, 0], [x, 3.85, 0], stroke_color=GRID_COL, stroke_width=0.7))
    for y in np.arange(-3.6, 3.7, 0.45):
        lines.add(Line([-6.95, y, 0], [6.95, y, 0], stroke_color=GRID_COL, stroke_width=0.7))
    frame = RoundedRectangle(
        width=13.8, height=7.65, corner_radius=0.18,
        stroke_color=FRAME_COL, stroke_width=2.5, fill_opacity=0,
    )
    footer = Tex(
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; Part I: Covering Tower \& Cantor Slice}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


def wavy_sheet(x0: float, x1: float, y: float, color: str, width: float = 2.0, amp: float = 0.055) -> VMobject:
    xs = np.linspace(x0, x1, 48)
    pts = [np.array([x, y + amp * np.sin(3.2 * (x - x0)), 0.0]) for x in xs]
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_smoothly(pts)
    return m


def make_menger_face(center: np.ndarray, size: float) -> VGroup:
    """2-level Menger sponge face drawn cleanly with nested squares."""
    grp = VGroup()
    outer = Square(side_length=size, fill_color="#f4d5d5", fill_opacity=0.95, stroke_color=RED, stroke_width=2.2).move_to(center)
    grp.add(outer)
    # Level 1 center hole
    s1 = size / 3.0
    grp.add(Square(side_length=s1, fill_color=WB_BG, fill_opacity=1.0, stroke_color=RED, stroke_width=1.6).move_to(center))
    # Level 2 holes in the 8 surrounding sub-squares
    s2 = size / 9.0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            sub_c = center + np.array([dx * s1, dy * s1, 0.0])
            grp.add(Square(side_length=s2, fill_color=WB_BG, fill_opacity=1.0, stroke_color=RED, stroke_width=1.1).move_to(sub_c))
    return grp


class CantorSliceLift(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Title & Whiteboard Canvas ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{Part I: Covering Tower $M^N = \varprojlim E_k$ \& Cantor Slice $s_\infty$}",
            font_size=42, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"\mbox{If $Y = M^N/\mathbb{Z}_p$ were $1$-LC anywhere, coherent lifts embed $U$ into $\mathbb{R}^N \implies N+2 \le N$!}",
            font_size=22, color=MUTED,
        ).next_to(title, DOWN, buff=0.09)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.35)

        # --- 2. Left Panel: Tower of Unbranched p^k-Covers ---
        left_panel = make_card(6.10, 5.45, TINT_BLUE, BLUE, 2.0).move_to([-3.35, -0.52, 0])
        left_hdr = Tex(
            r"\textbf{A. Tower of Unbranched $p^k$-Covers}",
            font_size=25, color=BLUE,
        ).move_to([-3.35, 1.88, 0])

        levels_spec = [
            (-2.45, r"Y = M^N / \mathbb{Z}_p", r"\text{Base (assume } 1\text{-LC)}", RED, 1),
            (-1.35, r"E_1 = M^N / (p\mathbb{Z}_p)", r"p \text{ sheets}", BLUE, 2),
            (-0.25, r"E_2 = M^N / (p^2\mathbb{Z}_p)", r"p^2 \text{ sheets}", BLUE, 3),
            ( 0.90, r"E_k = M^N / (p^k\mathbb{Z}_p)", r"p^k \text{ free sheets}", BLUE, 4),
        ]
        # Top inverse limit M^N above E_k inside left panel
        # Wait: let's space 5 levels cleanly between y = -2.65 and y = 1.35!
        levels_5 = [
            (-2.55, r"Y = M^N / \mathbb{Z}_p", r"\text{Orbit base (}1\text{-LC?)}", RED, 1),
            (-1.60, r"E_1 = M^N / p\mathbb{Z}_p", r"p \text{ sheets}", BLUE, 2),
            (-0.62, r"E_2 = M^N / p^2\mathbb{Z}_p", r"p^2 \text{ sheets}", BLUE, 3),
            ( 0.36, r"E_k = M^N / p^k\mathbb{Z}_p", r"p^k \text{ sheets}", BLUE, 4),
            ( 1.30, r"M^N = \varprojlim E_k", r"\text{Cantor fiber } \mathbb{Z}_p", GREEN, 5),
        ]

        level_groups = []
        picked_sheets = []
        for ly, lbl_tex, sub_tex, col, n_sh in levels_5:
            grp = VGroup()
            picked = None
            for s_i in range(n_sh):
                off = (s_i - (n_sh - 1) / 2.0) * 0.11
                is_pick = (s_i == n_sh // 2)
                sh = wavy_sheet(-5.95, -3.55, ly + off, RED if is_pick else col, width=2.8 if is_pick else 1.5)
                if not is_pick:
                    sh.set_stroke(opacity=0.60)
                grp.add(sh)
                if is_pick:
                    picked = sh
            lbl = MathTex(lbl_tex, font_size=22, color=col).next_to(np.array([-3.35, ly + 0.10, 0.0]), RIGHT, buff=0.05)
            sub = MathTex(sub_tex, font_size=17, color=MUTED).next_to(np.array([-3.35, ly - 0.16, 0.0]), RIGHT, buff=0.05)
            grp.add(lbl, sub)
            level_groups.append(grp)
            picked_sheets.append(picked)

        # Downward covering arrows on left, upward coherent lift arrows on right of sheets
        down_arrows = VGroup()
        lift_arrows = VGroup()
        arrow_ys = [(-2.55, -1.60, r"p:1", r"s_1"), (-1.60, -0.62, r"p:1", r"s_2"),
                    (-0.62, 0.36, r"p^{k-2}:1", r"s_k"), (0.36, 1.30, r"q_k", r"s_\infty")]
        for y_lo, y_hi, p_txt, s_txt in arrow_ys:
            da = Arrow([-5.70, y_hi - 0.22, 0], [-5.70, y_lo + 0.22, 0], color=BLUE, stroke_width=2.0, tip_length=0.14, buff=0)
            dl = MathTex(p_txt, font_size=15, color=BLUE).next_to(da, LEFT, buff=0.04)
            down_arrows.add(VGroup(da, dl))

            ua = Arrow([-3.75, y_lo + 0.22, 0], [-3.75, y_hi - 0.22, 0], color=GOLD, stroke_width=2.4, tip_length=0.15, buff=0)
            ul = MathTex(s_txt, font_size=18, color=GOLD).next_to(ua, RIGHT, buff=0.05)
            lift_arrows.add(VGroup(ua, ul))

        # Small red loop on base Y that shrinks to a point (1-LC!)
        base_loop = Circle(radius=0.26, stroke_color=RED, stroke_width=3.0, fill_color=TINT_RED, fill_opacity=0.45).move_to([-4.75, -2.55, 0])
        loop_tag = MathTex(r"\gamma \simeq 0", font_size=19, color=RED).next_to(base_loop, UP, buff=0.05)

        self.play(FadeIn(left_panel), FadeIn(left_hdr), FadeIn(level_groups[0]), run_time=0.9)
        self.play(Create(base_loop), Write(loop_tag), run_time=0.7)
        # Shrink loop to a point -> trivial pi_1(U) -> pi_1(V)
        self.play(base_loop.animate.scale(0.12), FadeOut(loop_tag), run_time=0.8)
        self.play(FadeOut(base_loop), run_time=0.25)

        # Rise up the covering tower with coherent golden lift arrows!
        for idx in range(4):
            self.play(
                FadeIn(level_groups[idx + 1], shift=UP * 0.15),
                Create(down_arrows[idx]),
                Create(lift_arrows[idx]),
                run_time=0.72,
            )

        # --- 3. Right Panel: Closed Cantor Slice U x Z_p Inside Euclidean Chart R^N ---
        right_panel = make_card(6.30, 5.45, TINT_GOLD, GOLD, 2.0).move_to([3.35, -0.52, 0])
        right_hdr = Tex(
            r"\textbf{B. Cantor Slice Inside $\mathbb{R}^N \subset M^N$}",
            font_size=25, color=GOLD,
        ).move_to([3.35, 1.88, 0])

        # Open Euclidean chart box B^N subset R^N
        chart_box = make_card(5.55, 2.75, "#ffffff", GREEN, 2.2).move_to([3.35, 0.22, 0])
        chart_hdr = Tex(
            r"\mbox{\textbf{Open Euclidean Chart \;$B^N \subset \mathbb{R}^N \subset M^N$}}",
            font_size=21, color=GREEN,
        ).move_to([3.35, 1.32, 0])

        # 8 Cantor-spaced ellipses representing U x Z_p
        cantor_ys = [-0.88, -0.72, -0.46, -0.30, 0.16, 0.32, 0.58, 0.74]
        cantor_ellipses = VGroup()
        slice_ellipse = None
        for idx_c, cy in enumerate(cantor_ys):
            is_s = (idx_c == 4)
            el = Ellipse(
                width=3.80, height=0.26,
                stroke_color=RED if is_s else BLUE,
                stroke_width=2.6 if is_s else 1.1,
                fill_color=TINT_RED if is_s else TINT_BLUE,
                fill_opacity=0.95 if is_s else 0.45,
            ).move_to([3.05, cy, 0])
            cantor_ellipses.add(el)
            if is_s:
                slice_ellipse = el

        slice_lbl = MathTex(r"s_\infty(U) \cong U \times \{0\}", font_size=20, color=RED).move_to([3.05, 0.16, 0])
        fiber_lbl = Tex(r"$\mathbb{Z}_p$\\fiber", font_size=19, color=BLUE).move_to([5.48, -0.06, 0])

        # Patch U subset V in Y below chart + green embedding arrow
        patch_box = make_card(4.20, 0.92, "#ffffff", RED, 1.8).move_to([3.35, -2.02, 0])
        patch_txt = MathTex(r"U \subset V \subset Y \quad (\pi_1(U) \to \pi_1(V) \text{ trivial})", font_size=20, color=RED).move_to([3.35, -2.02, 0])
        emb_arrow = Arrow([3.35, -1.54, 0], [3.35, -1.16, 0], color=GREEN, stroke_width=3.0, tip_length=0.16, buff=0)
        emb_lbl = MathTex(r"s_\infty \text{ embeds!}", font_size=19, color=GREEN).next_to(emb_arrow, RIGHT, buff=0.10)

        # Yang (1960) contradiction strip at bottom of Panel B
        yang_box = make_card(5.55, 0.56, TINT_RED, RED, 2.0).move_to([3.35, -2.84, 0])
        yang_eq = MathTex(
            r"\text{Yang (1960): } N+2 = \dim_{\mathbb{Z}}(U) \le \dim_{\mathbb{Z}}(\mathbb{R}^N) = N \;\Longrightarrow\; \bot!",
            font_size=19, color=RED,
        ).move_to([3.35, -2.84, 0])

        self.play(
            FadeIn(right_panel), FadeIn(right_hdr),
            FadeIn(patch_box), Write(patch_txt),
            run_time=0.9,
        )
        self.play(
            Create(emb_arrow), Write(emb_lbl),
            FadeIn(chart_box), FadeIn(chart_hdr),
            LaggedStart(*[FadeIn(e, scale=0.85) for e in cantor_ellipses], lag_ratio=0.06),
            Write(slice_lbl), FadeIn(fiber_lbl),
            run_time=1.4,
        )
        self.play(
            FadeIn(yang_box, scale=0.92), Write(yang_eq),
            Indicate(slice_ellipse, color=GOLD, scale_factor=1.06),
            run_time=1.1,
        )
        self.wait(1.3)

        # --- 4. Epilogue: Menger mu^N Sharpness Wall vs. Manifold Poincare Duality ---
        part1_all = VGroup(
            left_panel, left_hdr, *level_groups, down_arrows, lift_arrows,
            right_panel, right_hdr, chart_box, chart_hdr, cantor_ellipses,
            slice_lbl, fiber_lbl, patch_box, patch_txt, emb_arrow, emb_lbl,
            yang_box, yang_eq,
        )
        self.play(FadeOut(part1_all), run_time=0.7)

        m_card = make_card(5.65, 3.85, TINT_RED, RED, 2.3).move_to([-3.35, 0.05, 0])
        m_hdr = Tex(r"\textbf{Menger Compactum $\mu^N$ ($N \ge 6$)}", font_size=26, color=RED).move_to([-3.35, 1.56, 0])
        m_face = make_menger_face(np.array([-3.35, 0.05, 0.0]), 1.65)
        m_foot = Tex(
            r"\mbox{$LC^{N-1}$, $\dim_{\mathbb{Z}}=N$ — \textbf{ADMITS} free $\mathbb{Z}_p$!}",
            font_size=20, color=INK,
        ).move_to([-3.35, -1.35, 0])

        p_card = make_card(5.65, 3.85, TINT_GREEN, GREEN, 2.3).move_to([3.35, 0.05, 0])
        p_hdr = Tex(r"\textbf{Topological Manifold $M^N$}", font_size=26, color=GREEN).move_to([3.35, 1.56, 0])
        p_ball = Circle(radius=1.02, fill_color="#ffffff", fill_opacity=0.95, stroke_color=GREEN, stroke_width=2.6).move_to([3.35, 0.05, 0])
        p_eq = MathTex(r"H_N(M, M\setminus\{x\}) \cong \mathbb{Z}", font_size=18, color=GREEN).move_to([3.35, 0.05, 0])
        p_foot = Tex(
            r"\mbox{Local degree-$N$ \textbf{Poincar\'e duality} $\implies$ Signature!}",
            font_size=20, color=INK,
        ).move_to([3.35, -1.35, 0])

        vs_txt = Tex(r"\textbf{vs.}", font_size=30, color=PURPLE).move_to([0.0, 0.05, 0])

        verdict_bar = make_card(12.35, 1.05, TINT_PURPLE, PURPLE, 2.2).move_to([0.0, -2.55, 0])
        verdict_txt = Tex(
            r"\mbox{\textbf{Part I Verdict:} $Y$ is nowhere $1$-LC, so Part II exports $C_{p^k}$-covers onto smooth $L^{2M-1}(p^k)$!}",
            font_size=22, color=PURPLE,
        ).move_to([0.0, -2.55, 0])

        self.play(
            FadeIn(m_card), FadeIn(m_hdr), FadeIn(m_face, scale=0.85), FadeIn(m_foot),
            FadeIn(vs_txt),
            FadeIn(p_card), FadeIn(p_hdr), Create(p_ball), Write(p_eq), FadeIn(p_foot),
            run_time=1.3,
        )
        self.play(FadeIn(verdict_bar), Write(verdict_txt), run_time=1.0)
        self.wait(2.2)
