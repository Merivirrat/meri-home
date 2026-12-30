from ast import literal_eval
from itertools import combinations, product
from math import gcd
from sympy import Matrix
from pathlib import Path
from fractions import Fraction
F=[-11,40,-66,44,-107,34,-76] # overwritten by exact convolution
def conv(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for j,v in enumerate(b):c[i+j]+=u*v
 return c
F=conv([-11,18,-19],[1,-2,1,4,4])
N=11
mr=[(i,j,k) for i in range(5) for j in range(5-i) for k in range(5-i-j) if (i,j,k)!=(2,0,2)]
Q=literal_eval(Path(__file__).with_name("dup82.log").read_text().splitlines()[2]);assert len(Q)==136
mons=[(4-i-j-k,i,j,k) for i,j,k in mr]
delta=[list(zip(Q[i*34:(i+1)*34],mons)) for i in range(4)]
# Independent Kummer polynomial, from explicit norm relation
import sympy as S
s,p,z,x=S.symbols('s p z x')
f=sum(c*x**i for i,c in enumerate(F));R=S.Poly(S.rem(f,x*x-s*x+p,x),x)
a,b=R.nth(0),R.nth(1)
F0=2*F[0]+F[1]*s+2*F[2]*p+F[3]*s*p+2*F[4]*p*p+F[5]*s*p*p+2*F[6]*p**3
K=S.Poly(S.cancel((s*s-4*p)*z*z-2*F0*z+(F0**2-4*(a*a+a*b*s+b*b*p))/(s*s-4*p)),s,p,z)
Kmon=[(int(c),(4-i-j-k,i,j,k)) for (i,j,k),c in K.terms()]
def ev(P,X,m):
 return sum(c*pow(X[0],e[0],m)*pow(X[1],e[1],m)*pow(X[2],e[2],m)*pow(X[3],e[3],m) for c,e in P)%m
def ed(P,X,m):
 return [sum(c*e[j]*prod_m([pow(X[k],e[k]-(k==j),m) for k in range(4)],m) for c,e in P if e[j])%m for j in range(4)]
def prod_m(a,m):
 r=1
 for n in a:r=r*n%m
 return r
def ev8(X,m,derive=False):
 D=Matrix.eye(4)
 for _ in range(3):
  if derive: D=(Matrix([ed(P,X,m) for P in delta])*D).applyfunc(lambda a:int(a)%m)
  X=[ev(P,X,m) for P in delta]
 return X,D
# y1*y2=4²-6²*2=−56, x1+x2=0, x1*x2=−2
z0=int(F0.subs({s:0,p:-2})+112)*pow(8,-1,11)%11
X=[1,0,9,z0]
assert ev(Kmon,X,11)==0
print('residue',X)
Y,D=ev8(X,11,True)
print('eight residue',Y)
assert Y[0]%11 and all((Y[i]-Y[0]*X[i])%11==0 for i in range(1,4))
def values(v,m):
 X=[1]+list(v);Y,_=ev8(X,m);return [ev(Kmon,X,m)]+[(Y[i]-Y[0]*X[i])%m for i in range(1,4)]
der=[ed(Kmon,X,11)[1:]]
for i in range(1,4):der.append([(D[i,j]-D[0,j]*X[i]-Y[0]*(i==j))%11 for j in range(1,4)])
idx=next(I for I in combinations(range(4),3) if int(Matrix([der[i] for i in I]).det())%11)
A=Matrix([der[i] for i in idx]);B=A.inv_mod(11);print('Jacobian rows',idx,'det',int(A.det())%11)
v=X[1:];m=11
for k in range(1,80):
 w=values(v,11*m);assert all(w[i]%m==0 for i in idx)
 step=B*Matrix([(-w[i]//m)%11 for i in idx]);v=[a+m*(int(b)%11) for a,b in zip(v,step)];m*=11
assert all(a==0 for a in values(v,m))
print('s,p,z mod 11^80',v)
a=(-v[0])%m
print('a',a)
# Rational reconstruction via Euclidean algorithm (with numerator and denominator sqrt bound)
from math import isqrt
bound=isqrt(m//2); r0,r1=m,a; t0,t1=0,1
while abs(r1)>bound:r0,r1,t0,t1=r1,r0-(r0//r1)*r1,t1,t0-(r0//r1)*t1
if t1<0:r1,t1=-r1,-t1
assert gcd(r1,t1)==1 and (r1-a*t1)%m==0
print('reconstruction',r1,t1)
assert max(abs(r1),t1)>10**20
assert 10**20*(abs(r1)+abs(t1))<m
print('Small rational impossible; modulus',m)
