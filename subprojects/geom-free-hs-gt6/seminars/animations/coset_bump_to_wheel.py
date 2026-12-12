"""Manim Community animation: The Pullback Hinge — Coset Bumps to Rigid Lens Space.

Scene: CosetBumpToWheel
Illustrates Proposition 3.1 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb03_fourier_haar_pullback_lens.png`):
  1. Free action separates p^k = 4 cosets in R^N (for p=2, k=2) by gap Delta_0 > 0.
  2. Smooth Gaussian bump phi_{x_0} rises over coset a=0 only.
  3. Haar-averaged Fourier mode F_{chi_k} sweeps the 4 cosets onto 4 glowing dots
     rotating rigidly by 90 deg (e^{2 pi i / 4}) around the unitary sphere S^{2M-1}.
  4. Strict pullback square exports wild Z^+/H onto smooth L^{2M-1}(4) with 4
     disjoint spherical caps over geodesic ball U_alpha separated by Delta_lens > 0.

Render commands:
  Low-res preview:  manim -ql coset_bump_to_wheel.py CosetBumpToWheel
  1080p60 final:    manim -qh coset_bump_to_wheel.py CosetBumpToWheel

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
    Dot,
    DoubleArrow,
    Ellipse,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    Polygon,
    Rotate,
    RoundedRectangle,
    Scene,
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
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; Pullback Hinge onto $L^{2M-1}(p^k)$}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


class CosetBumpToWheel(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Title & Canvas ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{The Pullback Hinge: Coset Bumps $\to$ Rigid Lens Space}",
            font_size=42, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"\mbox{Gaussian bumps + Haar averaging turn wild $p$-adic orbits into exact rotations on $S^{2M-1}$}",
            font_size=22, color=MUTED,
        ).next_to(title, DOWN, buff=0.09)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.3)

        # --- 2. Left Panel: 4 Separated Cosets in R^N + Gaussian Bump over a=0 ---
        left_panel = make_card(6.05, 5.20, TINT_RED, RED, 2.0).move_to([-3.45, -0.52, 0])
        left_hdr = Tex(
            r"\textbf{1. Free Action Separates $p^k = 4$ Cosets in $\mathbb{R}^N$}",
            font_size=23, color=RED,
        ).move_to([-3.45, 1.72, 0])

        plot_box = make_card(5.45, 2.65, "#ffffff", RED, 1.5).move_to([-3.45, 0.10, 0])
        base_y = -0.46
        baseline = Line([-5.95, base_y, 0], [-0.95, base_y, 0], stroke_color=MUTED, stroke_width=1.4)

        coset_xs = [-5.25, -4.05, -2.85, -1.65]
        coset_cols = [BLUE, GREEN, RED, PURPLE]
        rng = np.random.default_rng(7)
        clusters = VGroup()
        for a_i, (cx, col) in enumerate(zip(coset_xs, coset_cols)):
            c_ring = Circle(radius=0.31, stroke_color=col, stroke_width=1.8, fill_color=col, fill_opacity=0.10).move_to([cx, base_y, 0])
            dots = VGroup(*[
                Dot([cx + rng.normal(0, 0.10), base_y + rng.normal(0, 0.08), 0], radius=0.038, color=col)
                for _ in range(9)
            ])
            lbl = MathTex(rf"a={a_i}", font_size=19, color=col).move_to([cx, base_y - 0.48, 0])
            clusters.add(VGroup(c_ring, dots, lbl))

        gap_d0 = DoubleArrow([-4.90, -0.02, 0], [-4.40, -0.02, 0], color=GOLD, stroke_width=2.2, tip_length=0.13, buff=0)
        gap_d0_lbl = MathTex(r"\Delta_0 > 0", font_size=19, color=GOLD).next_to(gap_d0, UP, buff=0.06)

        # Gaussian bump bell supported ONLY on coset a=0
        xs_b = np.linspace(-5.90, -1.00, 140)
        bump_pts = [np.array([x, base_y + 1.32 * np.exp(-((x - coset_xs[0]) / 0.28) ** 2), 0.0]) for x in xs_b]
        bump_curve = VMobject(stroke_color=BLUE, stroke_width=3.0)
        bump_curve.set_points_smoothly(bump_pts)
        fill_pts = [np.array([xs_b[0], base_y, 0.0])] + bump_pts + [np.array([xs_b[-1], base_y, 0.0])]
        bump_fill = Polygon(*fill_pts, fill_color=TINT_BLUE, fill_opacity=0.80, stroke_width=0)
        bump_lbl = MathTex(r"\phi_{x_0} \equiv 1 \text{ on } a=0", font_size=20, color=BLUE).move_to([-3.45, 1.02, 0])

        haar_eq1 = MathTex(
            r"F_{\chi_k}(x) = \int_H \overline{\chi_k(h)}\,\Phi(hx)\,d\mu_H(h) \in \mathbb{C}^M \setminus \{0\}",
            font_size=20, color=INK,
        ).move_to([-3.45, -1.78, 0])
        haar_eq2 = Tex(
            r"\mbox{At $x_0$: $\phi_{x_0}$ sees ONLY $a=0 \implies \|F_{\chi_k}\| > (2p^k)^{-1} > 0$}",
            font_size=19, color=MUTED,
        ).move_to([-3.45, -2.50, 0])

        self.play(
            FadeIn(left_panel), FadeIn(left_hdr), FadeIn(plot_box), Create(baseline),
            LaggedStart(*[FadeIn(cl, scale=0.7) for cl in clusters], lag_ratio=0.10),
            Create(gap_d0), Write(gap_d0_lbl),
            run_time=1.3,
        )
        # Smoothly grow the Gaussian bell over coset a=0!
        self.play(FadeIn(bump_fill), Create(bump_curve), Write(bump_lbl), run_time=1.1)
        self.play(Write(haar_eq1), FadeIn(haar_eq2), run_time=1.0)

        # --- 3. Right Panel: Rigid Unitary Phase Wheel S^{2M-1} ---
        mid_arr = Arrow([-0.34, 0.0, 0], [0.36, 0.0, 0], color=GOLD, stroke_width=3.2, tip_length=0.20, buff=0)
        mid_lbl = MathTex(r"\widetilde{\rho}_k", font_size=26, color=GOLD).next_to(mid_arr, UP, buff=0.08)

        right_panel = make_card(5.95, 5.20, TINT_GOLD, GOLD, 2.0).move_to([3.45, -0.52, 0])
        right_hdr = Tex(
            r"\textbf{2. Rigid Unitary Rotation on $S^{2M-1}$}",
            font_size=23, color=GOLD,
        ).move_to([3.45, 1.72, 0])

        wc = np.array([3.45, -0.14, 0.0])
        wr = 1.16
        wheel_ring = Circle(radius=wr, stroke_color=GOLD, stroke_width=2.8, fill_color="#ffffff", fill_opacity=0.92).move_to(wc)
        wheel_eq = MathTex(r"\widetilde{\rho}_k(gx) = e^{2\pi i / 4}\,\widetilde{\rho}_k(x)", font_size=19, color=INK).move_to(wc)

        wheel_dots = VGroup()
        for a_i, col in enumerate(coset_cols):
            ang = a_i * (PI / 2)
            pos = wc + np.array([wr * np.cos(ang), wr * np.sin(ang), 0.0])
            d = Circle(radius=0.24, fill_color=col, fill_opacity=1.0, stroke_color="#ffffff", stroke_width=2.0).move_to(pos)
            t = MathTex(rf"{a_i}", font_size=22, color="#ffffff").move_to(pos)
            wheel_dots.add(VGroup(d, t))

        rot_note = Tex(
            r"\mbox{Deck group $C_4$ acts \textbf{rigidly UPSTAIRS} on $S^{2M-1}$ by $90^\circ$!}",
            font_size=20, color=GOLD,
        ).move_to([3.45, -2.05, 0])
        rot_sub = Tex(
            r"\mbox{(Never on the base $L^{2M-1}(4)$ — fixes the \texttt{9d15} diagram bug!)}",
            font_size=18, color=MUTED,
        ).move_to([3.45, -2.55, 0])

        self.play(
            Create(mid_arr), Write(mid_lbl),
            FadeIn(right_panel), FadeIn(right_hdr),
            Create(wheel_ring), Write(wheel_eq),
            LaggedStart(*[FadeIn(wd, scale=0.6) for wd in wheel_dots], lag_ratio=0.10),
            FadeIn(rot_note), FadeIn(rot_sub),
            run_time=1.3,
        )
        # Rotate the 4 glowing coset dots rigidly by 90 degrees twice!
        self.play(Rotate(wheel_dots, angle=PI / 2, about_point=wc), run_time=1.2)
        self.wait(0.3)
        self.play(Rotate(wheel_dots, angle=PI / 2, about_point=wc), run_time=1.1)
        self.wait(0.6)

        # --- 4. Climax: Strict Pullback Square + 4 Separated Caps over L^{2M-1}(4) ---
        act1_all = VGroup(
            left_panel, left_hdr, plot_box, baseline, clusters, gap_d0, gap_d0_lbl,
            bump_fill, bump_curve, bump_lbl, haar_eq1, haar_eq2,
            mid_arr, mid_lbl, right_panel, right_hdr, wheel_ring, wheel_eq,
            wheel_dots, rot_note, rot_sub,
        )
        self.play(FadeOut(act1_all), run_time=0.7)

        # Left card: Strict Pullback Square
        sq_card = make_card(5.85, 4.35, TINT_BLUE, BLUE, 2.2).move_to([-3.35, -0.25, 0])
        sq_hdr = Tex(r"\textbf{Strict Pullback Square of $C_{p^k}$-Covers}", font_size=24, color=BLUE).move_to([-3.35, 1.48, 0])

        tl = MathTex(r"Z^+ / (p^k H)", font_size=29, color=BLUE).move_to([-4.95, 0.45, 0])
        tr = MathTex(r"S^{2M-1}", font_size=29, color=GREEN).move_to([-1.75, 0.45, 0])
        bl = MathTex(r"Z^+ / H", font_size=29, color=RED).move_to([-4.95, -1.15, 0])
        br = MathTex(r"L^{2M-1}(p^k)", font_size=29, color=GREEN).move_to([-1.75, -1.15, 0])

        a_top = Arrow([-3.75, 0.45, 0], [-2.52, 0.45, 0], color=INK, stroke_width=2.5, tip_length=0.16, buff=0)
        a_bot = Arrow([-4.15, -1.15, 0], [-2.82, -1.15, 0], color=INK, stroke_width=2.5, tip_length=0.16, buff=0)
        a_l = Arrow([-4.95, 0.08, 0], [-4.95, -0.78, 0], color=BLUE, stroke_width=2.5, tip_length=0.16, buff=0)
        a_r = Arrow([-1.75, 0.08, 0], [-1.75, -0.78, 0], color=GREEN, stroke_width=2.5, tip_length=0.16, buff=0)

        l_top = MathTex(r"\widetilde{\rho}_k", font_size=23, color=INK).next_to(a_top, UP, buff=0.06)
        l_bot = MathTex(r"\bar{\rho}_k", font_size=23, color=INK).next_to(a_bot, UP, buff=0.06)
        l_l = MathTex(r"C_{p^k}", font_size=21, color=BLUE).next_to(a_l, LEFT, buff=0.08)
        l_r = MathTex(r"C_{p^k}", font_size=21, color=GREEN).next_to(a_r, RIGHT, buff=0.08)

        # Pullback corner L-bracket
        pb_corner = VGroup(
            Line([-4.55, 0.05, 0], [-4.22, 0.05, 0], stroke_color=INK, stroke_width=1.8),
            Line([-4.22, 0.05, 0], [-4.22, -0.28, 0], stroke_color=INK, stroke_width=1.8),
        )
        sq_foot = Tex(
            r"\mbox{Wild $Z^+/H$ inherits smooth finite ball covers from $L^{2M-1}(p^k)$!}",
            font_size=19, color=MUTED,
        ).move_to([-3.35, -1.96, 0])

        # Right card: 4 Stacked Disjoint Spherical Caps over U_alpha with Delta_lens > 0
        cap_card = make_card(6.05, 4.35, TINT_GREEN, GREEN, 2.2).move_to([3.30, -0.25, 0])
        cap_hdr = Tex(r"\textbf{4 Separated Caps Over Ball $U_\alpha \subset L^{2M-1}(4)$}", font_size=23, color=GREEN).move_to([3.30, 1.48, 0])

        cap_ys = [0.85, 0.35, -0.15, -0.65]
        caps_grp = VGroup()
        for c_i, (cy, col) in enumerate(zip(cap_ys, coset_cols)):
            el = Ellipse(width=2.60, height=0.28, fill_color="#ffffff", fill_opacity=0.95, stroke_color=col, stroke_width=2.4).move_to([3.55, cy, 0])
            tlbl = MathTex(rf"\text{{cap }} a={c_i}", font_size=19, color=col).next_to(el, RIGHT, buff=0.14)
            caps_grp.add(VGroup(el, tlbl))

        d_lens_arr = DoubleArrow([2.00, 0.35, 0], [2.00, -0.15, 0], color=RED, stroke_width=2.6, tip_length=0.13, buff=0)
        d_lens_lbl = MathTex(r"\Delta_{\mathrm{lens}} > 0", font_size=20, color=RED).next_to(d_lens_arr, LEFT, buff=0.10)

        proj_u = Arrow([3.55, -0.84, 0], [3.55, -1.32, 0], color=INK, stroke_width=2.4, tip_length=0.15, buff=0)
        u_ball = Ellipse(width=3.10, height=0.48, fill_color=TINT_GREEN, fill_opacity=0.95, stroke_color=GREEN, stroke_width=2.4).move_to([3.55, -1.62, 0])
        u_lbl = MathTex(r"U_\alpha \subset L^{2M-1}(4)", font_size=21, color=GREEN).move_to([3.55, -1.62, 0])

        self.play(
            FadeIn(sq_card), FadeIn(sq_hdr),
            Write(tl), Write(tr), Write(bl), Write(br),
            Create(a_top), Create(a_bot), Create(a_l), Create(a_r),
            Write(l_top), Write(l_bot), Write(l_l), Write(l_r), Create(pb_corner),
            FadeIn(sq_foot),
            run_time=1.4,
        )
        self.play(
            FadeIn(cap_card), FadeIn(cap_hdr),
            LaggedStart(*[FadeIn(c, shift=DOWN * 0.12) for c in caps_grp], lag_ratio=0.10),
            Create(proj_u), FadeIn(u_ball), Write(u_lbl),
            run_time=1.3,
        )
        self.play(Create(d_lens_arr), Write(d_lens_lbl), Indicate(d_lens_lbl, color=GOLD, scale_factor=1.18), run_time=1.0)
        self.wait(2.2)
