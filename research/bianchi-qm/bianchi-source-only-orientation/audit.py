"""Independent finite lift check: enumerate all trace-fixed matrices mod 25
and all higher lifts for the nontrivial scalar classes."""
from itertools import product

def vp(a,p):
 if a==0:return 100
 k=0
 while a%p==0:a//=p;k+=1
 return k

def assess(p,n,t,q):
 m=p**n;D=t*t-4*q
 total=kcount=bad=sc=0
 for a,b,c in product(range(m),repeat=3):
  d=(t-a)%m
  if (a*d-b*c-q)%m:continue
  total+=1
  k=min(n,vp(a-d,p),vp(b,p),vp(c,p))
  if k==0:continue # nonscalar lift via smooth trace/determinant equations
  kcount+=1
  if k==n:
   criterion=D%p**(2*n)==0;sc+=1
  else:
   den=p**k;div=p**(n-k)
   aa=(2*a-t)//den;bb=2*b//den;cc=2*c//den
   assert (2*a-t)%den==0 and 2*b%den==0 and 2*c%den==0
   criterion=(D%den**2==0 and (aa*aa+bb*cc-D//den**2)%div==0)
  # exact determinant modulo p^(n+k), with d determined by exact trace.
  # This direct test doesn't use normalized-square formula.
  mod=p**(n+k)
  lift=False
  for u,v,w in product(range(p**k),repeat=3):
   A=a+m*u;B=b+m*v;C=c+m*w
   if (A*(t-A)-B*C-q)%mod==0:lift=True;break
  assert criterion==lift,(p,n,t,q,a,b,c,k,criterion,lift)
  bad+=not lift
 print('PASS',p,n,t,q,'all trace/det matrices',total,'scalar-positive-depth',kcount,'fully scalar',sc,'incompatible',bad)

for t,q in [(1,11),(7,31),(11,499)]:
 assess(5,2,t,q)
