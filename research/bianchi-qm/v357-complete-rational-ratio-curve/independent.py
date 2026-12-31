"""Independent F_17^2 enumeration and polynomial Cantor replay."""
from itertools import product
import sympy as s
p=17
D=3
assert pow(D,(p-1)//2,p)==p-1
# field with root of X²-3, encoded pairs
class F:
 def __init__(self,a=0,b=0):
  if isinstance(a,F): self.a,self.b=a.a,a.b
  else:self.a,self.b=a%p,b%p
 def __add__(self,o):
  o=F(o);return F(self.a+o.a,self.b+o.b)
 __radd__=__add__
 def __neg__(self):return F(-self.a,-self.b)
 def __sub__(self,o):return self+-F(o)
 def __rsub__(self,o):return F(o)+-self
 def __mul__(self,o):
  o=F(o);return F(self.a*o.a+D*self.b*o.b,self.a*o.b+self.b*o.a)
 __rmul__=__mul__
 def __pow__(self,e):
  if e<0:return self.inv()**(-e)
  z=F(1);a=self
  while e:
   if e&1:z=z*a
   a=a*a;e//=2
  return z
 def inv(self):
  n=pow((self.a*self.a-D*self.b*self.b)%p,-1,p)
  return F(self.a*n,-self.b*n)
 def __truediv__(self,o):return self*F(o).inv()
 def __eq__(self,o):
  if o is None:return False
  o=F(o);return (self.a,self.b)==(o.a,o.b)
 def __hash__(self):return hash((self.a,self.b))
 def __bool__(self):return bool(self.a or self.b)
 def __repr__(self):return str((self.a,self.b))
 def rational(self):assert self.b==0;return self.a
ff=[F(i,j) for i,j in product(range(p),repeat=2)]
qmap={}
for y in ff:qmap.setdefault(y*y,[]).append(y)
def f(z):return -27*z**6+138*z**3-243
def df(z):return -162*z**5+414*z**2
zroot=F(2);assert f(zroot)==0;c=df(zroot)
def point(z,y,inf):
 A=y;B=F(2) if inf else 6+2*z**3;C=F(-1) if inf else 3-z**3
 assert A or B or C
 if not (B-C): t=None;assert A-C
 else:t=(A-C)/(B-C)
 if t is not None and t.b:return None
 norm=next(a for a in [C,B,A] if a)
 mark=tuple(a/norm for a in [A,B,C])
 tval=F(1) if t is None else t;d=F(0) if t is None else F(1)
 br=not -2*(51*tval*tval-2*tval*d+26*d*d)
 trans=(F(0),c*c*y) if inf else None if z==zroot else (c/(z-zroot), c*c*y/(z-zroot)**3)
 return (z,y,inf,t,mark,br,trans)
pts=[]
for z in ff:
 for y in qmap.get(f(z),[]):
  P=point(z,y,False)
  if P:pts.append(P)
for y in qmap.get(F(-27),[]):
 P=point(F(0),y,True)
 if P:pts.append(P)
def conj(P,Q):return P[0]**p==Q[0] and P[1]**p==Q[1] and P[2]==Q[2]
def rational(P):return conj(P,P)
pairs=[]
for i,P in enumerate(pts):
 for Q in pts[i:]:
  if P[3]!=Q[3] or (P[4]==Q[4] and not P[5]):continue
  if rational(P) and rational(Q) or conj(P,Q):pairs.append((P,Q))
assert len(pairs)==12
x=s.symbols('x')
def poly(q):return s.Poly(q,x,modulus=p)
f0=poly(x**5+9*x**4+3*x*x+15*x+10)
def mk(coefs):return poly(sum(t.rational()*x**i for i,t in enumerate(coefs)))
zero=(poly(1),poly(0))
def pointpair(P,Q):
 if P is None:
  if Q is None:return zero
  return mk([-Q[0],F(1)]),mk([Q[1]])
 if Q is None:return pointpair(Q,P)
 X,Y=P;Z,W=Q
 if X==Z and Y==-W:return zero
 u=mk([X*Z,-(X+Z),F(1)])
 if X==Z:
  b=F(int(f0.diff().eval(X.rational())))/(2*Y)
 else:b=(Y-W)/(X-Z)
 v=mk([Y-b*X,b]);assert (f0-v*v).rem(u).is_zero
 return u,v
def compose(P,Q):
 if P==zero:return Q
 if Q==zero:return P
 u,v=P;w,z=Q
 # polynomial extended-GCD via SymPy; coefficients in F_17
 a,b,d=s.gcdex(u,w);l,m,g=(poly(1),poly(0),d) if (v+z).is_zero else s.gcdex(d,v+z)
 if g.is_zero:raise ValueError('gcd')
 new=(u*w).exquo(g*g).monic()
 y=(l*(a*u*z+b*w*v)+m*(v*z+f0)).exquo(g).rem(new)
 while new.degree()>2:
  new=(f0-y*y).exquo(new).monic();y=(-y).rem(new)
 assert (f0-y*y).rem(new).is_zero
 return new,y
def triple(P):return compose(compose(P,P),P)
G=(poly(x*x+4*x+11),poly(0))
roots=[z for z in ff if z*z+2*z+4==0]; assert len(roots)==2
assert pointpair(*[point(z,F(0),False)[-1] if point(z,F(0),False) is not None else (c/(z-zroot),F(0)) for z in roots])==G
assert compose(G,G)==zero
for P,Q in pairs:
 u=pointpair(P[-1],Q[-1]);v=triple(u)
 if v in (zero,G):print('surviving pair',P[:4],Q[:4],v)
assert sum(triple(pointpair(P[-1],Q[-1])) in (zero,G) for P,Q in pairs)==1
assert all(P[0]==F(-1) and Q[0]==F(-1) and not P[1] and not Q[1] for P,Q in pairs if triple(pointpair(P[-1],Q[-1])) in (zero,G))
print('PASS independent degree-two enumeration,12 candidates, unique W+W')
