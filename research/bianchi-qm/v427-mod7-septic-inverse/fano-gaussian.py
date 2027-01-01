"""Exact degree7→relative8 over Q(i,sqrt(-7)), paired q embeddings and Gaussian CRT."""
from pathlib import Path
from itertools import permutations,combinations
from math import prod
import ast, sympy as s
D=Path('bianchi-mod7-septic-inverse');x,y,z=s.symbols('x y z')
P=s.Poly(s.sympify((D/'gaussian-line7.gp').read_text().split('=')[1].rstrip(';\n').replace('^','**')),x)
# Express over Gaussian basis 1,tau, tau=(1+q)/2.
t=s.symbols('t');cf=[s.Poly(s.expand(a.subs(z,2*t-1)),y,t) for a in reversed(P.all_coeffs())]
assert all(all(i<=1 and j<=1 for (i,j),v in a.terms()) for a in cf)
coeff=[tuple(int(a.coeff_monomial(y**i*t**j)) for j in range(2) for i in range(2)) for a in cf]
assert all(all(a.coeff_monomial(y**i*t**j)==v for (j,i),v in zip([(0,0),(0,1),(1,0),(1,1)],vv)) for a,vv in zip(cf,coeff))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def rem(a,b):
    n=norm(b);q=mul(a,(b[0],-b[1]));q=tuple((2*v+n)//(2*n) for v in q)
    bb=mul(q,b);return a[0]-bb[0],a[1]-bb[1]
def gcdg(a,b):
    while b!=(0,0):a,b=b,rem(a,b)
    return a
def evg(a,r,p):return (a[0]+r*a[1])%p
def ev(a,r,q,p):return (evg(a[:2],r,p)+evg(a[2:],r,p)*(q+1)*pow(2,-1,p))%p
def pair(a,b,q1,q2,p):
    t1=(q1+1)*pow(2,-1,p)%p;t2=(q2+1)*pow(2,-1,p)%p
    bb=(b-a)*pow((t2-t1)%p,-1,p)%p;aa=(a-bb*t1)%p
    return aa,bb
def gpair(a,b):return a+b
lines=tuple(sorted(t for t in combinations(range(1,8),3) if t[0]^t[1]^t[2]==0))
def bimage(g):return tuple(sorted(tuple(sorted(g[i-1] for i in t)) for t in lines))
patterns={}
for g in permutations(range(1,8)):patterns.setdefault(bimage(g),g)
G={g for g in permutations(range(1,8)) if bimage(g)==lines}
assert len(patterns)==30 and len(G)==168
def permul(g,h):return tuple(g[i-1] for i in h)
def inv(g):return tuple(g.index(i)+1 for i in range(1,8))
I=tuple(range(1,8))
def order(g):
    h=I;k=0
    while True:
        h=permul(h,g);k+=1
        if h==I:return k
r=next(g for g in sorted(G) if order(g)==7)
def powers(g):
    z=I;out=[]
    for i in range(1,8):z=permul(z,g);out.append(z)
    return out
def label(g):return tuple(sorted(powers(g)[i-1] for i in (1,2,4)))
labels=sorted({label(permul(permul(g,r),inv(g))) for g in G})
assert len(labels)==8
R=1
while R**7<=sum((abs(a)+abs(b)+2*(abs(c)+abs(d)))*R**i for i,(a,b,c,d) in enumerate(coeff[:7])):R*=2
Z=7*R**3;B0=2*Z;print("Fano designs",len(patterns),"root bound",R,"invariant absolute bound",Z,"component bounds",B0)
rows=[ast.literal_eval(v) for v in (D/'gaussian-primes.txt').read_text().splitlines() if v.startswith('[')]
def values(roots,p):
    return {sum(prod(roots[i-1] for i in t) for t in L)%p for L in patterns}
p,r,q1,b1,q2,b2=rows[0];pi=gcdg((p,0),(-r,1));assert norm(pi)==p and evg(pi,r,p)==0
assert p>4*B0**2
cand=set()
for a in values(b1,p):
    for b in values(b2,p):
        u,v=pair(a,b,q1,q2,p);u=rem((u,0),pi);v=rem((v,0),pi)
        if norm(u)<=B0**2 and norm(v)<=B0**2:cand.add(u+v)
print("first rational prime paired embedding candidates",len(cand))
for p,r,q1,b1,q2,b2 in rows[1:]:
    cand={c for c in cand if ev(c,r,q1,p) in values(b1,p) and ev(c,r,q2,p) in values(b2,p)}
    if len(cand)==1:break
assert len(cand)==1
target=cand.pop();print("unique Fano invariant in [1,i,tau,i*tau]",target)
def polyroot(roots,p):
    v=[1]
    for z in roots:
        w=[0]*(len(v)+1)
        for j,a in enumerate(v):w[j]=(w[j]-a*z)%p;w[j+1]=(w[j+1]+a)%p
        v=w
    return v
def run(p,r,q,roots):
    assert all(sum(ev(a,r,q,p)*pow(v,i,p) for i,a in enumerate(coeff))%p==0 for v in roots)
    lab=[g for L,g in patterns.items() if sum(prod(roots[i-1] for i in t) for t in L)%p==ev(target,r,q,p)]
    if len(lab)!=1:return None
    b=[roots[i-1] for i in lab[0]]
    vv=[sum(b[i-1]**2*sum(b[g[i-1]-1] for g in rr) for i in range(1,8))%p for rr in labels]
    if len(set(vv))!=8:return None
    return polyroot(vv,p)
B=2*(1+21*R**3)**8;M=(1,0);v=[((0,0),(0,0))]*9
for idx,(p,r,q1,b1,q2,b2) in enumerate(rows):
    f=run(p,r,q1,b1);g=run(p,r,q2,b2)
    if f is None or g is None:continue
    ar=[pair(a,b,q1,q2,p) for a,b in zip(f,g)]
    pi=gcdg((p,0),(-r,1));assert norm(pi)==p and evg(pi,r,p)==0
    invm=pow(evg(M,r,p),-1,p);new=mul(M,pi)
    v=[tuple(rem(add(a,mul(M,((b-evg(a,r,p))*invm%p,0))),new) for a,b in zip(u,w)) for u,w in zip(v,ar)]
    M=new
    if norm(M)>4*B**2:break
assert norm(M)>4*B**2
assert all(norm(a)<=B**2 for t in v for a in t)
n=0
for p,r,q1,b1,q2,b2 in rows[idx+1:]:
    f=run(p,r,q1,b1);g=run(p,r,q2,b2)
    if f is None or g is None:continue
    assert [ev(a+b,r,q1,p) for a,b in v]==f and [ev(a+b,r,q2,p) for a,b in v]==g;n+=1
assert n>=5
P8=s.expand(sum((a+b*y+(c+d*y)*(1+z)/2)*x**i for i,((a,b),(c,d)) in enumerate(v)))
print("CRT primes",idx+1,"heldout",n,"relative P8",P8)
(D/'gaussian-relative8.gp').write_text("P8rel="+str(P8).replace("**","^")+";\n")
print("PASS source-only Gaussian septic to relative octic over sign field")
