from pathlib import Path
import hashlib,math,json,re,sympy as S
from functools import lru_cache
ROOT=Path('/tmp/bianchi-source-pinned-v445')
HERE=Path(__file__).resolve().parent/'native'
VER=dict((r.split()[1],r.split()[0]) for r in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines())
WANT={x[0] for l in Path('bianchi-source-all-catalogue/sieve.log').read_text().splitlines() if l.startswith('["') for x in [json.loads(l)] if x[4] is None}
def H(s):return hashlib.sha256(json.dumps(list(s),separators=(',',':')).encode()).hexdigest()
def absvec(t):return tuple(map(abs,t))
def T(t,q,n):
 a,b=2,t
 for _ in range(n):a,b=b,t*b-q*a
 return a
def sq(z,p):
 if not z:return False
 n=0
 while z%p==0:z//=p;n+=1
 return n%2==0 and (z%8==1 if p==2 else pow(z%p,(p-1)//2,p)==1)
@lru_cache(None)
def order(D):
 O=[]
 for p in S.primerange(2,3000):
  c=int(S.kronecker_symbol(-D,p)); O.extend([(p,p,c)]*(2 if c==1 else 1) if c!=-1 else [(p*p,p,c)])
 return sorted(O)[:300]
GP=[];seen=set()
for f in sorted(HERE.glob('D*-*.log')):
 m=re.fullmatch(r'D(\d+)-(\d+\.\d+)\.log',f.name)
 if not m:continue
 D,lev=int(m[1]),m[2];N=int(lev.split('.')[0]);d=D if D%4 else D//4
 s=f.read_text()
 if (D,lev) in seen or 'Making homspace and bases...done.' not in s or s.count('\nap for P')<6:continue
 seen.add((D,lev));path=next(ROOT.glob(f'newforms/newforms.{d}.*'));rel=str(path.relative_to(ROOT));b=path.read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==VER[rel]
 rows=[l.split() for l in b.decode().splitlines() if l.split()[1]==lev]
 nfl=HERE/f'D{D}-{lev}-nflist.sha256'
 digest=hashlib.sha256(('\n'.join(' '.join(w) for w in rows)+'\n').encode()).hexdigest()
 assert digest==nfl.read_text().strip()
 print('NATIVE SOURCE ROWS',D,lev,len(rows),digest)
 bases=re.findall(r'aplist SHA256=([0-9a-f]{64}) ABS_SHA256=([0-9a-f]{64})',s)
 assert all(any(H(json.loads(w[-1]))==base[0] for w in rows) for base in bases)
 AP=[]
 for l in s.splitlines():
  m=re.match(r'ap for P(\d+): \[([^\]]*)\]',l)
  if m:
   p=int(m[1]);t=list(map(int,m[2].split()));assert S.isprime(p) and S.kronecker_symbol(-D,p)==-1 and N%p and len(t)==len(bases) and all(a*a<=4*p*p for a in t)
   AP.append((p,t))
 assert AP
 for w in rows:
  label='-'.join(w[:3])
  if label not in WANT:continue
  data=json.loads(w[-1]);matches=[i for i,x in enumerate(bases) if x[1]==H(absvec(data))]
  assert len(matches)==1,(label,matches)
  c=matches[0];good=[(q,p,t) for (q,p,k),t in zip(order(D),data) if N%p]
  oldg=0;O=order(D)
  for j,(q,p,k) in enumerate(O[:len(data)]):
   if N%p==0:continue
   t=data[j]
   if k==1:
    if j+1<len(data) and O[j+1]==(q,p,k):oldg=math.gcd(oldg,T(t,q,12)-T(data[j+1],q,12))
   elif k==-1:oldg=math.gcd(oldg,p*(T(t,q,12)-2*q**6))
   else:oldg=math.gcd(oldg,p*(T(t,q,24)-2*q**12))
  assert oldg==0
  extra=[(p*p,p,t[c]) for p,t in AP];g=0
  for q,p,t in extra:g=math.gcd(g,p*(T(t,q,12)-2*p**12))
  assert g, label
  can=[int(p) for p in S.factorint(g) if S.kronecker_symbol(-D,p)!=1]
  W=[];left=[]
  for p in can:
   cand=next(((q,t) for q,l,t in good+extra if l!=p and sq(t*t-4*q,p)),None)
   if cand: W.append((p,*cand))
   else:left.append(p)
  print(label,'column',c+1,'gcd',g,'candidate',can,'witnesses',W,'remaining',left)
  GP.append([label,D,N,data,extra,can,left])
Path('/tmp/v454-qm-gp.gp').write_text('ROWS='+json.dumps(GP,separators=(',',':'))+';\n')
print('TOTAL rows',len(GP),'all-p closed',sum(not x[-1] for x in GP),'finite nonempty',sum(bool(x[-1]) for x in GP))
