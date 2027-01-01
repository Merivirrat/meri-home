from pathlib import Path
import json,math,hashlib
from collections import Counter
from functools import lru_cache
import sympy as S
root=Path('/tmp/bianchi-source-pinned-v445')
raw=[json.loads(l) for l in Path('bianchi-source-all-catalogue/sieve.log').read_text().splitlines() if l.startswith('["')]
r={}
for l in Path('bianchi-intrinsic-schur-all-ray/ray.log').read_text().splitlines():
 if l.startswith('["'):
  a,b=json.loads(l);r[a]=b
rem={lab:(bc,g,r[lab],st) for lab,bc,g,old,new,st in raw if lab in r}
assert len(rem)==88
@lru_cache(None)
def primes(D):
 out=[]
 for p in S.primerange(2,2000):
  c=int(S.kronecker_symbol(-D,p));out.extend([(p,p,c)]*(1 if c==0 else 2) if c>=0 else [(p*p,p,c)])
 return sorted(out)[:250]
new={}
for line in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=line.split();b=(root/rel).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for l in b.decode().splitlines():
  w=l.split();lab='-'.join(w[:3])
  if lab not in rem:continue
  bc,g,c,st=rem[lab];D=int(w[0].split('.')[2]);N=int(w[1].split('.')[0]);T=json.loads(w[-1]);O=primes(D)
  left=[];proof=[]
  for p in c:
   assert S.kronecker_symbol(-D,p)!=1
   if p in st:
    proof.append((p,'Steinberg at coefficient place'));continue
   if N%p!=0:
    idx=[i for i,(q,r,cc) in enumerate(O[:len(T)]) if r==p]
    if len(idx)==1 and T[idx[0]]%p!=0:
     proof.append((p,'ordinary unramified coefficient place',O[idx[0]][0],T[idx[0]]));continue
   left.append(p)
  new[lab]=(bc,c,left,proof)
assert set(new)==set(rem)
for lab,(bc,c,left,proof) in sorted(new.items()):
 if proof: print(lab, 'genuine' if bc==0 else 'other',c,'->',left,proof)
print('candidate prime exclusions',sum(len(x[3]) for x in new.values()))
print('counts by earlier and later candidate sets',sorted(Counter((tuple(c),tuple(l)) for bc,c,l,p in new.values()).items()))
print('new empty',sum(not l for bc,c,l,p in new.values()),'genuine',sum(bc==0 and not l for bc,c,l,p in new.values()))
print('remaining genuine',[(lab,c,l) for lab,(bc,c,l,p) in sorted(new.items()) if bc==0 and l])
