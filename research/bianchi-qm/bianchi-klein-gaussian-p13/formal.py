from km import *
from itertools import combinations,product
assert R==p*p
N={5:2198,8:2744}[ip]

def eq(A,Bneg):
 W=prodspace(A,Bneg,T[2,2]);assert W.shape[1]==14
 return primker(conditions(S[2],I2,W,T[2,2],True))
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted(set(tuple(x%p for x in normpoint(PP)) for PP in pts if evalpoly(PP)%p==0))
# Check enumeration uses finite coordinates normalized mod p (not mod p²).
pts=sorted(set(tuple(int(x)*pow(next(z for z in pt if z%p),-1,p)%p for x in pt) for pt in pts))
print('residue points',pts,flush=True)
ss=next(t for t in combinations(pts,3) if rank(np.array(t))==3)
QQ=[move(t,0) for t in ss]
TT=[sub(wpoint(move(t,p)),wpoint(t)) for t in QQ]
assert all(zero(times(t,p)) for t in TT)
print('chosen tangent lifts',QQ,flush=True)
# Store all kernel classes as sums, with negative representatives for direct comparison.
mt=[]
for t in TT:
 a=W0;L=[a]
 for i in range(1,p):a=add(a,t);L.append(a)
 mt.append(L)
cache=[]
for i,j in product(range(p),repeat=2):
 a=add(mt[0][i],mt[1][j]);
 for k in range(p):
  v=add(a,mt[2][k]);cache.append(((i,j,k),neg(v)))
print('generated kernel class representatives',len(cache),flush=True)
def direction(H):
 match=next((ijk for ijk,Bn in cache if eq(H,Bn)),None)
 assert match is not None
 return match
H=[times(G0,N),times(G1,N)]
a,b=[direction(t) for t in H]
print('generator formal log coordinates',a,b,flush=True)
if rank(np.array([a,b]))<2:
 print('BLOCK first layer rank deficient',flush=True);exit(0)
print("local generator coordinate rank",rank(np.array([a,b])),flush=True)
for Q0 in pts:
 q0=move(Q0,0);q1=move(q0,p)
 h=times(sub(wpoint(q0),WP),N);v=direction(h)
 t=sub(wpoint(q1),wpoint(q0));e=direction(t)
 print('disk',Q0,'base lift',q0,'formal',v,'tangent',e,flush=True)
print('PASS exact local affine log data',flush=True)
