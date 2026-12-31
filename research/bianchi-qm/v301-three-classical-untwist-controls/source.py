"""Read three upstream files locally, or restore from previous verified rows with --local.
The public results are just distinguishing witnesses, not the original Hecke tables."""
import hashlib, itertools, json, sys
from pathlib import Path
from sympy import primerange,kronecker_symbol as ksym
conf=[('D43',-43,'256.1','e','5bd81959919a64a5429788386a3f993cb8ac7a33',[2,43],-1),
      ('D228',-228,'81.1','a','990de9a7420b07d7a8394d26acaba5369c7ad57c',[2,3,19],-3),
      ('D408',-408,'81.1','a','78b3dc62c3c7d65cca17cd990581f125bd557913',[2,3,17],-3)]
if sys.argv[1:]==['--local']:
 base=Path(__file__).resolve().parents[2]
 rows=json.load(open(base/'bianchi-v286-control/private-input.json'))
 rows['D408']=json.load(open(base/'bianchi-v291-D408/private-row.json'))
else:
 if len(sys.argv)!=4:raise SystemExit('usage: source.py newforms.43.1-15000 newforms.57.1-100 newforms.102.1-100')
 rows={}
 for cfg,path in zip(conf,sys.argv[1:]):
  key,DK,lev,lab,sha,_,_=cfg; b=Path(path).read_bytes()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
  rows[key]=[v for v in b.decode().splitlines() if v.split()[1]==lev]
for key,DK,lev,lab,sha,S,want in conf:
 row,=[r for r in rows[key] if r.split()[1:3]==[lev,lab]]; ap=json.loads(row.split()[-1])
 ideals=sorted((p if c!=-1 else p*p,p,c,i) for p in primerange(2,1500) for c in [ksym(DK,p)] for i in range(2 if c==1 else 1))[:len(ap)]
 split={};inert={}
 for (_,p,c,i),a in zip(ideals,ap):
  if c==1:split.setdefault(p,[]).append(a)
  if c==-1:inert[p]=a
 options=sorted(set(s for s in (-1,1) for _ in [0]))
 for p in S:options+= [p*d for d in list(options)]
 opts=set(options); used=[]
 for p,v in split.items():
  if len(v)!=2 or p in S:continue
  assert v[0]**2==v[1]**2
  if not v[0]:continue
  q={d for d in opts if int(ksym(d,p))*v[0]==v[1]}
  if len(q)<len(opts):used.append((p,v[0],v[1]))
  opts=q
 assert want in opts and len(opts)==2
 assert inert[5]==0
 if key=='D43':assert [inert[p] for p in [3,5,7]]==[4,0,-4] and split[11]==[-3,3]
 if key=='D228':assert [inert[p] for p in [5,7,13,17]]==[0,4,26,6] and [split[p][0] for p in [11,23,29,31,61]]==[-1,2,-9,-3,3]
 if key=='D408':assert split[23][0]==-3 and ksym(17,23)==-1
 print(key,'surviving rational representatives:',sorted(opts),'separating split pairs:',used)
print('PASS source-only finite identification of the known-to-exist conjugation twist.')
