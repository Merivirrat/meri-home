import re,ast,json,collections
from pathlib import Path
a=Path('bianchi-source-all-catalogue/audit.log').read_text().splitlines()
g=[0,0];z=[0,0];sr=[0,0];hist=[collections.Counter(),collections.Counter()];rem={}
for l in a:
 m=re.match(r'PASS D(\d+) total (\[.*?\]) histogram \[([^;]+);([^]]+)\] zero (\[.*?\]) Steinberg resolved (\[.*?\]) remaining (.*)',l)
 assert m,l
 D=int(m[1]);n=ast.literal_eval(m[2]);zz=ast.literal_eval(m[5]);s=ast.literal_eval(m[6])
 for i in range(2):
  g[i]+=n[i];z[i]+=zz[i];sr[i]+=s[i]
  hist[i].update({k:int(v) for k,v in enumerate(m[3+i].split(','))})
 for lab,rr in ast.literal_eval(m[7]):
  rem[f'2.0.{D}.1-{lab}']=None if rr=='zero gcd' else rr
P={r[0]:r[4] for l in Path('bianchi-source-all-catalogue/sieve.log').read_text().splitlines() if l.startswith('[') for r in [json.loads(l)]}
print('GP totals',g,'zeros',z,'Steinberg',sr,'hist',hist,'remaining',len(rem))
print('EXACT LABELS AND CANDIDATES',P==rem)
assert P==rem
