from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt,gcd
import sympy as S,json,ast
Q=set(ast.literal_eval(Path('/tmp/bianchi-source-pinned-v445/missing_curves.txt').read_text().split('Labels of fake curves (status -1):',1)[1].split('Labels of missing curves (status 0):',1)[0].strip()))
SKIP={184,376,903,915}
ROOT=Path('/tmp/bianchi-source-pinned-v445/newforms')
@lru_cache(None)
def order(D):
 z=[]
 for p in S.primerange(2,5000):
  c=int(S.kronecker_symbol(D,p));z.extend([(p,p,c)]*(1 if c==0 else 2) if c>=0 else [(p*p,p,c)])
 return sorted(z)[:200]
@lru_cache(None)
def traces(p):
 L=[]
 for j in range(p):
  if j in (0,1728%p):L.append(None);continue
  k=j*pow((1728-j)%p,-1,p)%p;A=3*k%p;B=2*k%p
  t=-sum(0 if (x*x*x+A*x+B)%p==0 else 1 if pow((x*x*x+A*x+B)%p,(p-1)//2,p)==1 else -1 for x in range(p))
  L.append(t)
 return L
data=[]
for f in ROOT.glob('newforms.*'):
 for l in f.open():
  w=l.split();lab='-'.join(w[:3]);D=int(w[0].split('.')[2])
  if lab not in Q or w[5]!='-1' or w[6]!='0' or D in SKIP:continue
  N=int(w[1].split('.')[0]);T=json.loads(w[-1]);data.append((lab,D,N,T))
groups=defaultdict(list)
for lab,D,N,T in data:
 O=order(-D);A={}
 for (q,p,c),t in zip(O,T):
  if N%p==0:continue
  z=(t*t,c)
  if p in A and A[p]!=z: raise Exception('not rational BC abs trace',lab,p,A[p],z)
  A[p]=z
 groups[tuple(sorted(A.items()))].append((lab,D,N,T))
print('labels',len(data),'groups',len(groups),flush=True)
B=10**8
for i,(sig,rows) in enumerate(groups.items()):
 A=dict(sig);SS={}
 for p,(ts,c) in A.items():
  if p==2:SS[p]=[0] if ts%2==0 else [1];continue
  if p==3:continue
  L=traces(p);SS[p]=[j for j,r in enumerate(L) if r is None or ((r*r-2*p)**2==ts if c==-1 else r*r==ts)]
  if not SS[p]:raise Exception('empty',rows[0][0],p,ts,c)
 DD=set(S.factorint(rows[0][2]))
 denoms=[1]
 for p in sorted(DD):
  denoms=sorted({d*p**k for d in denoms for k in range(0,20) if d*p**k<=10**6})
 out=[]
 for d in denoms:
  P=1;R=[0]
  for p in sorted(SS,key=lambda p:len(SS[p])/p):
   H={j*d%p for j in SS[p]};inv=pow(P,-1,p) if P<=2*B else 0
   if P>2*B:
    R=[r for r in R if r%p in H or (r-P)%p in H]
   else:
    R=[r+P*((b-r)*inv%p) for r in R for b in H];P*=p;R=[r for r in R if r<=B or P-r<=B]
   if len(R)>100000:break
  if P<=2*B:continue
  for r in R:
   for a in (r,r-P):
    if abs(a)<=B and gcd(a,d)==1 and a not in (0,1728*d) and all(a%p*pow(d,-1,p)%p in SS[p] for p in SS):out.append((a,d))
 print('group',i,'labels',[z[0] for z in rows],'candidates',len(set(out)),sorted(set(out),key=lambda x:(max(abs(x[0]),x[1]),abs(x[0])))[:30],flush=True)
