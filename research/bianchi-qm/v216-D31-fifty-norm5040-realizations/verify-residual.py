import ast,json
from pathlib import Path
levels={};groups={}
for l in Path('levels.log').read_text().splitlines():
 lev=l.split()[0];s=ast.literal_eval(l.split(' S ')[1].split(' G ')[0]);key=tuple((p,b) for p,b,f,e in s);groups.setdefault(key,lev);levels[lev]=groups[key]
R={l.split()[1]+'-'+l.split()[2]:json.loads(l.split()[-1]) for l in Path('targets.txt').read_text().splitlines()};P=ast.literal_eval(Path('primes.txt').read_text());T={}
for l in Path('residual.log').read_text().splitlines():
 if l.startswith('GROUP '):
  _,lev,_,rest=l.split(' ',3);ps=ast.literal_eval(rest.split(' ram ')[0]);T[lev]=[ps,0]
 elif l.startswith('base '):
  z=ast.literal_eval(l[5:]);assert z[0]==z[1];T[lev][1]=max(T[lev][1],z[2])
 elif l.startswith('['):
  z=ast.literal_eval(l);assert z[2][0]==z[2][1];T[lev][1]=max(T[lev][1],z[2][2])
for lev,(ps,m) in T.items():
 for lab,trace in R.items():
  if levels[lab.split('-')[0]]!=lev:continue
  for p in ps[:m]:
   idx=[i for i,v in enumerate(P) if v[2]==p]
   assert idx and all(trace[i]%2==0 for i in idx),(lab,p)
 print(lev,ps[:m])
print('PASS',len(R))
