"""[COMPUTED] Run python3 -B endgame-geometry/checks/models.py from repo root."""
from itertools import product
from pathlib import Path
import numpy as np
import sympy as s
import scipy.linalg as la
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[1]/"figures"
INK="#142e43"; RED="#ba3e38"; GREY="#617483"
COL=["#13679c","#ae5315","#00806d","#83489d"]
mpl.rcParams.update({"font.size":12,"axes.titleweight":"bold","text.color":INK,
                     "axes.labelcolor":INK,"axes.edgecolor":GREY,
                     "xtick.color":GREY,"ytick.color":GREY,"axes.spines.top":False,
                     "axes.spines.right":False,"figure.dpi":110})

def check(b,label):
    print("PASS" if b else "FAIL",label,flush=True)
    if not b: raise AssertionError(label)

def save(fig,name):
    path=OUT/("fig_"+name+".png")
    fig.savefig(path,dpi=180,facecolor="white")
    plt.close(fig)
    check(path.stat().st_size>10000,str(path.name))

def canvas(title):
    fig,axs=plt.subplots(1,2,figsize=(11,5.3))
    fig.subplots_adjust(top=.79,bottom=.13,left=.04,right=.96,wspace=.1)
    fig.suptitle(title,fontsize=18,weight="bold",y=.96)
    for ax in axs:
        ax.set(xlim=(-1.48,1.48),ylim=(-1.45,1.45),aspect="equal")
        ax.axis("off")
    return fig,axs

def xy(a,r=1):
    t=np.deg2rad(a)
    return r*np.cos(t),r*np.sin(t)

def label(ax,a,r,t,c=INK,size=13):
    ax.text(*xy(a,r),t,color=c,ha="center",va="center",fontsize=size,weight="bold")

