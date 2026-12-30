import sympy as S
from itertools import product
x=S.symbols("x");p=3
def poly(a): return S.Poly(a,x,modulus=p)
f=poly(x**5+x**3+x*x+x-1)
pairs=[]
for n in range(3):
 for a in product(range(p),repeat=n):
  u=poly(x**n+sum(a[i]*x**i for i in range(n)))
  for b in product(range(p),repeat=n):
   v=poly(sum(b[i]*x**i for i in range(n)))
   if (f-v*v).rem(u).is_zero:pairs.append((u,v))
print("pairs",len(pairs)); assert len(pairs)==8
out=[]
for u,v in pairs:
 if v.is_zero:U,V=poly(1),poly(0)
 else:
  assert S.gcd(u,2*v).degree()==0
  U=u*u; V=(v+u*((f-v*v).exquo(u)*S.invert(2*v,u)).rem(u)).rem(U)
  assert (f-V*V).rem(U).is_zero
  while U.degree()>2:
   Q=(f-V*V).exquo(U).monic()
   V=(-V).rem(Q);U=Q
  assert (f-V*V).rem(U).is_zero
 print(u.as_expr(),v.as_expr(),"->",U.as_expr(),V.as_expr())
 out.append((U,V))
assert (poly(x*x-1),poly(0)) not in out
