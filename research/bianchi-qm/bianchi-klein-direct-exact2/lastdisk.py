"""Independent 5-primary reduction certificate at good p=11."""
from km import *
from itertools import product
assert R==p==11
N=1400
X=times(G0,56);Y=times(G1,56)
assert zero(times(X,5)) and zero(times(Y,5))
M=[W0];L=[W0]
for i in range(1,5):M.append(add(M[-1],X));L.append(add(L[-1],Y))
# Every nonzero combination is nonzero: direct generation of the whole 5-primary group.
assert all(not zero(add(M[a],L[b])) for a,b in product(range(5),repeat=2) if (a,b)!=(0,0))
forbidden={(1,1),(0,2),(2,4)};TARN=[neg(add(M[a],L[b])) for a,b in sorted(forbidden)]
pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
pts=sorted(set(normpoint(PP) for PP in pts if evalpoly(PP)==0));assert len(pts)==12
out=[]
for Q0 in pts:
 h=times(sub(wpoint(Q0),WP),56)
 ok=any(zero(add(h,Bn)) for Bn in TARN);assert not ok
 # exact coefficient pair of projected point, for independent diagnostic
 matches=[(a,b) for a,b in product(range(5),repeat=2) if zero(sub(h,add(M[a],L[b])))]
 assert len(matches)==1
 out+=matches
 print('point',Q0,'5-primary coefficient',matches[0],'any forbidden coefficient:',ok,flush=True)
assert forbidden.isdisjoint(out)
print('PASS all 12 F11 points exclude all three extra p5 disks via 5-primary coefficients')
