from pathlib import Path
import ast,json
mods={D:json.loads(Path(f'quartic{D}.json').read_text()) for D in (31,59)}
good={D:set(map(int,Path(f'good-{D}.txt').read_text().split())) for D in (31,59)}
for l in Path('euler.log').read_text().splitlines():
 if not l.startswith('['):continue
 D,p,c=ast.literal_eval(l)
 if p not in good[D]:continue
 t1=-c[1];t2=t1*t1-2*c[2];t3=-c[1]**3+3*c[1]*c[2]-3*c[3]
 for e,t in enumerate((t1,t2,t3),1):
  if e==2 and p>47 or e==3 and p>19:continue
  expected=p**e+1-t
  print(D,p,e,expected,*mods[D]['primitive_coefficients'])