def colouring():
    fig,axs=canvas("Three global colours force equal counts only with invariant signs")
    for q,ax in enumerate(axs):
        signs=[1,1,1] if q==0 else [1,1,-1]
        ax.set_title(["Invariant degree data","Degree one, broken symmetry"][q],pad=8)
        ax.plot(*xy(np.arange(361)),color="#d9e2e7",lw=2,zorder=0)
        x,y=s.symbols("x y",real=True)
        pts=[(0,1),(-s.sqrt(3)/2,-s.S.Half),(s.sqrt(3)/2,-s.S.Half)]
        f=s.prod((x-u)+v*s.I*(y-w) for (u,w),v in zip(pts,signs))
        J=s.Matrix(s.expand(f).as_real_imag()).jacobian([x,y])
        assert [s.sign(J.subs({x:u,y:w}).det()) for u,w in pts]==signs
        for j,v in enumerate(signs):
            a=90+120*j
            ax.scatter(*xy(a),s=1200,color=COL[j])
            label(ax,a,1,"+" if v>0 else "−","white",23)
            label(ax,a,.61,str(j),COL[j])
        label(ax,0,0,"total  "+str(sum(signs)),INK,14)
        check(sum(signs)==(1 if q else 3) and (signs[1:]+signs[:1]==signs)==(q==0),
              f"orbit signs {signs}, degree {sum(signs)}")
    fig.text(.5,.07,"Rotation carries each point to the next. The sign is its local degree.",ha="center")
    save(fig,"colouring_s1")

    fig,axs=canvas("Two local colourings disagree by one sheet across a cut")
    def c(a,cut): return ((a-cut)//120)%3
    for ax,cut in zip(axs,(0,60)):
        ax.set_title("Chart "+("A" if not cut else "B")+f"   |   first cut at {cut}°",pad=8)
        for j in range(3):
            a=cut+120*j
            ax.plot(*xy(np.linspace(a+3,a+117,150)),lw=8,color=COL[j],solid_capstyle="round")
            ax.plot(*xy(a,np.array([.78,1.21])),color=GREY,ls=":",lw=1.8)
            label(ax,a+60,.66,str(j),COL[j])
        for t,mark in [(40,"o"),(80,"s")]:
            ax.scatter(*xy(t),marker=mark,s=140,facecolor=RED,edgecolor="white",zorder=5)
        ax.annotate("",xy=xy(80,1.23),xytext=xy(40,1.23),
                    arrowprops=dict(arrowstyle="-|>",connectionstyle="arc3,rad=.23",color=RED,lw=2))
        label(ax,-90,1.33,f"local label:  {c(40,cut)} → {c(80,cut)}")
    fig.text(.5,.055,"A single positive zero moves from the dot to the square. Only chart B changes its label.",ha="center")
    check({(c(a,60)-c(a,0))%3 for a in range(1,360) if a%60}=={0,2}
          and [c(a,60) for a in (40,80)]==[2,0],"overlap jumps; flux B: 2 to 0")
    save(fig,"colouring_s2")

def radius(B):
    i,j=np.nonzero(B)
    return int(np.minimum(abs(i-j),len(B)-abs(i-j)).max())

def ring(n,t):
    # [DERIVED] N^2=0, so inverse is polynomial and no numerical inversion is needed.
    N=np.zeros((n,n),dtype=np.int64)
    for j in range(0,n,2): N[j,(j-1)%n]=N[j,j+1]=1
    J=np.diag([1,-1]*(n//2)); I=np.eye(n,dtype=np.int64)
    S=I+t*N; R=I-t*N
    B=S.T@J@S; C=R@J@R.T; G=np.roll(I,n//2,axis=0)
    assert np.array_equal(B@C,I) and np.array_equal(G@B,B@G)
    eig,V=la.eigh(B)
    tr=np.trace(G@((V*np.sign(eig))@V.T))
    assert abs(tr)<1e-7
    return max(radius(B),radius(C)),np.linalg.cond(B),tr

def wall():
    # [DERIVED] Four C8/C2 sheets. Each has a positive trivial and negative sign line.
    n=8; P=s.zeros(n)
    for i in range(n): P[(i+1)%n,i]=1
    D=P**4
    G=s.diag(P,P,P); O=s.zeros(n); I=s.eye(n)
    A=s.BlockMatrix([[D,O,O],[O,O,I],[O,I,O]]).as_explicit()
    T=s.BlockMatrix([[I,P,O],[O,I,O],[P.T,O,I]]).as_explicit()
    B=T.T*A*T
    check(G.T*B*G==B and T.det()==1 and B.det()!=0,"wall shear is equivariant and invertible")
    Z=s.diag(D,O,O)
    traces=[s.trace(G**j*A) for j in range(n)]
    check(A*A==s.eye(3*n) and traces==[s.trace(G**j*Z) for j in range(n)]
          and traces==[0,0,0,0,8,0,0,0],f"wall signature traces {traces}")

def locality():
    H=s.Matrix(la.hadamard(8).tolist())
    L=s.diag(1,2,3,8,12,-1,-1,-24)
    A=H*L*H.T/8
    B=s.BlockMatrix([[s.zeros(8),A],[A,s.zeros(8)]]).as_explicit()
    G=s.eye(16)[list(range(8,16))+list(range(8)),:]
    signA=H*L.applyfunc(s.sign)*H.T/8
    signB=s.diag(signA,signA)*G
    radii=[radius(np.array(X.tolist(),float)) for X in (B,B.inv())]
    check(B*G==G*B and max(radii)<8 and s.trace(G*signB)==4,
          f"counterexample: cyclic bands {radii}, shift 8, trace 4")
    for n in (16,32,64,128):
        rows=[ring(n,t) for t in [0,1,2,4,8,16]]
        check(max(x[0] for x in rows)==2,
              f"n={n}, max condition {rows[-1][1]:.3g}, max |trace| {max(abs(x[2]) for x in rows):.2g}")
    wall()
    fig,axs=plt.subplots(1,3,figsize=(12,4.95))
    fig.subplots_adjust(top=.74,bottom=.19,wspace=.23,left=.05,right=.97)
    fig.suptitle("The form and its inverse miss the shift. The sign does not.",fontsize=18,weight="bold",y=.95)
    for ax,X,title in zip(axs,[B,B.inv(),signB],["Form","Inverse","Spectral sign"]):
        M=np.array(X.tolist(),float)
        ax.imshow(abs(M)>0,cmap=mpl.colors.ListedColormap(["#edf1f3",COL[0]]),vmin=0,vmax=1)
        i,j=np.nonzero(np.array(G.tolist(),float))
        ax.scatter(j,i,facecolors="none",edgecolors="white",s=65,lw=3.8)
        ax.scatter(j,i,facecolors="none",edgecolors=RED,s=65,lw=1.8)
        ax.set_title(title+"   |   trace = "+str(s.trace(G*X)),pad=12)
        ax.axis("off")
    fig.text(.5,.075,"Blue: nonzero entries.   Red rings: half-turn positions on a 16-cycle.   Condition number: 24.",ha="center")
    save(fig,"locality_trace")

def tower():
    for p,k in [(2,1),(2,2),(3,1)]:
        for a in range(k,k+3):
            d=p**k; n=p**a
            totals=set()
            for m in product(range(-2,3),repeat=n//d):
                totals.add(sum(m*d))
            check(all((x in totals)==(x%d==0) for x in (1,2,d)),
                  f"order {n}, fibre {d}, feasible among 1,2,{d}: {sorted(totals&{1,2,d})}")
    fig,axs=plt.subplots(1,3,figsize=(12,5.1))
    fig.subplots_adjust(top=.82,bottom=.16,wspace=.18,left=.035,right=.965)
    fig.suptitle("Tripling each fibre multiplies the signed total by three",fontsize=18,weight="bold",y=.96)
    for ax,m in zip(axs,[(2,-1,0),(2,-1,0)*3,(2,-1,0)*9]):
        n=len(m)
        ax.set(xlim=(-1.3,1.3),ylim=(-1.3,1.3),aspect="equal")
        ax.axis("off")
        ax.plot(*xy(np.arange(361)),color="#cbd6dc",lw=1.4)
        for i,w in enumerate(m):
            a=90+360*i/n
            color={2:COL[0],-1:COL[1],0:GREY}[w]
            ax.scatter(*xy(a),s=220 if n<20 else 100,color=color,zorder=3)
        label(ax,0,0,f"total  {sum(m)}",size=15)
        ax.set_title(f"{n} roots")
        check(sum(m)==n//3 and all(m[j]==m[j%3] for j in range(n)),f"cube pullback order {n}")
    for x,c,w in [(.32,COL[0],"+2"),(.5,COL[1],"−1"),(.68,GREY,"0")]:
        fig.text(x,.11,"●  "+w,color=c,ha="center",weight="bold",fontsize=14)
    fig.text(.5,.038,"Read left to right: pull back along the cube map. This is not a constant-total tower.",ha="center")
    save(fig,"prufer_tower")

if __name__=="__main__":
    try:
        colouring(); locality(); tower()
    except Exception:
        print("FAIL models"); raise
