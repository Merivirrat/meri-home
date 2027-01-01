from pathlib import Path
from collections import Counter
import json,hashlib
DORDER=dict(json.loads(l) for l in Path('/tmp/v452-squared-order.log').read_text().splitlines())
root=Path('/tmp/bianchi-source-pinned-v445')
C=Counter();M=Counter();dg=hashlib.sha256()
for z in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=z.split();b=(root/rel).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for line in b.decode().splitlines():
  w=line.split();D=int(w[0].split('.')[2]);N=int(w[1].split('.')[0]);bc=int(w[5]);cm=int(w[6]);lab='-'.join(w[:3])
  if cm:continue
  t=json.loads(w[-1]);O=DORDER[D];assert len(t)<=len(O);j=0;W=None
  while j<len(t):
   q,p,k=O[j]
   if k==2 and j+1<len(t):
    assert O[j+1]==O[j]
    if N%p and abs(t[j])!=abs(t[j+1]):
     W=(p,t[j],t[j+1],j+1);break
    j+=2
   else:j+=1
  C[(bc==0,W is not None)]+=1
  if W:
   M[W[-1]]+=1;dg.update(json.dumps((lab,W),separators=(',',':')).encode())
print('TOTAL',sum(C.values()),'counts genuine-code,strict squared mismatch',sorted(C.items()),'digest',dg.hexdigest())
print('max first witness position',max(M),'first-witness index histogram',sorted(M.items()))
