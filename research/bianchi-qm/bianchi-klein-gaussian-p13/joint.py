import ast,re
from pathlib import Path
from itertools import product
p=13
D=Path(__file__).parent
locals=[]
for ip,N in [(5,2198),(8,2744)]:
 s=(D/f'formal13-{ip}.log').read_text()
 assert 'PASS exact local affine log data' in s
 a,b=map(ast.literal_eval,re.search(r'generator formal log coordinates (\([^\)]*\)) (\([^\)]*\))',s).groups())
 def vec(c,d):return tuple((c*x+d*y)%p for x,y in zip(a,b))
 pairs={vec(c,d):(c,d) for c,d in product(range(p),repeat=2)}
 assert len(pairs)==169
 rows=[]
 for Q,v,e in re.findall(r'disk (\([^\)]*\)) base lift \([^\)]*\) formal (\([^\)]*\)) tangent (\([^\)]*\))',s):
  Q,v,e=map(ast.literal_eval,[Q,v,e])
  candidates=[]
  for j in range(p):
   h=tuple((x+N*j*y)%p for x,y in zip(v,e))
   if h in pairs:candidates.append((j,pairs[h]))
  rows.append((Q,candidates))
 assert len(rows)==14
 print('embedding',ip,'rank-plane possibilities',rows)
 locals.append(rows)
joint=[]
for (Q,A),(T,B) in product(*locals):
 digits=[(a,b,c) for (a,c),(b,d) in product(A,B) if c==d]
 if digits:joint.append((Q,T,digits))
print('compatible joint tuple count',len(joint))
for item in joint:print('joint',item)
print('Known subgroup criterion: conclusions about all points conditional on rank exactly 2.')
