"""[COMPUTED] Finite sector and comb checks; [HEURISTIC] bordism drawings.
Run python3 -B endgame-geometry/checks/make_figure_one_sector.py from repo root.
"""
import sys
sys.dont_write_bytecode=True
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch, FancyArrowPatch, Polygon
from sector_comb import comb, rot, circ, bottleneck

INK="#142e43"; RED="#ba3e38"; GREY="#496374"; LINE="#cedce4"
BLUE,ORANGE,GREEN="#13679c","#ae5315","#00806d"
COL=[BLUE,ORANGE,GREEN]; TINT=["#d9ecf8","#fae7d6","#d7f2eb"]
mpl.rcParams.update({"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans",
                     "mathtext.default":"regular","font.size":14})
OUT=Path(__file__).resolve().parents[1]/"figures"/"fig_one_sector.png"

def t(a,x,y,s,size=14,c=INK,b=False,ha="center"):
    assert size>=11
    return a.text(x,y,s,ha=ha,va="center",fontsize=size,color=c,linespacing=1.32,
                  weight="bold" if b else "normal",zorder=15)

def line(a,x,y,u,v,c=LINE,w=1.3):
    a.plot([x,u],[y,v],color=c,lw=w,zorder=1)

def disk(a,x,y,r,fc,ec="none",w=1.6,z=5):
    a.add_patch(Circle((x,y),r,fc=fc,ec=ec,lw=w,zorder=z))

def pos(x,y,r,angle):
    u=np.deg2rad(angle)
    return x+r*np.cos(u),y+r*np.sin(u)

def arrow(a,xy,uv,c=INK,w=1.8,s=15):
    a.add_patch(FancyArrowPatch(xy,uv,arrowstyle="-|>",mutation_scale=s,lw=w,
                                color=c,shrinkA=0,shrinkB=0,zorder=7))

def arc(a,x,y,r,lo,hi,c,w=2,tip=False,z=3):
    u=np.linspace(lo,hi,120)
    a.plot(*pos(x,y,r,u),color=c,lw=w,zorder=z,solid_capstyle="round")
    if tip:
        arrow(a,pos(x,y,r,hi-min(8,abs(hi-lo)*.45)),pos(x,y,r,hi),c,w,16)

def panel(a,key,heading):
    a.set(xlim=(0,8.7),ylim=(0,6.1),aspect="equal")
    a.axis("off")
    disk(a,.40,5.73,.215,INK)
    t(a,.40,5.73,key,15,"white",True)
    t(a,.79,5.73,heading,16 if key=="a" else 17,INK,True,"left")
    line(a,.18,5.34,8.52,5.34)

