"""Exact Gaussian CRT of the degree-eight PGL2(7) block-design invariant."""
from itertools import product, permutations
from math import prod
from pathlib import Path
import ast
import sympy as s
D=Path("bianchi-mod7-gaussian")
x,y=s.symbols("x y")
lines=(D/"line-data.gp").read_text().splitlines()
P8=s.Poly(s.sympify(lines[0].split("=")[1].strip().rstrip(";").replace("^","**")),x)
dr=s.Poly(s.sympify(lines[1].split("=")[1].strip().rstrip(";").replace("^","**")),y)
c=(int(dr.nth(0)),int(dr.nth(1)))
coeff=[(int(s.Poly(a,y).nth(0)),int(s.Poly(a,y).nth(1))) for a in reversed(P8.all_coeffs())]
pts=[(1,k) for k in range(7)]+[(0,1)]
def index(a,b):return 7 if not a%7 else b*pow(a%7,-1,7)%7
G={tuple(index(a*u+b*v,c*u+d*v) for u,v in pts) for a,b,c,d in product(range(7),repeat=4) if (a*d-b*c)%7}
blocks=tuple(sorted({tuple(sorted(g[i] for i in (0,1,3,7))) for g in G}))
patterns={}
for g in permutations(range(8)):patterns.setdefault(tuple(sorted(tuple(sorted(g[i] for i in b)) for b in blocks)),g)
assert len(G)==336 and len(blocks)==28 and len(patterns)==120
B=1
while B**8<=sum((abs(a)+abs(b))*B**i for i,(a,b) in enumerate(coeff[:8])):B*=2
bound=28*B**4
print("B",B,"Gaussian invariant disk bound",bound)
def plus(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def nearest(a,b):return (2*a+b)//(2*b)
def rem(a,b):
    n=norm(b);q=mul(a,(b[0],-b[1]))
    q=tuple(nearest(t,n) for t in q)
    return plus(a,neg(mul(q,b)))
def gcd(a,b):
    while b!=(0,0):a,b=b,rem(a,b)
    return a
def ev(a,r,p):return (a[0]+a[1]*r)%p
def prime_generator(p,r):
    pi=gcd((p,0),(-r,1))
    assert norm(pi)==p and ev(pi,r,p)==0
    return pi
rows=[ast.literal_eval(t) for t in (D/"split-primes.txt").read_text().splitlines() if t.startswith("[")]
assert len(rows)>=3
def residues(row):
    p,r,roots=row
    assert s.isprime(p) and (r*r+1)%p==0 and len(set(roots))==8
    assert all(sum(ev(a,r,p)*pow(z,i,p) for i,a in enumerate(coeff))%p==0 for z in roots)
    return {sum(prod(roots[i] for i in b) for b in bs)%p for bs in patterns}
p1,r1,_=rows[0];p2,r2,_=rows[1]
pi1=prime_generator(p1,r1);pi2=prime_generator(p2,r2);mod=mul(pi1,pi2)
assert norm(mod)>4*bound*bound
a1=residues(rows[0]);a2=residues(rows[1])
inv=pow(ev(pi1,r2,p2),-1,p2)
cand=set()
for v in a1:
    for w in a2:
        k=(w-v)*inv%p2
        z=rem(plus((v,0),mul(pi1,(k,0))),mod)
        if norm(z)<=bound*bound:
            assert ev(z,r1,p1)==v and ev(z,r2,p2)==w
            cand.add(z)
print("CRT",p1,p2,"candidates",len(cand))
for row in rows[2:]:
    p,r,_=row;rr=residues(row)
    cand={z for z in cand if ev(z,r,p) in rr}
    print("prime",p,"candidates",len(cand))
    if len(cand)==1:break
assert len(cand)==1
target=cand.pop()
print("invariant",target)
for p,r,roots in rows:
    lab=[g for bs,g in patterns.items() if sum(prod(roots[i] for i in b) for b in bs)%p==ev(target,r,p)]
    assert len(lab)==1
    bet=[roots[i] for i in lab[0]]
    delta=prod(bet[j]-bet[i] for i in range(8) for j in range(i+1,8))%p
    sq=delta*pow(ev(c,r,p),-1,p)%p
    assert (sq*sq+7)%p==0
print("PASS all split primes uniquely labeled; both complex embeddings handled by Gaussian CRT")
with (D/"block-data.gp").open("w") as out:
    out.write("blockcosets="+str([[i+1 for i in g] for g in patterns.values()])+";\n")
    out.write("blockdesign="+str([[i+1 for i in b] for b in blocks])+";\n")
    out.write(f"blockvalue=({target[0]})+({target[1]})*y;\n")
