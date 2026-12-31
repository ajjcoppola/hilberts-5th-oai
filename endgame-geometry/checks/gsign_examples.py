"""[COMPUTED] Exact middle-form examples, including a nonfree regular control."""
import sympy as s

def check(ok, label):
    print("PASS" if ok else "FAIL",label)
    if not ok:
        raise AssertionError(label)

def character(name,q,B,U,J,v,expected):
    # [DERIVED] J splits the positive and negative spaces if BJ is positive definite.
    assert U.T*B*U==B and U**q==s.eye(B.rows)
    assert J*J==s.eye(B.rows) and J*U==U*J and (B*J).is_symmetric()
    assert (B*J).is_positive_definite and U*v==v and (v.T*B*v)[0]==1
    traces=[s.trace(J*U**r) for r in range(q)]
    # [DERIVED] Reduce the inverse DFT in Q[x]/Phi_q. Tested values are integers.
    x=s.Symbol("x")
    phi=s.Poly(s.cyclotomic_poly(q,x),x,domain=s.QQ)
    weights=[]
    for j in range(q):
        poly=sum(t*x**((-j*r)%q) for r,t in enumerate(traces))/q
        value=s.Poly(poly,x,domain=s.QQ).rem(phi).as_expr()
        assert value.is_Integer
        weights.append(int(value))
    assert sum(weights)==traces[0] and (len(set(weights))==1)==(not any(traces[1:]))
    check(weights==expected,f"C{q} {name}: h²=1; σ={traces[0]}; traces={traces}; m(χ₀,...,χ{q-1})={weights}")
    return traces,weights

def examples(q):
    assert q>1 and q%2==1
    H=s.Matrix([[0,1],[1,0]])
    I=s.eye(q); P=I[[(i-1)%q for i in range(q)],:]
    B=s.diag(H,I); U=s.diag(s.eye(2),P); d=s.ones(q,1)
    v=s.Matrix([1,(1-q)//2]+[1]*q)
    free=character("free torus product + orbit sum",q,B,U,B,v,[1]*q)
    nonfree=character("nonfree sphere product + orbit sum",q,B,U,B,v,[1]*q)
    check(free==nonfree,"same nonzero character with and without fixed points")
    character("projective rotation",q,*([s.eye(1)]*4),[1]+[0]*(q-1))
    character("rational sheet form",q,I/q,P,I,d,[1]*q)

def digit_test(p,a):
    def reverse(j,k):
        n=0
        for _ in range(k):
            n=n*p+j%p
            j//=p
        return n
    roots=p**a
    assert len({reverse(j,a) for j in range(roots)})==roots
    for k in range(a+1):
        d=p**k
        for j in range(roots):
            sector=j*d//roots
            assert reverse(j,a)%d==reverse(sector,k)
            assert reverse(j*p,a+1)==reverse(j,a)
            assert ((j+roots//d)%roots)*d//roots==(sector+1)%d
    check(True,f"digit reversal: {roots} roots, all levels 0..{a}, p={p}")

if __name__=="__main__":
    try:
        for q in (3,5,9):
            examples(q)
        for p in (2,3,5):
            digit_test(p,4)
    except Exception:
        print("FAIL gsign_examples"); raise
