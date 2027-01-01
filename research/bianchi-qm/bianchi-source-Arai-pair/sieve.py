import ast,hashlib,json,math
from pathlib import Path
from collections import Counter
import sympy as S
ns={}
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text();exec(s[:s.index('tot=[0,0')],ns)
SRC=ns['SRC'];coeffs=ns['coeffs'];local_factor=ns['local_factor']
s=Path('bianchi-source-Arai-class1/sieve.py').read_text();SRC1=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef order')])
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
for D,(slug,end,sha) in {**SRC,**SRC1}.items():
 d='bianchi-source-Arai/private' if D in SRC else 'bianchi-source-Arai-class1/private'
 b=(Path(d)/f'newforms.{slug}.1-{end}').read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 O=order(D)
 pair=[(j,q) for j,(q,p) in enumerate(O[:-1]) if q==p and O[j+1]==(q,p)]
 n=0;level=0;arith=0;unres=0;surv=[];allg=Counter();pu=set();cert=[];rawarith=0;zero=0
 for l in b.decode().splitlines():
  w=l.split()
  if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
  assert w[4]=='2';n+=1
  N=int(w[1].split('.')[0]);G=[coeffs(z) for z in w[3][1:-1].split(',')]
  lab='-'.join(w[:3]);F=local_factor(N,G,D)
  levelbad=any(e==1 or p>=5 and e!=2 for p,f,r,e in F)
  T=json.loads(w[-1]);pr=[(j+1,q,p,int(t)) for j,((q,p),t) in enumerate(zip(O,T)) if N%p!=0]
  assert all(t*t<=4*q for j,q,p,t in pr)
  g=0
  for j,q in pair:
   if N%q:
    if j+1<len(T):g=math.gcd(g,powertrace(int(T[j]),q,12)-powertrace(int(T[j+1]),q,12))
  if not g:
   zero+=1
   if levelbad:level+=1
   else:unres+=1;surv.append((lab,'zero paired gcd'))
   continue
  allg[g]+=1
  fs=S.factorint(g);assert math.prod(int(p)**int(e) for p,e in fs.items())==g and all(S.isprime(p) for p in fs)
  C={int(p) for p in fs if S.kronecker_symbol(D,p)!=1}
  cw=[]
  for r in sorted(C):
   z=next(((j,q,p,t) for j,q,p,t in pr if p!=r and square_local(t*t-4*q,r)),None)
   if z:cw.append((r,*z))
  rem=sorted(C-{z[0] for z in cw})
  pu|=C;cert.append((lab,g,sorted(C),cw,rem,levelbad))
  rawarith+=len(rem)<2
  if levelbad:level+=1
  elif len(rem)<2:arith+=1
  else:unres+=1;surv.append((lab,rem,g))
 print(D,'rows',n,'level',level,'additional paired',arith,'unresolved',unres,'arith alone',rawarith,'zero gcd',zero,'maxg',max(allg,default=0),'prime union',sorted(pu))
 print('survivors',surv[:10])
 print('gcd counts',sorted(allg.items()),'digest',hashlib.sha256(json.dumps(cert,separators=(',',':')).encode()).hexdigest())
