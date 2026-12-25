"""[COMPUTED] Run python3 -B endgame-geometry/checks/fixed.py from repo root."""
import sys
sys.dont_write_bytecode=True
import sympy as s
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form
from cup import check, torus, attach, analyse, four

def fixed(B,U):
    A=U-s.eye(U.rows)
    D,L,R=smith_normal_decomp(A,domain=s.ZZ)
    assert D==L*A*R and abs(R.det())==1
    X=R[:,D.rank():]
    assert A*X==s.zeros(A.rows,X.cols)
    return X.T*B*X

def test():
    for p in (2,3,5):
        F,g=torus(p)
        B,U,_=analyse(*attach(F,g,p,torus(1)[0]),p,integral=True)
        M=fixed(B,U)
        diag=list(map(abs,smith_normal_form(M,domain=s.ZZ).diagonal()))
        check(diag==[1,1,p,p],f"C{p} invariant lattice {M}, Smith {diag}")
    M=fixed(*four(True))
    check(M==s.Matrix([[2]]),f"free C2, H^1=0, invariant lattice {M}")

if __name__=="__main__":
    try:
        test()
    except Exception:
        print("FAIL fixed"); raise
