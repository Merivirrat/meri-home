import ast,hashlib,re
from pathlib import Path
s=Path('bianchi-source-Arai-ideal-level/scan.py').read_text();SRC=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef coeffs')])
s=Path('bianchi-source-Arai-class1/sieve.py').read_text();SRC1=ast.literal_eval(s[s.index('SRC=')+4:s.index('\ndef order')])
with open('/tmp/v442-rational-input.gp','w') as o:
 for D,(slug,end,sha) in {**SRC,**SRC1}.items():
  d='bianchi-source-Arai/private' if D in SRC else 'bianchi-source-Arai-class1/private'
  b=(Path(d)/f'newforms.{slug}.1-{end}').read_bytes()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
  rows=[]
  for line in b.decode().splitlines():
   w=line.split()
   if w[-2]!='x' or w[6]!='0':continue
   assert w[4]=='2'
   N=int(w[1].split('.')[0]);G=w[3][1:-1].split(',')
   G=[re.sub(r'([0-9])a',r'\1*a',g) for g in G]
   rows.append(f'["{w[1]}-{w[2]}",{N},[{",".join(G)}],{w[-1]},{int(w[5]!="0")}]')
  print(f'S{abs(D)}=[{",".join(rows)}];',file=o)
