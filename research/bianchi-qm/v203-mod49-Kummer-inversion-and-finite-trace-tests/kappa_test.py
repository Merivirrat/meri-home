import sympy as S
from collections import Counter
def add(P,Q,p,A,B):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u and (y+v)%p==0:return None
 l=((v-y)*pow((u-x)%p,-1,p) if x!=u else (3*x*x+2*A*x+B)*pow(2*y%p,-1,p))%p
 w=(l*l-A-x-u)%p
 return w,(l*(x-w)-y)%p
def mult(P,n,p,A,B):
 R=None
 while n:
  if n&1:R=add(R,P,p,A,B)
  n//=2
  if n:P=add(P,P,p,A,B)
 return R
allc=Counter()
for p in list(S.primerange(8,212)):
 if p%7!=1:continue
 c=Counter();sq={a*a%p for a in range(1,p)}
 sqrt={}
 for a in range(p):sqrt.setdefault(a*a%p,[]).append(a)
 for t in range(2,p):
  q=(t**3-8*t*t+5*t+1)%p
  if not q:continue
  b=t*t*(t-1)%p;ct=t*(t-1)%p;a1=(1-ct)%p;a2=-b%p;a3=-b%p
  A=(a2+a1*a1*pow(4,-1,p))%p;B=(a1*a3*pow(2,-1,p))%p;C=(a3*a3*pow(4,-1,p))%p
  P=[(x,y) for x in range(p) for y in sqrt.get((x**3+A*x*x+B*x+C)%p,[])]
  n=len(P)+1;a=p+1-n;delta=a*a-4*p
  assert n%7==0
  if n%49:
   jordan=True
  else:
   n7=1+sum(mult(P0,7,p,A,B) is None for P0 in P)
   assert n7 in (7,49)
   jordan=(n7==7)
  if not jordan:c['scalar']+=1;continue
  assert delta%7==0
  k=pow(t*(t-1)*(t-1)%p,(p-1)//7,p)
  assert (k==1)==(delta%49==0),(p,t,a,delta,k)
  c['unipotent trivial class' if k==1 else 'unipotent nontrivial class']+=1
 print(p,dict(c));allc.update(c)
print('total',dict(allc))
