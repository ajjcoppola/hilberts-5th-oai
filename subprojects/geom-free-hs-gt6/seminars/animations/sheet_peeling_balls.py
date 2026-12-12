"""Manim Community animation: Covering-Sheet Peeling on the Pullback Lens Space.

Scene: SheetPeelingBalls
Illustrates Theorem 5.2 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb04_sheet_peeling_lens_balls.png`):
  1. Target lens space L^{2M-1}(p^k) covered by 4 finite geodesic balls U_1,...,U_4
     of radius r < 1/2 inj(L^{2M-1}(p^k)).
  2. Universal cover S^{2M-1} showing p^k = 3 strictly disjoint lifted spherical caps
     separated by universal lens gap Delta_lens > 0 for every g notin Q_i.
  3. Ball-by-ball peeling: U_1 -> U_2 -> U_3 -> U_4 peel off into free G_i/Q_i orbits.
  4. Zero-diagonal trace conclusion: Sign_{G_i}(g) = 0 for all g notin Q_i.

Render commands:
  Low-res preview:  manim -ql sheet_peeling_balls.py SheetPeelingBalls
  1080p60 final:    manim -qh sheet_peeling_balls.py SheetPeelingBalls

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
    DashedLine,
    DoubleArrow,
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
    VGroup,
    Write,
)

# Warm seminar whiteboard palette (matches draw_seminar_whiteboards.py & CharacterWheelCollapse)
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
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; Covering-Sheet Peeling on $L^{2M-1}(p^k)$}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


class SheetPeelingBalls(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Canvas & Title ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{Covering-Sheet Peeling on the Pullback Lens Space}",
            font_size=44, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"\mbox{Finite geodesic balls split into $p^k$ disjoint sheets $\implies \mathrm{Sign}_{G_i}(g) = 0$ for every $g \notin Q_i$}",
            font_size=23, color=MUTED,
        ).next_to(title, DOWN, buff=0.10)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.35)

        # --- 2. Two Side-by-Side Geometric Panels ---
        # Left panel: Target Lens Space L^{2M-1}(p^k) covered by 4 overlapping balls U_1..U_4
        left_panel = make_card(5.65, 3.85, "#ffffff", PURPLE, 2.0).move_to([-3.50, 0.25, 0])
        left_hdr = Tex(
            r"\textbf{Target Lens Space \;$L^{2M-1}(p^k)$}",
            font_size=26, color=PURPLE,
        ).move_to([-3.50, 1.88, 0])
        left_sub = Tex(
            r"Covered by $4$ small balls \;$r < \tfrac{1}{2}\mathrm{inj}(L)$",
            font_size=20, color=MUTED,
        ).move_to([-3.50, 1.44, 0])

        lc = np.array([-3.50, -0.22, 0.0])
        lens_outline = Circle(radius=1.22, stroke_color=PURPLE, stroke_width=2.2, fill_color=TINT_PURPLE, fill_opacity=0.35).move_to(lc)

        ball_specs = [
            (lc + np.array([-0.48,  0.34, 0.0]), np.array([-0.15,  0.16, 0.0]), BLUE,  TINT_BLUE,  r"U_1"),
            (lc + np.array([ 0.48,  0.34, 0.0]), np.array([ 0.15,  0.16, 0.0]), GREEN, TINT_GREEN, r"U_2"),
            (lc + np.array([-0.48, -0.34, 0.0]), np.array([-0.15, -0.14, 0.0]), GOLD,  TINT_GOLD,  r"U_3"),
            (lc + np.array([ 0.48, -0.34, 0.0]), np.array([ 0.15, -0.14, 0.0]), RED,   TINT_RED,   r"U_4"),
        ]
        lens_balls = VGroup()
        for pos, lbl_off, ec, fc, lbl_txt in ball_specs:
            c = Circle(radius=0.66, stroke_color=ec, stroke_width=2.4, fill_color=fc, fill_opacity=0.68).move_to(pos)
            t = MathTex(lbl_txt, font_size=26, color=ec).move_to(pos + lbl_off)
            lens_balls.add(VGroup(c, t))

        # Right panel: Universal Cover S^{2M-1} with p^k = 3 separated sheets!
        right_panel = make_card(5.85, 3.85, "#ffffff", BLUE, 2.0).move_to([3.40, 0.25, 0])
        right_hdr = Tex(
            r"\textbf{Pullback Cover \;$S^{2M-1}$ \;($p^k = 3$ Sheets)}",
            font_size=26, color=BLUE,
        ).move_to([3.40, 1.88, 0])
        right_sub = Tex(
            r"Each ball $U_r$ lifts to $p^k$ strictly disjoint caps",
            font_size=20, color=MUTED,
        ).move_to([3.40, 1.44, 0])

        rc = np.array([3.40, -0.22, 0.0])
        r_sphere = 1.18
        sphere_circle = Circle(radius=r_sphere, stroke_color=BLUE, stroke_width=2.4, fill_color=TINT_BLUE, fill_opacity=0.22).move_to(rc)
        sphere_lbl = MathTex(r"\nu_k^{-1}(U_r)", font_size=26, color=INK).move_to(rc)

        # Center pullback arrow between panels
        pb_arrow = Arrow([-0.55, 0.10, 0], [0.35, 0.10, 0], color=INK, stroke_width=3.0, max_tip_length_to_length_ratio=0.28)
        pb_lbl = MathTex(r"\nu_k^{-1}", font_size=26, color=INK).next_to(pb_arrow, UP, buff=0.08)

        # Bottom peeling progress / zero-trace status bar
        status_card = make_card(12.75, 1.38, TINT_GOLD, GOLD, 2.2).move_to([0.0, -2.55, 0])
        status_hdr = Tex(
            r"\textbf{Peeling Induction:} \;$K_0 = \overline{V_i} \supset K_1 \supset K_2 \supset K_3 \supset K_4 = \varnothing$",
            font_size=25, color=GOLD,
        ).move_to([0.0, -2.18, 0])
        status_eq = MathTex(
            r"\text{Ready to peel } 4 \text{ geodesic balls via pullback } \nu_k : \overline{V_i} \to L^{2M-1}(p^k)",
            font_size=24, color=INK,
        ).move_to([0.0, -2.76, 0])

        self.play(
            FadeIn(left_panel), FadeIn(left_hdr), FadeIn(left_sub),
            Create(lens_outline),
            LaggedStart(*[FadeIn(b, scale=0.7) for b in lens_balls], lag_ratio=0.12),
            run_time=1.3,
        )
        self.play(
            Create(pb_arrow), Write(pb_lbl),
            FadeIn(right_panel), FadeIn(right_hdr), FadeIn(right_sub),
            Create(sphere_circle), Write(sphere_lbl),
            FadeIn(status_card), FadeIn(status_hdr), Write(status_eq),
            run_time=1.2,
        )

        # --- 3. Show the Universal Lens Gap Delta_lens > 0 for Ball U_1 ---
        def make_lifted_caps(idx: int, ec: str, fc: str) -> VGroup:
            """3 symmetric spherical caps (arc-like dots) around S^{2M-1} at 120-deg intervals."""
            caps = VGroup()
            base_ang = PI / 2 - idx * (PI / 12)
            for s in range(3):
                ang = base_ang - s * (2 * PI / 3)
                pos = rc + np.array([r_sphere * np.cos(ang), r_sphere * np.sin(ang), 0.0])
                cap = Circle(radius=0.30, stroke_color=ec, stroke_width=2.6, fill_color=fc, fill_opacity=0.95).move_to(pos)
                tag = MathTex(rf"g^{{{s}}}\tilde{{U}}_{{{idx+1}}}" if s > 0 else rf"\tilde{{U}}_{{{idx+1}}}", font_size=18, color=ec).move_to(pos)
                caps.add(VGroup(cap, tag))
            return caps

        caps_1 = make_lifted_caps(0, BLUE, TINT_BLUE)
        # Gap indicator between sheet 0 (top) and sheet 1 (lower-right)
        p0 = rc + np.array([r_sphere * np.cos(PI / 2 - 0.34), r_sphere * np.sin(PI / 2 - 0.34), 0.0])
        p1 = rc + np.array([r_sphere * np.cos(PI / 2 - 2 * PI / 3 + 0.34), r_sphere * np.sin(PI / 2 - 2 * PI / 3 + 0.34), 0.0])
        gap_arrow = DoubleArrow(p0, p1, color=RED, stroke_width=2.8, tip_length=0.16, buff=0.04)
        gap_lbl = MathTex(r"\Delta_{\mathrm{lens}} > 0", font_size=23, color=RED).next_to(gap_arrow.get_center(), RIGHT, buff=0.30).shift(UP * 0.20)

        self.play(
            Indicate(lens_balls[0], color=BLUE, scale_factor=1.12),
            LaggedStart(*[FadeIn(c, scale=0.6) for c in caps_1], lag_ratio=0.12),
            run_time=1.0,
        )
        self.play(Create(gap_arrow), Write(gap_lbl), run_time=0.9)

        step1_eq = MathTex(
            r"\text{Step 1: } g \notin Q_i \text{ permutes the } 3 \text{ disjoint caps of } U_1 \text{ with ZERO fixed sheet } \implies \mathrm{Tr}_{U_1}(g) = 0",
            font_size=23, color=BLUE,
        ).move_to([0.0, -2.76, 0])
        self.play(ReplacementTransform(status_eq, step1_eq), run_time=0.7)
        self.wait(1.0)

        # Peel U_1 off!
        self.play(
            FadeOut(gap_arrow), FadeOut(gap_lbl),
            lens_balls[0].animate.set_opacity(0.14),
            *[c.animate.shift(RIGHT * 1.15).set_opacity(0.0) for c in caps_1],
            run_time=1.0,
        )

        # --- 4. Peel Balls U_2, U_3, U_4 briskly in sequence ---
        peel_data = [
            (1, GREEN, TINT_GREEN, r"\text{Step 2: Peel } U_2 \;\text{(free } G_i/Q_i\text{-orbit of } 3 \text{ sheets)} \implies \mathrm{Tr}_{U_2}(g) = 0"),
            (2, GOLD,  TINT_GOLD,  r"\text{Step 3: Peel } U_3 \;\text{(free } G_i/Q_i\text{-orbit of } 3 \text{ sheets)} \implies \mathrm{Tr}_{U_3}(g) = 0"),
            (3, RED,   TINT_RED,   r"\text{Step 4: Peel } U_4 \;\text{(last ball removed: } K_4 = \varnothing\text{)} \implies \mathrm{Tr}_{U_4}(g) = 0"),
        ]
        prev_eq = step1_eq
        for idx, ec, fc, eq_tex in peel_data:
            caps = make_lifted_caps(idx, ec, fc)
            new_eq = MathTex(eq_tex, font_size=23, color=ec).move_to([0.0, -2.76, 0])
            self.play(
                Indicate(lens_balls[idx], color=ec, scale_factor=1.10),
                FadeIn(caps, scale=0.7),
                ReplacementTransform(prev_eq, new_eq),
                run_time=0.85,
            )
            self.wait(0.35)
            self.play(
                lens_balls[idx].animate.set_opacity(0.14),
                *[c.animate.shift(RIGHT * 1.15).set_opacity(0.0) for c in caps],
                run_time=0.80,
            )
            prev_eq = new_eq

        # --- 5. Grand Takeaway Climax: Zero-Diagonal Permutation Matrix => Sign_{G_i}(g) = 0 ---
        stage_all = VGroup(
            left_panel, left_hdr, left_sub, lens_outline, lens_balls,
            pb_arrow, pb_lbl,
            right_panel, right_hdr, right_sub, sphere_circle, sphere_lbl,
            status_card, status_hdr, prev_eq,
        )
        self.play(FadeOut(stage_all), run_time=0.7)

        # Left card: Block permutation matrix with zero diagonal
        mat_card = make_card(5.55, 3.70, TINT_BLUE, BLUE, 2.4).move_to([-3.35, -0.30, 0])
        mat_hdr = Tex(r"\textbf{Action of $g \notin Q_i$ on $p^k$ Sheets}", font_size=27, color=BLUE).move_to([-3.35, 1.12, 0])
        mat_eq = MathTex(
            r"g_* \;=\; \begin{pmatrix} \mathbf{0} & 0 & I \\ I & \mathbf{0} & 0 \\ 0 & I & \mathbf{0} \end{pmatrix}",
            font_size=34, color=INK,
        ).move_to([-3.35, -0.18, 0])
        mat_foot = Tex(
            r"Every diagonal block is \textbf{identically zero}!",
            font_size=22, color=RED,
        ).move_to([-3.35, -1.58, 0])

        # Right card: Additivity across the 4 peeled layers -> Theorem 5.2
        thm_card = make_card(6.10, 3.70, TINT_GREEN, GREEN, 2.4).move_to([3.20, -0.30, 0])
        thm_hdr = Tex(r"\textbf{Theorem 5.2 — Off-$Q_i$ Trace Vanishing}", font_size=27, color=GREEN).move_to([3.20, 1.12, 0])
        thm_eq1 = MathTex(
            r"\mathrm{Sign}_{G_i}(g) \;=\; \sum_{r=1}^{4} \mathrm{Tr}_{U_r}(g) \;=\; 0",
            font_size=31, color=GREEN,
        ).move_to([3.20, 0.12, 0])
        thm_eq2 = MathTex(
            r"\forall\, g \in G_i \setminus Q_i \qquad \bigl(|G_i / Q_i| = p^k\bigr)",
            font_size=26, color=INK,
        ).move_to([3.20, -0.78, 0])
        thm_next = Tex(
            r"\mbox{Feeds directly into the 3-Line $Q_i$-Subcover Proof $\to p^k \mid \sigma_i$}",
            font_size=19, color=PURPLE,
        ).move_to([3.20, -1.58, 0])

        link_arr = Arrow([-0.45, -0.30, 0], [0.05, -0.30, 0], color=INK, stroke_width=3.2)

        self.play(
            FadeIn(mat_card), FadeIn(mat_hdr), Write(mat_eq), FadeIn(mat_foot),
            run_time=1.1,
        )
        self.play(
            Create(link_arr),
            FadeIn(thm_card), FadeIn(thm_hdr), Write(thm_eq1), Write(thm_eq2), FadeIn(thm_next),
            run_time=1.3,
        )
        self.play(Indicate(thm_eq1, color=GOLD, scale_factor=1.08), run_time=0.9)
        self.wait(2.4)
