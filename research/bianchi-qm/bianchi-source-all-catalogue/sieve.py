import hashlib,json,math
from pathlib import Path
from collections import Counter
from functools import lru_cache
import sympy as S
ns={}
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text();exec(s[:s.index('tot=[0,0')],ns)
coeffs=ns['coeffs'];local_factor=ns['local_factor']
SKIP={3,4,7,8,11,15,19,20,23,24,31,35,39,40,43,47,51,67,163}
PRIMES=list(map(int,S.primerange(2,15000)))
@lru_cache(None)
def order(D):
 out=[]
 for p in PRIMES:
  c=int(S.kronecker_symbol(D,p));out.extend([(p,p,c)]*(1 if c==0 else 2) if c>=0 else [(p*p,p,c)])
  if p>3000 and len(out)>500:break
 return sorted(out)[:300]
@lru_cache(None)
def powertrace(t,q,n):
 a,b=2,t
 for i in range(n):a,b=b,t*b-q*a
 return a
@lru_cache(None)
def square_local(n,p):
 if n==0:return False
 e=0
 while n%p==0:n//=p;e+=1
 if e%2:return False
 return n%8==1 if p==2 else pow(n%p,(p-1)//2,p)==1
@lru_cache(None)
def candidates(D,g):
 fs=S.factorint(g);assert math.prod(int(p)**int(e) for p,e in fs.items())==g and all(S.isprime(p) for p in fs)
 return tuple(sorted(int(p) for p in fs if S.kronecker_symbol(D,p)!=1))
ROOT=Path('/tmp/bianchi-source-pinned-v445')
n=[0,0];cm=0;skipped=0;nf=0;hist=[Counter(),Counter()];g0=[0,0];resolved=[0,0];final=[Counter(),Counter()];bad=[];surv=[];dh=hashlib.sha256();fields=set()
for line in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=line.split()
 b=(ROOT/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 nf+=1
 for l in b.decode().splitlines():
  w=l.split();D=-int(w[0].split('.')[2])
  assert w[-2]=='x' and w[4]=='2'
  if w[6]!='0':cm+=1;continue
  if -D in SKIP:skipped+=1;continue
  fields.add(D);bc=int(w[5]!='0');n[bc]+=1;N=int(w[1].split('.')[0]);lab='-'.join(w[:3]);T=json.loads(w[-1]);O=order(D);assert len(O)>=len(T)
  pr=[(j+1,q,p,t) for j,((q,p,c),t) in enumerate(zip(O,T)) if N%p!=0]
  if not all(t*t<=4*q for j,q,p,t in pr):
   bad.append((lab,'Hasse mismatch',[(j,q,p,t) for j,q,p,t in pr if t*t>4*q]));continue
  g=0
  for j,(q,p,c) in enumerate(O[:len(T)]):
   if N%p==0:continue
   if c==1:
    if j+1<len(T) and O[j+1]==O[j]:g=math.gcd(g,powertrace(T[j],q,12)-powertrace(T[j+1],q,12))
   elif c==-1:g=math.gcd(g,p*(powertrace(T[j],q,12)-2*q**6))
   else:g=math.gcd(g,p*(powertrace(T[j],q,24)-2*q**12))
  if g:
   C=candidates(D,g);cw=[]
   for r in C:
    z=next(((j,q,p,t) for j,q,p,t in pr if p!=r and square_local(t*t-4*q,r)),None)
    if z:cw.append((r,*z))
   rem=sorted(set(C)-{z[0] for z in cw})
   dh.update(json.dumps((lab,g,C,cw,rem),separators=(',',':')).encode())
   hist[bc][len(rem)]+=1
   if not rem:final[bc][0]+=1;continue
  else:g0[bc]+=1;rem=None
  try:
   G=[coeffs(z.replace("i","a").replace("t","a").replace("w","a")) for z in w[3][1:-1].split(',')]
   F=local_factor(N,G,D)
  except Exception as ex:
   bad.append((lab,'ideal parse',w[3],str(ex)));surv.append((lab,bc,g,rem,rem,'ideal parse'));continue
  st={p for p,f,r,e in F if e==1}
  if len(st)>=2:new=[]
  elif st:
   r=next(iter(st));new=[r] if (rem is None or r in rem) and S.kronecker_symbol(D,r)!=1 and not any(p!=r and square_local(t*t-4*q,r) for j,q,p,t in pr) else []
  else:new=rem
  if new==[]:resolved[bc]+=1
  final[bc][len(new) if new is not None else -1]+=1
  if new!=[]:surv.append((lab,bc,g,rem,new,sorted(st)))
print('FILES',nf,'fields',len(fields),'prior scoped nonCM',skipped,'CM coded omitted',cm,'new nonCM genuine/other',n,flush=True)
print('Arithmetic hist',[sorted(x.items()) for x in hist],'zero gcd',g0, 'Steinberg resolved',resolved,flush=True)
print('Final Schur hist',[sorted(x.items()) for x in final],'digest',dh.hexdigest(),flush=True)
print('Bad',len(bad),bad,flush=True);print('Remaining',len(surv),flush=True)
for row in surv:print(json.dumps(row,separators=(',',':')),flush=True)
