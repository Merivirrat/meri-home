from pathlib import Path
import ast,re
P={}
for l in Path('pair.log').read_text().splitlines():
 if l.startswith('['):
  d,lab,partners=ast.literal_eval(l);P[d,lab]=partners
for (d,lab),p in P.items():
 if p:assert len(p)==1 and P[d,p[0]]==[lab]
reps=[(d,lab) for (d,lab),p in P.items() if not p or lab<p[0]]
assert len(reps)==26
m={}
for l in Path('old-models.log').read_text().splitlines():
 r=re.match(r'^\[(\d+), "([^"]+)", (\d+), \[([^\]]+)\], \[([^\]]+)\], \[([^\]]+)\]\]$',l)
 if r:
  d,lab,nt,J,co,T=r.groups();m[int(d),lab]=(co,J)
Path('reps.gp').write_text('REPS=['+','.join(f'[{d},"{lab}",[{m[d,lab][0]}],[{m[d,lab][1]}]]' for d,lab in sorted(reps))+'];\n')
