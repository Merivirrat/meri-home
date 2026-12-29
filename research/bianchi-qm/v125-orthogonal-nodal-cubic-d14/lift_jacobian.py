"""Exact finite-field Jacobian for simultaneous nodal-cubic/tangency conditions."""
from pathlib import Path
import json,itertools,sys, numpy as np
here=Path(__file__).resolve().parent
control=sys.argv[1] if len(sys.argv)>1 else 'pair_control.json'
D=json.loads((here/control).read_text());p=D['first']['p'];n=17
class J:
 def __init__(self,v,g=None):
  if isinstance(v,J):self.v=v.v;self.g=v.g.copy()
  else:self.v=int(v)%p;self.g=np.zeros(n,dtype=np.int64)if g is None else np.array(g,dtype=np.int64)%p
 def __add__(a,b):
  b=J(b);return J(a.v+b.v,a.g+b.g)
 __radd__=__add__
 def __neg__(a):return J(-a.v,-a.g)
 def __sub__(a,b):return a+-J(b)
 def __rsub__(a,b):return J(b)+-a
 def __mul__(a,b):
  b=J(b);return J(a.v*b.v,a.v*b.g+b.v*a.g)
 __rmul__=__mul__
 def inv(a):
  z=pow(a.v,-1,p);return J(z,-z*z*a.g)
 def __truediv__(a,b):return a*J(b).inv()
 def __rtruediv__(a,b):return J(b)*a.inv()
 def __pow__(a,k):
  if k<0:return a.inv()**(-k)
  z=J(1)
  for _ in range(k):z=z*a
  return z
def var(x,i):
 g=[0]*n;g[i]=1;return J(x,g)
sv=[var(x,i)for i,x in enumerate(D['first']['xyz'])]
tv=[var(x,i+3)for i,x in enumerate(D['first']['T'])]
F=[J(D['second']['F'][0])]+[var(x,i+6)for i,x in enumerate(D['second']['F'][1:])]
N=[J(1),var(D['second']['node'][1],15),var(D['second']['node'][2],16)]
mons=[(i,j,3-i-j)for i in range(4)for j in range(4-i)]
def point(s):return (s*s-1,s*(s*s-1),J(1))
def cross(a,b):return(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def nz(a):return any(x.v for x in a)
Hs=[cross(point(s),point(t))for s,t in zip(sv,sv[1:]+sv[:1])]
Us=[-H[0]/H[1]-s-t for H,s,t in zip(Hs,sv,sv[1:]+sv[:1])]
L=Hs+[(-U-2*t,J(1),-U-2*t-U*t*t)for U,t in zip(Us,tv)]
eq=[t*t+2*U*t+1 for U,t in zip(Us,tv)]
def f(P):
 return sum(c*P[0]**i*P[1]**j*P[2]**k for c,(i,j,k)in zip(F,mons))
def grad(P,r):
 out=J(0)
 for c,mm in zip(F,mons):
  if not mm[r]:continue
  ex=list(mm);ex[r]-=1
  out+=c*mm[r]*P[0]**ex[0]*P[1]**ex[1]*P[2]**ex[2]
 return out
high=D['high'];low=D['low'];VV=[cross(L[high[i]],L[high[(i+1)%3]])for i in range(3)]
UU=[cross(L[i],L[j])for i,j in zip(high,low)]
for P in VV+UU:eq.append(f(P))
from math import comb
def restriction(U,V):
 R=[J(0)for _ in range(4)]
 for f,(i,j,k)in zip(F,mons):
  for a,b,c in itertools.product(range(i+1),range(j+1),range(k+1)):
   coef=f*comb(i,a)*comb(j,b)*comb(k,c)*U[0]**(i-a)*V[0]**a*U[1]**(j-b)*V[1]**b*U[2]**(k-c)*V[2]**c
   R[a+b+c]+=coef
 return R
for U,j in zip(UU,low):
 a,b,c=L[j];Vs=[(b,-a,J(0)),(c,J(0),-a),(J(0),c,-b)]
 V=next(V for V in Vs if nz(cross(U,V)))
 q=restriction(U,V)
 assert q[0].v==0 and q[1].v!=0
 eq.append(q[2]*q[2]-4*q[1]*q[3])
eq.extend([grad(N,r)for r in range(3)])
assert len(eq)==15
assert all(e.v==0 for e in eq),[e.v for e in eq]
A=np.array([e.g for e in eq],dtype=np.int64);R=A.copy();k=0;piv=[]
for j in range(n):
 ls=np.flatnonzero(R[k:,j])
 if not len(ls):continue
 i=k+int(ls[0]);R[[k,i]]=R[[i,k]];R[k]=R[k]*pow(int(R[k,j]),-1,p)%p
 for i in range(len(R)):
  if i!=k:R[i]=(R[i]-R[i,j]*R[k])%p
 piv.append(j);k+=1
 if k==len(R):break
print('equations',len(eq),'variables',n,'residual all zero; Jacobian rank',k,'pivots',piv)
print('free coordinates',[i for i in range(n)if i not in piv])
(here/('jacobian_certificate.json' if control=='pair_control.json' else 'jacobian_certificate_p31.json')).write_text(json.dumps({'p':p,'rank':k,'matrix':A.tolist(),'pivots':piv},indent=2)+'\n')
