from pathlib import Path
from math import isqrt
import json,hashlib
import sympy as S
root=Path('/tmp/bianchi-source-pinned-v445')
manifest=dict((r.split()[1],r.split()[0]) for r in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines())
for D,sl in [(184,46),(376,94)]:
 rel=f'newforms/newforms.{sl}.1-100'
 b=(root/rel).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==manifest[rel]
 w=next(w for l in b.decode().splitlines() if (w:=l.split())[1:3]==['9.1','a'])
 assert w[3]=='(3)' and w[5]=='-1' and w[6]=='0'
 T=json.loads(w[-1]);O=[]
 for p0 in S.primerange(2,3000):
  p=int(p0);c=int(S.kronecker_symbol(-D,p));O.extend([(p,p,c)]*(1 if c==0 else 2) if c>=0 else [(p*p,p,c)])
 O.sort();O=O[:len(T)]
 A={}
 for (q,p,c),t in zip(O,T):
  if p<5:continue
  if c==-1:
   aa=sorted(set(isqrt(v) for v in [2*p+t,2*p-t] if v>=0 and isqrt(v)**2==v))
  else: aa=[abs(t)]
  if not aa:raise ValueError((D,p,c,t))
  if p in A:assert A[p]==aa
  A[p]=aa
 print('D',D,'rational abs trace constraints',A,flush=True)
 def resset(p,aa):
  L=[0]*p
  for u in range(1,p):L[u]=1 if pow(u,(p-1)//2,p)==1 else -1
  cubes=[x*x*x%p for x in range(p)]
  out=[0,1728%p]
  for j in range(p):
   if j in out:continue
   k=j*pow((1728-j)%p,-1,p)%p
   if abs(sum(L[(cubes[x]+3*k*x+2*k)%p] for x in range(p))) in aa:out.append(j)
  return sorted(set(out))
 R={p:resset(p,aa) for p,aa in A.items()}
 print('sizes',[(p,len(r)) for p,r in R.items()],flush=True)
 # Parent requested bounded but exact search; all other candidates retained as unresolved.
 B=10**10
 order=sorted(R,key=lambda p:len(R[p])/p)
 for k in range(21):
  d=3**k;P=1;V=[0]
  for p in order:
   if P>2*B:
    V=[r for r in V if r%p*pow(d,-1,p)%p in R[p] or (r-P)%p*pow(d,-1,p)%p in R[p]]
    continue
   H=[j*d%p for j in R[p]];inv=pow(P,-1,p)
   V=[r+P*((h-r)*inv%p) for r in V for h in H];P*=p
   V=[r for r in V if r<=B or P-r<=B]
   if len(V)>10000000:raise RuntimeError('cap')
  out=set()
  for r in V:
   for a in [r,r-P]:
    if abs(a)<=B and (d==1 or a%3) and all(a%p*pow(d,-1,p)%p in R[p] for p in R):out.add(a)
  if out:print('D',D,'denominator',d,'numerator candidates',len(out),sorted(out)[:100],flush=True)
