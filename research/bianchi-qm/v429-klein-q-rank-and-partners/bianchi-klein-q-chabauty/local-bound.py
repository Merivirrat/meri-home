"""Good reduction and small-prime Strassmann bound on both source quartics."""
from pathlib import Path
from itertools import product
import ast, sympy as s
D=Path('bianchi-mod7-axis-quartic')
dat={k:ast.literal_eval(v) for k,v in (line.rstrip(';').split('=',1) for line in (D/'compact-data.gp').read_text().splitlines())}
x,y,z=s.symbols('x y z');vs=(x,y,z)
def smooth(F,p):
    g=[s.diff(F,v) for v in vs]
    return all(list(s.groebner([f.subs(v,1) for f in [F]+g],*[w for w in vs if w!=v],modulus=p))==[1] for v in vs)
def vp(n,p):
    d=0
    while n%p==0:n//=p;d+=1
    return d
def strass(m,p):
    d=m+1-vp(m+1,p)
    # For k>=2d+4, k-v_p(k)>d using v_p(k)<=k/2 for k>=2.
    return max(k for k in range(1,2*d+4) if k-vp(k,p)<=d)
assert [strass(m,5) for m in range(5)]==[1,2,3,5,5]
# Distribute at most 4 zero orders across 6 rational residue disks.
bound=max(sum(strass(m,5) for m in ms) for ms in product(range(5),repeat=6) if sum(ms)<=4)
assert bound==11
for k in (1,2):
    cs=dat['co'+str(k)]
    F=sum(c*x**a*y**b*z**d for c,(a,b,d) in zip(cs,dat['mon']))
    for p in (5,11,17):
        assert smooth(F,p)
        pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
        good=[(a,b,d) for a,b,d in pts if sum(c*pow(a,i,p)*pow(b,j,p)*pow(d,l,p) for c,(i,j,l) in zip(cs,dat['mon']))%p==0]
        print('orientation',k,'smooth',p,'point count',len(good))
        if p==5:assert len(good)==6
print("small prime index bound per zero order", [strass(m,5) for m in range(5)])
print("PASS both curves #C(Q)<=11 from rank<=2 and p5 Strassmann")
