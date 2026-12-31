"""[COMPUTED] Round 2 figures for circle_lens_digest.md: fig_trichotomy.png, fig_cp2_three_lines.png.
Style copied from checks/geometry.py (1400 x 700, white, navy ink, blue/orange/green accents).
Run: python3 -B endgame-geometry/checks/circle_lens_figures.py"""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, FancyArrowPatch, Rectangle

OUT = Path(__file__).resolve().parents[1] / "figures"
INK = "#142e43"; RED = "#ba3e38"; GREY = "#496374"; LINE = "#cedce4"
BLUE, ORANGE, GREEN = "#13679c", "#ae5315", "#00806d"
COL = [BLUE, ORANGE, GREEN]; TINT = ["#d9ecf8", "#fae7d6", "#d7f2eb"]
mpl.rcParams.update({"font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans"})

def txt(x, y, t, size=14, c=INK, b=False, ha="center", **kw):
    return ax.text(x, y, t, ha=ha, va="center", fontsize=size, color=c,
                   weight="bold" if b else "normal", zorder=9, **kw)

def line(x, y, X, Y, c=LINE, w=1.6, style="-", z=1):
    ax.plot([x, X], [y, Y], color=c, linewidth=w, linestyle=style, zorder=z)

def arrow(x, y, X, Y, c=GREY, rad=0.0, w=1.8):
    ax.add_patch(FancyArrowPatch((x, y), (X, Y), arrowstyle="-|>", mutation_scale=14, color=c,
                                 lw=w, zorder=6, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}"))

def start(title):
    global fig, ax
    fig = plt.figure(figsize=(14, 7), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 14), ylim=(0, 7), aspect="equal")
    ax.axis("off")
    txt(7, 6.54, title, 22, b=True)
    line(.43, 6.15, 13.57, 6.15)

def save(name):
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    bounds = [t.get_window_extent(r) for t in ax.texts]
    assert all(b.x0 >= 4 and b.x1 <= 1396 and b.y0 >= 4 and b.y1 <= 696 for b in bounds)
    bad = [(ax.texts[i].get_text(), ax.texts[j].get_text())
           for i, a in enumerate(bounds) for j, b in enumerate(bounds) if j > i and a.overlaps(b)]
    assert not bad, bad
    path = OUT / ("fig_" + name + ".png")
    fig.savefig(path, dpi=100, facecolor="white")
    plt.close(fig)
    assert plt.imread(path).shape[:2] == (700, 1400)
    print("PASS", path.name, "1400 x 700, text bounds and pairwise clearance")

def cp2_icon(x, y, s, c):
    ax.add_patch(Polygon([(x - s / 2, y - s / 2.6), (x + s / 2, y - s / 2.6), (x - s / 2, y + s / 1.6)],
                         closed=True, facecolor="white", edgecolor=c, lw=1.5, zorder=5))

