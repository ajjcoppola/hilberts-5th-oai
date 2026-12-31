"""[COMPUTED] Three schematic figures. Run python3 -B endgame-geometry/checks/geometry.py."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Circle, Ellipse, Rectangle, FancyArrowPatch

OUT=Path(__file__).resolve().parents[1]/"figures"
INK="#142e43"; RED="#ba3e38"; GREY="#496374"; LINE="#cedce4"
BLUE,ORANGE,GREEN="#13679c","#ae5315","#00806d"
COL=[BLUE,ORANGE,GREEN]; TINT=["#d9ecf8","#fae7d6","#d7f2eb"]
mpl.rcParams.update({"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans"})

def txt(x,y,t,size=14,c=INK,b=False,ha="center",**kw):
    return ax.text(x,y,t,ha=ha,va="center",fontsize=size,color=c,
                   weight="bold" if b else "normal",zorder=9,**kw)

def line(x,y,X,Y,c=LINE,w=1.6,style="-",z=1):
    ax.plot([x,X],[y,Y],color=c,linewidth=w,linestyle=style,zorder=z)

def arrow(x,y,X,Y,c=GREY,both=False):
    ax.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle="<->" if both else "-|>",
                 mutation_scale=14,color=c,lw=1.8,zorder=6,shrinkA=0,shrinkB=0))

def start(title):
    global fig,ax
    fig=plt.figure(figsize=(14,7),dpi=100)
    ax=fig.add_axes([0,0,1,1],xlim=(0,14),ylim=(0,7),aspect="equal")
    ax.axis("off")
    txt(7,6.54,title,22,b=True)
    line(.43,6.15,13.57,6.15)

def save(name):
    fig.canvas.draw()
    bounds=[t.get_window_extent(fig.canvas.get_renderer()) for t in ax.texts]
    assert all(b.x0>=4 and b.x1<=1396 and b.y0>=4 and b.y1<=696 for b in bounds)
    assert not any(a.overlaps(b) for i,a in enumerate(bounds) for b in bounds[i+1:])
    path=OUT/("fig_"+name+".png")
    fig.savefig(path,dpi=100)
    plt.close(fig)
    assert plt.imread(path).shape[:2]==(700,1400)
    print("PASS",path.name,"1400 × 700, text bounds and pairwise clearance")

def pt(x,y,r,a):
    t=np.deg2rad(a)
    return x+r*np.cos(t),y+r*np.sin(t)

def surface(x,y,n):
    # [HEURISTIC] Unrolled handle icons on annular strips, not embedded surfaces.
    for j in range(n):
        a=90+j*360/n; b=a+360/n
        ax.add_patch(Wedge((x,y),1.69,a,b,width=1.16,facecolor=TINT[j],
                           edgecolor=COL[j],linewidth=1.9))
        u,v=pt(x,y,1.28,(a+b)/2)
        ax.add_patch(Ellipse((u,v),.56,.22,angle=(a+b)/2+90,facecolor="white",
                             edgecolor=COL[j],lw=2,zorder=4))
        t=np.linspace(-.30,.30,51)
        off=.22-.8*t*t
        ang=np.deg2rad((a+b)/2)
        ax.plot(u-t*np.sin(ang)+off*np.cos(ang),v+t*np.cos(ang)+off*np.sin(ang),
                lw=1.7,color=COL[j],zorder=4)
        line(*pt(x,y,.53,a),*pt(x,y,1.69,a),RED if j==0 else GREY,3,"--" if n==1 else "-",5)
    ax.add_patch(Circle((x,y),.83,facecolor="none",edgecolor=INK,lw=2,zorder=5))
    arrow(*pt(x,y,.83,179),*pt(x,y,.83,193),INK)
    txt(x+.19,y+1.39,r"$\ell$" if n==1 else r"$\widetilde{\ell}$",19,RED,True)
    txt(x-.10,y+.21,r"$m$" if n==1 else r"$\widetilde{m}$",18,INK,True)
    arrow(x+.10,y+.17,x+.66,y+.46,INK)

def pardon():
    start("One seam pair survives. The other handles repeat on every sheet.")
    for x in (4.62,9.24): line(x,1.04,x,5.92)
    for x,t in zip([2.31,6.93,11.62],["Cut the genus-two quotient","Glue three copies cyclically","Compare square-one cores"]):
        txt(x,5.69,t,16,b=True)
    surface(2.31,3.57,1); surface(6.93,3.57,3)
    for j,(x,y) in enumerate([(11.62,4.73),(10.52,3.02),(12.72,3.02)]):
        ax.add_patch(Circle((x,y),.47,facecolor=TINT[j],edgecolor=COL[j],lw=2))
        txt(x,y,rf"$e_{j}$",18,COL[j],True)
        u,v=11.62,3.67
        arrow(x+.48*(u-x),y+.48*(v-y),x+.76*(u-x),y+.76*(v-y),COL[j])
    txt(11.62,3.67,r"$v$",18,b=True)
    for x,t,u in [(2.31,r"$\ell\cdot m=1$","Red cut, black dual curve"),
                  (6.93,r"$\widetilde{\ell}\cdot\widetilde{m}=1$","Diagonal handle pairing: 3 times H"),
                  (11.62,r"$v=e_0+e_1+e_2,\quad v^2=3$","Orthogonal cores, cyclic exchange")]:
        txt(x,1.48,t,16,b=True); txt(x,1.12,u,13,GREY)
    line(.45,.85,13.55,.85)
    txt(7,.43,r"Surface fixed form:  $H\oplus pH$     |     Orthogonal sheet sum:  $(\sum_j e_j)^2=p\,e_0^2$     |     Here $p=3$.",15)
    save("pardon_cut_glue")

def haar():
    start("Nine equal shares of one cannot all have integer weight")
    line(7.2,1,7.2,5.94)
    txt(3.6,5.72,"Balls in the 3-adic integers",17,b=True)
    txt(10.58,5.72,"Nine roots, one rotation orbit",17,b=True)
    rows=[(5.01,[3.6],"1"),(3.68,[1.5,3.6,5.7],"1/3"),(2.35,[.8+.7*j for j in range(9)],"1/9")]
    for i,(y,xx,value) in enumerate(rows):
        for j,x in enumerate(xx):
            if i:
                Y,X,_=rows[i-1]
                line(X[j//3],Y,x,y,BLUE if not j else LINE,2.6 if not j else 1.7)
            ax.add_patch(Circle((x,y),.294,facecolor=BLUE if not j else TINT[0],
                                edgecolor=BLUE if not j else "#8bb5ce",lw=1.6,zorder=4))
            txt(x,y,value,12,"white" if not j else INK,True)
    txt(3.6,1.55,r"Dark path:   $\mathbf{Z}_3\supset 3\mathbf{Z}_3\supset9\mathbf{Z}_3$",15,BLUE)
    txt(3.6,1.14,r"Each of the $3^k$ balls has mass $3^{-k}$.",14,GREY)
    x,y,r=10.58,3.53,1.45
    ax.add_patch(Circle((x,y),r,facecolor="none",edgecolor=LINE,lw=2))
    for j in range(9):
        u,v=pt(x,y,r,90+40*j)
        ax.add_patch(Circle((u,v),.215,facecolor=GREEN,edgecolor="white",lw=1.4,zorder=4))
        txt(u,v,r"$a$",15,"white",True)
        arrow(*pt(x,y,r,100+40*j),*pt(x,y,r,119+40*j),GREEN)
    txt(x,y+.22,r"$9a=1$",21,b=True)
    txt(x,y-.24,r"$a\notin\mathbf{Z}$",17,RED)
    txt(x,1.42,r"Rotation by $40^\circ$ forces all weights equal.",14,GREY)
    line(.45,.85,13.55,.85)
    txt(7,.43,"Left: a probability on balls.     Right: a finite signed count on characters.     The two are not the same measure.",14)
    save("haar_vs_integer")

def scales():
    start("One detector patch: small orbits, intermediate mesh, separated sheets")
    for j in range(3):
        x=.72+4.86*j
        txt(x+1.43,5.67,"Sheet "+str(j),17,COL[j],True)
        ax.add_patch(Rectangle((x,2.42),2.86,2.86,facecolor=TINT[j],edgecolor=COL[j],lw=2))
        step=2.86/4
        for i in range(1,4):
            line(x+i*step,2.42,x+i*step,5.28,COL[j],1)
            line(x,2.42+i*step,x+2.86,2.42+i*step,COL[j],1)
        for a,b in [(1.5,2.5),(.5,.5),(3.5,1.5),(2.5,3.5)]:
            u=x+a*step; v=2.42+b*step
            for dx,dy in [(-.065,0),(.065,0),(0,.042),(.02,-.038)]:
                ax.add_patch(Circle((u+dx,v+dy),.022,facecolor=INK,zorder=4))
        if j<2:
            arrow(x+2.86,3.85,x+4.86,3.85,INK,True)
            txt(x+3.86,4.17,r"$\delta_k$",19,b=True)
            txt(x+3.86,3.49,"sheet gap",13,GREY)
    arrow(.72,2.42+2.86/4,.72+2.86/4,2.42+2.86/2,INK,True)
    txt(.93,3.68,r"$\eta_i$",15,b=True)
    line(1.79,4.21,3.1,1.91,INK,1.1,":",5)
    ax.add_patch(Circle((3.45,1.57),.57,facecolor="white",edgecolor=INK,lw=1.4,zorder=5))
    for dx,dy in [(-.32,0),(.32,0),(0,.21),(.1,-.19)]:
        ax.add_patch(Circle((3.45+dx,1.57+dy),.062,facecolor=INK,zorder=6))
    arrow(3.13,1.57,3.77,1.57,INK,True)
    txt(2.64,1.62,r"$\varepsilon_i$",18,b=True,ha="right")
    txt(2.64,1.25,"orbit, enlarged",13,GREY,ha="right")
    txt(8.91,1.68,r"$\varepsilon_i\ \ll\ \eta_i\ \ll\ \delta_k$",23,b=True)
    txt(8.91,1.20,"Choose the sheet level first. Then refine inside each sheet.",14,GREY)
    line(.45,.81,13.55,.81)
    txt(7,.39,"Schematic only: the orbit, mesh and gap need one metric or a comparison estimate. No numerical threshold is asserted.",13)
    save("three_scales")

if __name__=="__main__":
    try:
        pardon(); haar(); scales()
    except Exception:
        print("FAIL geometry"); raise
