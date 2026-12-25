"""[HEURISTIC] Three deterministic diagrams. Run from repository root with python3 -B."""
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Circle, Ellipse, Rectangle, FancyBboxPatch,
                                FancyArrowPatch, Wedge, Arc, Polygon)

OUT=Path(__file__).resolve().parents[1]/"figures"
INK="#142e43"; RED="#ba3e38"; GREY="#496374"; LINE="#cedce4"
BLUE,ORANGE,GREEN="#13679c","#ae5315","#00806d"
COL=[BLUE,ORANGE,GREEN]; TINT=["#d9ecf8","#fae7d6","#d7f2eb"]
mpl.rcParams.update({"font.family":"DejaVu Sans","mathtext.fontset":"dejavusans"})

def t(x,y,s,size=13,c=INK,b=False,**kw):
    return ax.text(x,y,s,ha="center",va="center",fontsize=size,color=c,
                   weight="bold" if b else "normal",zorder=20,**kw)

def line(x,y,X,Y,c=LINE,w=1.5,style="-",z=2):
    ax.plot([x,X],[y,Y],color=c,linewidth=w,linestyle=style,zorder=z)

def arrow(x,y,X,Y,c=GREY,rad=0,both=False):
    ax.add_patch(FancyArrowPatch((x,y),(X,Y),arrowstyle="<->" if both else "-|>",
                 mutation_scale=13,color=c,lw=1.65,zorder=8,shrinkA=0,shrinkB=0,
                 connectionstyle=f"arc3,rad={rad}"))

def ellipse(x,y,w,h,fc,ec,lw=1.5,z=4):
    ax.add_patch(Ellipse((x,y),w,h,facecolor=fc,edgecolor=ec,lw=lw,zorder=z))

def disk(x,y,r,fc,ec="none",z=4):
    ellipse(x,y,2*r,2*r,fc,ec,z=z)

def box(x,y,w,h,fc,ec,r=.1,z=1):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",
                               facecolor=fc,edgecolor=ec,lw=1.3,zorder=z))

def start(title,h):
    global fig,ax
    fig=plt.figure(figsize=(14,h),dpi=100)
    ax=fig.add_axes([0,0,1,1],xlim=(0,14),ylim=(0,h),aspect="equal")
    ax.axis("off")
    t(7,h-.45,title,22,b=True)
    line(.38,h-.83,13.62,h-.83)

def save(name):
    fig.canvas.draw()
    boxes=[a.get_window_extent(fig.canvas.get_renderer()) for a in ax.texts]
    for i,a in enumerate(boxes):
        assert a.x0>4 and a.x1<1396 and a.y0>4 and a.y1<fig.bbox.y1-4,ax.texts[i]
        for j,b in enumerate(boxes[:i]):
            assert not a.overlaps(b),(ax.texts[i],ax.texts[j])
    dest=OUT/("fig_"+name+".png")
    fig.savefig(dest,dpi=100,facecolor="white")
    plt.close(fig)
    assert plt.imread(dest).shape[1]==1400
    print("PASS",dest.name,"1400px; text bounds and clearance")

