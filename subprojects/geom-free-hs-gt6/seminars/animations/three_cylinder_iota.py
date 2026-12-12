"""Manim Community animation: Reflection J = 2E - 1 & the 3-Cylinder Lagrangian iota.

Scene: ThreeCylinderIota
Illustrates Section 5.3 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb05_witt_cobordism_3cylinders.png`):
  1. Sheeted chain wave z splits into flat orbit-average Ez (+b_0) plus
     oscillating component (1-E)z (+B).
  2. Reflection J = 2E - 1 fixes the flat average (+b_0 -> +b_0) and flips
     the oscillation upside down (+B -> -B), bypassing Karoubi completion!
  3. The 4x2 free-module Lagrangian iota(z, w) = (z, (1-E)z + vw, uz, w)
     is literally 3 horizontal cylinder cobordisms:
       - Cyl 1 (Red): pairs (+B) and (-B) -> cancels to 0!
       - Cyl 2 (Green): pairs Copy-1 Avg (+b_0) with 1st -CP^2 (-b_0)
       - Cyl 3 (Purple): pairs Copy-2 Avg (+b_0) with 2nd -CP^2 (-b_0)
     giving [M, B] + [M, B o J] = 2[CP^2] (persistent signature sigma = +2).
  4. Brief Dim-4 epilogue: smooth Sigma^4 has 3 fixed points balancing sigma = +1.

Render commands:
  Low-res preview:  manim -ql three_cylinder_iota.py ThreeCylinderIota
  1080p60 final:    manim -qh three_cylinder_iota.py ThreeCylinderIota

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
    Star,
    Tex,
    Transform,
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
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; Reflection $J=2E-1$ \& 3-Cylinder $\iota$}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


def sine_wave(x0: float, x1: float, y0: float, amp: float, color: str, width: float = 2.8) -> VMobject:
    xs = np.linspace(x0, x1, 64)
    pts = [np.array([x, y0 + amp * np.sin(2 * PI * (x - x0) / (x1 - x0)), 0.0]) for x in xs]
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_smoothly(pts)
    return m


def make_cylinder_card(
    cx: float, cy: float, title_tex: str, col: str, tint: str,
    left_tex: str, right_tex: str, eq_tex: str, foot_tex: str,
) -> VGroup:
    card = make_card(4.02, 3.05, "#ffffff", col, 2.0).move_to([cx, cy, 0])
    hdr = Tex(title_tex, font_size=21, color=col).move_to([cx, cy + 1.20, 0])

    # Horizontal 3D cylinder tube centered at (cx, cy + 0.30)
    ty = cy + 0.34
    lx, rx = cx - 0.85, cx + 0.85
    body = Rectangle(width=rx - lx, height=0.66, fill_color=tint, fill_opacity=0.95, stroke_width=0).move_to([cx, ty, 0])
    top_e = Line([lx, ty + 0.33, 0], [rx, ty + 0.33, 0], stroke_color=col, stroke_width=2.2)
    bot_e = Line([lx, ty - 0.33, 0], [rx, ty - 0.33, 0], stroke_color=col, stroke_width=2.2)
    ov_l = Ellipse(width=0.30, height=0.66, fill_color="#ffffff", fill_opacity=0.98, stroke_color=col, stroke_width=2.2).move_to([lx, ty, 0])
    ov_r = Ellipse(width=0.30, height=0.66, fill_color="#ffffff", fill_opacity=0.98, stroke_color=col, stroke_width=2.2).move_to([rx, ty, 0])
    mid_t = MathTex(r"\times [0,1]", font_size=20, color=col).move_to([cx, ty, 0])

    l_lbl = MathTex(left_tex, font_size=18, color=INK).move_to([lx - 0.56, ty, 0])
    r_lbl = MathTex(right_tex, font_size=18, color=INK).move_to([rx + 0.56, ty, 0])

    eq = MathTex(eq_tex, font_size=16, color=INK).move_to([cx, cy - 0.56, 0])
    foot = Tex(foot_tex, font_size=17, color=MUTED).move_to([cx, cy - 1.12, 0])
    return VGroup(card, hdr, body, top_e, bot_e, ov_l, ov_r, mid_t, l_lbl, r_lbl, eq, foot)


class ThreeCylinderIota(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Title & Canvas ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{Reflection $J = 2E - 1$ \& the 3-Cylinder Lagrangian $\iota$}",
            font_size=42, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"\mbox{No Karoubi completion: flip oscillation to kill it, double the average to $2[\mathbb{CP}^2]$ ($\sigma = +2$)}",
            font_size=22, color=MUTED,
        ).next_to(title, DOWN, buff=0.09)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.3)

        # --- 2. Act 1: Wave Split z = Ez + (1-E)z and Reflection J = 2E - 1 ---
        # Left card: Flat Orbit Average Ez (+b_0, +b_0 -> +2)
        avg_card = make_card(5.80, 3.65, TINT_GREEN, GREEN, 2.2).move_to([-3.35, -0.10, 0])
        avg_hdr = Tex(r"\textbf{Orbit-Average Mode \;$Ez$}", font_size=26, color=GREEN).move_to([-3.35, 1.32, 0])
        avg_plot = make_card(5.00, 1.55, "#ffffff", GREEN, 1.4).move_to([-3.35, 0.10, 0])
        avg_line = Line([-5.45, 0.25, 0], [-1.25, 0.25, 0], stroke_color=GREEN, stroke_width=3.6)
        avg_dots = VGroup(*[Dot([x, 0.25, 0], radius=0.08, color=GREEN) for x in np.linspace(-5.15, -1.55, 5)])
        avg_note = MathTex(r"J(Ez) = +Ez \quad\Longrightarrow\quad (+b_0) + (+b_0) = 2[\mathbb{CP}^2]", font_size=22, color=GREEN).move_to([-3.35, -1.20, 0])

        # Right card: Sheet Oscillation (1-E)z (+B flipped to -B -> cancels!)
        osc_card = make_card(5.80, 3.65, TINT_RED, RED, 2.2).move_to([3.35, -0.10, 0])
        osc_hdr = Tex(r"\textbf{Sheet-Oscillation Mode \;$(1-E)z$}", font_size=26, color=RED).move_to([3.35, 1.32, 0])
        osc_plot = make_card(5.00, 1.55, "#ffffff", RED, 1.4).move_to([3.35, 0.10, 0])
        osc_axis = Line([1.20, 0.10, 0], [5.50, 0.10, 0], stroke_color=MUTED, stroke_width=1.2)
        wave_pos = sine_wave(1.35, 5.35, 0.10, 0.45, BLUE, 3.2)
        wave_neg = DashedVMobject(sine_wave(1.35, 5.35, 0.10, -0.45, RED, 3.0), num_dashes=22)
        osc_note = MathTex(r"J((1-E)z) = -(1-E)z \;\Longrightarrow\; (+B) + (-B) = 0", font_size=21, color=RED).move_to([3.35, -1.20, 0])

        # Bottom reflection formula bar
        j_bar = make_card(12.50, 0.96, TINT_GOLD, GOLD, 2.0).move_to([0.0, -2.62, 0])
        j_eq = MathTex(
            r"J = 2E - 1 \;\text{ satisfies }\; J^2 = 1 + 4(E^2 - E) \simeq 1 \;\text{ directly on the free module } M!",
            font_size=24, color=INK,
        ).move_to([0.0, -2.62, 0])

        self.play(
            FadeIn(avg_card), FadeIn(avg_hdr), FadeIn(avg_plot),
            Create(avg_line), FadeIn(avg_dots),
            FadeIn(osc_card), FadeIn(osc_hdr), FadeIn(osc_plot),
            Create(osc_axis), Create(wave_pos),
            FadeIn(j_bar), Write(j_eq),
            run_time=1.3,
        )
        self.wait(0.4)
        # Apply reflection J = 2E - 1: keep green bar fixed, flip blue sine wave into red dashed wave!
        wave_clone = wave_pos.copy()
        self.add(wave_clone)
        self.play(
            Indicate(avg_line, color=GOLD, scale_factor=1.08),
            Transform(wave_clone, wave_neg),
            Write(avg_note), Write(osc_note),
            run_time=1.4,
        )
        self.wait(1.0)

        # --- 3. Act 2: Three Literal Cylinder Cobordisms Encoding 4x2 Lagrangian iota ---
        act1_all = VGroup(
            avg_card, avg_hdr, avg_plot, avg_line, avg_dots, avg_note,
            osc_card, osc_hdr, osc_plot, osc_axis, wave_pos, wave_clone, osc_note,
            j_bar, j_eq,
        )
        self.play(FadeOut(act1_all), run_time=0.65)

        iota_hdr = Tex(
            r"\mbox{\textbf{The $4\times 2$ Lagrangian $\iota(z, w) = (z,\; (1-E)z + vw,\; uz,\; w)$ = Three Literal Cylinders}}",
            font_size=25, color=BLUE,
        ).move_to([0.0, 1.88, 0])

        cyl1 = make_cylinder_card(
            -4.32, -0.10,
            r"\textbf{Cyl 1: Oscillation Pairing}", RED, TINT_RED,
            r"+B", r"-B",
            r"\iota((1-E)z,0)=((1-E)z,(1-E)z,0,0)",
            r"\mbox{$\partial(X_{\mathrm{osc}}\times[0,1])$ cancels to $0$!}",
        )
        cyl2 = make_cylinder_card(
            0.00, -0.10,
            r"\textbf{Cyl 2: Copy-1 Average}", GREEN, TINT_GREEN,
            r"+b_0", r"-b_0",
            r"\iota(vw_1, 0) = (vw_1, 0, w_1, 0)",
            r"\mbox{Pairs Copy-1 avg with 1st $-\mathbb{CP}^2$}",
        )
        cyl3 = make_cylinder_card(
            4.32, -0.10,
            r"\textbf{Cyl 3: Copy-2 Average}", PURPLE, TINT_PURPLE,
            r"+b_0", r"-b_0",
            r"\iota(0, w_2) = (0, vw_2, 0, w_2)",
            r"\mbox{Pairs Copy-2 avg with 2nd $-\mathbb{CP}^2$}",
        )

        res_bar = make_card(12.66, 1.05, TINT_GREEN, GREEN, 2.3).move_to([0.0, -2.55, 0])
        res_eq = MathTex(
            r"\pi_{\mathrm{left}}(x_1, x_2, c_3, c_4) = (x_1, c_4) \;\Longrightarrow\; [M, B] + [M, B\circ J] = 2[\mathbb{CP}^2] \;\; (\sigma = +2)!",
            font_size=23, color=GREEN,
        ).move_to([0.0, -2.55, 0])

        self.play(FadeIn(iota_hdr), run_time=0.6)
        self.play(LaggedStart(FadeIn(cyl1, shift=UP * 0.2), FadeIn(cyl2, shift=UP * 0.2), FadeIn(cyl3, shift=UP * 0.2), lag_ratio=0.25), run_time=1.8)
        self.play(FadeIn(res_bar), Write(res_eq), run_time=1.2)
        self.play(Indicate(res_eq, color=GOLD, scale_factor=1.05), run_time=0.9)
        self.wait(1.2)

        # --- 4. Act 3: Brief Dim-4 Smooth Sigma^4 Fixed-Point Epilogue ---
        act2_all = VGroup(iota_hdr, cyl1, cyl2, cyl3, res_bar, res_eq)
        self.play(FadeOut(act2_all), run_time=0.65)

        trap_card = make_card(11.60, 4.10, TINT_RED, RED, 2.4).move_to([0.0, -0.35, 0])
        trap_hdr = Tex(
            r"\textbf{Why Free Action Is Mandatory in Dim $\ge 4$: The Smooth $\Sigma^4$ Gate}",
            font_size=28, color=RED,
        ).move_to([0.0, 1.24, 0])

        # Drawn CP^2 disk with 3 fixed-point stars & 3 attached S^1 x S^3 handles on left
        cp_c = np.array([-3.35, -0.45, 0.0])
        cp_disk = Circle(radius=0.88, fill_color="#ffffff", fill_opacity=0.95, stroke_color=BLUE, stroke_width=2.6).move_to(cp_c)
        cp_lbl = MathTex(r"\mathbb{CP}^2", font_size=26, color=BLUE).move_to(cp_c)
        stars = VGroup()
        handles = VGroup()
        for deg in (90, 210, 330):
            rad = np.deg2rad(deg)
            sp = cp_c + np.array([0.52 * np.cos(rad), 0.52 * np.sin(rad), 0.0])
            st = Star(n=5, outer_radius=0.14, inner_radius=0.06, fill_color=RED, fill_opacity=1.0, stroke_width=0).move_to(sp)
            stars.add(st)
            hp = cp_c + np.array([1.10 * np.cos(rad), 1.10 * np.sin(rad), 0.0])
            handles.add(Circle(radius=0.24, fill_color=TINT_GOLD, fill_opacity=0.95, stroke_color=GOLD, stroke_width=2.0).move_to(hp))

        trap_eq1 = MathTex(r"\Sigma^4 = \mathbb{CP}^2 \,\#_{C_p}\, (S^1 \times S^3)^{\# p}", font_size=30, color=INK).move_to([1.85, 0.25, 0])
        trap_eq2 = MathTex(r"\sigma(\Sigma^4) = +1 \notin p\mathbb{Z} \quad\text{(balanced by } 3 \text{ fixed points!)}", font_size=25, color=RED).move_to([1.85, -0.55, 0])
        trap_foot = Tex(
            r"\mbox{No fixed points $\implies$ sheet-peeling holds $\implies p^k \mid \sigma_i$ crashes against $\sigma_i = +2$!}",
            font_size=21, color=GREEN,
        ).move_to([1.85, -1.42, 0])

        self.play(
            FadeIn(trap_card), FadeIn(trap_hdr),
            FadeIn(handles), Create(cp_disk), Write(cp_lbl), FadeIn(stars, scale=0.5),
            Write(trap_eq1), Write(trap_eq2), FadeIn(trap_foot),
            run_time=1.5,
        )
        self.play(*[Indicate(s, color=GOLD, scale_factor=1.45) for s in stars], run_time=0.9)
        self.wait(2.0)
