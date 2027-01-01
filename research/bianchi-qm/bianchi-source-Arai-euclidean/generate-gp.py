import ast,hashlib,re
from pathlib import Path
s=Path('bianchi-source-Arai-euclidean/sieve.py').read_text()
SRC=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef order')])
for D,(slug,end,sha) in SRC.items():
 b=(Path('bianchi-source-Arai-euclidean/private')/f'newforms.{slug}.1-{end}').read_bytes()
 assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
 with open(f'/tmp/v443-euclidean-{abs(D)}.gp','w') as o:
  print('R=List();',file=o)
  for line in b.decode().splitlines():
   w=line.split()
   if w[-2]!='x' or w[6]!='0':continue
   assert w[4]=='2'
   N=int(w[1].split('.')[0]);G=w[3][1:-1].split(',')
   G=[re.sub(r'([0-9])a',r'\1*a',g.replace('i','a').replace('w','a').replace('t','a')) for g in G]
   print(f'listput(R,["{w[1]}-{w[2]}",{N},[{",".join(G)}],{w[-1]},{int(w[5]!="0")}]);',file=o)
