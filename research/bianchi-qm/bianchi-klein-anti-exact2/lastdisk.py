"""Independent 2- and 5-primary reductions at p11 for anti orientation."""
from km import *
from itertools import product
assert R==p==11
assert zero(times(G0,175)) and zero(times(G1,175))
X=times(G0,56);Y=times(G1,56)
assert zero(times(X,5)) and zero(times(Y,5))
M=[W0];L=[W0]
for i in range(1,5):M.append(add(M[-1],X));L.append(add(L[-1],Y))
assert all(not zero(add(M[a],L[b])) for a,b in product(range(5),repeat=2) if (a,b)!=(0,0))
forbidden={(3,2),(2,2),(4,2)}
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted(set(normpoint(PP) for PP in pts if evalpoly(PP)==0));assert len(pts)==12
allowed=[]
for Q0 in pts:
 h0=sub(wpoint(Q0),WP)
 h=times(h0,56)
 matches=[(a,b) for a,b in product(range(5),repeat=2) if zero(sub(h,add(M[a],L[b])))]
 assert len(matches)==1
 ok=zero(times(h0,175))
 print('point',Q0,'5-primary coefficient',matches[0],'2-primary zero',ok,flush=True)
 if ok:allowed+=matches
assert set(allowed)=={(0,0),(0,1),(3,4)} and forbidden.isdisjoint(allowed)
print('PASS all twelve F11 points exclude four extra p5 disks via 2- and 5-primary coefficients')
