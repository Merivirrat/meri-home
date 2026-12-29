"""Compare conjugation on O/2 (four order-three subgroups) with PGL2(F3)
for the exact normed generators of Elkies (65), discriminant 14.
"""
import itertools,sympy as s
B=s.Matrix([[1,0,s.Rational(1,2),0],[0,1,s.Rational(1,2),s.Rational(1,2)],[0,0,s.Rational(1,2),0],[0,0,0,s.Rational(1,2)]])
BI=B.inv()
# basis of Q quaternion 1,b,g,bg, b²=-2,g²=7, bg=-gb
def mul(x,y):
 z=[0]*4
 for i in range(4):
  for j in range(4):
   ei,fi=i&1,(i>>1)&1;ej,fj=j&1,(j>>1)&1
   k=(ei^ej)+2*(fi^fj)
   z[k]+=x[i]*y[j]*(-1)**(fi*ej)*(-2)**(ei*ej)*7**(fi*fj)
 return s.Matrix(z)
def conj(x):return s.Matrix([x[0],-x[1],-x[2],-x[3]])
def norm(x):return mul(x,conj(x))[0]
def coord(x):
 v=BI*x
 assert all(q.is_Integer for q in v),v
 return tuple(int(q)%2 for q in v)
def fromcoord(v):return B*s.Matrix(v)
def m2(x,y):return coord(mul(fromcoord(x),fromcoord(y)))
one=(1,0,0,0)
units=[v for v in itertools.product(range(2),repeat=4) if norm(fromcoord(v))%2==1]
assert len(units)==12
C3=[]
for g in units:
 g2=m2(g,g)
 if g!=one and g2!=one and m2(g2,g)==one:
  h=frozenset([one,g,g2])
  if h not in C3:C3.append(h)
assert len(C3)==4
C3.sort(key=lambda h:sorted(h))
gens=[s.Matrix([0,1,0,0]),s.Matrix([0,7,-2,-1])/2,s.Matrix([0,7,2,-1])/2,s.Matrix([1,2,1,0])]
def conjperm(g):
 return tuple(C3.index(frozenset(coord(mul(mul(g,fromcoord(x)),conj(g)/norm(g)))for x in h))for h in C3)
# b=diag(1,-1),g=exchange matrix over F3
bb=s.diag(1,-1);gg=s.Matrix([[0,1],[1,0]])
points=[(1,0),(0,1),(1,1),(2,1)]
def m3(g):
 m=g[0]*s.eye(2)+g[1]*bb+g[2]*gg+g[3]*bb*gg
 def normpt(v):
  a,b=map(lambda q:int(q.p)*pow(int(q.q),-1,3)%3,v)
  return (1,0) if b==0 else (a*pow(b,-1,3)%3,1)
 return tuple(points.index(normpt(m*s.Matrix(x)))for x in points)
P=[conjperm(g)for g in gens];Q=[m3(g)for g in gens]
print("norms",list(map(norm,gens)),"O/2 C3s",C3)
print("mod2",P,"mod3",Q)
trans=[]
for a in itertools.permutations(range(4)):
 if all(all(a[P[k][i]]==Q[k][a[i]] for i in range(4))for k in range(4)):trans.append(a)
print("equivariant relabelings",trans)
