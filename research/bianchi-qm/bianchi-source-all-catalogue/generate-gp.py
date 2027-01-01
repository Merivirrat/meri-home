import hashlib,re
from pathlib import Path
ROOT=Path('/tmp/bianchi-source-pinned-v445')
SKIP={3,4,7,8,11,15,19,20,23,24,31,35,39,40,43,47,51,67,163}
O=Path('/tmp/v446-all');O.mkdir(exist_ok=True)
seen=set()
for line in Path('bianchi-source-all-catalogue/manifest.tsv').read_text().splitlines():
 sha,rel=line.split();b=(ROOT/rel).read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 for l in b.decode().splitlines():
  w=l.split();D=int(w[0].split('.')[2])
  if D in SKIP or w[6]!='0':continue
  assert w[-2]=='x' and w[4]=='2'
  G=[re.sub(r'([0-9])a',r'\1*a',g.replace('i','a').replace('w','a').replace('t','a')) for g in w[3][1:-1].split(',')]
  path=O/f'{D}.gp'
  if D not in seen:
   path.write_text('R=List();\n');seen.add(D)
  with path.open('a') as o:print(f'listput(R,["{w[1]}-{w[2]}",{int(w[1].split(".")[0])},[{",".join(G)}],{w[-1]},{int(w[5]!="0")}]);',file=o)
(O/'fields.gp').write_text('FIELDS='+str(sorted(seen))+';\n')
print('Verified',len(seen),'new fields')
