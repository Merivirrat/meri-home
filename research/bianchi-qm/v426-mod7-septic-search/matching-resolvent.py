"""Two size-seven matching orbits on eight projective lines; exact source-only septic resolvents."""
from pathlib import Path
from itertools import product,permutations
from math import prod,isqrt
import ast, sympy as s
D=Path('bianchi-mod7-septic')
x,y=s.symbols('x y');pts=[(1,k) for k in range(7)]+[(0,1)]
def index(a,b):return 7 if not a%7 else b*pow(a%7,-1,7)%7
G={tuple(index(a*u+b*v,c*u+d*v) for u,v in pts) for a,b,c,d in product(range(7),repeat=4) if (a*d-b*c)%7}
N={tuple(index(a*u+b*v,c*u+d*v) for u,v in pts) for a,b,c,d in product(range(7),repeat=4) if (a*d-b*c)%7 in (1,2,4)}
def match(L):
    if not L:yield ();return
    for j in L[1:]:
        for z in match([k for k in L[1:] if k!=j]):yield ((L[0],j),)+z
def act(g,m):return tuple(sorted(tuple(sorted((g[a],g[b]))) for a,b in m))
M=set(match(list(range(8))));orbits=[]
while M:
    m=min(M);o={act(g,m) for g in N};M-=o;orbits.append(o)
assert sorted(map(len,orbits))==[7,7,21,21,21,28]
O=[o for o in orbits if len(o)==7];assert len(O)==2
for g in G:assert {act(g,m) for m in O[0]}==(O[0] if g in N else O[1])
O=[sorted(o) for o in O]
print("PSL matching orbit sizes",sorted(map(len,orbits)),"outer sign swaps 7-orbits")
# Point permutation characters on the two seven-element orbits agree, and bound
# the discriminant conductor for every ramification subgroup by elementwise test.
c8=lambda g:sum(i==j for i,j in enumerate(g))
c7=lambda g,o:sum(act(g,m)==m for m in o)
assert all(c7(g,O[0])==c7(g,O[1]) and c8(g)-c7(g,O[0])<=1 for g in N)
print("PASS point/line character equality and chi8-chi7<=1 on all 168 elements")
def pair(poly):
    p=s.Poly(poly,y);return int(p.nth(0)),int(p.nth(1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def rem(a,b):
    n=norm(b);q=mul(a,(b[0],-b[1]));q=tuple((2*v+n)//(2*n) for v in q)
    bb=mul(q,b);return a[0]-bb[0],a[1]-bb[1]
def gcdg(a,b):
    while b!=(0,0):a,b=b,rem(a,b)
    return a
def ev(a,r,p):return (a[0]+r*a[1])%p
def polyroots(roots,p):
    v=[1]
    for z in roots:
        w=[0]*(len(v)+1)
        for j,a in enumerate(v):w[j]=(w[j]-z*a)%p;w[j+1]=(w[j+1]+a)%p
        v=w
    return v
def run(gauss):
    d=Path('bianchi-mod7-gaussian' if gauss else 'bianchi-mod7-axis-quartic')
    lines=(d/'line-data.gp').read_text().splitlines()
    P=s.Poly(s.sympify(lines[0].split('=')[1].strip().rstrip(';').replace('^','**')),x)
    cf=[pair(a) for a in reversed(P.all_coeffs())]
    blocks={}
    for line in (d/'block-data.gp').read_text().splitlines():
        k,v=line.rstrip(';').split('=',1)
        if k=='blockvalue':target=pair(s.sympify(v))
        elif k=='blockdiscroot':c=(int(v),0)
        else:blocks[k]=ast.literal_eval(v)
    if gauss:c=pair(s.sympify(lines[1].split('=')[1].strip().rstrip(';').replace('^','**')))
    B=1
    while B**8<=sum((abs(a)+abs(b))*B**i for i,(a,b) in enumerate(cf[:8])):B*=2
    Z=4*B*B;bound=6*(1+Z)**7
    print("K", "Q(i)" if gauss else "Q", "matching root bound",Z,"A/B coefficients bits",bound.bit_length())
    rows=[ast.literal_eval(t) for t in ((d/'quartic-primes.txt') if gauss else (D/'q-split.txt')).read_text().splitlines() if t.startswith('[')]
    v=[(0,0)]*16;mod=(1,0) if gauss else 1
    for idx,(p,r,root) in enumerate(rows):
        assert s.isprime(p) and len(set(root))==8
        assert all(sum(ev(a,r,p)*pow(z,i,p) for i,a in enumerate(cf))%p==0 for z in root)
        lab=[g for g in blocks['blockcosets'] if sum(prod(root[g[h-1]-1] for h in b) for b in blocks['blockdesign'])%p==ev(target,r,p)]
        if len(lab)!=1:continue
        bet=[root[g-1] for g in lab[0]]
        q=prod(bet[j]-bet[i] for i in range(8) for j in range(i+1,8))*pow(ev(c,r,p),-1,p)%p
        assert (q*q+7)%p==0
        val=[[sum(bet[a]*bet[b] for a,b in m)%p for m in o] for o in O]
        if len(set(val[0]+val[1]))!=14:continue
        F=[polyroots(a,p) for a in val]
        arr=[(a+b)%p for a,b in zip(*F)]+[q*(a-b)%p for a,b in zip(*F)]
        if gauss:
            pi=gcdg((p,0),(-r,1));assert norm(pi)==p and ev(pi,r,p)==0
            inv=pow(ev(mod,r,p),-1,p);new=mul(mod,pi)
            v=[rem(add(a,mul(mod,((b-ev(a,r,p))*inv%p,0))),new) for a,b in zip(v,arr)];mod=new
            if norm(mod)>4*bound**2:break
        else:
            inv=pow(mod,-1,p);new=mod*p
            v=[((a[0]+mod*((b-a[0])*inv%p)+new//2)%new-new//2,0) for a,b in zip(v,arr)];mod=new
            if mod>2*bound:break
    assert norm(mod)>4*bound**2 if gauss else mod>2*bound
    assert all(norm(a)<=bound**2 for a in v)
    n=0
    for p,r,root in rows[idx+1:]:
        lab=[g for g in blocks['blockcosets'] if sum(prod(root[g[h-1]-1] for h in b) for b in blocks['blockdesign'])%p==ev(target,r,p)]
        if len(lab)!=1:continue
        bet=[root[g-1] for g in lab[0]]
        q=prod(bet[j]-bet[i] for i in range(8) for j in range(i+1,8))*pow(ev(c,r,p),-1,p)%p
        val=[[sum(bet[a]*bet[b] for a,b in m)%p for m in o] for o in O]
        F=[polyroots(a,p) for a in val];arr=[(a+b)%p for a,b in zip(*F)]+[q*(a-b)%p for a,b in zip(*F)]
        assert [ev(a,r,p) for a in v]==arr;n+=1
    assert n>=5
    aa=sum((a+b*y)*x**i for i,(a,b) in enumerate(v[:8]))
    bb=sum((a+b*y)*x**i for i,(a,b) in enumerate(v[8:]))
    print("CRT",idx+1,"heldout",n,"A=",aa,"B=",bb)
    path=D/("gaussian-resolvent.gp" if gauss else "q-resolvent.gp")
    path.write_text("AA="+str(aa).replace("**","^")+";\nBB="+str(bb).replace("**","^")+";\n")
    print("PASS exact two septic resolvent coefficients")
run(False);run(True)
