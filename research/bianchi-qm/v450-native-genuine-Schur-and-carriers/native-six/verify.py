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
def vecdigest(v): return hashlib.sha256(json.dumps(list(v),separators=(",",":")).encode()).hexdigest()
def parse(path):
 out={};level=None
 for l in Path(path).read_text().splitlines():
  m=re.search(r'>>>> Level ([\d.]+) =',l)
  if m:level=m[1];out[level]={"base":[],"ap":{}}
  m=re.search(r'^(\d+):.*aplist SHA256=([0-9a-f]{64})',l)
  if m:
   R=out[level]["base"];assert int(m[1])==len(R)+1
   R.append(m[2])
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
  selected=[w for w in rows if w[1]==level and w[2] in labels]
  assert sorted(w[2] for w in selected)==sorted(labels)
  for w in selected:
   assert w[6]=="0" and int(w[1].split('.')[0])%q!=0
   t=tuple(json.loads(w[-1]));B=R["base"]
   assert not twist # the six source rows are direct signed column matches
   matches=[i for i,s in enumerate(B) if s==vecdigest(t)]
   assert len(matches)==1
   i=matches[0]
   a,b=R["ap"][(q,"a")][i],R["ap"][(q,"b")][i]
   assert a*a<=4*q and b*b<=4*q
   W=[x*x-4*q for x in (a,b) if square(x*x-4*q,p)]
   assert W
   print("-".join(w[:3]),"column",i+1,"q",q,"native traces",a,b,"square local",p,"discriminants",W)
  # Every absolute native representative corresponds to exact source row
  for i,s in enumerate(R["base"]):
   assert any(w[1]==level and vecdigest(json.loads(w[-1]))==s for w in rows)
if __name__=="__main__":
 run(547,"newforms/newforms.547.1-100","f2b5147952d0a8dabafb1d4a520e433efcfb1e61",here/"D547-moreap.log",{"64.1":139},"ab",2)
 run(643,"newforms/newforms.643.1-100","9fd72498839ab4eef92131189606987474d3aed0",here/"D643-moreap.log",{"1.1":191,"81.1":191},"ab",2)
 print("ALL SIX native exact Schur exclusions PASS")
