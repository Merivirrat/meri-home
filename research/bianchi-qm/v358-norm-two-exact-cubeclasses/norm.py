from itertools import product
from sympy import primerange,primitive_root
from common import Split,gen,evalvars
from common import v,evaluate
def loc(p):
 G=Split(p); s=G.s; im=set();cnt=0
 def disk(t,n,inv):
  nonlocal cnt
  cnt+=1
  assert n<15
  b,d=(1,t) if inv else (t,1)
  P,Q,r=evaluate(b,d)
  A,B=v(P,p),v(Q,p)
  L=[b+d+3*s*d,b+d-3*s*d,3*b-d+3*s*d,3*b-d-3*s*d]
  # cube equation P/Q=1, when both stable need test exact, near one root
  # absent stable value imposed equal to the other; keep whole necessary image.
  if n>A and n>B and G.cl(P,Q)!=0:return
  if n>A or n>B:
   z=G.cl(P) if n>A else G.cl(Q)
   # alpha ratio alpha²/P; use alpha-bar when necessary
   x=G.sub(G.times(G.cl(L[0]),2),z) if n>v(L[0],p) else G.sub(z,G.times(G.cl(L[1]),2)) if n>v(L[1],p) else None
   y=G.sub(G.times(G.cl(L[2]),2),z) if n>v(L[2],p) else G.sub(z,G.times(G.cl(L[3]),2)) if n>v(L[3],p) else None
   if x is not None and y is not None:im.add((x,y));return
  for j in range(p):disk(t+j*p**n,n+1,inv)
 for i in range(p):disk(i,1,False)
 disk(0,1,True)
 return G,im,cnt
S=[7,31]
V=list(product(range(3),repeat=6))
for p in primerange(7,300):
 if p%3!=1:continue
 G,im,len0=loc(p)
 ec=[evalvars(q,G) for q in S];wc=G.cl(G.w)
 vv=[]
 for j,e1,e2,k,f1,f2 in V:
  A=G.add(G.times(wc,j),G.add(G.times(ec[0],e1),G.times(ec[1],e2)))
  B=G.add(G.times(wc,k),G.add(G.times(ec[0],f1),G.times(ec[1],f2)))
  if (A,B) in im:vv.append((j,e1,e2,k,f1,f2))
 V=vv
 print(p,len(im),len0,len(V))
print('remaining',V)