# ---------------------------------------------------------------- trichotomy
def trichotomy():
    start("Three kinds of free orbit, seen by a fibre of an invariant map")
    for xs in (4.67, 9.33):
        line(xs, 1.25, xs, 5.95)
    cx = [2.33, 7.0, 11.67]
    heads = [r"$G = C_m$  (here m = 5)", r"$G = S^1$", r"$G = \mathbb{Z}_p$  (here p = 3)"]
    for x, h, c in zip(cx, heads, COL):
        txt(x, 5.72, h, 16, c=c, b=True)
    # panel 1: m points x CP^2
    x0, y0, R = cx[0], 3.55, 1.15
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(x0 + R * np.cos(t), y0 + R * np.sin(t), color=LINE, lw=1.4, zorder=1)
    for j in range(5):
        a = np.pi / 2 + 2 * np.pi * j / 5
        px, py = x0 + R * np.cos(a), y0 + R * np.sin(a)
        ax.add_patch(Circle((px, py), .09, color=BLUE, zorder=6))
        cp2_icon(px + .26 * np.cos(a), py + .26 * np.sin(a), .3, BLUE)
        b = a + 2 * np.pi / 5
        arrow(x0 + .72 * np.cos(a + .25), y0 + .72 * np.sin(a + .25),
              x0 + .72 * np.cos(b - .25), y0 + .72 * np.sin(b - .25), c=GREY, rad=.25, w=1.3)
    txt(x0, y0, "g", 13, c=GREY)
    txt(x0, 1.98, r"fibre = m points $\times\ \mathbb{CP}^2$", 13)
    txt(x0, 1.58, r"$\sigma = m$, Sign(g) = 0 for g $\neq$ 1: regular", 12, c=GREY)
    # panel 2: S^1 x CP^2 = boundary of D^2 x CP^2
    x0, y0, R = cx[1], 3.55, 1.15
    ax.add_patch(Circle((x0, y0), R, facecolor=TINT[1], edgecolor="none", zorder=1))
    ax.plot(x0 + R * np.cos(t), y0 + R * np.sin(t), color=ORANGE, lw=3, zorder=3)
    arrow(x0 + R * np.cos(.3), y0 + R * np.sin(.3), x0 + R * np.cos(.9), y0 + R * np.sin(.9),
          c=ORANGE, rad=.18, w=2.2)
    cp2_icon(x0 + R + .35, y0 - .05, .34, ORANGE)
    ax.add_patch(Circle((x0, y0), .07, color=GREY, zorder=6))
    txt(x0, y0 - .38, r"$D^2$ (centre fixed)", 11, c=GREY)
    txt(x0, 1.98, r"fibre = $S^1 \times \mathbb{CP}^2 = \partial(D^2 \times \mathbb{CP}^2)$", 13)
    txt(x0, 1.58, "AS defect 0; one orbit counts with weight 0", 12, c=GREY)
    # panel 3: Cantor orbit coloured
    x0 = cx[2]; L = 3.6; left = x0 - L / 2
    levels = [(4.75, [(0, 1)])]
    ints = [(0.0, 1.0)]
    ys = [4.75, 4.05, 3.35, 2.8]
    for k, y in enumerate(ys):
        if k > 0:
            ints = [(a + (b - a) * j / 3 + (b - a) * .06, a + (b - a) * (j + 1) / 3 - (b - a) * .06)
                    for a, b in ints for j in range(3)]
        for idx, (a, b) in enumerate(ints):
            colour = INK if k == 0 else COL[(idx // (3 ** (k - 1))) % 3] if k == 1 else COL[(idx // 3 ** (k - 1)) % 3]
            ax.plot([left + L * a, left + L * b], [y, y], color=colour,
                    lw=7 if k < 3 else 4, solid_capstyle="butt", zorder=4)
    txt(left - .12, ys[0], "1", 12, c=INK, ha="right")
    txt(left - .12, ys[1], r"$p^{-1}$", 12, c=GREY, ha="right")
    txt(left - .12, ys[2], r"$p^{-2}$", 12, c=GREY, ha="right")
    txt(x0, 4.4, r"level-1 colours: cosets of $p\mathbb{Z}_p$", 11, c=GREY)
    txt(x0, 2.45, r"1 = $p^k\cdot d$ ?   impossible", 14, c=RED, b=True)
    txt(x0, 1.98, r"fibre = Cantor orbit $\times\ \mathbb{CP}^2$ in $p^k$ clopen colours", 13)
    txt(x0, 1.58, "degree is additive over disjoint opens and invariant", 12, c=GREY)
    line(.43, 1.15, 13.57, 1.15)
    txt(7, .62, "Exact when the fibre has a global $p^k$-colouring (one orbit, or any totally disconnected fibre). "
                "Otherwise it is a model.", 12.5)
    save("trichotomy")

# ---------------------------------------------------------------- CP^2 three lines
def cp2_three_lines():
    start("CP² from a triangle: three invariant lines, three circles on one torus")
    # moment triangle
    v0, v1, v2 = np.array([1.0, 2.05]), np.array([5.6, 2.05]), np.array([1.0, 5.75])
    q = (v0 + v1 + v2) / 3
    mA = (v0 + v2) / 2          # left edge z1=0, circle (1,0)
    mB = (v0 + v1) / 2          # bottom edge z2=0, circle (0,1)
    mC = (v1 + v2) / 2          # hypotenuse z0=0, circle (1,1)
    ax.add_patch(Polygon([v0, mB, q, mA], closed=True, facecolor=TINT[0], edgecolor="none", zorder=1))
    ax.add_patch(Polygon([mB, v1, mC, q], closed=True, facecolor=TINT[1], edgecolor="none", zorder=1))
    ax.add_patch(Polygon([q, mC, v2, mA], closed=True, facecolor="#edf1f3", edgecolor="none", zorder=1))
    line(*v0, *v2, c=BLUE, w=4, z=3); line(*v0, *v1, c=ORANGE, w=4, z=3); line(*v1, *v2, c=GREEN, w=4, z=3)
    for m, c in [(mA, BLUE), (mB, ORANGE), (mC, GREEN)]:
        line(*q, *m, c=c, w=2, style="--", z=3)
    for v in (v0, v1, v2):
        ax.add_patch(Circle(v, .08, color=INK, zorder=6))
    ax.add_patch(Circle(q, .07, color=INK, zorder=6))
    txt(q[0] + .28, q[1] + .2, "q", 13)
    txt(v0[0] - .1, v0[1] - .3, "[1:0:0]", 11, c=GREY)
    txt(v1[0] + .05, v1[1] - .3, "[0:1:0]", 11, c=GREY)
    txt(v2[0] + .62, v2[1] + .02, "[0:0:1]", 11, c=GREY)
    txt(.62, 3.9, r"$z_1=0$", 12, c=BLUE, rotation=90)
    txt(3.3, 1.78, r"$z_2=0$", 12, c=ORANGE)
    txt(3.95, 4.3, r"$z_0=0$", 12, c=GREEN, rotation=-39)
    txt(1.95, 2.6, r"$Y_-$", 13, c=BLUE, b=True)
    txt(4.15, 2.6, r"$Y_+$", 13, c=ORANGE, b=True)
    txt(1.75, 4.5, "ball", 12, c=GREY)
    txt(3.3, 1.33, r"$Y_\pm \cong D^2\times D^2$, $\sigma(Y_\pm)=0$; spokes = solid tori", 12, c=GREY)
    # flat torus over q
    x0, y0, s = 6.55, 1.6, 3.6
    ax.add_patch(Rectangle((x0, y0), s, s, facecolor="white", edgecolor=INK, lw=1.8, zorder=2))
    for (a, b, c) in [((x0, y0 + s * .32), (x0 + s, y0 + s * .32), BLUE),
                      ((x0 + s * .32, y0), (x0 + s * .32, y0 + s), ORANGE),
                      ((x0, y0), (x0 + s, y0 + s), GREEN)]:
        line(*a, *b, c=c, w=3.4, z=4)
    for (xa, ya, xb, yb) in [(x0 + s * .45, y0, x0 + s * .55, y0), (x0 + s * .45, y0 + s, x0 + s * .55, y0 + s),
                             (x0, y0 + s * .62, x0, y0 + s * .72), (x0 + s, y0 + s * .62, x0 + s, y0 + s * .72)]:
        arrow(xa, ya, xb, yb, c=INK, w=1.4)
    txt(x0 + s / 2, y0 - .32, r"corner torus $Z = T^2$ over q (opposite sides identified)", 11.5, c=GREY)
    # Maslov column
    xt = 10.55
    txt(xt, 5.45, r"$V = H_1(T^2;\mathbb{R})$, skew form $\Phi$", 13, ha="left")
    txt(xt, 4.85, r"A = (1,0)   meridian of $X_-$", 13, c=BLUE, ha="left")
    txt(xt, 4.35, r"B = (0,1)   meridian of $X_0$", 13, c=ORANGE, ha="left")
    txt(xt, 3.85, r"C = (1,1)   meridian of $X_+$", 13, c=GREEN, ha="left")
    txt(xt, 3.2, r"a + b $-$ c = 0 gives $\psi(a,a) = \Phi(a,b)$", 12.5, ha="left")
    txt(xt, 2.65, "Maslov triple: |σ(V; A, B, C)| = 1", 12.5, ha="left")
    txt(xt + 1.5, 1.85, "σ(CP²) = 0 + 0 + 1", 20, b=True)
    line(.43, 1.0, 13.57, 1.0)
    txt(7, .5, "Wall 1969, Theorem p. 271: σ(Y) = σ(Y₋) + σ(Y₊) − σ(V; A, B, C). The sign is fixed by orienting the corner torus.", 12)
    save("cp2_three_lines")

if __name__ == "__main__":
    trichotomy()
    cp2_three_lines()
    print("ALL CHECKS PASSED")
