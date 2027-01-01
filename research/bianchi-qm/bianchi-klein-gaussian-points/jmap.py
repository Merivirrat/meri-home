"""Exact Q(i) ternary Klein covariants and j-normalization, sparse Poly operations."""
from pathlib import Path
import ast, math
from itertools import permutations
import sympy as S
D=Path('bianchi-klein-gaussian-points')
co=ast.literal_eval((D/'coeff-pairs.txt').read_text())
mon=[(a,b,4-a-b) for a in range(5) for b in range(5-a)]
x,y,z=S.symbols('x y z');v=(x,y,z);I=S.I
K=S.QQ.algebraic_field(I)
def poly(a): return S.Poly(a,*v,domain=K)
zero=poly(0)
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a):return (a[0],-a[1])
def nr(a):return a[0]**2+a[1]**2
def near(a,b):return (2*a+b)//(2*b)
def divg(a,b):
    c=mul(a,conj(b));n=nr(b)
    assert c[0]%n==0 and c[1]%n==0
    return c[0]//n,c[1]//n
def gcdg(a,b):
    while b!=(0,0):
        c=mul(a,conj(b));n=nr(b);q=(near(c[0],n),near(c[1],n));qb=mul(q,b)
        a,b=b,(a[0]-qb[0],a[1]-qb[1])
    return a
def pp(P):
    vals=P.terms();coeff=[]
    for m,c in vals:
        a,b=c.as_real_imag();coeff.append((m,a,b))
    den=math.lcm(*[int(S.denom(t)) for _,a,b in coeff for t in (a,b)])
    raw=[(m,(int(a*den),int(b*den))) for m,a,b in coeff]
    g=(0,0)
    for m,c in raw:g=gcdg(g,c)
    assert g!=(0,0)
    return S.Poly.from_dict({m:S.Integer(a)+I*S.Integer(b) for m,c in raw for a,b in [divg(c,g)]},v,domain=K)
def det(M):
    n=len(M);ans=zero
    for p in permutations(range(n)):
        sg=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        pr=poly(sg)
        for i,j in enumerate(p):
            if M[i][j].is_zero:pr=zero;break
            pr=pr*M[i][j]
        ans+=pr
    return ans
def gp(p):
    t=str(p.as_expr() if hasattr(p,'as_expr') else p)
    return t.replace("**","^").replace("I","ii")
out=["ii=Mod(w,w^2+1);"]
for i in (1,2):
    F=poly(sum((a+I*b)*x**j*y**k*z**h for (a,b),(j,k,h) in zip(co[i-1],mon)))
    hd=[[F.diff(t).diff(u) for u in v] for t in v]
    H=pp(det(hd));print("orientation",i,"Hessian finished",flush=True)
    gradH=[H.diff(t) for t in v]
    bordered=[hd[j]+[gradH[j]] for j in range(3)]+[gradH+[zero]]
    J=pp(det(bordered));print("bordered Hessian finished",flush=True)
    L=pp(det([[p.diff(t) for t in v] for p in (F,H,J)]));print("Jacobian finished",flush=True)
    assert [q.total_degree() for q in (F,H,J,L)]==[4,6,14,21]
    def rem(p):return p.rem(F)
    assert all(not rem(p).is_zero for p in (H,J,L))
    def powrem(p,n):
        r=poly(1);p=rem(p)
        for _ in range(n):r=rem(r*p)
        return r
    a=powrem(J,3);b=powrem(H,7);c=powrem(L,2)
    print("degree42 remainders done",flush=True)
    ad=a.rep.to_dict();bd=b.rep.to_dict();cd=c.rep.to_dict()
    mons=sorted(set(ad)|set(bd)|set(cd));Z=K.zero
    m0=next(m for m in mons if bd.get(m,Z)!=Z or cd.get(m,Z)!=Z)
    b0=bd.get(m0,Z);c0=cd.get(m0,Z);a0=ad.get(m0,Z)
    m1=next(m for m in mons if b0*cd.get(m,Z)-c0*bd.get(m,Z)!=Z)
    b1=bd.get(m1,Z);c1=cd.get(m1,Z);a1=ad.get(m1,Z);dd=b0*c1-c0*b1
    k=(a0*c1-c0*a1)/dd;l=(b0*a1-a0*b1)/dd
    assert k and l and all(ad.get(m,Z)==k*bd.get(m,Z)+l*cd.get(m,Z) for m in mons)
    k=K.to_sympy(k);l=K.to_sympy(l)
    print("orientation",i,"covariant degrees",[q.total_degree() for q in (F,H,J,L)],"k=",k,"l=",l,flush=True)
    out += [f"F{i}={gp(F)};",f"H{i}={gp(H)};",f"J{i}={gp(J)};",f"k{i}={gp(k)};"]
(D/'jmap-data.gp').write_text('\n'.join(out)+'\n')
print("PASS exact Gaussian Klein j-map normalization on both models")
