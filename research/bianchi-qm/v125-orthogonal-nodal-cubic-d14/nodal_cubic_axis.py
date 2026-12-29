"""Construct a nodal rational cubic with transverse triangle+three spokes and simple tangencies."""
import sympy as S,itertools,random,warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
t=S.symbols('t')
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def cross(a,b,p):return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def norm(a,p):return tuple(x*pow(next(x for x in a if x),-1,p)%p for x in a)
def point(s,p):return ((s*s-1)%p,s*(s*s-1)%p,1)
def high(s,r,p):
 L=norm(cross(point(s,p),point(r,p),p),p);A,B,C=L
 if not B:return None
 U=(-A*pow(B,-1,p)-s-r)%p
 if U in [s,r,1,p-1]:return None
 assert dot(L,point(U,p),p)==0
 return L,U
def low(U,v,p):
 # line polynomial (t-U)(t-v)^2 with t coefficient -1, maps to A*x+B*y+C.
 A=-(U+2*v)%p;B=1;C=(A-U*v*v)%p
 L=norm((A,B,C),p);assert dot(L,point(U,p),p)==0 and dot(L,point(v,p),p)==0
 assert (v*v+2*U*v+1)%p==0
 return L
def candidates(p):
 for xyz in itertools.combinations([s for s in range(p)if s not in [1,p-1]],3):
  hs=[high(s,r,p)for s,r in zip(xyz,xyz[1:]+xyz[:1])]
  if any(h is None for h in hs):continue
  Hs=[h[0]for h in hs];Us=[h[1]for h in hs]
  if len(set(xyz+tuple(Us)))!=6:continue
  ts=[]
  for U in Us:ts.append([(-U+int(z))%p for z in S.sqrt_mod((U*U-1)%p,p,all_roots=True)])
  for T in itertools.product(*ts):
   if len(set(xyz+tuple(Us)+T+(1,p-1)))!=11:continue
   L=Hs+[low(U,v,p)for U,v in zip(Us,T)]
   if len(set(L))!=6 or any(dot(x,cross(y,z,p),p)==0 for x,y,z in itertools.combinations(L,3)):continue
   if any(Li[2]==0 for Li in L):continue
   h=S.prod(t-r for r in xyz+tuple(Us)+T);P=S.Poly(S.prod(B*t**3+A*t*t-B*t+C-A for A,B,C in L),t,modulus=p)
   G=S.Poly(h*h,t,modulus=p);assert P==G.mul_ground(P.LC())
   s=int(h.subs(t,1))*pow(int(h.subs(t,-1))%p,-1,p)%p
   assert s in [1,p-1]
   if s!=p-1:continue
   yield {'p':p,'xyz':xyz,'U':Us,'T':T,'lines':L,'node sign':s}
if __name__=='__main__':
 import json,pathlib
 for p in [17,19,23,29,31,37,41,43,47,53,59,61,67,71]:
  ans=next(candidates(p),None)
  if ans:
   print('valid geometric D14 single axis control',ans,flush=True)
   pathlib.Path(__file__).with_name('single_axis_control.json').write_text(json.dumps(ans,indent=2)+'\n')
   break
