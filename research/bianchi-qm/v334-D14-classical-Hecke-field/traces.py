import ast
from pathlib import Path
C=[(-12750385648,752242904),(3549580776,-873176472),(-2680387220,937597360),(-826728980,-308070840),(266808430,96632410),(-183303414,1347108),(913132,-2951961)]
def leg(a,p):
 a%=p
 return 0 if not a else 1 if pow(a,(p-1)//2,p)==1 else -1
def tr(p):
 def M(x,y):return ((x[0]*y[0]-29*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
 def L(x):return leg(x[0]*x[0]+29*x[1]*x[1],p)
 def ev(x):
  v=(0,0)
  for a,b in C[::-1]:
   z=M(v,x);v=((z[0]+a)%p,(z[1]+b)%p)
  return v
 t=-L((161,-29))*(sum(L(ev((a,b))) for a in range(p) for b in range(p))+L(C[-1]))
 assert t%2==0
 return t//2
def split(p,s):
 co=[(a+b*s)%p for a,b in C]
 def ev(x):
  v=0
  for a in co[::-1]:v=(v*x+a)%p
  return v
 t=-leg(161-29*s,p)*(sum(leg(ev(a),p) for a in range(p))+leg(co[-1],p))
 assert t%2==0
 return t//2
def sqcls(n):
 if not n:return 0
 r=1
 for k in range(2,n+1):
  if k*k>n:break
  t=0
  while n%k==0:n//=k;t^=1
  if t:r*=k
 return r*n
data=[]
for l in (Path(__file__).with_name('characters.log')).read_text().splitlines():
 p,f,s,k,o=ast.literal_eval(l)
 if f==1:
  a=split(p,s);print(p,'split',s,'a',a,'zeta8 exponent',k,'omega i exponent',o)
  data.append((p,f,s,k,o,a))
 else:
  a=tr(p);assert (k-2*o)%8 in (0,4)
  A=2*p+((-1 if (k-2*o)%8==4 else 1)*a)
  assert A>=0
  print(p,'inert','a_v',a,'zeta8 exp',k,'omega i exp',o,'a_p²/omega',A,'squareclass',sqcls(A))
  data.append((p,f,s,k,o,a,A,sqcls(A)))
