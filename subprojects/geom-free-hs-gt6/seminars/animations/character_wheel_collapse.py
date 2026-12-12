"""Manim Community animation: The 3-Line Q_i-Subcover Fourier Miracle.

Scene: CharacterWheelCollapse
Illustrates Theorem 6.1 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb07_three_line_qi_fourier_collision.png`):
  1. C_9 -> C_3 (p=3, a_i=2, k=1): 9 characters grouped into 3 colored
     triangles collapsing 3-to-1 onto Q_i-hat => sigma in 3Z.
  2. C_8 -> C_2 (p=2, a_i=3, k=2): 8 characters grouped into 2 squares
     collapsing 4-to-1 onto Q_i-hat => sigma in 4Z (fixes p=2 parity!).
  3. Head-on collision with persistent sigma_i = +2: p | 2 (odd p) and 4 | 2 (p=2) => contradiction!

Render commands:
  Low-res preview:  manim -ql character_wheel_collapse.py CharacterWheelCollapse
  1080p60 final:    manim -qh character_wheel_collapse.py CharacterWheelCollapse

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
    Arrow,
    Circle,
    Create,
    DashedLine,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    ReplacementTransform,
    RoundedRectangle,
    Scene,
    Tex,
    Text,
    VGroup,
    Write,
)

# Warm seminar whiteboard palette (matches draw_seminar_whiteboards.py)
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
    """Subtle seminar whiteboard grid + warm rounded outer border."""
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
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; 3-Line $Q_i$-Subcover Fourier Proof}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


class CharacterWheelCollapse(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Whiteboard canvas & Title ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{The 3-Line $Q_i$-Subcover Fourier Miracle}",
            font_size=46, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"Replacing cyclotomic polynomials \& Gauss's lemma by character restriction",
            font_size=26, color=MUTED,
        ).next_to(title, DOWN, buff=0.10)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.4)

        # --- 2. Setup Case 1: p=3, k=1 (C_9 -> C_3) on Left, 3-Line Proof on Right ---
        left_center = np.array([-4.55, -0.45, 0.0])
        q_center = np.array([-0.90, -0.45, 0.0])
        r_big = 1.52
        r_small = 0.58

        case1_tag = Tex(
            r"\textbf{Example 1:} \;$p = 3,\; k = 1$ \;($G_i = C_9,\; Q_i = C_3$)",
            font_size=28, color=PURPLE,
        ).move_to([-3.35, 1.98, 0.0])

        big_circle = Circle(
            radius=r_big, stroke_color=PURPLE, stroke_width=2.6,
            fill_color="#ffffff", fill_opacity=0.88,
        ).move_to(left_center)
        big_label = MathTex(r"\widehat{G_i} = \widehat{C_9}", font_size=27, color=INK).move_to(left_center + UP * 0.16)
        big_sub = Tex(r"9 characters", font_size=22, color=MUTED).move_to(left_center + DOWN * 0.24)

        fiber_cols = [BLUE, GREEN, RED]
        nodes_9 = VGroup()
        node_positions_9 = []
        for j in range(9):
            ang = PI / 2 - j * (2 * PI / 9)
            pos = left_center + np.array([r_big * np.cos(ang), r_big * np.sin(ang), 0.0])
            node_positions_9.append(pos)
            col = fiber_cols[j % 3]
            dot = Circle(radius=0.23, fill_color=col, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=2.0).move_to(pos)
            lbl = MathTex(rf"\chi_{{{j}}}", font_size=20, color="#ffffff").move_to(pos)
            nodes_9.add(VGroup(dot, lbl))

        # Dashed triangles linking each 3-element fiber
        triangles_9 = VGroup()
        for f_idx in range(3):
            pts = [node_positions_9[f_idx + 3 * c] for c in range(3)]
            col = fiber_cols[f_idx]
            tri = VGroup(
                DashedLine(pts[0], pts[1], stroke_color=col, stroke_width=1.8, dash_length=0.09),
                DashedLine(pts[1], pts[2], stroke_color=col, stroke_width=1.8, dash_length=0.09),
                DashedLine(pts[2], pts[0], stroke_color=col, stroke_width=1.8, dash_length=0.09),
            )
            triangles_9.add(tri)

        # Target circle Q_i-hat (C_3) with generous arrow gap
        proj_arrow = Arrow(
            left_center + RIGHT * (r_big + 0.34),
            q_center + LEFT * (r_small + 0.26),
            buff=0.04, color=PURPLE, stroke_width=3.2, max_tip_length_to_length_ratio=0.22,
        )
        proj_lbl = Tex(r"\textbf{3-to-1}", font_size=24, color=PURPLE).next_to(proj_arrow, UP, buff=0.10)

        small_circle = Circle(
            radius=r_small, stroke_color=PURPLE, stroke_width=2.4,
            fill_color="#ffffff", fill_opacity=0.88,
        ).move_to(q_center)
        small_label = MathTex(r"\widehat{Q_i}", font_size=26, color=PURPLE).move_to(q_center)
        q_positions_3 = []
        nodes_3 = VGroup()
        for j in range(3):
            ang = PI / 2 - j * (2 * PI / 3)
            pos = q_center + np.array([r_small * np.cos(ang), r_small * np.sin(ang), 0.0])
            q_positions_3.append(pos)
            dot = Circle(radius=0.17, fill_color=fiber_cols[j], fill_opacity=1.0, stroke_color="#ffffff", stroke_width=1.8).move_to(pos)
            nodes_3.add(dot)

        self.play(
            FadeIn(case1_tag),
            Create(big_circle),
            Write(big_label),
            FadeIn(big_sub),
            LaggedStart(*[FadeIn(n, scale=0.6) for n in nodes_9], lag_ratio=0.05),
            run_time=1.4,
        )

        # --- 3. Right Side: 3-Line Proof Cards (cleanly separated from x = -0.15) ---
        rx = 3.55
        cw = 6.00
        card1 = make_card(cw, 1.40, TINT_GREEN, GREEN).move_to([rx, 1.44, 0])
        c1_hdr = Tex(
            r"\textbf{Line 1 — Sheet-Peeling Kills Off-$Q_i$ Traces}",
            font_size=22, color=GREEN,
        ).move_to([rx, 1.88, 0])
        c1_eq = MathTex(
            r"\mathrm{Sign}_{G_i}(g) = 0 \;\; (\forall\, g \notin Q_i), \qquad m_j \in \mathbb{Z}",
            font_size=25, color=INK,
        ).move_to([rx, 1.24, 0])

        card2 = make_card(cw, 1.76, TINT_BLUE, BLUE).move_to([rx, -0.34, 0])
        c2_hdr = Tex(
            r"\textbf{Line 2 — Fourier Sum Depends Only on $\chi_j|_{Q_i}$}",
            font_size=22, color=BLUE,
        ).move_to([rx, 0.28, 0])
        c2_eq = MathTex(
            r"m_j = \frac{1}{|G_i|} \sum_{g \in Q_i} \mathrm{Sign}_{G_i}(g)\,\overline{\chi_j(g)}",
            font_size=25, color=INK,
        ).move_to([rx, -0.34, 0])
        c2_sub = MathTex(
            r"\implies m_0 = m_3 = m_6,\;\; m_1 = m_4 = m_7,\;\; m_2 = m_5 = m_8",
            font_size=20, color=BLUE,
        ).move_to([rx, -0.96, 0])

        card3 = make_card(cw, 1.40, TINT_RED, RED).move_to([rx, -2.14, 0])
        c3_hdr = Tex(
            r"\textbf{Line 3 — Sum All Characters $\to$ Divisible by $3$!}",
            font_size=22, color=RED,
        ).move_to([rx, -1.68, 0])
        c3_eq = MathTex(
            r"\sigma = \sum_{j=0}^{8} m_j = 3\,(m_0 + m_1 + m_2) \in 3\mathbb{Z}",
            font_size=25, color=RED,
        ).move_to([rx, -2.30, 0])

        self.play(FadeIn(card1), FadeIn(c1_hdr), Write(c1_eq), run_time=1.0)
        self.wait(0.4)
        self.play(FadeIn(card2), FadeIn(c2_hdr), Write(c2_eq), run_time=1.1)

        # Draw triangles + target circle Q_i-hat + animate 3-to-1 fiber collapse!
        self.play(
            Create(triangles_9),
            Create(proj_arrow),
            FadeIn(proj_lbl),
            Create(small_circle),
            Write(small_label),
            FadeIn(nodes_3),
            run_time=1.2,
        )

        # Ghost clones of all 9 nodes glide cleanly onto their 3 target Q_i dots
        ghosts_9 = nodes_9.copy()
        collapse_anims = [
            ghosts_9[j].animate.scale(0.72).move_to(q_positions_3[j % 3]).set_opacity(0.0)
            for j in range(9)
        ]

        self.add(ghosts_9)
        self.play(
            LaggedStart(*collapse_anims, lag_ratio=0.05),
            Write(c2_sub),
            run_time=1.9,
        )
        self.remove(ghosts_9)

        # Pulse target dots & reveal Line 3
        self.play(
            *[Indicate(d, color=GOLD, scale_factor=1.35) for d in nodes_3],
            FadeIn(card3),
            FadeIn(c3_hdr),
            Write(c3_eq),
            run_time=1.2,
        )
        self.wait(1.6)

        # --- 4. Morph smoothly into Case 2: Even prime p=2, k=2 (C_8 -> C_2, 4-to-1!) ---
        case2_tag = Tex(
            r"\textbf{Even $p = 2$ Fix:} \;$k = 2$ \;($G_i = C_8,\; Q_i = C_2$)",
            font_size=28, color=GOLD,
        ).move_to([-3.35, 1.98, 0.0])

        big_label_8 = MathTex(r"\widehat{G_i} = \widehat{C_8}", font_size=27, color=INK).move_to(left_center + UP * 0.16)
        big_sub_8 = Tex(r"8 characters", font_size=22, color=MUTED).move_to(left_center + DOWN * 0.24)

        nodes_8 = VGroup()
        node_positions_8 = []
        cols_2 = [BLUE, RED]
        for j in range(8):
            ang = PI / 2 - j * (2 * PI / 8)
            pos = left_center + np.array([r_big * np.cos(ang), r_big * np.sin(ang), 0.0])
            node_positions_8.append(pos)
            col = cols_2[j % 2]
            dot = Circle(radius=0.23, fill_color=col, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=2.0).move_to(pos)
            lbl = MathTex(rf"\chi_{{{j}}}", font_size=20, color="#ffffff").move_to(pos)
            nodes_8.add(VGroup(dot, lbl))

        squares_8 = VGroup()
        for f_idx in range(2):
            pts = [node_positions_8[f_idx + 2 * c] for c in range(4)]
            col = cols_2[f_idx]
            sq = VGroup(*[
                DashedLine(pts[m], pts[(m + 1) % 4], stroke_color=col, stroke_width=2.0, dash_length=0.09)
                for m in range(4)
            ])
            squares_8.add(sq)

        proj_lbl_4 = Tex(r"\textbf{4-to-1}", font_size=24, color=GOLD).next_to(proj_arrow, UP, buff=0.10)
        q_positions_2 = [q_center + UP * r_small, q_center + DOWN * r_small]
        nodes_2 = VGroup(
            Circle(radius=0.19, fill_color=BLUE, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=1.8).move_to(q_positions_2[0]),
            Circle(radius=0.19, fill_color=RED, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=1.8).move_to(q_positions_2[1]),
        )

        c2_sub_8 = MathTex(
            r"\implies m_0=m_2=m_4=m_6,\quad m_1=m_3=m_5=m_7",
            font_size=20, color=BLUE,
        ).move_to([rx, -0.96, 0])
        c3_hdr_8 = Tex(
            r"\textbf{Line 3 — Sum All 8 Characters $\to$ Divisible by $4$!}",
            font_size=22, color=RED,
        ).move_to([rx, -1.68, 0])
        c3_eq_8 = MathTex(
            r"\sigma = \sum_{j=0}^{7} m_j = 4\,(m_0 + m_1) \in 4\mathbb{Z}",
            font_size=25, color=RED,
        ).move_to([rx, -2.30, 0])

        self.play(
            ReplacementTransform(case1_tag, case2_tag),
            ReplacementTransform(big_label, big_label_8),
            ReplacementTransform(big_sub, big_sub_8),
            FadeOut(triangles_9),
            ReplacementTransform(nodes_9, nodes_8),
            ReplacementTransform(proj_lbl, proj_lbl_4),
            ReplacementTransform(nodes_3, nodes_2),
            ReplacementTransform(c2_sub, c2_sub_8),
            ReplacementTransform(c3_hdr, c3_hdr_8),
            ReplacementTransform(c3_eq, c3_eq_8),
            run_time=1.3,
        )
        self.play(Create(squares_8), run_time=0.8)

        # Animate 4-to-1 collapse onto C_2-hat!
        ghosts_8 = nodes_8.copy()
        collapse_8 = [
            ghosts_8[j].animate.scale(0.72).move_to(q_positions_2[j % 2]).set_opacity(0.0)
            for j in range(8)
        ]
        self.add(ghosts_8)
        self.play(LaggedStart(*collapse_8, lag_ratio=0.05), run_time=1.8)
        self.remove(ghosts_8)
        self.play(*[Indicate(d, color=GOLD, scale_factor=1.35) for d in nodes_2], run_time=0.9)
        self.wait(1.5)

        # --- 5. Grand Climax: Head-On Collision in Z (sigma_i = +2 vs p^k | sigma_i) ---
        scene_body = VGroup(
            case2_tag, big_circle, big_label_8, big_sub_8, nodes_8, squares_8,
            proj_arrow, proj_lbl_4, small_circle, small_label, nodes_2,
            card1, c1_hdr, c1_eq, card2, c2_hdr, c2_eq, c2_sub_8,
            card3, c3_hdr_8, c3_eq_8,
        )
        self.play(FadeOut(scene_body), run_time=0.7)

        left_box = make_card(5.3, 2.35, TINT_GREEN, GREEN, 2.5).move_to([-3.40, 0.72, 0])
        lb_title = Tex(r"\textbf{Macroscopic Persistent Class}", font_size=30, color=GREEN).move_to([-3.40, 1.46, 0])
        lb_sub = Tex(r"Degree-1 $F_0$ $+$ 3-Cylinder Reflection $\iota$", font_size=22, color=MUTED).move_to([-3.40, 0.96, 0])
        lb_eq = MathTex(r"\sigma(V_i, b_i) = +2", font_size=40, color=GREEN).move_to([-3.40, 0.16, 0])

        right_box = make_card(5.3, 2.35, TINT_BLUE, BLUE, 2.5).move_to([3.40, 0.72, 0])
        rb_title = Tex(r"\textbf{Microscopic $Q_i$-Fiber Track}", font_size=30, color=BLUE).move_to([3.40, 1.46, 0])
        rb_sub = Tex(r"3-Line $Q_i$-Subcover Fourier Restriction", font_size=22, color=MUTED).move_to([3.40, 0.96, 0])
        rb_eq = MathTex(r"p^k \mid \sigma(V_i, b_i)", font_size=40, color=BLUE).move_to([3.40, 0.16, 0])

        clash_box = make_card(10.8, 2.15, TINT_RED, RED, 3.0).move_to([0.0, -1.90, 0])
        cl_title = Tex(
            r"\textbf{Head-On Collision at Any Resolved Stage \;$i \ge \max(i_0, k)$}",
            font_size=31, color=RED,
        ).move_to([0.0, -1.22, 0])
        cl_eq1 = MathTex(
            r"\text{Odd prime } p \ge 3 \;(k=1):\quad p \mid 2 \;\Longrightarrow\; \bot",
            font_size=30, color=INK,
        ).move_to([0.0, -1.84, 0])
        cl_eq2 = MathTex(
            r"\text{Even prime } p = 2 \;(k=2):\quad 4 \mid 2 \;\Longrightarrow\; \bot \qquad \blacksquare",
            font_size=30, color=RED,
        ).move_to([0.0, -2.48, 0])

        arr_l = Arrow([-3.40, -0.48, 0], [-1.55, -0.82, 0], color=RED, stroke_width=3.5)
        arr_r = Arrow([3.40, -0.48, 0], [1.55, -0.82, 0], color=RED, stroke_width=3.5)

        self.play(
            FadeIn(VGroup(left_box, lb_title, lb_sub, lb_eq), shift=RIGHT * 0.5),
            FadeIn(VGroup(right_box, rb_title, rb_sub, rb_eq), shift=LEFT * 0.5),
            run_time=1.0,
        )
        self.play(
            Create(arr_l), Create(arr_r),
            FadeIn(clash_box, scale=0.92),
            FadeIn(cl_title),
            Write(cl_eq1),
            Write(cl_eq2),
            run_time=1.3,
        )
        self.play(Indicate(clash_box, color=RED, scale_factor=1.03), run_time=0.8)
        self.wait(2.5)
