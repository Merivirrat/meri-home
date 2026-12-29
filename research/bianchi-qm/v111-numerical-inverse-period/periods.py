"""Experimental numerical genus-two periods for the known QM6 curve.
The exact endomorphism/cycle marking is to be independently certified.
"""
import mpmath as mp, json, pathlib, sys
mp.mp.dps=int(sys.argv[1]) if len(sys.argv)>1 else 65
w=mp.sqrt(-19)
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
f=[2*(a+b*w)for a,b in pairs]
roots=mp.polyroots(f[::-1],maxsteps=1000,error=False,extraprec=100)
roots=sorted(roots,key=lambda x:mp.re(x))
print('roots')
for r in roots:print(mp.nstr(r,25))
# use change x=a+(b-a)sin²(t) to remove endpoint square-root singularities.
# For the other four roots, choose a continuous square root of x-r
# along the segment; straight segment never passes r because x real-part monotone.
# A reference branch at midpoint and continuity ensure the integral signs
# are internally consistent, but each arc's sign may still be chosen.
def arg_diff(z0,z):
 q=z/z0
 return mp.arg(q)
def integral(i):
 a,b=roots[i],roots[i+1];mid=(a+b)/2;d=b-a
 others=[roots[j]for j in range(6)if j not in [i,i+1]]
 sr=[mp.sqrt(mid-r)for r in others]
 # f6*(x-a)*(x-b) = -f6*d² sin² cos² times remaining product.
 # dx/y = 2/sqrt(-f6) / product sqrt(x-r)
 def sqprod(x):
  out=1
  for r,v in zip(others,sr):
   out*=v*mp.sqrt((x-r)/(mid-r))
  return out
 def fn(t,k):
  x=a+d*mp.sin(t)**2
  return 2*x**k/(mp.sqrt(-f[-1])*sqprod(x))
 return [2*mp.quad(lambda t:fn(t,k),[0,mp.pi/4,mp.pi/2])for k in range(2)]
p=[integral(i)for i in range(5)]
for i,pt in enumerate(p):print('arc',i,*map(lambda z:mp.nstr(z,30),pt))
# relation on three disjoint alternate arcs must be 0 with signs:
for s1 in [-1,1]:
 for s2 in [-1,1]:
  err=max(abs(p[0][k]+s1*p[2][k]+s2*p[4][k])for k in range(2))
  print('relation',s1,s2,mp.nstr(err,10))
# Four arc cycles, determine signs of intersections from exact bilinear zero
# For chain form first entry sign fixed; other signs varied.
P=mp.matrix([[p[j][i]for j in range(4)]for i in range(2)])
def cross(A,B):return sum(A[i]*B[i]for i in range(len(A)))
for a in [-1,1]:
 for b in [-1,1]:
  for c in [-1,1]:
   E=mp.matrix([[0,a,0,0],[-a,0,b,0],[0,-b,0,c],[0,0,-c,0]])
   Z=P*(E**-1)*P.T
   H=(P*(E**-1)*P.H)*1j
   err=max(abs(Z[i,j])for i in range(2)for j in range(2))
   print('E',a,b,c,'bilin',mp.nstr(err,8),'Herm diag',mp.nstr(H[0,0],8),mp.nstr(H[1,1],8))
   if err<mp.mpf('1e-45') and H[0,0].real>0 and mp.det(H).real>0:
    out={'dps':mp.mp.dps,'periods':[[[mp.nstr(P[i,j].real,mp.mp.dps),mp.nstr(P[i,j].imag,mp.mp.dps)]for j in range(4)]for i in range(2)],'intersection':[[int(E[i,j])for j in range(4)]for i in range(4)]}
    pathlib.Path(__file__).with_name('periods.json').write_text(json.dumps(out,indent=2)+'\n')
