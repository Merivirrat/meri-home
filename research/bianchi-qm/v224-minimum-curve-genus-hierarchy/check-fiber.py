from pathlib import Path
from fractions import Fraction
import sympy as sp,ast,collections
from math import gcd
root=Path('../v220-bianchi-paramodular-occurrence-bridge')
# local convenience fallback only for this temporary replay
if not root.exists():raise FileNotFoundError(root)
table={}
for f in sorted(root.glob('spin-euler-part-*')):
 for l in f.read_text().splitlines():
  if l.startswith('D_K'):continue
  d,lab,p,typ,cs=l.split('\t')
  table[int(d),lab,int(p)]=typ,ast.literal_eval(cs)
x=sp.symbols('x')
cnt=collections.Counter()
for l in Path('fiber-models.tsv').read_text().splitlines()[1:]:
 d,lab,g,RR,SS,CC=l.split('\t');D,g=int(d),int(g)
 R,S,C=[list(map(Fraction,z.split(','))) for z in (RR,SS,CC)]
 Cpol=sp.Poly.from_list(C,x)
 assert Cpol.degree()==2*g-2 and Cpol.gcd(Cpol.diff()).degree()==0
 comp=sp.Poly.from_list(R,x)**2+D*sp.Poly.from_list(S,x)**2
 assert (comp-Cpol*(sp.Poly(x*x,x) if g==3 else 1)).is_zero,(D,lab)
 for p in (3,5,7,11,13,17,19,23,29,31):
  if D%p==0 or (D,lab,p) not in table.keys():continue
  if any(z.denominator%p==0 for z in R+S+C):continue
  mod=lambda z:(z.numerator*pow(z.denominator,-1,p))%p
  cr,cs,cd=[[mod(z) for z in r] for r in (R,S,C)]
  pp=sp.Poly.from_list(cd,x,modulus=p)
  if pp.degree()!=2*g-2 or pp.gcd(pp.diff()).degree()!=0 or (g==3 and cd[-1]==0):continue
  typ,coef=table[D,lab,p]
  ns=next(i for i in range(2,p) if pow(i,(p-1)//2,p)==p-1)
  def mul(u,v):return ((u[0]*v[0]+ns*u[1]*v[1])%p,(u[0]*v[1]+u[1]*v[0])%p)
  def add(u,v):return ((u[0]+v[0])%p,(u[1]+v[1])%p)
  def neg(u):return (-u[0]%p,-u[1]%p)
  def chi1(i):return 0 if i==0 else (1 if pow(i,(p-1)//2,p)==1 else -1)
  def chi2(u):return chi1((u[0]*u[0]-ns*u[1]*u[1])%p)
  def poly1(r,u):
   t=0
   for z in r:t=(t*u+z)%p
   return t
  def poly2(r,u):
   t=(0,0)
   for z in r:t=add(mul(t,u),(z,0))
   return t
  th1=next((r for r in range(p) if (r*r+D)%p==0),None)
  assert (th1 is not None)==(typ=='split')
  if th1 is None:th2=(0,next(r for r in range(p) if (ns*r*r+D)%p==0))
  else:th2=(th1,0)
  N1D=2;N1C=2
  for u in range(p):
   z=poly1(cd,u);N1D+=1+chi1(z)
   if g==3 and u==0:N1C+=1+chi1(z)
   else:
    a,b=poly1(cr,u),poly1(cs,u)
    if th1 is None:N1C+=1+chi1((a*a+D*b*b)%p)
    else:N1C+=(1+chi1((a+th1*b)%p))*(1+chi1((a-th1*b)%p))
  N2D=2;N2C=2
  for u in range(p):
   for v in range(p):
    w=(u,v);z=poly2(cd,w);N2D+=1+chi2(z)
    if g==3 and w==(0,0):N2C+=1+chi2(z)
    else:
     a,b=poly2(cr,w),poly2(cs,w);plus=add(a,mul(th2,b));minus=add(a,neg(mul(th2,b)))
     N2C+=(1+chi2(plus))*(1+chi2(minus))
  t1=-coef[1];t2=t1*t1-2*coef[2]
  assert N1D-N1C==t1 and N2D-N2C==t2,(D,lab,p,N1D,N1C,N2D,N2C,t1,t2)
  cnt[g]+=1
  print(D,lab,g,p,typ,N1C,N1D,N2C,N2D,t1,t2)
print('PASS',dict(cnt),'total',sum(cnt.values()))
