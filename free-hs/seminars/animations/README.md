# Manim Community Animations (`geom-free-hs-gt6`)

Complete 6-clip **1080p60** animation pack rendered with **Manim Community v0.22.1** on the matching warm seminar whiteboard palette (`#fcfbf7`, `#ece7dc`, `#cbbba0`) for direct insertion into the 4-part live seminar decks and 8-episode YouTube arc.

## Rendered MP4 Clips (`rendered/`)

| Ep | Clip | Scene / Script | Resolution & FPS | Duration | Size | Companion Whiteboard & Seminar |
|---|---|---|---:|---:|---:|---|
| **Ep 2** | [`CantorSliceLift.mp4`](rendered/CantorSliceLift.mp4) | `CantorSliceLift` in [`cantor_slice_lift.py`](cantor_slice_lift.py) | 1920×1080 @ 60 fps | 16.73 s | 1.9 MB | `wb02` · Seminar 1 (Prop. 2.1: $p^k$-covering tower, shrinking $1$-LC loop, Cantor slice $U\times\mathbb{Z}_p \subset \mathbb{R}^N$, Yang $N+2 \le N$ contradiction, Menger $\mu^N$ vs. $M^N$) |
| **Ep 3** | [`CosetBumpToWheel.mp4`](rendered/CosetBumpToWheel.mp4) | `CosetBumpToWheel` in [`coset_bump_to_wheel.py`](coset_bump_to_wheel.py) | 1920×1080 @ 60 fps | 15.70 s | 1.8 MB | `wb03` · Seminar 2 (Prop. 3.1: 4 coset clusters in $\mathbb{R}^N$, Gaussian bump $\phi_{x_0}$, rigid $90^\circ$ rotation on $S^{2M-1}$, strict pullback square onto $L^{2M-1}(4)$ with $\Delta_{\mathrm{lens}} > 0$) |
| **Ep 4** | [`SheetPeelingBalls.mp4`](rendered/SheetPeelingBalls.mp4) | `SheetPeelingBalls` in [`sheet_peeling_balls.py`](sheet_peeling_balls.py) | 1920×1080 @ 60 fps | 20.75 s | 2.8 MB | `wb04` · Seminar 2 (Prop. 4.1 / Thm. 5.2: 4 geodesic balls on $L^{2M-1}(p^k)$, $\Delta_{\mathrm{lens}} > 0$ cap separation, ball-by-ball peeling, zero-diagonal block matrix $\implies \mathrm{Sign}_{G_i}(g) = 0$) |
| **Ep 6** | [`ThreeCylinderIota.mp4`](rendered/ThreeCylinderIota.mp4) | `ThreeCylinderIota` in [`three_cylinder_iota.py`](three_cylinder_iota.py) | 1920×1080 @ 60 fps | 16.70 s | 2.1 MB | `wb05` · Seminar 3 (§5.3: $J = 2E - 1$ wave flip, 3 literal cylinder cobordisms encoding $4\times 2$ Lagrangian $\iota \implies \sigma = +2$, linear $C_p$ on $\mathbb{CP}^2$ 3-fixed-point gate) |
| **Ep 7** | [`MicroscopeGateI0.mp4`](rendered/MicroscopeGateI0.mp4) | `MicroscopeGateI0` in [`microscope_gate_i0.py`](microscope_gate_i0.py) | 1920×1080 @ 60 fps | 15.35 s | 2.3 MB | `wb06` · Seminar 4 (§6.1: 2-tier cover $E_{a_i}\to E_k\to Y$, $3\times 3\to 6\times 6\to 12\times 12$ mesh refinement, coset clouds snapping crisp across Gate $i=i_0$, scale-$0^+$ germ) |
| **Ep 7** | [`CharacterWheelCollapse.mp4`](rendered/CharacterWheelCollapse.mp4) | `CharacterWheelCollapse` in [`character_wheel_collapse.py`](character_wheel_collapse.py) | 1920×1080 @ 60 fps | 23.70 s | 2.8 MB | `wb07` · Seminar 4 (Thm. 6.1: $C_9 \to C_3$ 3-to-1 collapse, $C_8 \to C_2$ 4-to-1 even-prime parity fix, head-on collision $\sigma_i = +2$ vs. $p^k \mid \sigma_i$) |

## Re-rendering Locally

```bash
cd subprojects/geom-free-hs-gt6/seminars/animations

# Render all 6 broadcast 1080p60 MP4s
for pair in \
  "cantor_slice_lift.py:CantorSliceLift" \
  "coset_bump_to_wheel.py:CosetBumpToWheel" \
  "sheet_peeling_balls.py:SheetPeelingBalls" \
  "three_cylinder_iota.py:ThreeCylinderIota" \
  "microscope_gate_i0.py:MicroscopeGateI0" \
  "character_wheel_collapse.py:CharacterWheelCollapse"; do
  IFS=':' read -r script scene <<< "$pair"
  manim -qh --media_dir /tmp/manim_build "$script" "$scene"
  cp "/tmp/manim_build/videos/${script%.py}/1080p60/${scene}.mp4" rendered/
done
```
