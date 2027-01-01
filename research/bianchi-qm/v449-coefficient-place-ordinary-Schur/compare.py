import re
from pathlib import Path
P={}
for l in Path('bianchi-source-schur-at-p/scan.log').read_text().splitlines():
 if l.startswith('2.0.'):
  a=l.split()[0];p=int(l.split('[')[1].split(']')[0]);m=re.search(r"ordinary unramified coefficient place', (\d+), (-?\d+)",l)
  P[(a,p)]=('ORDINARY',int(m[1]),int(m[2])) if m else ('STEINBERG',)
G={}
for l in Path('bianchi-source-schur-at-p/audit.log').read_text().splitlines():
 if l.startswith('2.0.'):
  a,p,k,*v=l.split();G[(a,int(p))]=(k,*map(int,v))
assert P==G and len(P)==42
print('EXACT COEFFICIENT-PLACE EXCLUSIONS',len(P),'ALL MATCH')
