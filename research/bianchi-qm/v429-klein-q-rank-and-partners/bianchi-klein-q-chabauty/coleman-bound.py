"""Exact smoothness and finite-field point counts for the two source trace quartics."""
from pathlib import Path
import ast, sympy as s
D=Path('bianchi-mod7-axis-quartic')
dat={k:ast.literal_eval(v) for k,v in (line.rstrip(';').split('=',1) for line in (D/'compact-data.gp').read_text().splitlines())}
x,y,z=s.symbols('x y z');vs=(x,y,z)
p=11
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
for k in (1,2):
    cs=dat['co'+str(k)]
    F=sum(c*x**a*y**b*z**d for c,(a,b,d) in zip(cs,dat['mon']))
    g=[s.diff(F,v) for v in vs]
    for v in vs:
        assert list(s.groebner([f.subs(v,1) for f in [F]+g],*[w for w in vs if w!=v],modulus=p))==[1]
    good=[(a,b,d) for a,b,d in pts if sum(c*pow(a,i,p)*pow(b,j,p)*pow(d,l,p) for c,(i,j,l) in zip(cs,dat['mon']))%p==0]
    print("orientation",k,"smooth at",p,"points",len(good),"Coleman upper",len(good)+4)
    print(good)
print("PASS exact finite-field Chabauty-Coleman point bounds (ranks <=2 from v428 + p7 refinement)")
