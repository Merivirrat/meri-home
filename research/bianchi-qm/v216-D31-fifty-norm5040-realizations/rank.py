import ast,itertools
from pathlib import Path
groups={}
for l in Path('livne.log').read_text().splitlines():
 if l.startswith('GROUP'):
  _,group,_,n=l.split();groups[group]={'n':int(n),'rows':[],'local':[]}
 elif l.startswith('ROW '):groups[group]['rows'].append(ast.literal_eval(l[4:]))
 elif l.startswith('LOCAL '):groups[group]['local'].append(ast.literal_eval(l[6:]))
for group,G in groups.items():
 n=G['n'];mon=[m for d in (1,2,3) for m in itertools.combinations(range(n),d)];B={};selected=[];rank0=None
 for r in G['rows']+G['local']:
  v=sum(all(r[-1][j] for j in m)<<i for i,m in enumerate(mon))
  while v:
   k=v.bit_length()-1
   if k in B:v^=B[k]
   else:B[k]=v;selected.append(r);break
  if rank0 is None and r==G['rows'][-1]:rank0=len(B)
 print(group,'good',len(G['rows']),'rank',rank0,'aug rank',len(B),'expected',len(mon),'local added',len(G['local']))
 if len(B)<len(mon):print('DEFICIT',group)
