"""Exact unmarked septic to relative octic using Fano designs and oriented Sylow-7 resolvents."""
from pathlib import Path
from itertools import permutations,combinations
from math import prod
import ast,sympy as s
D=Path('bianchi-mod7-septic-inverse');x,y=s.symbols('x y')
P=s.Poly(s.sympify((D/'line7.gp').read_text().split('=')[1].rstrip(';\n').replace('^','**')),x)
cf=[(int(s.Poly(a,y).nth(0)),int(s.Poly(a,y).nth(1))) for a in reversed(P.all_coeffs())]
lines=tuple(sorted(t for t in combinations(range(1,8),3) if t[0]^t[1]^t[2]==0))
def bimage(g):return tuple(sorted(tuple(sorted(g[i-1] for i in t)) for t in lines))
patterns={}
for g in permutations(range(1,8)):patterns.setdefault(bimage(g),g)
G={g for g in permutations(range(1,8)) if bimage(g)==lines}
assert len(patterns)==30 and len(G)==168
def mul(g,h):return tuple(g[i-1] for i in h)
def inv(g):return tuple(g.index(i)+1 for i in range(1,8))
I=tuple(range(1,8))
def order(g):
    h=I;k=0
    while True:
        h=mul(h,g);k+=1
        if h==I:return k
r=next(g for g in sorted(G) if order(g)==7)
def powers(g):
    z=I;out=[]
    for i in range(1,8):z=mul(z,g);out.append(z)
    return out
def label(g):return tuple(sorted(powers(g)[i-1] for i in (1,2,4)))
labels=sorted({label(mul(mul(g,r),inv(g))) for g in G})
assert len(labels)==8
print("Fano designs",len(patterns),"PSL",len(G),"oriented Sylow-7 labels",len(labels))
R=1
while R**7<=sum((abs(a)+3*abs(b))*R**i for i,(a,b) in enumerate(cf[:7])):R*=2
Z=7*R**3;print("septic root bound",R,"Fano invariant absolute bound",Z)
rows=[ast.literal_eval(t) for t in (D/'q-primes.txt').read_text().splitlines() if t.startswith('[')]
def values(roots,p):
    return {sum(prod(roots[i-1] for i in t) for t in L)%p:g for L,g in patterns.items()}
def center(a,p):return (a+p//2)%p-p//2
def pair(a,b,q1,q2,p): # coefficient a+b tau where tau=(1+sqrt(-7))/2
    tau1=(q1+1)*pow(2,-1,p)%p;tau2=(q2+1)*pow(2,-1,p)%p
    bb=(b-a)*pow((tau2-tau1)%p,-1,p)%p
    aa=(a-bb*tau1)%p
    return aa,bb
def ev(a,q,p):return (a[0]+a[1]*(q+1)*pow(2,-1,p))%p
def norm(a):return a[0]**2+a[0]*a[1]+2*a[1]**2
p,q1,b1,q2,b2=rows[0];assert p>4*Z
cand=set()
for a in values(b1,p):
    for b in values(b2,p):
        c=tuple(center(t,p) for t in pair(a,b,q1,q2,p))
        if norm(c)<=Z**2:cand.add(c)
print("first split prime candidate count",len(cand))
for p,q1,b1,q2,b2 in rows[1:]:
    cand={c for c in cand if ev(c,q1,p) in values(b1,p) and ev(c,q2,p) in values(b2,p)}
    if len(cand)==1:break
assert len(cand)==1
target=cand.pop();print("unique Fano invariant in O_Q(sqrt(-7)) basis [1,tau]",target)
B=2*(1+21*R**3)**8;M=1;v=[(0,0)]*9
def polyroot(roots,p):
    v=[1]
    for z in roots:
        w=[0]*(len(v)+1)
        for j,a in enumerate(v):w[j]=(w[j]-a*z)%p;w[j+1]=(w[j+1]+a)%p
        v=w
    return v
def run(p,q,roots):
    lab=[g for L,g in patterns.items() if sum(prod(roots[i-1] for i in t) for t in L)%p==ev(target,q,p)]
    if len(lab)!=1:return None
    b=[roots[i-1] for i in lab[0]]
    vv=[sum(b[i-1]**2*sum(b[g[i-1]-1] for g in rr) for i in range(1,8))%p for rr in labels]
    if len(set(vv))!=8:return None
    return polyroot(vv,p)
for idx,(p,q1,b1,q2,b2) in enumerate(rows):
    f=run(p,q1,b1);g=run(p,q2,b2)
    if f is None or g is None:continue
    ar=[pair(a,b,q1,q2,p) for a,b in zip(f,g)]
    inv=pow(M,-1,p);new=M*p
    v=[tuple((a+M*((b-a)*inv%p))%new for a,b in zip(u,w)) for u,w in zip(v,ar)]
    M=new
    if M>4*B:break
assert M>4*B
v=[tuple(center(a,M) for a in t) for t in v]
assert all(norm(a)<=B**2 for a in v)
n=0
for p,q1,b1,q2,b2 in rows[idx+1:]:
    f=run(p,q1,b1);g=run(p,q2,b2)
    if f is None or g is None:continue
    assert [ev(a,q1,p) for a in v]==f and [ev(a,q2,p) for a in v]==g;n+=1
assert n>=5
P8=s.expand(sum((a+b*(1+y)/2)*x**i for i,(a,b) in enumerate(v)))
print("CRT primes",idx+1,"heldout",n,"relative P8",P8)
(D/'relative8.gp').write_text("P8rel="+str(P8).replace("**","^")+";\n")
print("PASS source-only septic to octic over the determinant-sign field")
