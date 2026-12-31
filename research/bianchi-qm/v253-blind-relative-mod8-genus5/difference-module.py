from itertools import product
U=[(1,0),(0,1),(1,1)]
def mul(x,y):
 return tuple(z%2 for z in (x[0]*y[0]+x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]+x[3]*y[3]))
def act(x,p):return ((x[0]*p[0]+x[1]*p[1])%2,(x[2]*p[0]+x[3]*p[1])%2)
def tr(x):return x[0]^x[3]
def lm(x):return x[0]^x[1]^x[2]
def m(x,p):
 z=act(x,p)
 return lm(x)^((z[0]*p[1]+z[1]*p[0])%2)
I=(1,0,0,1);R=(0,1,1,1)
G=[x for x in product(range(2),repeat=4) if (x[0]*x[3]-x[1]*x[2])%2]
xs=[x for x in product(range(2),repeat=4) if not tr(x)]
assert len({tuple(m(x,p) for p in U) for x in xs})==8
for g in G:
 inv=next(h for h in G if mul(g,h)==I)
 istrans=sum(act(g,p)==p for p in U)==1
 assert tuple(a^b for a,b in zip(mul(mul(g,R),inv),R))==tuple(istrans*a for a in I)
 for x in xs:
  gx=mul(mul(g,x),inv)
  assert lm(gx)==lm(x) and lm(x)==sum(m(x,p) for p in U)%2
  assert all(m(gx,act(g,p))==m(x,p) for p in U)
  target=tr(mul(x,g))
  if g==I:assert target==0
  elif istrans:
   p=next(p for p in U if act(g,p)==p)
   assert target==m(x,p)^lm(x)
  else:assert target==lm(x)
print('PASS G-equivariant permutation coordinates, scalar sum=N, all 48 trace channels, sign-character coboundary in End via trace-one R.')
