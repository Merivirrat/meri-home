import ast,itertools
from pathlib import Path
groups={};k=None
for l in Path('c3-decomp.log').read_text().splitlines():
 if l.startswith('GROUP'):
  _,k,_,n=l.split();k=int(k);groups[k]={'n':int(n),'rows':[],'local':[]}
 elif l.startswith('ACTION '):
  s=l[7:]; groups[k]['C']=ast.literal_eval('['+s[1:-1].replace(';','],[').join(['[',']'])+']')
 elif l.startswith(('ROW ','LOCAL ')):
  tag,raw=l.split(' ',1);r=ast.literal_eval(raw);groups[k]['local' if tag=='LOCAL' else 'rows'].append(r[-1])
def add(B,x):
 while x:
  t=x.bit_length()-1
  if t in B:x^=B[t]
  else:B[t]=x;return True
 return False
def reduce(B,x):
 while x:
  t=x.bit_length()-1
  if t not in B:return x
  x^=B[t]
 return x
def ev(rows,vs):
 out=0
 for i,r in enumerate(rows):
  if all((r&v).bit_count()%2 for v in vs):out|=1<<i
 return out
for k,g in groups.items():
 n=g['n']; C=g['C']; ms=[sum(x<<j for j,x in enumerate(r)) for r in C]
 act=lambda v:sum(((c&v).bit_count()%2)<<i for i,c in enumerate(ms))
 fixed=[v for v in range(1,1<<n) if act(v)==v]
 anti=[v for v in range(1,1<<n) if v^act(v)^act(act(v))==0 and v==min(v,act(v),act(act(v)))]
 fixedspaces={}
 for t,u,v in itertools.combinations(fixed,3):
  span={t,u,v,t^u,t^v,u^v,t^u^v}
  if len(span)==7 and 0 not in span:fixedspaces.setdefault(tuple(sorted(span)),(t,u,v))
 for name,raw in [('good',g['rows']),('aug',g['rows']+g['local'])]:
  rows=[sum(x<<j for j,x in enumerate(r)) for r in raw];B={}
  for i in range(n):add(B,ev(rows,[1<<i]))
  for i,j in itertools.combinations(range(n),2):add(B,ev(rows,[1<<i,1<<j]))
  Z=[reduce(B,ev(rows,[t,u,act(u)]))==0 for t in fixed for u in anti]
  F=[reduce(B,ev(rows,list(v)))==0 for v in fixedspaces.values()]
  print(k,name,'rows',len(rows),'quadratic rank',len(B),'expected',n+n*(n-1)//2,'type1+2',len(Z),'zero',sum(Z),'type111',len(F),'zero',sum(F))
  if name=='aug':
   assert len(B)==n+n*(n-1)//2 and not any(Z) and not any(F)
