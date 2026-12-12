# Manim Community Animations (`geom-free-hs-gt6`)

Broadcast-grade **1080p60** animations rendered with **Manim Community v0.22.1** on the matching warm seminar whiteboard palette (`#fcfbf7`, `#ece7dc`, `#cbbba0`) for direct insertion into the 4-part live seminar decks and YouTube episodes.

## Rendered MP4 Clips (`rendered/`)

| Clip | Scene / Script | Resolution & FPS | Duration | Size | Companion Whiteboard & Seminar |
|---|---|---:|---:|---:|---|
| [`CharacterWheelCollapse.mp4`](rendered/CharacterWheelCollapse.mp4) | `CharacterWheelCollapse` in [`character_wheel_collapse.py`](character_wheel_collapse.py) | 1920×1080 @ 60 fps | 23.70 s | 2.8 MB | `wb07` · Seminar 4 (Theorem 6.1: $C_9 \to C_3$ 3-to-1 collapse, $C_8 \to C_2$ 4-to-1 even-prime fix, head-on collision $\sigma_i = +2$ vs. $p^k \mid \sigma_i$) |
| [`SheetPeelingBalls.mp4`](rendered/SheetPeelingBalls.mp4) | `SheetPeelingBalls` in [`sheet_peeling_balls.py`](sheet_peeling_balls.py) | 1920×1080 @ 60 fps | 20.75 s | 2.8 MB | `wb04` · Seminar 2 (Theorem 5.2: 4 geodesic balls on $L^{2M-1}(p^k)$, $\Delta_{\mathrm{lens}} > 0$ sheet separation on $S^{2M-1}$, ball-by-ball peeling, zero-diagonal permutation matrix $\implies \mathrm{Sign}_{G_i}(g) = 0$) |

## Re-rendering Locally

```bash
cd subprojects/geom-free-hs-gt6/seminars/animations

# Fast 480p15 preview
manim -ql --media_dir /tmp/manim_build character_wheel_collapse.py CharacterWheelCollapse
manim -ql --media_dir /tmp/manim_build sheet_peeling_balls.py SheetPeelingBalls

# Final 1080p60 broadcast MP4s
manim -qh --media_dir /tmp/manim_build character_wheel_collapse.py CharacterWheelCollapse
cp /tmp/manim_build/videos/character_wheel_collapse/1080p60/CharacterWheelCollapse.mp4 rendered/

manim -qh --media_dir /tmp/manim_build sheet_peeling_balls.py SheetPeelingBalls
cp /tmp/manim_build/videos/sheet_peeling_balls/1080p60/SheetPeelingBalls.mp4 rendered/
```

## Remaining Planned Scenes (from `../AI_VIDEO_PRODUCTION_GUIDE.md`)

1. `CantorSliceLift` (Seminar 1 — Cantor fiber $\mathbb{Z}_p$ lifting to $p^i$-sheeted tower)
2. `CosetBumpToWheel` (Seminar 2 — Pulling back the lens space classifying map $\nu_k$)
3. `ThreeCylinderIota` (Seminar 3 — 3-cylinder reflection involution $\iota$ splitting $E$ with $\sigma_i = +2$)
4. `MicroscopeGateI0` (Seminar 4 — Stage-$i_0$ resolution threshold & dual inverse-limit bridge)
