from norm import loc
from common import Split,evalvars
from itertools import product
V=[(1,1,0,2,2,0),(1,1,2,1,2,2),(2,0,0,0,0,0),(2,0,2,2,0,2)]
for t in (0,1):
 keep=V.copy()
 for p in [7,13,19,31,37,43,61,67,73,79]:
  G=Split(p);s=G.s
  a=G.cl(t+1+3*s,t+1-3*s)
  b=G.cl(3*t-1+3*s,3*t-1-3*s)
  ec=[evalvars(q,G) for q in [7,31]];wc=G.cl(G.w)
  keep=[(j,e1,e2,k,f1,f2) for j,e1,e2,k,f1,f2 in keep if (G.add(G.times(wc,j),G.add(G.times(ec[0],e1),G.times(ec[1],e2))),G.add(G.times(wc,k),G.add(G.times(ec[0],f1),G.times(ec[1],f2))))==(a,b)]
 print(t,keep)
