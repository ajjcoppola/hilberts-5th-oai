"""Manim Community animation: Dual Inverse Limits & the Microscope Gate i = i_0.

Scene: MicroscopeGateI0
Illustrates Section 6.1 of `subprojects/geom-free-hs-gt6/paper/main.tex`
(matching `seminars/figures/wb06_dual_inverse_limits_germ.png`):
  1. Top band — Inverse Limit 1: 2-tier covering factorization
     E_{a_i} (9 micro-sheets) -> E_k (3 macro lens sheets) -> Y (index [G_i:Q_i] = p^k).
  2. Bottom-left — Macroscopic Track: triangulated CP^2 subdivides 3x3 -> 6x6 -> 12x12
     while the red/blue CP^1 intersection stays invariant at +1 (sigma_i = +2 locked).
  3. Bottom-right — Microscopic Coset Microscope: animated stage indicator i slides
     across the golden vertical Gate i = i_0 (eta_i + beta_i < Delta_lens). Blurred
     overlapping red coset clouds snap apart into 3 crisp separated colored circles!
  4. Scale-0+ germ takeaway: (-7, 13, 0, 5 | 2, 2, 2, ...) in prod Z / oplus Z means
     pure finite integer collision at ANY single stage i >= max(i_0, k).

Render commands:
  Low-res preview:  manim -ql microscope_gate_i0.py MicroscopeGateI0
  1080p60 final:    manim -qh microscope_gate_i0.py MicroscopeGateI0

Authorship: ajjax.coppola (AI agent directed by Alan Coppola) & Alan J. Coppola.
"""

from __future__ import annotations

import numpy as np
from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Circle,
    Create,
    DashedLine,
    DashedVMobject,
    Dot,
    Ellipse,
    FadeIn,
    FadeOut,
    Indicate,
    Line,
    MathTex,
    ReplacementTransform,
    RoundedRectangle,
    Scene,
    Square,
    Tex,
    VGroup,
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
        r"\mbox{\texttt{geom-free-hs-gt6} \;$\cdot$\; ajjax.coppola \& Alan J. Coppola \;$\cdot$\; Dual Inverse Limits \& Gate $i = i_0$}",
        font_size=19, color=MUTED,
    ).to_edge(DOWN, buff=0.24)
    return VGroup(lines, frame, footer)


def make_card(w: float, h: float, fc: str, ec: str, stroke_w: float = 2.0) -> RoundedRectangle:
    return RoundedRectangle(
        width=w, height=h, corner_radius=0.14,
        fill_color=fc, fill_opacity=0.93,
        stroke_color=ec, stroke_width=stroke_w,
    )


def make_tri_grid(center: np.ndarray, size: float, n: int, mesh_col: str) -> VGroup:
    """Triangulated square of CP^2 with n x n cells + invariant red/blue CP^1 cycles."""
    grp = VGroup()
    x0 = center[0] - size / 2.0
    y0 = center[1] - size / 2.0
    step = size / n
    grp.add(Square(side_length=size, fill_color="#ffffff", fill_opacity=0.95, stroke_color=mesh_col, stroke_width=1.8).move_to(center))
    sw = 1.2 if n <= 3 else (0.85 if n <= 6 else 0.55)
    for k in range(1, n):
        grp.add(Line([x0 + k * step, y0, 0], [x0 + k * step, y0 + size, 0], stroke_color=mesh_col, stroke_width=sw))
        grp.add(Line([x0, y0 + k * step, 0], [x0 + size, y0 + k * step, 0], stroke_color=mesh_col, stroke_width=sw))
    # Diagonals
    for i in range(n):
        for j in range(n):
            p1 = [x0 + i * step, y0 + j * step, 0]
            p2 = [x0 + (i + 1) * step, y0 + (j + 1) * step, 0]
            grp.add(Line(p1, p2, stroke_color=mesh_col, stroke_width=sw * 0.75, stroke_opacity=0.65))
    # Invariant red & blue CP^1 curves crossing cleanly at center (+1)
    red_c = Line([x0 + 0.08 * size, center[1] - 0.14 * size, 0], [x0 + 0.92 * size, center[1] + 0.14 * size, 0], stroke_color=RED, stroke_width=3.2)
    blue_c = Line([center[0] - 0.14 * size, y0 + 0.08 * size, 0], [center[0] + 0.14 * size, y0 + 0.92 * size, 0], stroke_color=BLUE, stroke_width=3.2)
    hit = Dot(center, radius=0.075, color=GOLD)
    grp.add(red_c, blue_c, hit)
    return grp


