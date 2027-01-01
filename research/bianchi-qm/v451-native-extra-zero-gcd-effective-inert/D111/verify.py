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
if __name__=="__main__":
 run(111,"newforms/newforms.111.1-1000","528b37d988d4994209d994e4f9d3667197de88cf",here/"moreap.log",{"144.1":211,"144.5":211,"441.1":211,"441.3":211},"bc",3,twist=True)
 rows=get("newforms/newforms.111.1-1000","528b37d988d4994209d994e4f9d3667197de88cf").splitlines()
 levels={"144.1","144.5","441.1","441.3"}
 raw=set(l for l in rows if l.split()[1] in levels)
 digest=hashlib.sha256(('\n'.join(sorted(raw))+'\n').encode()).hexdigest()
 assert len(raw)==16 and digest==(here/'nflist.sha256').read_text().strip()
 print("Native nflist labels and signed vectors = original source all 16 rows")
 print("ALL EIGHT native exact Schur exclusions PASS")
