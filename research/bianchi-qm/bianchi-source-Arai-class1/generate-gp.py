import ast,hashlib,json,re
from pathlib import Path
s=Path('bianchi-source-Arai-class1/sieve.py').read_text()
SRC=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef order')])
with open('/tmp/v442-arai-input.gp','w') as o:
 for D in [-19,-43,-67,-163]:
  slug,end,sha=SRC[D]
  b=(Path('bianchi-source-Arai-class1/private')/f'newforms.{slug}.1-{end}').read_bytes()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
  rows=[]
  for line in b.decode().splitlines():
   w=line.split()
   if w[-2]!='x' or w[5]!='0' or w[6]!='0':continue
   assert w[4]=='2'
   N=int(w[1].split('.')[0]);G=w[3][1:-1].split(',')
   # Convert the exact affine integer generator expressions to GP syntax.
   G=[re.sub(r'([0-9])a',r'\1*a',g) for g in G]
   rows.append(f'["{w[1]}-{w[2]}",{N},[{",".join(G)}],{w[-1]}]')
  print(f'S{abs(D)}=[{",".join(rows)}];',file=o)
