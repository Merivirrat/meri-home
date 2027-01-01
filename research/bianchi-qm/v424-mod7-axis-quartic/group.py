"""Exact 21-dimensional signed involution-axis model of Klein's two canonical modules."""
from itertools import product
from collections import Counter
import sympy as S
p=7
def norm(g):
    t=next(x for x in g if x%p)
    u=pow(t%p,-1,p)
    return tuple(x*u%p for x in g)
def mul(g,h):
    a,b,c,d=g;e,f,i,j=h
    return norm(((a*e+b*i)%p,(a*f+b*j)%p,(c*e+d*i)%p,(c*f+d*j)%p))
def inv(g):
    a,b,c,d=g
    return norm((d%p,-b%p,-c%p,a%p))
def det(g):
    a,b,c,d=g;return (a*d-b*c)%p
def sign(g): return 1 if det(g) in (1,2,4) else -1
def ord(g):
    I=(1,0,0,1);h=I;n=0
    while True:
        h=mul(h,g);n+=1
        if h==I:return n
G=sorted({norm(g) for g in product(range(p),repeat=4) if (g[0]*g[3]-g[1]*g[2])%p})
N=[g for g in G if sign(g)==1];I=(1,0,0,1)
assert len(G)==336 and len(N)==168
s=norm((0,-1,1,0))
assert ord(s)==2 and s in N
H=[g for g in G if mul(g,s)==mul(s,g)]
assert len(H)==16
R=next(g for g in H if ord(g)==8)
Torus=set();r=I
for _ in range(8):Torus.add(r);r=mul(r,R)
assert len(Torus)==8
def ch(h):return 1 if h in Torus else -1
assert all(ch(mul(g,h))==ch(g)*ch(h) for g in H for h in H)
Reps=[]; lookup={}
for g in G:
    if g in lookup:continue
    i=len(Reps);Reps.append(g)
    for h in H:lookup[mul(g,h)]=(i,ch(h))
assert len(Reps)==21 and len(lookup)==336
def mat(g):
    M=S.zeros(21)
    for i,h in enumerate(Reps):
        j,sg=lookup[mul(g,h)];M[j,i]=sg
    return M
W={g:mat(g) for g in G}
u=norm((1,1,0,1))
clsA={mul(mul(g,u),inv(g)) for g in N}
clsB={inv(g) for g in clsA}
assert len(clsA)==len(clsB)==24 and not(clsA&clsB)
assert Counter(ord(g) for g in N)==Counter({1:1,2:21,3:56,4:42,7:48})
P0=S.zeros(21);T0=S.zeros(21)
for g in N:
    o=ord(g)
    cs={1:6,2:-2,3:0,4:2,7:-1}[o]
    P0+=cs*W[g]
    if o==7:T0+=(7 if g in clsA else -7)*W[g]
P=P0* S.Rational(3,168)
T=T0* S.Rational(3,168)
assert P*P==P and P.rank()==6 and T*T==-7*P and P*T==T*P==T
for g in G:
    assert W[g]*P==P*W[g] and W[g]*T==sign(g)*T*W[g]
print("projectors rank",P.rank(),"denominator checks",all(a.q==1 for a in 56*P),all(a.q==1 for a in 56*T))
# Select 3 rational cyclic pairs (v,Tv) forming the 6-dimensional isotypic space.
V=[];B=S.zeros(21,0)
for j in range(21):
    v=P[:,j];t=T[:,j]
    C=B.row_join(v).row_join(t)
    if C.rank()==B.cols+2:
        V.append(v);B=C
    if len(V)==3:break
assert B.cols==6
q=S.sqrt(-7);U=S.Matrix.hstack(*[v+T*v/q for v in V])
assert U.rank()==3 and (T*U-q*U).applyfunc(S.simplify)==S.zeros(21,3)
# χ3± exactly: trace check inner product and inequivalence.
Cplus=(P+T/q)/2
chars={g:S.simplify((Cplus*W[g]).trace()) for g in N}
assert all(chars[g]==({1:3,2:-1,3:0,4:1}.get(ord(g),(-1+q)/2 if g in clsA else (-1-q)/2)) for g in N)
assert S.simplify(sum(S.conjugate(z)*z for z in chars.values())/168)==1
print("faithful canonical chars verified on all 168 PSL elements")
x,y,z=S.symbols('x y z');vs=S.Matrix([x,y,z])
vv=U*vs
F=S.Poly(sum(v**4 for v in vv),x,y,z,extension=q)
assert not F.is_zero
print("Q4=",F.as_expr())
# get exact representation matrices via 3 independent rows
inds=[]
for i in range(21):
    new=inds+[i]
    if U[new,:].rank()==len(new):inds=new
    if len(inds)==3:break
Ui=U[inds,:].inv()
gens=[norm((1,1,0,1)),norm((0,-1,1,0))]
Cs=[(Ui*(W[g]*U)[inds,:]).applyfunc(S.simplify) for g in gens]
for g,A in zip(gens,Cs):
    assert (W[g]*U-U*A).applyfunc(S.simplify)==S.zeros(21,3)
    w=A*vs
    assert S.Poly(F.as_expr().subs(dict(zip(vs,w)),simultaneous=True)-F.as_expr(),x,y,z,extension=q).is_zero
# invariant quartic dimension via exact averaging of Sym^4 character.
def sym4(g):
    pw=[I]
    for i in range(4):pw.append(mul(pw[-1],g))
    h=[S.Integer(1)]
    for i in range(1,5):
        h.append(S.simplify(sum(chars[pw[j]]*h[i-j] for j in range(1,i+1))/i))
    return h[4]
dim=S.simplify(sum(sym4(g) for g in N)/168)
assert dim==1
print("invariant quartic dimension",dim)
# smoothness in three affine charts by exact groebner
Fexpr=F.as_expr();g=[S.diff(Fexpr,v) for v in vs]
for v in vs:
    rem=[w for w in vs if w!=v]
    gb=S.groebner([p.subs(v,1) for p in g],*rem,extension=q)
    assert list(gb)==[1]
print("PASS smooth trace-fourth quartic, both conjugate canonical modules")
# The 42 oriented labels are the conjugates of R or, equivalently,
# the non-rational F49-lines; choose one orientation per involution axis.
lines=[(1,i) for i in range(7)]+[(0,1)]
def lid(v):
    a,b=v
    return 8 if a%7==0 else 1+b*pow(a%7,-1,7)%7
def lineperm(g):
    a,b,c,d=g
    return [lid((a*x+b*y,c*x+d*y)) for x,y in lines]
axes=[mul(mul(g,R),inv(g)) for g in Reps]
assert len(set(axes)|{inv(g) for g in axes})==42
Cyc=[lineperm(g) for g in axes];Inv=[lineperm(inv(g)) for g in axes]
assert all(ord(g)==8 for g in axes)
for g in G:
    for i,r in enumerate(axes):
        j,sg=lookup[mul(g,Reps[i])]
        assert mul(mul(g,r),inv(g))==(axes[j] if sg==1 else inv(axes[j]))
def gpvec(A):return str(A).replace(' ','')
def gpmat(M):return '['+';'.join(','.join(str(v) for v in M.row(i)) for i in range(M.rows))+'];'
with open('bianchi-mod7-axis-quartic/axis-group-data.gp','w') as f:
    f.write('axisC='+gpvec(Cyc)+';\naxisI='+gpvec(Inv)+';\n')
    f.write('P56='+gpmat(56*P)+'\nT56='+gpmat(56*T)+'\n')
print("PASS signed 42 conjugate order-eight cycle labels")
