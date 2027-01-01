"""Replay certificate from exact native logs, not from a candidate curve.
Input raw pinned public catalogue via --source checkout (or download).
"""
import hashlib,json,os,re,urllib.request
from pathlib import Path
from sys import argv
here=Path(__file__).resolve().parent
PIN="73d00de01edf963b8ed144f0ac8a9f9460155a96"
ROOT=Path(os.environ.get("BIANCHI_DATA","/tmp/bianchi-source-pinned-v445"))
def get(rel,sha):
 p=ROOT/rel
 b=p.read_bytes() if p.exists() else urllib.request.urlopen(f"https://raw.githubusercontent.com/JohnCremona/bianchi-data/{PIN}/{rel}").read()
 assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==sha
 return b.decode()
def H(v):return hashlib.sha256(json.dumps(list(v),separators=(",",":")).encode()).hexdigest()
def parse(path):
 out={};level=None
 for l in Path(path).read_text().splitlines():
  m=re.search(r'>>>> Level ([\d.]+) =',l)
  if m:level=m[1];out[level]={"base":[],"ap":{}}
  m=re.search(r'^(\d+):.*aplist SHA256=([0-9a-f]{64}) ABS_SHA256=([0-9a-f]{64})',l)
  if m:
   R=out[level]["base"];assert int(m[1])==len(R)+1
   R.append((m[2],m[3]))
  m=re.match(r'ap for P(\d+)([ab]?): \[([^\]]*)\]',l)
  if m:
   key=(int(m[1]),m[2]);R=out[level]
   A=tuple(map(int,m[3].split()));assert len(A)==len(R["base"]) and key not in R["ap"]
   R["ap"][key]=A
 return out
def square(n,p):
 if n==0:return False
 v=0
 while n%p==0:n//=p;v+=1
 return v%2==0 and (n%8==1 if p==2 else pow(n%p,(p-1)//2,p)==1)
def absvec(x):return tuple(map(abs,x))
def run(D,rel,sha,path,level_q,labels,p,twist=False):
 rows=[l.split() for l in get(rel,sha).splitlines()]
 native=parse(path)
 for level,q in level_q.items():
  R=native[level]
  assert q>2 and all(q%d for d in range(2,int(q**0.5)+1)) and pow((-D)%q,(q-1)//2,q)==1
  selected=[w for w in rows if w[1]==level and w[2] in labels]
  assert sorted(w[2] for w in selected)==sorted(labels)
  for w in selected:
   assert w[0]==f"2.0.{D}.1" and w[6]=="0" and int(w[1].split('.')[0])%q!=0
   t=tuple(json.loads(w[-1]));B=R["base"]
   matches=[i for i,s in enumerate(B) if (s[1]==H(absvec(t)) if twist else s[0]==H(t))]
   assert len(matches)==1
   i=matches[0]
   a,b=R["ap"][(q,"a")][i],R["ap"][(q,"b")][i]
   assert a*a<=4*q and b*b<=4*q
   W=[x*x-4*q for x in (a,b) if square(x*x-4*q,p)]
   assert W
   print("-".join(w[:3]),"column",i+1,"q",q,"native traces",a,b,"square local",p,"discriminants",W)
  # Every absolute native representative corresponds to exact source row
  for i,s in enumerate(R["base"]):
   assert any(w[1]==level and H(json.loads(w[-1]))==s[0] for w in rows)
import math,sympy as S
def powertrace(t,q,n):
 a,b=2,t
 for _ in range(n):a,b=b,t*b-q*a
 return a
for g in json.loads((here/"groups.json").read_text()):
 D,N,level=g["D"],g["N"],g["level"];f=here/f"{D}-{level}.log"
 r=parse(f)[level]
 rows=[l for l in get(g["source"],g["sourcesha"]).splitlines() if l.split()[1]==level]
 digest=hashlib.sha256(('\n'.join(sorted(set(rows)))+'\n').encode()).hexdigest()
 assert digest==(here/f'{D}-{level}-nflist.sha256').read_text().strip()
 assert all(any(H(json.loads(w.split()[-1]))==b[0] for w in rows) for b in r['base'])
 print("Native nflist full signed equality",D,level,len(rows))
 exs=parse(here/f"{D}-{level}-extra.log")[level] if g["extra"] else None
 if exs:
  assert exs["base"]==r["base"]
  for key,A in r["ap"].items():assert exs["ap"][key]==A
  AP=exs["ap"]
 else:AP=r["ap"]
 # Source-prime ordering by norm only; conjugate tie order does not affect
 # the square test or the symmetric paired trace gcd.
 O=[]
 for q0 in S.primerange(2,3000):
  q=int(q0);c=int(S.kronecker_symbol(-D,q));O.extend([(q,q,c)]*(1 if c==0 else 2) if c>=0 else [(q*q,q,c)])
 O.sort()
 for l in rows:
  w=l.split();lab="-".join(w[:3])
  if lab not in g["labels"]:continue
  T=tuple(json.loads(w[-1]));B=[i for i,s in enumerate(r["base"]) if H(absvec(T))==s[1]]
  assert len(B)==1 and w[6]=="0"
  i=B[0];old=[(q,t,p) for (q,p,c),t in zip(O,T) if N%p!=0]
  # verify original gcd zero as claimed, using every complete split pair.
  oldg=0
  for j,(q,p,c) in enumerate(O[:len(T)]):
   if N%p==0:continue
   t=T[j]
   if c==1:
    if j+1<len(T) and O[j+1]==(q,p,c):oldg=math.gcd(oldg,powertrace(t,q,12)-powertrace(T[j+1],q,12))
   elif c==-1:oldg=math.gcd(oldg,p*(powertrace(t,q,12)-2*q**6))
   else:oldg=math.gcd(oldg,p*(powertrace(t,q,24)-2*q**12))
  assert oldg==0
  A=[(p,L[i]) for (p,k),L in AP.items() if k==""]
  assert sorted(p for p,t in A)==sorted(g["qs"])
  assert all(S.isprime(p) and S.kronecker_symbol(-D,p)==-1 and N%p!=0 and t*t<=4*p*p for p,t in A)
  G=abs(math.gcd(*(p*(powertrace(t,p*p,12)-2*p**12) for p,t in A)))
  assert G>0
  C=S.factorint(G);assert math.prod(p**e for p,e in C.items())==G and all(S.isprime(p) for p in C)
  C=sorted(int(p) for p in C if S.kronecker_symbol(-D,p)!=1)
  splits=[(q,L[i],q) for (q,k),L in AP.items() if k]
  assert all(S.isprime(q) and S.kronecker_symbol(-D,q)==1 and N%q!=0 and t*t<=4*q for q,t,p in splits)
  PR=old+[(p*p,t,p) for p,t in A]+splits
  W=[(p,next(((q,t) for q,t,c in PR if c!=p and square(t*t-4*q,p)),None)) for p in C]
  assert all(z is not None for p,z in W)
  print(lab,"column",i+1,"extra inert",A,"g",G,"prime list",C,"square witnesses",W,"remainder []")
print("ALL TWELVE D516 72.1 zero-gcd source Schur exclusions PASS")
