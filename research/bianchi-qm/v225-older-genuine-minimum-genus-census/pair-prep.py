from pathlib import Path
import re
rows=[]
for l in Path('old-models.log').read_text().splitlines():
 m=re.match(r'^\[(\d+), "([^"]+)", (\d+), \[([^\]]+)\], \[([^\]]+)\], \[([^\]]+)\]\]$',l)
 if m:rows.append(m.groups())
assert len(rows)==48
with open('pair-data.gp','w') as f:
 f.write('MD=['+','.join(f'[{d},"{lab}",[{co}]]' for d,lab,nt,J,co,T in rows)+'];\n')
