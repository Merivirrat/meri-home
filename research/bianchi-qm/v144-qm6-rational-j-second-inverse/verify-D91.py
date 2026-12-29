from ast import literal_eval
from pathlib import Path
import re
import sympy as sp
from fractions import Fraction as Q
p=59;j=sp.Rational(1,4);u=sp.symbols("u")
b=4*u*u+3*j;c=4*u*(3*u-2);d=4*(3*u-2)
M=sp.Matrix([[0,0,0,j],[1,0,0,-2*j],[0,1,0,0],[0,0,1,0]])
F=sp.Poly(sp.expand(-(b*M+c*M**2+d*(M**3+3*j/2*sp.eye(4))).det()),u)
co=[int(Q(F.nth(i)).numerator)*pow(int(Q(F.nth(i)).denominator),-1,p)%p for i in range(9)]
f=sp.Poly(sum(c*u**i for i,c in enumerate(co)),u,modulus=p)
assert f.degree()==8 and sp.gcd(f,f.diff()).degree()==0
print("octic mod59",co,"derivative resultant",int(f.resultant(f.diff()))%p)
expected={(1,t,y) for t in range(p) for y in range(p) if (y*y-sum(c*pow(t,i,p) for i,c in enumerate(co)))%p==0}
expected|={(2,0,y) for y in range(p) if (y*y-co[-1])%p==0}
assert len(expected)==48
pattern=re.compile(r"disc (\d+),(\d+),(\d+) lifts=(\[.*?\]) scaled logs=(\[\[.*?\]\]) intercept=(\[.*?\]) deriv=(\[.*?\]) residues=(\[.*?\]) transverse=(\d+)")
def verify(path,q,lifts):
    rows={}; pivot=next(i for i,x in enumerate(q) if x)
    def on_line(v): return all((v[i]*q[pivot]-v[pivot]*q[i])%p==0 for i in range(3))
    for line in path.read_text().splitlines():
        m=pattern.fullmatch(line)
        if not m: continue
        ch,t,y=map(int,m.groups()[:3]); ks,ls,a,d,sol=map(literal_eval,m.groups()[3:8]); tr=int(m.group(9))
        key=(ch,t,y)
        assert key in expected and key not in rows and ks==lifts
        deriv=[(ls[1][i]-ls[0][i])*pow(ks[1]-ks[0],-1,p)%p for i in range(3)]
        intercept=[(ls[0][i]-ks[0]*deriv[i])%p for i in range(3)]
        assert d==deriv and a==intercept
        assert sol==[k for k in range(p) if on_line([(a[i]+k*d[i])%p for i in range(3)])]
        assert tr==int(not on_line(d))
        rows[key]=(sol,tr)
    assert rows.keys()==expected
    surv={k:v for k,v in rows.items() if v[0]}
    assert surv=={(1,40,20):([19],1),(1,40,39):([19],1)}
    print(path.name, len(rows), "discs, survivors",surv)
base=Path(__file__).parent
verify(base/'chabautyD91-independent.log',[17,39,49],[5,6])
root=base/'D91-chabauty-59.log'
if root.exists(): verify(root,[10,20,42],[3,4])
assert 2*pow(3,-1,p*p)%(p*p)==40+19*p
assert ( (4*pow(2*pow(3,-1,p)%p,2,p)+3*pow(4,-1,p))**2*pow(2,-1,p))%p==39
