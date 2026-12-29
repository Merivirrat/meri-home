"""Independent finite-field coverage and line arithmetic verification."""
from ast import literal_eval
from pathlib import Path
import re
p=83
co=[2,78,7,29,81,16,7,48,41]
def poly(t): return sum(c*pow(t,i,p) for i,c in enumerate(co))%p
expected={(1,t,y) for t in range(p) for y in range(p) if (y*y-poly(t))%p==0}
expected|={(2,0,y) for y in range(p) if (y*y-co[-1])%p==0}
assert len(expected)==80 and all(y!=0 for _,_,y in expected)
q=[43,6,59]
pivot=next(i for i,x in enumerate(q) if x)
def on_line(v):
    return all((v[i]*q[pivot]-v[pivot]*q[i])%p==0 for i in range(3))
pattern=re.compile(r"disc (\d+),(\d+),(\d+) lifts=(\[.*?\]) scaled logs=(\[\[.*?\]\]) intercept=(\[.*?\]) deriv=(\[.*?\]) residues=(\[.*?\]) transverse=(\d+)")
rows={}
for line in Path(__file__).with_name('chabauty-independent.log').read_text().splitlines():
    m=pattern.fullmatch(line)
    if not m: continue
    ch,t,y=map(int,m.groups()[:3]); ks,ls,a,d,sol=map(literal_eval,m.groups()[3:8]); tr=int(m.group(9))
    key=(ch,t,y)
    assert key in expected and key not in rows and ks==[3,4]
    deriv=[(ls[1][i]-ls[0][i])%p for i in range(3)]
    intercept=[(ls[0][i]-ks[0]*deriv[i])%p for i in range(3)]
    assert d==deriv and a==intercept
    assert sol==[k for k in range(p) if on_line([(a[i]+k*d[i])%p for i in range(3)])]
    assert tr==int(not on_line(d))
    rows[key]=(sol,tr)
assert rows.keys()==expected
surv={k:v for k,v in rows.items() if v[0]}
assert surv=={(1,56,2):([27],1),(1,56,81):([27],1)}
# Both known points u/v=2/3 reduce to t0=56 and k=27 modulo p.
t2=2*pow(3,-1,p*p)%(p*p)
assert t2==56+27*p
print("80/80 residue discs verified; only two, both transverse:",surv)
