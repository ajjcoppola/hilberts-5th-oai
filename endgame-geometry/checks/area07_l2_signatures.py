"""[COMPUTED] Per-sheet signatures and a one-dimensional periodic operator."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt

def check(ok,label):
    print("PASS" if ok else "FAIL",label)
    if not ok: raise AssertionError(label)

def inertia(M):
    eig=np.linalg.eigvalsh(M)
    return tuple(int(np.sum(test)) for test in (eig>1e-9,eig< -1e-9,abs(eig)<=1e-9))

def signs(m):
    j=np.arange(m)
    return np.sign(m-6*np.minimum(j,m-j))

def verify():
    H=np.array([[0,1],[1,0]])
    for m in [1,2,3,4,8,16,32,64]:
        B=np.eye(m+2); B[:2,:2]=H
        U=np.eye(m+2); U[2:,2:]=np.roll(np.eye(m),1,axis=0)
        traces=[int(np.trace(B@np.linalg.matrix_power(U,r))) for r in range(m)]
        check(inertia(B)==(m+1,1,0) and traces==[m]+[0]*(m-1),
              f"closed m={m}: signature={m}, per sheet=1")
    for m in [4,6,8,12,16,32,64,128,256]:
        S=np.roll(np.eye(m),1,axis=0)
        B=S+S.T-np.eye(m)
        z=signs(m)
        pos,neg,zero=inertia(B)
        assert (pos,neg,zero)==tuple(int((z==j).sum()) for j in [1,-1,0])
        assert pos==1+2*((m-1)//6) and zero==2*int(m%6==0)
        rate=F(pos-neg,m)
        check(abs(rate+F(1,3))<=F(2,m),
              f"band m={m}: (+,-,0)={(pos,neg,zero)}, signature={pos-neg}, per sheet={rate}")
    swap=H
    v=np.array([1,1]);w=np.array([1,-1])
    check(inertia(H)==(1,1,0) and v@H@v==2 and w@H@w==-2 and
          np.array_equal(swap@v,v) and np.array_equal(swap@w,-w),
          "branched symmetric square: invariant +1, anti-invariant -1, per sheet 0")

def draw():
    blue="#13679c";orange="#ae5315";green="#00806d";ink="#142e43";grey="#496374"
    fig=plt.figure(figsize=(14,8.3),dpi=120)
    fig.suptitle("The roots spread evenly. The signs need not agree.",y=.97,
                 fontsize=22,color=ink,weight="bold")
    for k,m in enumerate([8,16,64]):
        a=fig.add_axes([.045+.317*k,.493,.278,.369])
        a.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2),aspect="equal")
        a.axis("off");a.set_title(f"{m} sheets",fontsize=16,weight="bold",color=ink,pad=1)
        for lo,hi,color in [(-60,60,blue),(60,300,orange)]:
            t=np.deg2rad(np.linspace(lo,hi,200))
            a.plot(np.cos(t),np.sin(t),color=color,lw=3,zorder=1)
        for angle in [-np.pi/3,np.pi/3]:
            a.plot(np.cos(angle)*np.array([.54,1.12]),np.sin(angle)*np.array([.54,1.12]),
                   color=grey,lw=1.2,ls="--",zorder=1)
        z=signs(m)
        theta=np.arange(m)*2*np.pi/m
        a.scatter(np.cos(theta),np.sin(theta),c=np.where(z>0,blue,orange),s=170 if m<32 else 54,
                  edgecolors="white",linewidths=1.1,zorder=3)
        a.text(0,.15,f"{sum(z>0)} +    {sum(z<0)} −",size=15,ha="center",color=ink)
        a.text(0,-.18,f"σ / m = {F(int(z.sum()),m)}",size=14,ha="center",color=ink)
    fig.text(.5,.465,"Blue: positive on the right-hand third.    Orange: negative on the other two thirds.    Each dot has mass 1/m.",
             ha="center",color=grey,fontsize=13)
    a=fig.add_axes([.098,.106,.705,.285])
    ms=2**np.arange(2,9);x=np.arange(len(ms))
    a.plot(x,np.ones_like(x),color=green,marker="o",lw=2.5)
    a.axhline(-1/3,color=grey,lw=1.5,ls="--",zorder=1)
    a.plot(x,[signs(m).mean() for m in ms],color=blue,marker="o",lw=2.5)
    a.set_xticks(x,ms);a.set_xlim(-.15,len(ms)-.84);a.set_ylim(-.68,1.23)
    a.set_yticks([-.5,0,.5,1],["−0.5","0","0.5","1"])
    a.spines[["top","right"]].set_visible(False)
    a.set_xlabel("Sheets in the cyclic cover or period",size=13,color=ink)
    a.set_ylabel("Signature per sheet",size=13,color=ink)
    a.tick_params(labelsize=12,colors=grey)
    a.text(1.018,.877,"Closed cover: 1",size=13,transform=a.transAxes,color=green,va="center")
    a.text(1.018,.21,"Band model",size=13,transform=a.transAxes,color=blue)
    a.text(1.018,.08,"Limit: −1/3",size=13,transform=a.transAxes,color=grey)
    dest=Path(__file__).resolve().parents[1]/"figures"/"fig_area07_l2_signatures.png"
    fig.savefig(dest,facecolor="white");plt.close(fig)
    check(dest.stat().st_size>10000,dest.name)

if __name__=="__main__":
    verify();draw()
