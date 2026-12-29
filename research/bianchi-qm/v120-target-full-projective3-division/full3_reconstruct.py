"""Lift 40 sign classes in each split embedding and reconstruct full projective-3 division polynomial."""
import sys, pathlib,json,math,time
from fractions import Fraction
import p3_lift_lib as L
L.p=2791
p=L.p;here=pathlib.Path(__file__).resolve().parent
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
rows=[]
for w,tw in [(1308,1),(1483,3)]:
 pts=[[int(t)for t in l.split()]for l in (here/f'p2791_w{w}.txt').read_text().splitlines()]
 assert len(pts)==40 and len({tuple(x[:2])for x in pts})==40
 rows.append(pts)
k=next(k for k in range(p)if all(len({(v[0]+k*v[1])%p for v in pts})==40 for pts in rows))
print('separating coordinate u0+',k,'u1',flush=True)
results=[]
for (w,tw),pts in zip([(1308,1),(1483,3)],rows):
 w,m,pts=L.lift(w,tw,pts,N)
 print('lifted',len(pts),'digits',N,'tw',tw,flush=True)
 rs=[(x[0]+k*x[1])%m for x in pts]
 P=[1]
 for x in rs:P=L.mul(P,[-x,1],m)
 # save interpolants for separate reconstruction at later point; h normalized by any nonzero coefficient.
 results.append((w,m,P,pts))
w,m,P,pts=results[0];v,m2,Q,pts2=results[1];assert m==m2
bbinv=pow(w-v,-1,m)
out=[]
for x,y in zip(P,Q):
 bb=(x-y)*bbinv%m;aa=(x-bb*w)%m
 out.append([str(L.reconstruct(aa,m)),str(L.reconstruct(bb,m))])
print('max rational reconstructed coeff length',max(len(y) for c in out for y in c),flush=True)
(here/'full3_R.json').write_text(json.dumps({'p':p,'digits':N,'coord_u0_plus_k_u1':k,'R_ascending':out},indent=2)+'\n')
(here/'full3_lifts.json').write_text(json.dumps({'k':k,'digits':N,'results':results},indent=2)+'\n')
