import ast,hashlib,json,math
from pathlib import Path
import sympy as S
# Read same parser and pinned source definition without executing the first batch.
ns={}
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text()
exec(s[:s.index('tot=[0,0')],ns)
SRC=ns['SRC'];coeffs=ns['coeffs'];local_factor=ns['local_factor']
BASE={-20:[2,5,11,13,17,19,31,71],-23:[5,7,11,17,23],-31:[3,11,13,17,23,31],-47:[5,11,23,47]}
H={-20:2,-23:3,-31:3,-47:5}
# Verify earlier field-only finite A1/A2 union plus small and ramified; do not use ERH tail.
for line in Path('bianchi-Arai-prime-cut/arai.log').read_text().splitlines():
 if not line.startswith('["result"'):continue
 _,D,h,_,_,A1,A2,A3,_=ast.literal_eval(line)
 if D not in BASE:continue
 b={2,3,5,7}|set(S.factorint(-D))|set(A1)|{p for p in A2 if p%3==1}
 b={int(p) for p in b if S.kronecker_symbol(D,p)!=1}
 assert b<=set(BASE[D]) and h==H[D]
 # A3 may be included harmlessly, but does not replace the source-specific gcd.
 print('unconditional prior finite set (A1/A2, small, ramified)',D,sorted(b))
def order(D):
 out=[]
 for p in S.primerange(2,3001):
  c=int(S.kronecker_symbol(D,p));out.extend([(p,p)]*(1 if c==0 else 2) if c>=0 else [(p*p,p)])
 return sorted(out)[:100]
def powertrace(t,q,n):
 a,b=2,t
 for i in range(n):a,b=b,t*b-q*a
 return a
def square_local(n,p):
 if n==0:return False
 e=0
 while n%p==0:n//=p;e+=1
 if e%2:return False
 return n%8==1 if p==2 else pow(n%p,(p-1)//2,p)==1
for D in BASE:
 slug,end,sha=SRC[D];b=(Path('bianchi-source-Arai/private')/f'newforms.{slug}.1-{end}').read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 O=order(D);out=[];unresolved=[];maxg=0;extras=set();gsets={}
 for l in b.decode().splitlines():
  w=l.split()
  if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
  assert w[4]=='2'
  N=int(w[1].split('.')[0]);G=[coeffs(z) for z in w[3][1:-1].split(',')]
  if any(e==1 for p,f,r,e in local_factor(N,G,D)):continue
  lab='-'.join(w[:3]);T=json.loads(w[-1]);h=H[D]
  probes=[(j+1,q,p,int(t)) for j,((q,p),t) in enumerate(zip(O,T)) if N%p!=0]
  assert all(t*t<=4*q for j,q,p,t in probes)
  # use split rational good primes exclusively (then no ramified quaternion p is equal to test prime)
  good=[(j,q,t) for j,q,p,t in probes if q==p and S.kronecker_symbol(D,p)==1]
  g=0
  for j,q,t in good:g=math.gcd(g,powertrace(t,q,12*h)-2*q**(6*h))
  if not g:unresolved.append((lab,'no nonzero source difference'));continue
  maxg=max(maxg,g);f=S.factorint(g)
  assert math.prod(int(p)**int(e) for p,e in f.items())==g and all(S.isprime(p) for p in f)
  add={int(p) for p in f if p>7 and p%4==1 and S.kronecker_symbol(D,p)==-1}
  extras|=add-set(BASE[D]);gsets[g]=gsets.get(g,0)+1
  C=sorted(set(BASE[D])|add);cw=[]
  for r in C:
   z=next(((j,q,p,t) for j,q,p,t in probes if p!=r and square_local(t*t-4*q,r)),None)
   if z:cw.append((r,*z))
  rem=sorted(set(C)-{z[0] for z in cw})
  if len(rem)>=2:unresolved.append((lab,rem,g))
  out.append((lab,g,sorted(f),C,cw,rem))
 print(D,'rows',len(out)+len([x for x in unresolved if x[1]=='no nonzero source difference']),'gcd max',maxg,'distinct gcds',len(gsets),'additional candidate primes',sorted(extras),'excluded',len(out)-sum(len(x[-1])>=2 for x in out),'unresolved',unresolved[:10])
 print('gcd distribution',sorted(gsets.items()))
 print('certificate digest',hashlib.sha256(json.dumps(out,separators=(',',':')).encode()).hexdigest())
 assert len(unresolved)==0