def handles(x,y,w,h,d,n):
    # [HEURISTIC] The lasso goes around one leg only, not both ends of a handle.
    radius=.24*w
    u=x-radius; v=y-.39*h
    if n==0: ellipse(u,v,2.9*d,1.04*d,"none",RED,2.5,3)
    for i in range(-4,5):
        shift=d*(i//3*.34+(i%3)*.085+.13)
        X=x+shift
        ry=.27*h
        a=np.linspace(np.pi,2*np.pi,70)
        ax.plot([X-radius,*(X+radius*np.cos(a)),X+radius],
                [y,*(y-h+ry+ry*np.sin(a)),y],color=COL[n],lw=1.45,zorder=5,
                solid_capstyle="round")
    if n==0:
        ax.add_patch(Arc((u,v),2.9*d,1.04*d,theta1=180,theta2=360,color=RED,lw=2.6,zorder=7))
    return u,v

def cantor():
    start("A colour class of tiny handles splits again at the next scale",7.55)
    line(6.98,1.52,6.98,6.48)
    t(3.50,6.26,"A genus-two core with a fuzzy boundary",16,b=True)
    t(10.46,6.26,"Inside colour 0: three classes modulo 9",16,b=True)
    theta=np.linspace(0,2*np.pi,620)
    def shell(rad):
        return 3.5+(2.56+rad)*np.cos(theta),4.69+(1.06+rad)*np.sin(theta)*(1+.12*np.cos(2*theta))
    fuzz=.14+.023*np.sin(79*theta)+.017*np.sin(123*theta)
    ax.fill(*shell(fuzz),facecolor="#dbe5eb",edgecolor="#94aebf",lw=1.3,zorder=1)
    ax.fill(*shell(0),facecolor="#accede",edgecolor=BLUE,lw=1.8,zorder=2)
    for x in [2.18,4.82]:
        ellipse(x,4.78,1.34,.68,"white",BLUE,1.7)
        ax.add_patch(Arc((x,4.77),1.65,.96,theta1=198,theta2=342,color=BLUE,lw=1.4,zorder=5))
        ax.add_patch(Arc((x,4.71),1.27,.54,theta1=15,theta2=165,color="#88adbf",lw=2,zorder=5))
    t(3.50,4.82,r"$K_0$",18,b=True)
    arrow(6.53,4.68,6.18,4.68,GREY)
    t(6.5,4.95,r"$\eta$",17,GREY)
    box(7.53,4.71,5.87,.75,"#dbe5eb","none",.13)
    box(7.53,4.89,5.87,.57,"#accede","none",.13)
    t(10.46,5.15,"Enlarged attachment region",13,INK,b=True)
    for j in range(3):
        x=2.46+j*1.04
        u,v=handles(x,3.85,1.03,1.11,.19,j)
        t(x,2.42,str(j),14,COL[j],True)
        if not j:
            t(u-.74,v-.13,r"$c_1$",18,RED,True)
            line(u-.54,v-.12,u-.27,v,RED,1.5)
        x=8.65+j*1.81
        u,v=handles(x,4.98,1.84,2.32,.345,j)
        t(x,2.32,str(3*j),15,COL[j],True)
        if not j:
            t(u-.64,v-.49,r"$c_2$",18,RED,True)
            line(u-.58,v-.31,u-.39,v-.10,RED,1.5)
    t(3.5,1.84,"Cantor orbit of a short arc, modulo 3",14,GREY)
    t(10.46,1.84,"The red cycle links only the chosen ends.",14,GREY)
    line(.38,1.39,13.62,1.39)
    t(7,.95,r"Same picture at every scale: the stabiliser of $c_k$ is $p^k\,\mathbf{Z}_p$.",17,b=True)
    t(7,.42,"Free endpoint orbit, p = 3. The loops depict dual cycles in three dimensions; the translated arcs need not be disjoint.",13,GREY)
    save("cantor_handles")

def card(j,kind,caption,formula):
    x=1.975+3.35*j if j<4 else 3.65+3.35*(j-4)
    y=4.29 if j<4 else .49
    color=[BLUE,ORANGE,GREY][kind]
    box(x-1.57,y,3.14,3.54,"white",LINE,.16)
    disk(x-1.27,y+3.24,.18,color)
    t(x-1.27,y+3.24,str(j+1),12,"white",True)
    t(x,y+1.49,formula,15,INK,b=True)
    label_obj=t(x,y+.99,caption,12.4)
    assert label_obj.get_window_extent(fig.canvas.get_renderer()).width<290,caption
    label=["GEOMETRIC","AFTER FORGETTING","ALGEBRA ONLY"][kind]
    width=[1.39,2.22,1.79][kind]
    box(x-width/2,y+.19,width,.39,color,"none",.19)
    t(x,y+.385,label,10,"white",True)
    return x,y+2.51

def sphere(x,y,r=.43):
    disk(x,y,r,TINT[0],BLUE)
    ellipse(x,y,2*r,.57*r,"none",BLUE,1.2,5)
    ellipse(x,y,.91*r,2*r,"none",BLUE,1.1,5)

def pinch(x,y,thick):
    if thick:
        for k in (2,1,0):
            box(x-1.16+.06*k,y-.30+.07*k,.74,.58,TINT[2],GREEN,.1)
    else:
        disk(x-.75,y,.39,TINT[2],GREEN)
    for a,b in [(-.15,.1),(.11,.18),(.11,-.09),(-.13,-.16)]:
        disk(x-.75+a,y+b,.042,GREEN,z=6)
    disk(x-.75,y,.051,INK,z=6)
    arrow(x-.20,y,x+.27,y)
    sphere(x+.79,y)

def flag(x,y):
    for j in (2,1,0):
        z=x-.48+j*.14; h=y-.35+j*.13
        ax.add_patch(Polygon([(z-.54,h),(z+.52,h),(z+.32,h+.61),(z-.75,h+.61)],
                             fc=TINT[j],ec=COL[j],lw=1.5,zorder=5-j))
        if j==0:
            line(z-.54,h,z+.32,h+.61,BLUE,1.2,z=6)
            line(z+.52,h,z-.75,h+.61,BLUE,1.2,z=6)
    arrow(x+1.11,y+.3,x+.52,y+.3,ORANGE)
    arrow(x+1.11,y,x+.52,y,GREEN)
    arrow(x+1.11,y-.3,x+.52,y-.30,BLUE)

def cylinder(x,y):
    ax.add_patch(Rectangle((x-.81,y-.34),1.62,.68,facecolor=TINT[1],edgecolor=ORANGE,lw=1.5,zorder=2))
    for u in np.linspace(-.81,.81,8):
        ellipse(x+u,y,.23,.68,"none",ORANGE,1.15)
    arrow(x-.59,y+.50,x+.62,y+.50,ORANGE)
    t(x-1.14,y,r"$f$",16,ORANGE);t(x+1.15,y,r"$h$",16,ORANGE)

def ruler(x,y,final):
    step=1.86 if final else .63
    count=1 if final else 3
    u=x-step*count/2
    line(u-.20,y,u+count*step+.20,y,INK,2)
    for j in range(count+1):
        at=u+j*step
        line(at,y-.11,at,y+.13,INK,1.8)
        if j<2:t(at,y-.32,str(j) if final or j==0 else r"$1/L_d$",13)
    if final:
        disk(x-.11,y,.075,RED,z=7)
        arrow(x-.11,y+.48,x-.11,y+.10,RED)
    else:
        arrow(u,y+.33,u+step,y+.33,BLUE,both=True)
        t(x+.54,y+.35,r"$1/L_d$",13,BLUE)

def sectors(x,y,rotate):
    for j in range(9):
        a=40*j
        ax.add_patch(Wedge((x,y),.55,a,a+40,facecolor=TINT[j%3],edgecolor="white",lw=1,zorder=3))
        for d in (40/9,120/9,200/9,280/9):
            angle=np.deg2rad(a+d)
            disk(x+.55*np.cos(angle),y+.55*np.sin(angle),.031,COL[j%3],z=5)
    if rotate:
        arrow(x+.68,y+.05,x+.34,y+.65,RED,rad=.27)
        t(x+.89,y+.29,r"$\beta$",14,RED)
    else:
        t(x+.97,y,r"$\Lambda$",16,GREY)

def board_D():
    start("Dąbrowski: one projective plane and two readings of the same class",8.95)
    x,y=card(0,0,"Average the chart, then pinch.",r"$S^n\to S^n,\quad\deg f=1$")
    pinch(x,y,False)
    x,y=card(1,0,"Sheet changes rotate\nthe unit vector.",r"$T=S^{2b-1}$")
    sphere(x,y,.52)
    arrow(x,y,x+.32,y+.41,GREEN)
    arrow(x,y,x-.44,y+.24,ORANGE)
    arrow(x+.42,y+.46,x-.47,y+.42,RED,rad=.43)
    x,y=card(2,2,"Triangulate with a flag;\nundo sheet shifts.",r"$S^n\times\mathrm{CP}^{2}$")
    flag(x,y)
    x,y=card(3,2,"Cut n times. Keep one end.",r"$T\times S^0$")
    sphere(x-.76,y,.41)
    line(x-.76,y-.43,x-.76,y+.43,RED,2,"--",6)
    arrow(x-.19,y,x+.32,y)
    disk(x+.78,y+.29,.15,GREEN)
    disk(x+.78,y-.29,.15,"white",GREY)
    line(x+.58,y-.46,x+.98,y-.12,RED,2,z=8)
    x,y=card(4,1,"The cylinder moves f\nto a homeomorphism.",r"$q^{-1}\cdot q=1$")
    cylinder(x,y)
    x,y=card(5,1,"Flag cuts retain one\nprojective plane.",r"$\mathrm{CP}^{2}:\quad \sigma=+1$")
    sphere(x-.85,y,.33)
    line(x-.85,y-.42,x-.85,y+.42,RED,2,"--",6)
    arrow(x-.36,y,x+.15,y,ORANGE)
    box(x+.36,y-.42,.85,.84,TINT[1],ORANGE,.14)
    line(x+.46,y-.27,x+1.11,y+.28,ORANGE,2)
    line(x+.46,y+.28,x+1.11,y-.27,ORANGE,2)
    disk(x+.785,y,.052,INK,z=8)
    x,y=card(6,2,"Detector: equal weights\nin character p-tuples.",r"$(p-\tau)^s=0,\quad p\mid\sigma$")
    for j in range(3):
        disk(x-.91+.23*j,y,.24,TINT[j],COL[j],z=4+j)
    t(x-.68,y-.49,"s patches",11,GREY)
    arrow(x-.10,y,x+.28,y)
    for j in range(3):
        disk(x+.53+.27*j,y,.095,GREEN)
    save("storyboard_D")

def board_O():
    start("OpenAI: equal angular sectors meet a fixed integer ruler",8.95)
    x,y=card(0,0,"Thicken and collapse;\naverage and descend.",r"$S^d\to W^+\to S^d,\quad\deg=1$")
    pinch(x,y,True)
    x,y=card(1,2,"Fix the ruler before choosing m.",r"$m=p^k>4L_d$")
    ruler(x,y,False)
    x,y=card(2,0,"Roots name the sheets\nover one patch.",r"$\beta\in\mu_m$")
    for j in range(3):
        box(x-1.13,y-.43+.35*j,1.12,.21,TINT[j],COL[j],.07)
    t(x-.57,y-.64,"V",12,BLUE,True)
    arrow(x+.13,y,x+.39,y)
    disk(x+.84,y,.34,"white",LINE)
    for j in range(9):
        a=2*np.pi*j/9
        disk(x+.84+.34*np.cos(a),y+.34*np.sin(a),.046,COL[j%3],z=6)
    x,y=card(3,0,"Slide the pinch ball into V.",r"$h\simeq D_s a,\quad s>0$")
    box(x+.24,y-.47,.94,.94,TINT[2],GREEN,.15)
    t(x+.95,y+.26,"V",11,GREEN,True)
    disk(x-.86,y,.21,"white",BLUE)
    disk(x+.64,y-.08,.21,BLUE)
    arrow(x-.58,y+.10,x+.39,y+.06,BLUE,.39)
    x,y=card(4,2,"Reflect the m sector projectors.",r"$2\times2\,\bar u_d=4\bar u_d$")
    sectors(x,y,False)
    x,y=card(5,2,"Rotation conjugates neighbours;\ncancel s rationally.",r"$\mathrm{each\ coefficient}=4/m$")
    sectors(x,y,True)
    x,y=card(6,2,"No integer lies\nbetween these ticks.",r"$0<4L_d/m<1$")
    ruler(x,y,True)
    save("storyboard_O")

if __name__=="__main__":
    try:
        cantor(); board_D(); board_O()
    except Exception:
        print("FAIL make_figures_round3"); raise
