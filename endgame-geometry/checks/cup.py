"""[COMPUTED] Finite oriented examples; run python3 -B endgame-geometry/checks/cup.py."""
from itertools import combinations, product
from collections import defaultdict
import sympy as s

def check(condition, label):
    print("PASS" if condition else "FAIL", label, flush=True)
    if not condition:
        raise AssertionError(label)

def ordered(t):
    return tuple(sorted(t)), (-1)**sum(x > y for x,y in combinations(t,2))

def orient(F):
    walls=defaultdict(list)
    for f in F:
        for i in range(len(f)):
            walls[f[:i]+f[i+1:]].append((f,(-1)**i))
    assert all(len(v)==2 for v in walls.values())
    adj=defaultdict(list)
    for (f,a),(h,b) in walls.values():
        adj[f].append((h,-a*b)); adj[h].append((f,-a*b))
    z={min(F):1}; todo=list(z)
    while todo:
        f=todo.pop()
        for h,b in adj[f]:
            if h not in z:
                todo.append(h); z[h]=b*z[f]
            assert z[h]==b*z[f]
    assert len(z)==len(F), "connected input required"
    return z

def cells(F,k):
    return sorted({t for f in F for t in combinations(f,k+1)})

def delta(lo,hi):
    ix={t:i for i,t in enumerate(lo)}
    return s.SparseMatrix(len(hi),len(lo),{
        (i,ix[t[:j]+t[j+1:]]):(-1)**j for i,t in enumerate(hi) for j in range(len(t))})

def inertia(B):
    # [DERIVED] Congruence elimination, with a two-coordinate pivot if necessary.
    ans=0
    while B.rows:
        B=B.applyfunc(s.simplify)
        i=next((i for i in range(B.rows) if B[i,i]!=0),None)
        if i is None:
            j=next(j for j in range(1,B.rows) if B[0,j]!=0)
            E=s.eye(B.rows); E[j,0]=s.conjugate(B[0,j])
            B=(E.H*B*E).applyfunc(s.simplify); i=0
        B.row_swap(0,i); B.col_swap(0,i)
        t=s.sign(B[0,0])
        assert t in (1,-1), "unresolved algebraic sign"
        ans+=int(t)
        B=B[1:,1:]-B[1:,0]*B[0,1:]/B[0,0]
    return ans

