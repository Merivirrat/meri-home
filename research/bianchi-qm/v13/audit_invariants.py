"""Compute binary-sextic invariants from transvectants in Q(s).
Conventions: Mestre 1991 and Sage invariant documentation; I10
independently via the polynomial discriminant.
"""
import sympy as S, json
from pathlib import Path
from math import factorial,comb
ROOT=Path(__file__).resolve().parents[1]
x,y=S.symbols('x y')
def falling(n,k): return factorial(n)//factorial(n-k) if n>=k>=0 else 0
def tv(a,b,k,K):
    n,m=len(a)-1,len(b)-1
    out=[K.zero]*(n+m-2*k+1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            z=0
            for h in range(k+1):
                z+=(-1)**h*comb(k,h)*falling(i,k-h)*falling(n-i,h)*falling(j,h)*falling(m-j,k-h)
            if z:
                out[i+j-k]+=u*v*K.convert(S.Rational(z*factorial(n-k)*factorial(m-k),factorial(n)*factorial(m)))
    return out
def ic(a,K):
    i=tv(a,a,4,K);delta=tv(i,i,2,K)
    A=tv(a,a,6,K)[0];B=tv(i,i,4,K)[0];C=tv(i,delta,4,K)[0]
    p=S.Poly(sum(K.to_sympy(v)*x**j for j,v in enumerate(a)),x,domain=K)
    return (-120*A,-720*A*A+6750*B,8640*A**3-108000*A*B+202500*C,K.convert(p.discriminant()))
def target(D):
    if D==183:
        j=S.Rational(9);b=(j+3)**2*(j-1)**4
        return [12*(j**4+15*j**3+105*j*j+125*j+10),45*(4*j+1)*b,9*(84*j**5+1414*j**4+8865*j**3+11157*j*j+3895*j+185)*b,2*b**3]
    if D==1731:
        j=S.Rational(625,46656);A=12*(j+1);B=6*(j*j+j+1);C=4*(j**3-2*j*j+1)
        return [8*A,4*A*A-96*B,8*A**3-160*A*B-576*C,4096*j**3]
    j=S.Rational(5,16);q=j*j*(j-1)**2
    g=3*j**6-6*j**5+4*j**4+4*j**3+j*j-6*j+3
    h=36*j**8+48*j**7-29*j**6-34*j**5+233*j**4+120*j**3-138*j*j-80*j+100
    return [8*g,4*(3*j+5)**2*q*q,8*h*q*q,4*q**6]
out=[]
for D in (183,1731,932):
    raw=json.loads((ROOT/('v10' if D==183 else 'v11')/f'model{D}.json').read_text())
    s=S.sqrt(raw['sqrtD']);K=S.QQ.algebraic_field(s)
    a=[K.convert(u+v*s) for u,v in raw['coef_ascending']]
    inv=ic(a,K);exp=[K.convert(v) for v in target(D)]
    scale=inv[0]/exp[0]
    for i,w in zip((1,2,3,5),range(4)):
        assert inv[w]==exp[w]*scale**i,(D,w,K.to_sympy(inv[w]/exp[w]-scale**i))
    normalized=[K.to_sympy(inv[w]/inv[0]**i) for i,w in zip((1,2,3,5),range(4))]
    print(D,'exact weighted Igusa invariants matched',normalized)
    out.append({'D':D,'normalized':[str(v) for v in normalized],'scale':str(K.to_sympy(scale))})
Path('audit_invariants.json').write_text(json.dumps(out,indent=2))
