"""Check whether distinct cubic conjugates are projectively equivalent as six-line arrangements mod p (a necessary test for generic equivalence)."""
import sympy as S,itertools,warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
from math import prod
x=S.symbols('x')
def mul(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def cross(a,b,p):return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def sig(L,p):
 l0,l1,l2,l3,l4,l5=L
 # cofactor basis expresses row w in axes of l0,l1,l2, up to common det.
 axes=[cross(l1,l2,p),cross(l2,l0,p),cross(l0,l1,p)]
 c=[mul(l3,a,p)for a in axes]
 assert all(c)
 cs=[pow(u,-1,p)for u in c]
 out=[]
 for w in [l4,l5]:
  z=[mul(w,a,p)*u%p for a,u in zip(axes,cs)]
  assert all(z)
  out.extend([z[1]*pow(z[0],-1,p)%p,z[2]*pow(z[0],-1,p)%p])
 return tuple(out)
def canon(L,p):return min(sig(v,p)for v in itertools.permutations(L))
def roots(f,p):
 out=[]
 for g,e in S.factor_list(S.Poly(f,x,modulus=p))[1]:
  if g.degree()==1:out.extend([int(-g.monic().nth(0))%p]*e)
 return out
for p in S.primerange(11,8000):
 p=int(p)
 if p in [19,43]:continue
 bs=roots(x**3+172*x-516,p)
 if len(set(bs))!=3:continue
 c=[]
 for k in bs:
  h=(181+3*k+k*k)*pow(9,-1,p)%p
  F=x**4-(4*h+2)*x*x+40*h*pow(3,-1,p)*x+1-4*h
  zs=roots(F,p)
  if len(set(zs))!=4:continue
  a,b,c1,d=zs
  if a==-1%p:continue
  u=(1-a*b)%p;l=u*pow((a+1)**2,-1,p)%p;v=l*(1-a*c1)%p;s=l*(1-a*d)%p
  L=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,u,v),(1,s,l)]
  if any(mul(q,cross(r,t,p),p)==0 for q,r,t in itertools.combinations(L,3)):continue
  c.append((k,canon(L,p)))
 if len(c)>=2:
  print('p',p,'pairwise reduced projective invariants',c,'distinct',len(set(y for _,y in c)),flush=True)
  if len(c)==3:break
