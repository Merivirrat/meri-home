from pathlib import Path
import json,re
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
J=re.findall(r'\[([^\[\]]+),([^\[\]]+)\]',Path('js.gp').read_text())
lines=Path('trace-j.log').read_text().splitlines();hits=[]
for i,l in enumerate(lines):
 if l.startswith('j-index'):
  k=int(l.split()[-1])-1;t=json.loads(lines[i+1]);out=[lab for lab,A in rows.items() if all(abs(x)==abs(y) for x,y in zip(t,A) if x!='bad')]
  if out:print(J[k],out,sum(x!='bad' for x in t));hits+=out
assert set(hits)=={'1156.1-a','1088.1-a','1156.2-a','1156.2-b','1156.2-d','1156.2-e'}