class MicroscopeGateI0(Scene):
    def construct(self):
        self.camera.background_color = WB_BG

        # --- 1. Title & Canvas ---
        bg = make_whiteboard_bg()
        title = Tex(
            r"\textbf{Dual Inverse Limits \& the Microscope Gate $i = i_0$}",
            font_size=42, color=INK,
        ).to_edge(UP, buff=0.30)
        subtitle = Tex(
            r"\mbox{Synchronizing 2-tier covers ($Q_i \trianglelefteq G_i \to C_{p^k}$) with refining triangulations ($\eta_i + \beta_i \downarrow 0$)}",
            font_size=22, color=MUTED,
        ).next_to(title, DOWN, buff=0.09)

        self.add(bg)
        self.play(FadeIn(title, shift=DOWN * 0.12), FadeIn(subtitle, shift=DOWN * 0.08), run_time=0.9)
        self.wait(0.25)

        # --- 2. Top Band: Inverse Limit 1 (2-Tier Covering Factorization) ---
        top_band = make_card(12.70, 1.82, TINT_BLUE, BLUE, 2.0).move_to([0.0, 1.18, 0])
        top_hdr = Tex(
            r"\mbox{\textbf{Inverse Limit 1 (2-Tier Cover):} \;$1 \to Q_i \to G_i \to C_{p^k} \to 1$, index $[G_i : Q_i] = p^k$ at every $i \ge k$}",
            font_size=21, color=BLUE,
        ).move_to([0.0, 1.84, 0])

        # 3 compact boxes inside top band: E_{a_i} -> E_k -> Y
        b1 = make_card(3.40, 1.06, "#ffffff", GREEN, 1.6).move_to([-4.35, 0.94, 0])
        b1_t = MathTex(r"E_{a_i} = M^N / K_i", font_size=21, color=GREEN).move_to([-4.35, 1.24, 0])
        b1_sheets = VGroup()
        for g_i, col in enumerate((BLUE, GREEN, PURPLE)):
            for m_i in range(3):
                yy = 0.96 - g_i * 0.20 - m_i * 0.045
                b1_sheets.add(Line([-5.65, yy, 0], [-3.05, yy, 0], stroke_color=col, stroke_width=1.8))

        a1 = Arrow([-2.55, 0.94, 0], [-1.78, 0.94, 0], color=GREEN, stroke_width=2.6, tip_length=0.16, buff=0)
        a1_l = MathTex(r"Q_i", font_size=20, color=GREEN).next_to(a1, UP, buff=0.05)

        b2 = make_card(3.30, 1.06, "#ffffff", BLUE, 1.6).move_to([0.0, 0.94, 0])
        b2_t = MathTex(r"E_k = M^N / (p^k H)", font_size=21, color=BLUE).move_to([0.0, 1.24, 0])
        b2_sheets = VGroup()
        for g_i, col in enumerate((BLUE, GREEN, PURPLE)):
            yy = 0.94 - g_i * 0.21
            b2_sheets.add(Line([-1.20, yy, 0], [1.20, yy, 0], stroke_color=col, stroke_width=2.8))

        a2 = Arrow([1.78, 0.94, 0], [2.55, 0.94, 0], color=RED, stroke_width=2.6, tip_length=0.16, buff=0)
        a2_l = MathTex(r"C_{p^k}", font_size=20, color=RED).next_to(a2, UP, buff=0.05)

        b3 = make_card(3.40, 1.06, "#ffffff", RED, 1.6).move_to([4.35, 0.94, 0])
        b3_t = MathTex(r"Y = M^N / H", font_size=21, color=RED).move_to([4.35, 1.24, 0])
        b3_sub = MathTex(r"\text{via } L^{2M-1}(p^k)", font_size=20, color=INK).move_to([4.35, 0.72, 0])

        self.play(
            FadeIn(top_band), FadeIn(top_hdr),
            FadeIn(b1), Write(b1_t), Create(b1_sheets),
            Create(a1), Write(a1_l),
            FadeIn(b2), Write(b2_t), Create(b2_sheets),
            Create(a2), Write(a2_l),
            FadeIn(b3), Write(b3_t), Write(b3_sub),
            run_time=1.3,
        )

        # --- 3. Bottom-Left: Refining Triangulation of CP^2 (3x3 -> 6x6 -> 12x12) ---
        mesh_card = make_card(5.25, 3.25, TINT_GREEN, GREEN, 2.0).move_to([-3.72, -1.62, 0])
        mesh_hdr = Tex(r"\textbf{Macroscopic: Refining Mesh $Y_i$}", font_size=22, color=GREEN).move_to([-3.72, -0.26, 0])
        mc = np.array([-3.72, -1.58, 0.0])
        grid_3 = make_tri_grid(mc, 1.85, 3, "#6d8c7a")
        grid_6 = make_tri_grid(mc, 1.85, 6, "#4d7d62")
        grid_12 = make_tri_grid(mc, 1.85, 12, "#2f6b4c")
        mesh_lbl = MathTex(r"\text{Mesh } 3\times 3:\;\; \mathbb{CP}^1 \cdot \mathbb{CP}^1 = +1", font_size=20, color=INK).move_to([-3.72, -2.90, 0])

        # --- 4. Bottom-Right: Microscopic Coset Clouds Crossing Gate i = i_0 ---
        scope_card = make_card(7.15, 3.25, TINT_GOLD, GOLD, 2.0).move_to([2.77, -1.62, 0])
        scope_hdr = Tex(r"\textbf{Microscopic: Crossing Resolution Gate $i = i_0$}", font_size=22, color=GOLD).move_to([2.77, -0.26, 0])

        # Horizontal stage slider track at bottom of scope_card (zero overlap with circles!)
        track = Line([-0.25, -2.88, 0], [5.80, -2.88, 0], stroke_color=MUTED, stroke_width=2.6)
        gate_x = 2.77
        gate_line = DashedLine([gate_x, -2.56, 0], [gate_x, -3.10, 0], stroke_color=GOLD, stroke_width=3.2, dash_length=0.08)
        gate_pill = RoundedRectangle(width=1.65, height=0.34, corner_radius=0.08, fill_color="#fff9eb", fill_opacity=1.0, stroke_color=GOLD, stroke_width=1.6).move_to([gate_x, -2.42, 0])
        gate_tag = VGroup(gate_pill, Tex(r"\textbf{Gate $i = i_0$}", font_size=18, color=GOLD).move_to([gate_x, -2.42, 0]))
        slider_dot = Dot([0.55, -2.88, 0], radius=0.11, color=RED)
        stage_lbl = MathTex(r"i < i_0:\; \eta_i + \beta_i \ge \Delta_{\mathrm{lens}} \text{ (blurred!)}", font_size=19, color=RED).move_to([2.77, -1.96, 0])

        # 3 coset circles starting blurry/overlapping in red (centered at y = -1.12)
        cy_c = -1.12
        c_left = DashedVMobject(Circle(radius=0.46, stroke_color=RED, stroke_width=2.4), num_dashes=18).move_to([2.25, cy_c, 0])
        c_mid = DashedVMobject(Circle(radius=0.46, stroke_color=RED, stroke_width=2.4), num_dashes=18).move_to([2.77, cy_c, 0])
        c_right = DashedVMobject(Circle(radius=0.46, stroke_color=RED, stroke_width=2.4), num_dashes=18).move_to([3.29, cy_c, 0])
        blur_txt = Tex(r"\textbf{sheets blur!}", font_size=18, color=RED).move_to([2.77, cy_c, 0])

        # Resolved crisp separated circles (blue, green, purple)
        r_left = Circle(radius=0.40, fill_color=TINT_BLUE, fill_opacity=0.92, stroke_color=BLUE, stroke_width=2.6).move_to([1.35, cy_c, 0])
        r_mid = Circle(radius=0.40, fill_color=TINT_GREEN, fill_opacity=0.92, stroke_color=GREEN, stroke_width=2.6).move_to([2.77, cy_c, 0])
        r_right = Circle(radius=0.40, fill_color=TINT_PURPLE, fill_opacity=0.92, stroke_color=PURPLE, stroke_width=2.6).move_to([4.19, cy_c, 0])
        r_tags = VGroup(
            MathTex(r"a=0", font_size=19, color=BLUE).move_to([1.35, cy_c, 0]),
            MathTex(r"a=1", font_size=19, color=GREEN).move_to([2.77, cy_c, 0]),
            MathTex(r"a=2", font_size=19, color=PURPLE).move_to([4.19, cy_c, 0]),
        )

        self.play(
            FadeIn(mesh_card), FadeIn(mesh_hdr), FadeIn(grid_3), Write(mesh_lbl),
            FadeIn(scope_card), FadeIn(scope_hdr), Create(track), Create(gate_line), FadeIn(gate_tag),
            FadeIn(slider_dot), Write(stage_lbl),
            Create(c_left), Create(c_mid), Create(c_right), FadeIn(blur_txt),
            run_time=1.4,
        )
        self.wait(0.5)

        # Refine 3x3 -> 6x6 as slider approaches gate i_0
        mesh_lbl_6 = MathTex(r"\text{Mesh } 6\times 6:\;\; \mathbb{CP}^1 \cdot \mathbb{CP}^1 = +1", font_size=20, color=GREEN).move_to([-3.72, -2.90, 0])
        self.play(
            ReplacementTransform(grid_3, grid_6),
            ReplacementTransform(mesh_lbl, mesh_lbl_6),
            slider_dot.animate.move_to([2.15, -2.88, 0]),
            run_time=1.1,
        )
        self.wait(0.3)

        # CROSS GATE i = i_0!! Mesh refines to 12x12, circles SNAP APART into crisp colored sheets!
        mesh_lbl_12 = MathTex(r"\text{Mesh } 12\times 12:\;\; \sigma_i = +2 \text{ LOCKED!}", font_size=20, color=GREEN).move_to([-3.72, -2.90, 0])
        stage_lbl_ok = MathTex(r"i \ge i_0:\; \eta_i + \beta_i < \Delta_{\mathrm{lens}} \text{ (every cap crisp!)}", font_size=19, color=GREEN).move_to([2.77, -1.96, 0])

        self.play(
            ReplacementTransform(grid_6, grid_12),
            ReplacementTransform(mesh_lbl_6, mesh_lbl_12),
            slider_dot.animate.move_to([4.75, -2.88, 0]).set_color(GREEN),
            FadeOut(blur_txt),
            ReplacementTransform(c_left, r_left),
            ReplacementTransform(c_mid, r_mid),
            ReplacementTransform(c_right, r_right),
            ReplacementTransform(stage_lbl, stage_lbl_ok),
            run_time=1.5,
        )
        self.play(FadeIn(r_tags), Indicate(gate_tag, color=RED, scale_factor=1.20), run_time=0.8)
        self.wait(1.0)

        # --- 5. Climax: Scale-0+ Germ Takeaway (prod Z / oplus Z -> Pure Finite Collision!) ---
        body_all = VGroup(
            top_band, top_hdr, b1, b1_t, b1_sheets, a1, a1_l, b2, b2_t, b2_sheets, a2, a2_l, b3, b3_t, b3_sub,
            mesh_card, mesh_hdr, grid_12, mesh_lbl_12,
            scope_card, scope_hdr, track, gate_line, gate_tag, slider_dot, stage_lbl_ok,
            r_left, r_mid, r_right, r_tags,
        )
        self.play(FadeOut(body_all), run_time=0.7)

        germ_card = make_card(12.20, 3.95, TINT_GREEN, GREEN, 2.4).move_to([0.0, -0.35, 0])
        germ_hdr = Tex(
            r"\textbf{Scale-$0^+$ Germ \;$\prod \mathbb{Z} / \bigoplus \mathbb{Z}$ \;=\; Finite Integer Collision!}",
            font_size=30, color=GREEN,
        ).move_to([0.0, 1.12, 0])
        germ_eq1 = MathTex(
            r"(\,\underbrace{-7,\; 13,\; 0,\; 5}_{\text{blurry } i < i_0 \;\in\; \bigoplus \mathbb{Z}} \;\Big|\; \underbrace{2,\; 2,\; 2,\; 2,\; \dots}_{\text{resolved tail } i \ge i_0}\,) \;\equiv\; (0,\; 0,\; 0,\; 0 \mid 2,\; 2,\; 2,\; \dots)",
            font_size=26, color=INK,
        ).move_to([0.0, 0.05, 0])
        germ_eq2 = MathTex(
            r"\text{At ANY single finite stage } i \ge \max(i_0, k):\qquad \sigma_i = +2 \quad\text{AND}\quad p^k \mid \sigma_i \;\Longrightarrow\; \bot!",
            font_size=25, color=RED,
        ).move_to([0.0, -1.10, 0])
        germ_foot = Tex(
            r"\mbox{Nothing mystical happens at $\infty$: just zoom past the finitely many coarse scales where blur $\ge \Delta_{\mathrm{lens}}$!}",
            font_size=20, color=MUTED,
        ).move_to([0.0, -1.86, 0])

        self.play(FadeIn(germ_card), FadeIn(germ_hdr), Write(germ_eq1), run_time=1.3)
        self.play(Write(germ_eq2), FadeIn(germ_foot), run_time=1.2)
        self.play(Indicate(germ_eq2, color=GOLD, scale_factor=1.05), run_time=0.9)
        self.wait(2.2)
