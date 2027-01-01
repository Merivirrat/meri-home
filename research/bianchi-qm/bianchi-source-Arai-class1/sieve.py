import ast,hashlib,json,math
from pathlib import Path
import sympy as S
ns={}
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text()
exec(s[:s.index('tot=[0,0')],ns)
coeffs=ns['coeffs'];local_factor=ns['local_factor']
SRC={-19:('19','15000','7471bdf4e62a258a012d0d99c18905ea3de1d7f5'),-43:('43','15000','5bd81959919a64a5429788386a3f993cb8ac7a33'),-67:('67','10000','3c8e0470e6cb3b3e34e3bad160ddc4a1acd17b86'),-163:('163','5000','9749987d5fb423be8fc0ae4fdd6bf9b09b208628')}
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
def beta(D,q):
 for y in range(math.isqrt(4*q//(-D))+1):
  T2=4*q+D*y*y
  if T2<0:continue
  T=math.isqrt(T2)
  if T*T==T2 and (T-y)%2==0:
   x=(T-y)//2
   assert x*x+x*y+(1-D)//4*y*y==q
   return x,y
 raise AssertionError(('no principal generator',D,q))
for D,(slug,end,sha) in SRC.items():
 b=(Path('bianchi-source-Arai-class1/private')/f'newforms.{slug}.1-{end}').read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 O=order(D);constants={}
 for q,p in O:
  if q==p and S.kronecker_symbol(D,q)==1:
   x,y=beta(D,q);t0=2*x+y
   constants[q]=(powertrace(t0,q,12),q**4*powertrace(t0,q,4),2*q**6)
 print('field',D,'split principal test primes',len(constants))
 total=level=arith=unres=0;maxg=[0,0,0];gs=[set(),set(),set()];surv=[];cert=[];primeunion=set()
 for l in b.decode().splitlines():
  w=l.split()
  if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
  assert w[4]=='2'
  total+=1;N=int(w[1].split('.')[0]);G=[coeffs(z) for z in w[3][1:-1].split(',')]
  lab='-'.join(w[:3])
  F=local_factor(N,G,D)
  if any(e==1 or p>=5 and e!=2 for p,f,r,e in F):level+=1;continue
  T=json.loads(w[-1]);probes=[(j+1,q,p,int(t)) for j,((q,p),t) in enumerate(zip(O,T)) if N%p!=0]
  assert all(t*t<=4*q for j,q,p,t in probes)
  g=[0,0,0]
  for j,q,p,t in probes:
   if q!=p or q not in constants:continue
   z=powertrace(t,q,12)
   g=[math.gcd(e,z-c) for e,c in zip(g,constants[q])]
  if not all(g):unres+=1;surv.append((lab,'zero gcd',g));continue
  C={p for p in [2,3,5,7,-D] if S.kronecker_symbol(D,p)!=1}
  for i,d in enumerate(g):
   maxg[i]=max(maxg[i],d);gs[i].add(d)
   ff=S.factorint(d);assert math.prod(int(p)**int(e) for p,e in ff.items())==d and all(S.isprime(p) for p in ff)
   C|={int(p) for p in ff if p>7 and S.kronecker_symbol(D,p)==-1 and (i!=1 or p%3==1) and (i!=2 or p%4==1)}
  primeunion|=C
  cw=[]
  for r in sorted(C):
   z=next(((j,q,p,t) for j,q,p,t in probes if p!=r and square_local(t*t-4*q,r)),None)
   if z:cw.append((r,*z))
  rem=sorted(C-{z[0] for z in cw})
  cert.append((lab,g,sorted(C),cw,rem))
  if len(rem)>=2:unres+=1;surv.append((lab,rem,g))
  else:arith+=1
 print(D,'total genuine',total,'level excluded',level,'arithmetic excluded',arith,'unresolved',unres,'max gcds',maxg,'candidate prime union',sorted(primeunion))
 print('survivors',surv)
 print('cert digest',hashlib.sha256(json.dumps(cert,separators=(',',':')).encode()).hexdigest())