def sector(a):
    panel(a,"a","A detector-level sector is a flat line bundle on the quotient")
    x,y,r=2.25,2.86,1.54
    for k in range(3):
        assert {j%3 for j in range(9) if j//3==k}=={0,1,2}
        # Closed initial point; open terminal point on the offset arc.
        u=120*k
        arc(a,x,y,r,u,u+120,COL[k],5)
        arc(a,x,y,r+.19,u+2,u+118,COL[k],1.8)
        disk(a,*pos(x,y,r+.19,u+2),.048,COL[k])
        disk(a,*pos(x,y,r+.19,u+118),.048,"white",COL[k],1.45)
    for j in range(9):
        a.scatter(*pos(x,y,r,40*j),marker=["o","s","^"][j%3],s=172,
                  color=COL[j//3],edgecolors="white",lw=1.5,zorder=8)
    arc(a,x,y,.94,0,120,INK,2.25,True)
    t(a,x,y+.30,r"$\lambda$",17,INK,True)
    t(a,x,y-.20,r"$\mu_9$",19,INK,True)
    t(a,x,y-.65,"p = 3",13,GREY)
    t(a,4.47,4.61,"Three half-open sectors",15,INK,True,"left")
    t(a,4.47,4.16,"Each takes one point from\neach coset of μ₃ in μ₉.",14,GREY,False,"left")
    for k in range(3):
        a.scatter(4.57+1.28*k,3.55,marker=["o","s","^"][k],s=114,color=INK,zorder=6)
        t(a,4.75+1.28*k,3.55,f"coset {k}",12.5,INK,False,"left")
    line(a,4.46,3.17,8.40,3.17)
    t(a,4.47,2.78,"At the finer stage",15,INK,True,"left")
    t(a,4.47,2.31,"One character gives one flat line.\nOne sector here gives three.",14,GREY,False,"left")
    t(a,4.47,1.49,r"$E_A=\bigoplus_{\chi\in A}L_\chi$",17,BLUE,True,"left")
    t(a,4.35,.47,r"Rotate by a generator $\lambda$ of $\mu_3$   =   tensor with $L_\lambda$",15,INK,True)

def blob(a,x,y,idx=0):
    a.add_patch(Ellipse((x,y),.72,.48,fc=TINT[idx],ec=COL[idx],lw=1.65,zorder=6))
    t(a,x,y,"CP²",12,COL[idx],True)

def ring(a,x,y,r):
    disk(a,x,y,r,"#e3edf2",GREY,1.4)
    disk(a,x,y,r*.50,"white",GREY,1.3)

def bordism(a):
    panel(a,"b","Closed model: the rotation is a bordism")
    t(a,2.05,5.00,"X = (S¹ × S³) # 3 CP²",14,INK,True)
    t(a,6.62,5.00,r"$C_m\times$ CP²: sheets permuted",14,INK,True)
    x,y=2.04,3.84
    ring(a,x,y,.67)
    for j in range(3):
        blob(a,*pos(x,y,.67,90+120*j),j)
    arc(a,x,y,1.04,113,182,BLUE,1.85,True)
    t(a,x,y,"X",13,INK,True)
    a.add_patch(Polygon([(3.05,4.27),(4.15,4.05),(5.39,4.27),(5.39,3.41),
                         (4.15,3.63),(3.05,3.41)],fc="#e9f0f4",ec=GREY,lw=1.3))
    t(a,4.21,3.84,"lift of W",13,INK,True)
    arrow(a,(5.49,3.84),(5.96,3.84),GREY)
    for j in range(3):
        blob(a,*pos(6.72,3.78,.61,90+j*120),j)
    arc(a,6.72,3.78,.99,335,410,BLUE,1.85,True)
    arrow(a,(2.04,2.96),(2.04,2.40),GREY)
    arrow(a,(6.72,2.99),(6.72,2.34),GREY)
    t(a,4.27,2.70,"quotient by C₃",13,GREY)
    a.add_patch(Polygon([(2.39,2.15),(3.61,1.99),(5.25,1.99),(6.68,2.01),
                         (6.68,1.52),(5.25,1.54),(3.61,1.54),(2.39,1.38)],
                        fc=TINT[0],ec=BLUE,lw=1.45,zorder=1))
    ring(a,2.04,1.77,.49)
    blob(a,1.49,1.77)
    t(a,2.04,1.77,"B",12,INK,True)
    t(a,4.37,1.77,"W",15,BLUE,True)
    blob(a,6.72,1.77)
    t(a,2.04,.99,"B = (S¹ × S³) # CP²",13.5,INK,True)
    t(a,6.14,.99,"σ(B) copies of CP², trivial covering",13,INK,True)
    t(a,4.35,.57,r"$\Omega_4(BC_m)\cong\mathbf{Z}$, detected by signature",15,INK,True)
    t(a,4.35,.21,"all sectors are compared at the trivial end",12,GREY)

def track_data():
    N,p=6,3
    positive,negative=comb(N),comb(N-1)
    moved=rot(negative,p)
    choices=[list(zip(moved,negative[j:]+negative[:j])) for j in range(N-1)]
    def cost(pairs):
        return max(circ(x,y) for x,y in pairs)
    pairs=min(choices,key=cost)
    assert set(rot(positive,p))==set(positive)
    assert cost(pairs)==bottleneck(moved,negative)==F(1,15)==F(1,p*(N-1))
    assert all((y-x)%1==F(1,15) for x,y in pairs)
    assert len(positive)-len(negative)==1
    print("PASS signed count 1, displacement 1/3, maximum matching track",cost(pairs))
    return positive,negative,pairs

def comb_panel(a):
    panel(a,"c","The comb: short tracks are not enough")
    positive,negative,pairs=track_data()
    x,y=2.34,2.91
    for r in [1.21,1.61]:disk(a,x,y,r,"white" if r==1.21 else "none",LINE,1.5,2)
    def theta(f): return 90+360*float(f)
    for u in positive:
        disk(a,*pos(x,y,1.21,theta(u)),.095,BLUE,"white",1,9)
    for u,v in pairs:
        angle=theta(u)
        arc(a,x,y,1.61,angle,angle+20.5,ORANGE,1.85,True)
        disk(a,*pos(x,y,1.61,angle),.043,ORANGE,z=8)
        disk(a,*pos(x,y,1.61,theta(v)),.088,"white",ORANGE,2.2,9)
    arc(a,x,y,1.99,90,210,INK,2.5,True)
    t(a,x,y+.19,r"$\mathrm{R}/\mathrm{Z}$",18,INK,True)
    t(a,x,y-.24,"N = 6,  p = 3",13,GREY)
    t(a,4.50,4.66,"Two combs, one circle",15,INK,True,"left")
    disk(a,4.61,4.16,.09,BLUE)
    t(a,4.86,4.16,"Six positive points k/6",13.5,INK,False,"left")
    disk(a,4.61,3.72,.09,"white",ORANGE,2.2)
    t(a,4.86,3.72,"Five negative points k/5",13.5,INK,False,"left")
    t(a,4.5,3.21,"Radii separated for clarity.",13,GREY,False,"left")
    line(a,4.5,2.90,8.41,2.90)
    arrow(a,(4.52,2.52),(4.98,2.52),INK)
    t(a,5.12,2.52,"Rotate by 1/3 turn.",13,INK,True,"left")
    arrow(a,(4.52,2.09),(4.98,2.09),ORANGE)
    t(a,5.12,2.09,"Match back by 1/15.",13,ORANGE,True,"left")
    t(a,4.5,1.49,"Positive points already match.\nOnly the negatives need tracks.",13,GREY,False,"left")
    t(a,4.35,.51,"Signed count 1. Short matching is not an action.",14,INK,True)

def slice_icon(a,x,y,c):
    a.add_patch(Polygon([(x-.33,y-.19),(x+.25,y-.19),(x+.34,y+.19),(x-.24,y+.19)],
                        fc="white",ec=c,lw=1.65,zorder=6))
    line(a,x-.26,y-.17,x+.28,y+.17,c)
    disk(a,x,y,.053,c,z=7)

def missing(a):
    panel(a,"d","Hypothetical action: two honest objects, one missing")
    for j,(x,title,c,bg) in enumerate([(1.53,"One slice",BLUE,"#f0f7fc"),
                                        (4.35,"A formal orbit",GREEN,"#edf9f6"),
                                        (7.17,"Problem A",RED,"#fff8f7")]):
        a.add_patch(FancyBboxPatch((x-1.29,1.19),2.58,3.77,boxstyle="round,pad=0,rounding_size=.13",
                                    edgecolor=c,facecolor=bg,lw=1.65,ls=(0,(5,3)) if j==2 else "-"))
        t(a,x,4.60,title,15,c,True)
        if j==0:
            slice_icon(a,x,3.73,c)
            text="P × CP²\nNo group action"
        elif j==1:
            for k in range(3):
                slice_icon(a,*pos(x,3.67,.41,90+120*k),c)
            arc(a,x,3.67,.78,344,409,c,1.6,True)
            text="$p^k$ labelled copies\nof the slice\nfree $C_{p^k}$ action on the labels"
        else:
            t(a,x,3.70,"?",34,c,True)
            text="A cycle carrying the\ncontrol data,\nwith equal sector weights"
        t(a,x,2.52 if j else 2.60,text,12 if j else 12.8,INK)
        t(a,x,1.68,r"Total $p^k$" if j==1 else "Total 1",15,c,True)
    t(a,4.35,.71,"The algebra supplies classes. The missing objects are cycles.",14,INK,True)

def main():
    fig=plt.figure(figsize=(18,13),dpi=100,facecolor="white")
    panels=[]
    for i,draw in enumerate((sector,bordism,comb_panel,missing)):
        left=.20+8.90*(i%2); bottom=6.78-6.32*(i//2)
        a=fig.add_axes([left/18,bottom/13,8.70/18,6.10/13])
        panels.append(a)
        draw(a)
    fig.add_artist(plt.Line2D([.5,.5],[.066,.977],transform=fig.transFigure,color=LINE,lw=1.5))
    fig.add_artist(plt.Line2D([.025,.975],[6.67/13]*2,transform=fig.transFigure,color=LINE,lw=1.5))
    fig.text(.5,.026,"Schematic; not a proof.",fontsize=12.5,color=GREY,ha="center")
    fig.canvas.draw()
    renderer=fig.canvas.get_renderer()
    for a in panels:
        boxes=[label.get_window_extent(renderer) for label in a.texts]
        for j,b in enumerate(boxes):
            assert a.bbox.contains(b.x0,b.y0) and a.bbox.contains(b.x1,b.y1),a.texts[j]
            for k,h in enumerate(boxes[:j]):
                assert not b.overlaps(h),(a.texts[j],a.texts[k])
    fig.savefig(OUT,dpi=100,facecolor="white")
    plt.close(fig)
    assert plt.imread(OUT).shape[:2]==(1300,1800)
    print("PASS",OUT.name,"1800 × 1300; text bounds and clearance")

if __name__=="__main__":
    try:
        main()
    except Exception:
        print("FAIL make_figure_one_sector");raise
