"""Exact line, Meyer and graph forms plus an illustrative figure."""
from pathlib import Path
from itertools import permutations
import sympy as s
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Rectangle

J=s.Matrix([[0,1],[-1,0]])
I=s.eye(2)
T=s.Matrix([[1,1],[0,1]])
U=s.Matrix([[1,0],[-1,1]])

def check(b,msg):
    print("PASS" if b else "FAIL",msg)
    if not b: raise AssertionError(msg)

def sig(G):
    assert G==G.H
    return sum(s.sign(x)*n for x,n in G.eigenvals().items())

def wall(A,B,C,omega):
    for L in [A,B,C]:
        assert (L.T*omega*L.conjugate()).applyfunc(s.simplify).is_zero_matrix
    basis=s.Matrix.hstack(*A.row_join(B).row_join(C).nullspace())
    a=A*basis[:A.cols,:]
    b=B*basis[A.cols:A.cols+B.cols,:]
    G=(a.T*omega*b.conjugate()).applyfunc(s.simplify)
    return sig(G)

def meyer(A,B):
    N=s.Matrix.hstack(*(A.inv()-I).row_join(B-I).nullspace())
    X,Y=N[:2,:],N[2:,:]
    return sig((X+Y).T*J*(I-B)*Y)

def test():
    lines=[I[:,0],I[:,1],s.ones(2,1)]
    signs=[wall(*(lines[i] for i in p),J) for p in permutations(range(3))]
    check(signs==[1,-1,-1,1,1,-1],"ABC ACB BAC BCA CAB CBA: "+str(signs))
    check(wall(*lines,-J)==-1 and wall(lines[0],lines[0],lines[2],J)==0,
          "induced torus orientation gives Wall correction +1; repeated lines give 0")
    R=s.Matrix([[0,-1],[1,0]])
    vals=[meyer(A,B) for A,B in [(T,T),(T,U),(T,T.inv()),(-I,T),(-I,R),(-I,-I)]]
    check(vals==[1,0,0,1,-2,0],"Meyer cocycle: "+str(vals))
    for B in [I,-I,T,T.inv(),U,R,-R,T*U,T*U.inv(),T**3]:
        a,b,c,d=B
        H=s.Matrix([[-c,(a-d)/2],[(a-d)/2,b]])
        assert H.det()==1-s.trace(B)**2/4 and meyer(-I,B)==sig(H)
    check(True,"-I reduction: 10 examples")
    q=(-1+s.I*s.sqrt(3))/2
    graph=lambda A:I.col_join(A)
    vals=[wall(graph(I),graph(u*I),graph(T),s.diag(J,-J)) for u in (1,q,q.conjugate())]
    check(vals==[0,1,1],"three character-dependent graph indices: "+str(vals))

def draw():
    ink="#142e43"; grey="#496374"; blue="#13679c"; orange="#ae5315"; green="#00806d"
    fig,axs=plt.subplots(1,3,figsize=(15,5.8),dpi=110)
    fig.subplots_adjust(left=.022,right=.978,top=.83,bottom=.15,wspace=.05)
    fig.suptitle("Three slopes record a signature that the pieces miss",size=22,color=ink,weight="bold",y=.965)
    for ax,title in zip(axs,["A half-turn in the plane","The same slopes on a torus","A torus over each point"]):
        ax.set(xlim=(-2.1,2.1),ylim=(-1.83,1.83),aspect="equal")
        ax.axis("off"); ax.set_title(title,fontsize=16,color=ink,weight="bold",pad=8)
    def txt(a,x,y,v,c=ink,size=13):
        a.text(x,y,v,color=c,size=size,ha="center",va="center")
    a,b,c=axs
    base=np.array([-1.,1.])
    for ang,color,name in [(0,blue,"A"),(np.pi/2,orange,"B"),(np.pi/4,green,"C")]:
        x,y=np.cos(ang),np.sin(ang)
        a.plot(1.29*x*base,.13+1.29*y*base,c=color,lw=3)
        txt(a,1.52*x,.13+1.52*y,name,color,15)
    angle=np.linspace(.06,3.08,100)
    a.plot(.76*np.cos(angle),.13+.76*np.sin(angle),color=grey,lw=1.6)
    a.annotate("",(-.76,.19),(-.72,.42),arrowprops=dict(arrowstyle="-|>",color=grey,lw=1.7))
    txt(a,0,-1.57,"Counterclockwise: A, C, B",size=13)
    b.add_patch(Rectangle((-1.22,-1.09),2.44,2.44,fc="#f1f6fa",ec=grey,lw=1.8))
    b.plot([-1.22,1.22],[.13,.13],lw=3,c=blue)
    b.plot([0,0],[-1.09,1.35],lw=3,c=orange)
    b.plot([-1.22,1.22],[-1.09,1.35],lw=3,c=green)
    txt(b,1.50,.13,"A",blue,15);txt(b,0,1.61,"B",orange,15);txt(b,1.48,1.45,"C",green,15)
    for x in [-1.22,1.22]:
        b.annotate("",(x,.93),(x,.54),arrowprops=dict(arrowstyle="-|>",lw=2,color=grey))
    for y in [-1.09,1.35]:
        b.annotate("",(-.51,y),(-.87,y),arrowprops=dict(arrowstyle="-|>",lw=2,color=grey))
    txt(b,0,-1.57,"Identify opposite edges",size=13)
    c.add_patch(Ellipse((0,-.21),3.55,1.85,fc="#d9ecf8",ec=blue,lw=2))
    for x in [-.81,.81]:
        c.add_patch(Circle((x,-.21),.39,fc="white",ec=blue,lw=2))
        txt(c,x,-.21,"T",orange,17)
    c.plot([0,0],[.09,1.17],ls=":",color=grey,lw=1.8)
    c.scatter(0,.09,s=45,c=ink)
    c.add_patch(Ellipse((0,1.21),1.23,.62,fc="#d7f2eb",ec=green,lw=2,zorder=4))
    c.add_patch(Ellipse((0,1.24),.52,.20,fc="white",ec=green,lw=1.4,zorder=5))
    txt(c,.96,1.21,"T²",green,15)
    txt(c,0,-1.57,"Two identical twists: σ = −1",size=13)
    fig.text(.5,.052,"Left and centre: exact directions.   Right: schematic pair of pants, with the two monodromies labelled T.",
             ha="center",size=13,color=grey)
    dest=Path(__file__).resolve().parents[1]/"figures"/"fig_area01_maslov_meyer.png"
    fig.savefig(dest,facecolor="white");plt.close(fig)
    check(dest.stat().st_size>10000,dest.name)

if __name__=="__main__":
    test();draw()
