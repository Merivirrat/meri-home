from km import *
from itertools import product,combinations
assert R==125 and p==5
N=156

def eq(A,Bneg):
 W=prodspace(A,Bneg,T[2,2]);assert W.shape[1]==14
 return primker(conditions(S[2],I2,W,T[2,2],True))
pts0=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted(set(tuple(x%p for x in normpoint(QQ)) for QQ in pts0 if evalpoly(QQ)%p==0))
ss=next(t for t in combinations(pts,3) if rank(np.array(t))==3)
QQ=[move(t,0) for t in ss]
TT=[sub(wpoint(move(t,p)),wpoint(t)) for t in QQ]
pTT=[times(t,p) for t in TT]
assert all(zero(times(t,p)) for t in pTT)
print('tangent lifts at precision125',QQ,flush=True)
mt=[]
for t in pTT:
 a=W0;L=[a]
 for i in range(1,p):a=add(a,t);L.append(a)
 mt.append(L)
cache=[]
for i,j in product(range(p),repeat=2):
 a=add(mt[0][i],mt[1][j]);
 for k in range(p):
  v=add(a,mt[2][k]);cache.append(((i,j,k),neg(v)))
def dir5(H):
 matches=[ijk for ijk,Bn in cache if eq(H,Bn)]
 assert len(matches)==1,matches
 return matches[0]
def lincomb(v):
 a=W0
 for t,k in zip(TT,v):a=add(a,times(t,int(k)))
 return a
def coord(H):
 a=dir5(times(H,p));r=sub(H,lincomb(a));assert zero(times(r,p));b=dir5(r)
 v=tuple(a[i]+p*b[i] for i in range(3));assert zero(sub(H,lincomb(v)))
 return v
a,b=[coord(times(t,N)) for t in (G0,G1)]
print('formal generator coords mod25',a,b,flush=True)
w=tuple(x%25 for x in (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]))
assert any(x%5 for x in w);print('annihilator mod25',w,flush=True)
dot=lambda z:sum(x*y for x,y in zip(w,z))%25
vv=[]
for s in range(5):
 Qs=move(P,5*s);H=times(sub(wpoint(Qs),WP),N);v=coord(H);t=dot(v);vv.append(t)
 print('P0 parameter digit',s,'lift',Qs,'formal coords',v,'annihilator mod25',t,flush=True)
assert vv[0]==0
B=(vv[2]-2*vv[1])*pow(2,-1,25)%25;A=(vv[1]-B)%25
assert A%5==0 and B%5==0 and all((A*s+B*s*s)%25==v for s,v in enumerate(vv))
roots=[s for s in range(5) if (A//5*s+B//5*s*s)%5==0]
print('P0 second-order coefficients (after dividing 5)',A//5,B//5,'digits',roots,flush=True)
print('PASS exact second-order anti P0 disk analytic coefficients')
