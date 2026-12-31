"""Independently identify the 4 tetrahedral diagonals of the semilinear action
with the S4 quotient GL2(Z/4)/(1+2 F4). Uses just integer matrices and permutations."""
from itertools import product
from collections import deque
I=(1,0,0,1);S=(0,7,1,0);T=(1,1,0,1);R=(0,3,1,3)
def m(x,y,n):return tuple(z%n for z in (x[0]*y[0]+x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]+x[3]*y[3]))
V=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
def cl(v):return V.index(tuple(-x for x in v) if v[0]*v[1]*v[2]<0 else v)
s=tuple(cl((z,-y,x)) for x,y,z in V)
t=tuple(cl((-y,x,z)) for x,y,z in V)
j=tuple(cl((x,-y,z)) for x,y,z in V)
ident=tuple(range(4))
def pm(x,y):return tuple(x[k] for k in y)
G={I:ident};Q=deque([I])
while Q:
 a=Q.popleft()
 for b,bb in [(S,s),(T,t),((1,0,0,3),j),((1,0,0,5),ident)]:
  g=m(a,b,8);P=pm(G[a],bb)
  if g in G:assert G[g]==P
  else:G[g]=P;Q.append(g)
F4={x for x in product(range(2),repeat=4) if m(x,R,2)==m(R,x,2)}
C={tuple((v+2*w)%4 for v,w in zip(I,x)) for x in F4}
assert len(G)==1536 and len(set(G.values()))==24
assert all((tuple(v%4 for v in g) in C)==(G[g]==ident) for g in G)
print('PASS all 1536 matrices: GL2(Z/8) semilinear action on four tetrahedral diagonals has exactly the required GL2(Z/4) Cartan kernel; orientation signs global. S,T,D3,D5=',s,t,j,ident)