def analyse(facets,g,n,free=True,orientation=1,integral=False):
    """Connected closed oriented input, g vertex dictionary. Caller supplies manifold hypothesis."""
    F={tuple(sorted(f)) for f in facets}
    z=orient(F); d=len(min(F))-1; k=d//2
    assert d in (2,4) and set(g)==set(g.values())=={x for f in F for x in f}
    for f in F:
        t,e=ordered(tuple(g[x] for x in f)); assert z[t]==z[f]*e
    A=cells(F,k); idx={t:i for i,t in enumerate(A)}
    P={}
    for i,t in enumerate(A):
        u,e=ordered(tuple(g[x] for x in t)); P[i,idx[u]]=e
    P=s.SparseMatrix(len(A),len(A),P)
    for v in g:
        x=v
        for j in range(1,n+1):
            x=g[x]
            if free and j<n:
                w=x; sub={v}
                while w!=v:
                    sub.add(w)
                    for _ in range(j): w=g[w]
                assert not any(sub.issubset(f) for f in F)
        assert x==v
    D=delta(cells(F,k-1),A)
    R,piv=delta(A,cells(F,k+1)).to_DM().rref()
    R=R.to_Matrix()
    rest=sorted(set(range(len(A)))-set(piv))
    E,ep=D[rest,:].T.to_DM().rref()
    E=E.to_Matrix()
    use=sorted(set(range(len(rest)))-set(ep))
    J=[rest[i] for i in use]
    X=s.zeros(len(A),len(J))
    for j,t in enumerate(J): X[t,j]=1
    for i,t in enumerate(piv): X[t,:]=-R[i,J]
    Y=P*X
    U=Y[J,:]-E[:len(ep),use].T*Y[[rest[i] for i in ep],:]
    C=s.SparseMatrix(len(A),len(A),{(idx[f[:k+1]],idx[f[k:]]):orientation*z[f] for f in F})
    B=X.T*C*X
    if integral:
        assert all(t.is_Integer for t in X) and abs(B.det())==1
        if d==4:
            assert D.rank()==D.cols-len(g)+1
    assert B.T==(-1)**k*B and B.det()!=0 and U.T*B*U==B and U**n==s.eye(U.rows)
    m=[]
    for j in range(n):
        root=s.expand_complex(s.exp(2*s.pi*s.I*j/n))
        W=(U-root*s.eye(U.rows)).nullspace()
        V=s.Matrix.hstack(*W) if W else s.zeros(U.rows,0)
        m.append(len(W) if d==2 else inertia(V.H*B*V))
    if d==2:
        chi=len(g)-len(A)+len(F)
        assert sum(m)==2-chi
        if free:
            assert chi%n==0 and m==[2-chi//n]+[-chi//n]*(n-1)
            assert all(2-(U**j).trace()==0 for j in range(1,n))
    else:
        assert sum(m)==inertia(B)
        if free: assert len(set(m))==1
    return B,U,m

def torus(n):
    w=3*n
    def v(i,j): return i%w+ w*(j%3)
    F=set()
    for i,j in product(range(w),range(3)):
        a,b,c,d=v(i,j),v(i+1,j),v(i+1,j+1),v(i,j+1)
        F.update([tuple(sorted((a,b,c))),tuple(sorted((a,c,d)))])
    return F,{v(i,j):v(i+3,j) for i,j in product(range(w),range(3))}

def attach(F,g,n,T):
    # [DERIVED] Remove one orbit of disjoint facets; fill each hole with a punctured copy.
    F=F.copy(); g=g.copy()
    a=min(F); b=min(T); offset=max(g)+1
    for j in range(n):
        F.remove(tuple(sorted(a)))
        h=dict(zip(b,a))
        for x in {x for f in T for x in f}-set(b):
            h[x]=offset+100*j+x; g[h[x]]=offset+100*((j+1)%n)+x
        F.update(tuple(sorted(h[x] for x in f)) for f in T-{b})
        a=tuple(g[x] for x in a)
    return F,g

def shell_link(T):
    L=[frozenset(f)-{0} for f in sorted(T) if 0 in f]
    used={L[0]}; todo=set(L[1:])
    while todo:
        for f in sorted(todo,key=sorted):
            faces=[f&h for h in used]
            triangles={u for u in faces if len(u)==3}
            if triangles and (len(triangles)<4 or len(todo)==1) and all(
                    any(u<=v for v in triangles) for u in faces):
                todo.remove(f); used.add(f); break
        else: return False
    return len(triangles)==4

def four(integral=False):
    def shift(x,h): return 3*((x//3+h//3)%3)+(x+h)%3
    O=[(0,1,2,3,4),(0,1,3,4,6),(0,1,3,5,7),(0,1,4,5,6)]
    T={tuple(sorted(shift(x,h) for x in f)) for f in O for h in range(9)}
    check(shell_link(T),"nine vertices: tetrahedral link shelling")
    B,U,m=analyse(T,{x:shift(x,1) for x in range(9)},3,False,-1)
    check(abs(B.det())==1 and B.rows==1 and m[1:]==[0,0],f"nonfree C3: B={B}, m={m}")
    # [DERIVED] Staircase product of octahedral boundaries, ordered by coordinate axis.
    S=[tuple(2*i+b for i,b in enumerate(bits)) for bits in product(range(2),repeat=3)]
    F=set()
    for a,b,t in product(S,S,combinations(range(4),2)):
        i=j=0; f=[]
        for h in range(5):
            f.append(6*a[i]+b[j]); i+=h in t; j+=h not in t
        F.add(tuple(f))
    g={x:6*((x//6)^1)+((x%6)^1) for x in range(36)}
    B,U,m=analyse(*attach(F,g,2,T),2,orientation=-1,integral=integral)
    check(B.rows==4 and abs(m[0])==1 and m[0]==m[1],f"free connected C2: B={B}, U={U}, m={m}")
    return B,U

if __name__=="__main__":
    try:
        for n in (2,3,4):
            F,g=torus(n)
            for extra in (False,True):
                B,U,m=analyse(*(attach(F,g,n,torus(1)[0]) if extra else (F,g)),n)
                check(B.rows==(2+2*n if extra else 2),f"free C{n}: genus {B.rows//2}, H1={m}, L(nonidentity)=0")
        four()
    except Exception:
        print("FAIL cup"); raise
