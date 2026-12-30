from pathlib import Path
import ast,json
P=ast.literal_eval(Path('primes.txt').read_text())
levels={l.split()[0]:2 if 'p5 [0, 1]' in l else 1 for l in Path('levels.log').read_text().splitlines()}
rows={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()}
assert len(rows)==94
for lab,t in rows.items():
 side=levels[lab.split('-')[0]];b5=3 if side==1 else 1
 for i,(q,b,p,f) in enumerate(P):
  if p==2 or (p==5 and b==b5):continue
  assert t[i]%2==0, (lab,p,b,t[i])
 for p in (3,7):
  idx=[i for i,(q,b,r,f) in enumerate(P) if r==p]
  assert len(idx)==(1 if p==3 else 2) and all(t[i]%2==0 for i in idx)
print('94 labels all good traces even; all primes at 3 and 7 tested')
