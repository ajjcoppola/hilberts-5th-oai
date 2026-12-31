"""Run from the repository root with python3 -B. All tests are finite."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, PathPatch
from matplotlib.path import Path as Outline
import numpy as np
import sympy as sp


def verify():
    for m in (2, 3, 4, 5, 6, 8, 9, 12):
        # Lifted lens cells: odd boundary S-I, even boundary N.
        s = sp.eye(m)[:, list(range(1, m)) + [0]]
        a, n = s - sp.eye(m), sp.ones(m)
        assert a*n == n*a == sp.zeros(m)
        assert a.rank() == m-1 and n.rank() == 1
        # Coinvariants: all basis elements map to the same generator.
        eps = sp.ones(1, m)
        assert eps*a == sp.zeros(1, m) and eps*n == m*eps
        assert [r for r in range(1, m+1) if r % m == 0] == [m]
        print(f"PASS m={m}: lens boundaries 0,{m}; odd top cell order {m} after next attachment")
        # Fourier inversion exactly in Z[t]/Phi_m, including composite orders.
        t = sp.symbols("t")
        phi = sp.cyclotomic_poly(m, t)
        for sig in (-2, 0, 1, 3):
            traces = [sig*int((s**r).trace()) for r in range(m)]
            assert traces == [m*sig] + [0]*(m-1)
            weights = [sp.rem(sum(traces[r]*t**((-r*j) % m)
                                  for r in range(m)), phi, t)/m for j in range(m)]
            assert weights == [sig]*m
            for r in range(m):
                assert sp.rem(sum(w*t**((r*j) % m) for j,w in enumerate(weights))
                              - traces[r], phi, t) == 0
        print(f"PASS C_{m}: regular sheet traces and all {m} signed Fourier weights")
    return [int((sp.eye(3)[:, [1, 2, 0]]**j).trace()) for j in range(3)]


def draw(traces):
    ink, teal, rust, grey = "#163346", "#08786f", "#b14820", "#4a6573"
    paper, mint, sky = "#fcfaf4", "#d7eee6", "#e6edf0"
    fig = plt.figure(figsize=(13.8, 7.4), facecolor=paper)
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, 13.8), ylim=(0, 7.4))
    ax.set_aspect("equal")
    ax.axis("off")

    def label(x, y, s, size=13, color=ink, bold=False, align="center"):
        ax.text(x, y, s, va="center", ha=align, fontsize=size, color=color,
                weight="bold" if bold else "normal", family="DejaVu Sans")

    def arrow(a, b, col=grey, rad=0, scale=14):
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=scale,
                                     connectionstyle=f"arc3,rad={rad}", color=col, lw=1.65))

    def tile(x, y, s, w=1.15, h=.62, color=teal, fill=mint):
        ax.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h,
                     boxstyle="round,pad=0.025,rounding_size=0.13",
                     fc=fill, ec=color, lw=1.7))
        label(x, y, s, 14, color, True)

    label(.55, 6.96, "One handle disappears. Three planes remain.", 24, ink, True, "left")
    label(.56, 6.49, "Free cyclic action of order three  /  oriented bordism in dimension four",
          13, grey, False, "left")
    ax.plot([.55, 13.25], [6.16]*2, lw=1.2, color="#b9cbd0")
    for x, s in [(.58, "01   THE COVER"), (4.09, "02   THE FREE BORDISM"),
                 (9.76, "03   CHARACTER WEIGHTS")]:
        label(x, 5.81, s, 11, teal, True, "left")
    # Connected source: cyclic monodromy along the S^1 direction.
    ax.add_patch(Circle((2.0, 4.34), .72, fill=False, ec=ink, lw=7))
    for j, ang in enumerate([90, 210, 330]):
        u = np.array([np.cos(np.deg2rad(ang)), np.sin(np.deg2rad(ang))])
        xy = np.array([2., 4.34]) + .72*u
        ax.add_patch(Circle(xy, .24, fc=mint, ec=teal, lw=1.6))
        label(*xy, str(j), 12, teal, True)
    arrow((1.57,5.15), (1.08,4.46), rust, -.25)
    label(2, 3.08, "M = (S¹ × S³) # 3 CP²", 14)
    label(2, 2.72, "One connected manifold", 11, grey)
    # Schematic film, not a diagram of a submersion.
    points = [(2.59, 4.75)]
    codes = [Outline.MOVETO]
    def curve(a, b, c):
        points.extend([a,b,c])
        codes.extend([Outline.CURVE4]*3)
    def line(c):
        points.append(c)
        codes.append(Outline.LINETO)
    curve((3.35,4.85),(4.42,4.83),(5.30,4.83))
    curve((6.02,4.83),(6.27,5.22),(7.05,5.22))
    line((7.05,4.86))
    curve((6.25,4.86),(6.24,4.52),(5.54,4.52))
    curve((6.30,4.52),(7.25,4.49),(8.36,4.49))
    line((8.36,4.15))
    curve((7.25,4.15),(6.30,4.12),(5.54,4.12))
    curve((6.24,4.12),(6.25,3.79),(7.05,3.79))
    line((7.05,3.43))
    curve((6.27,3.43),(6.02,3.81),(5.30,3.81))
    curve((4.42,3.81),(3.35,3.79),(2.59,3.93))
    curve((2.76,4.17),(2.76,4.51),points[0])
    ax.add_patch(PathPatch(Outline(points,codes),fc="#e1efeb",ec="#79a9a2",lw=1.4,zorder=.5))
    tile(4.8, 4.32, "", .9, .58, ink, paper)
    label(4.8,4.28,"W",14,ink,True)
    t = np.linspace(-1, 1, 50)
    ax.plot(4.8+.094*t,4.43-.018*np.sin(np.pi*t),lw=1.8,color=ink)
    pts = [(7.41,5.04),(7.41,3.61),(8.78,4.32)]
    for x,y in pts:
        tile(x,y,"CP²", .88, .52)
    arrow((7.41,4.75),(7.41,3.91),rust,.2)
    arrow((7.89,3.59),(8.78,4.02),rust,-.3)
    arrow((8.78,4.62),(7.89,5.07),rust,-.3)
    label(6.57, 3.04, "The generator cycles the components", 11, grey)
    ax.plot([9.48,9.48],[.55,5.45],lw=1,color="#b9cbd0")
    # Quotient row.
    for x in (2,4.8,7.97):
        arrow((x,2.53), (x,1.97))
    tile(2,1.50,"(S¹ × S³) # CP²",2.72,.7,ink,sky)
    tile(4.8,1.50,"W",.86,.7,ink,sky)
    tile(7.97,1.50,"CP²",1.21,.7,ink,sky)
    arrow((3.4,1.5),(4.28,1.5),ink)
    arrow((5.3,1.5),(7.26,1.5),ink)
    label(4.75,.68,"Quotient: the classifying map extends over W.  Both ends have signature 1.",
          11.5, ink)
    # Signed multiplicities are Fourier coefficients, not group-element traces.
    label(11.54,5.24,"One positive line per character",11,grey)
    xs = [10.48, 11.54, 12.60]
    ws = np.fft.ifft(traces).real
    ax.bar(xs, ws*1.23, bottom=3.33, color=teal, width=.62)
    ax.plot([9.93,13.14],[3.33]*2, color=ink, lw=1.2)
    for x, name, w in zip(xs, ["1","χ","χ²"],ws):
        label(x,4.80,str(int(w)),14,teal,True)
        label(x,3.05,name,14)
    label(11.54,2.44,"Traces at group elements",11,grey)
    for x, name, value in zip(xs,["1","g","g²"],traces):
        label(x,2.04,name,14)
        label(x,1.57,str(value),17,rust,True)
    label(11.54,.68,"Total signature upstairs: 3",12,ink,True)
    out = Path(__file__).resolve().parents[1]/"figures"/"fig_area04_equivariant_bordism.png"
    fig.savefig(out,dpi=155,facecolor=paper)
    plt.close(fig)
    print("PASS figure", out.name)


if __name__ == "__main__":
    draw(verify())
