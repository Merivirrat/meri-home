from pathlib import Path
import hashlib,json,sympy as S
from functools import lru_cache
from collections import Counter
root=Path('/tmp/bianchi-source-pinned-v445')
manifest=Path('bianchi-source-all-catalogue/manifest.tsv')
P=list(map(int,S.primerange(2,200000)))
MAX={}
for rel in manifest.read_text().splitlines():
 _,rel=rel.split();
 for l in (root/rel).open():
  w=l.split();D=int(w[0].split('.')[2]);MAX[D]=max(MAX.get(D,0),w[-1].count(',')+1)
@lru_cache(None)
def order(D):
 o=[]
 for p in P:
  c=int(S.kronecker_symbol(-D,p))
  o.extend([(p,p,c)]*(2 if c==1 else 1) if c!=-1 else [(p*p,p,c)])
  if len(o)>2*MAX[D]+100 and p>sorted(o)[MAX[D]-1][0]:break
 out=sorted(o)[:MAX[D]];assert len(out)>=MAX[D]
 return out
count=Counter();first_pos=Counter();passed=[];bad=[];dig=hashlib.sha256();fields={}
for line in manifest.read_text().splitlines():
 sha,rel=line.split();b=(root/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for line in b.decode().splitlines():
  w=line.split();D=int(w[0].split('.')[2]);N=int(w[1].split('.')[0]);bc=int(w[5]);cm=int(w[6]);lab='-'.join(w[:3]);assert w[4]=='2' and w[-2]=='x'
  if cm:continue
  T=json.loads(w[-1]);O=order(D);W=[];tested=0
  for j,(q,p,c) in enumerate(O[:len(T)]):
   if c==1 and N%p and j+1<len(T) and O[j+1]==O[j]:
    tested+=1
    if T[j]**2!=T[j+1]**2:W.append((p,T[j],T[j+1],j+1))
  c=(bc==0, bool(W));count[c]+=1;fields.setdefault(D,Counter())[c]+=1
  if W:first_pos[W[0][3]]+=1
  if W:dig.update(json.dumps((lab,W[0]),separators=(',',':')).encode())
  if not W and bc==0:passed.append((lab,tested,len(T)))
  if W and bc!=0:bad.append((lab,bc,W[0]))
print('TOTAL',sum(count.values()),'counts genuine-code,strict squared mismatch',sorted(count.items()),'digest',dig.hexdigest())
print('max first witness position',max(first_pos),'first-witness index histogram',sorted(first_pos.items()))
print('Genuine-code with no stored mismatch',len(passed),'Other-code with actual mismatch',len(bad))
for z in passed: print('PASS',*z)
for z in bad: print('METADATA MISMATCH',*z)
