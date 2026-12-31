"""Fixed D228 exact rational-isogeny descents and projective finite-field tests."""
from itertools import combinations
from math import prod
from fractions import Fraction as F
import sympy as sp
def projective(p,e):
 m=p**e
 return [(i,1) for i in range(m)]+[(1,p*i) for i in range(m//p)]
def q(x,v):return 3*x*x-2*x*v+3*v*v
def Q(x,v):return 9*x**4+6*x**3*v-5*x*x*v*v+6*x*v**3+9*v**4
def H(x,v):return 4*(117*x**4-354*x**3*v-1001*x*x*v*v-354*x*v**3+117*v**4)
def G(x,v):return 5184*(x-v)*(x+v)*(x*x+3*x*v+v*v)*(3*x*x+4*x*v+3*v*v)
x=sp.symbols('x')
f=Q(x,1)
assert sp.expand(H(x,1)-3*sp.diff(f,x)**2+4*f*sp.diff(f,x,2))==0
assert sp.expand(G(x,1)-f*sp.diff(H(x,1),x)+H(x,1)*sp.diff(f,x))==0
assert sp.expand(3*G(x,1)**2-H(x,1)**3+42672*H(x,1)*f**2-3073664*f**3)==0
for a,b,x3 in [(-234,-135,-3),(-18,-3375,-75)]:
 assert sum(1 for X in range(7) for Y in range(7) if (Y*Y-X*(X*X+a*X+b))%7==0)+1==6
 assert sp.polys.polytools.ground_roots(3*x**4+4*a*x**3+6*b*x*x-b*b)=={sp.Integer(x3):1}
 assert x3*(x3*x3+a*x3+b)<0
 for c,d,expected in [(a,b,{-15,1}),(-2*a,a*a-4*b,{1,6})]:
  ps=list(sp.factorint(abs(d)));ds={sg*prod(T) for k in range(len(ps)+1) for T in combinations(ps,k) for sg in [-1,1]}
  for p,e in [(2,8),(3,5),(5,4)]:
   m=p**e;sq={i*i%m for i in range(m)}
   ds={D for D in ds if any((D*u**4+c*u*u*v*v+(d//D)*v**4)%m in sq for u,v in projective(p,e))}
  assert ds==expected
  print('Q rank descent',a,c,sorted(ds))
def field(p):
 sq={i*i%p:i for i in range(p)}
 zs=[i for i in range(p) if (i*i+i+1)%p==0];assert len(zs)==2
 return sq,zs
def targ(p):
 sq,zs=field(p);return [(u,v) for u,v in projective(p,1) if q(u,v)%p in sq and all((57*(-8-z)*q(z*u,v))%p in sq for z in zs)]
sq,z=field(19);assert z==[7,11]
first=[(u,v) for u,v in projective(19,1) if q(11*u,v)%19==0]
assert first==[(5,1),(6,1)]
assert [(-(-8-7)*q(7*u,v))%19 for u,v in first]==[8,18]
assert not {8,18}.intersection(sq)
assert targ(13)==[(10,1)]
print('orientations, projective: at 19 the rejected class has no residues; at 13 the surviving class forces u=10.')
def add(P,R,a,b,p):
 if P is None:return R
 if R is None:return P
 x,y=P;X,Y=R
 if x==X and (y+Y)%p==0:return None
 m=((3*x*x+2*a*x+b)*pow(2*y,-1,p) if x==X else (Y-y)*pow(X-x,-1,p))%p
 j=(m*m-a-x-X)%p;return j,(m*(x-j)-y)%p
def mul(n,P,a,b,p):
 A=None
 while n:
  if n&1:A=add(A,P,a,b,p)
  P=add(P,P,a,b,p);n//=2
 return A
def neg(P,p):return None if P is None else (P[0],(-P[1])%p)
sq,zs=field(61);p=61;orders=[];data=[]
for z in zs:
 s=(2*z+1)%p;d=(-8-z)%p;a=-59*d;b=864*d*d;P=((19*s-179)%p,(758-356*s)%p)
 nc=1+sum(1 for i in range(p) for j in range(p) if (j*j-i*(i*i+a*i+b))%p==0)
 assert nc==52 and (P[1]**2-P[0]*(P[0]**2+a*P[0]+b))%p==0
 T=mul(4,P,a,b,p);orders.append(1 if T is None else 13);assert mul(13,T,a,b,p) is None
 data.append((z,d,a,b,T))
assert 13 in orders
allowed=[]
for u,v in targ(p):
 ns=set(range(13))
 for z,d,a,b,T in data:
  X=z*u;ff=Q(X,v)%p
  if ff:
   Y=sq[ff*pow(d,-1,p)%p];I=(d*(H(X,v)*pow(12*ff,-1,p)+59*pow(3,-1,p)))%p;J=G(X,v)*pow(24*Y**3,-1,p)%p
   assert (J*J-I*(I*I+a*I+b))%p==0
   R=(I,J)
  else:R=None
  M=mul(4,R,a,b,p);ns&={i for i in range(13) if mul(i,T,a,b,p) in {M,neg(M,p)}}
 if ns:allowed.append((u,v,sorted(ns)))
assert allowed==[(58,1,[1,12])]
print('61 eligible inputs before [4]:',targ(p),'projected P orders:',orders,'after [4]:',allowed)
print('PASS finite part')
