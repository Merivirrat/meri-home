"""Signed inert checks on the three previously identified QM10 packets.
Usage as in the adjacent three-untwists source.py, same pinned inputs. No full source datasets are redistributed."""
import sys,hashlib,json
from pathlib import Path
from math import isqrt
from sympy import primerange,kronecker_symbol as k
cfg=[('D43',-43,43,'256.1','e','5bd81959919a64a5429788386a3f993cb8ac7a33'),('D228',-228,19,'81.1','a','990de9a7420b07d7a8394d26acaba5369c7ad57c'),('D408',-408,34,'81.1','a','78b3dc62c3c7d65cca17cd990581f125bd557913')]
if sys.argv[1:]==['--local']:
 root=Path(__file__).resolve().parents[1];rows=json.load(open(root/'bianchi-v286-control/private-input.json'));rows['D408']=json.load(open(root/'bianchi-v291-D408/private-row.json'))
else:
 if len(sys.argv)!=4:raise SystemExit('usage: controls.py newforms.43.1-15000 newforms.57.1-100 newforms.102.1-100')
 rows={}
 for c,pth in zip(cfg,sys.argv[1:]):
  buf=Path(pth).read_bytes(); assert hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()==c[-1];rows[c[0]]=buf.decode().splitlines()
for tag,D,kap,lev,lab,_ in cfg:
 row,=[v for v in rows[tag] if v.split()[1:3]==[lev,lab]];a=json.loads(row.split()[-1]);qn=sorted((p if c!=-1 else p*p,p,c,i) for p in primerange(2,2200) for c in [k(D,p)] for i in range(1+(c==1)))[:len(a)]
 out=[]
 for aa,(_,p,c,i) in zip(a,qn):
  if c!=-1 or (2*D*int(lev.split('.')[0]))%p==0:continue
  r=2*p+int(k(kap,p))*aa; assert r>=0 and 10*isqrt(r//10)**2==r;out.append((p,aa,r,isqrt(r//10)))
 assert (5,0,10,1) in out
 print(tag,'(p,a_(p),r_p,n) with r_p=10 n^2:',out)
print('PASS all computable original-good odd inert primes in the three pinned packets.')
