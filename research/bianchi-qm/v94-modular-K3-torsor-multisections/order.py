from sympy import primerange, legendre_symbol
from fractions import Fraction
for p in primerange(5,300):
 if p in (13,43): continue
 roots=[a for a in range(p) if (a**3+a*a-14*a+8)%p==0]
 if len(roots)!=3:continue
 def d(a,b):return a*pow(b%p,-1,p)%p
 a=roots[0];b=d(a*a+a-10,2);c=d(8-3*a-a*a,2)
 v=[d(-14+45*u+3*u*u,86) for u in (a,b,c)]
 N=v[0]*v[1]*v[2]%p
 if N==0:continue
 t=d(N,3);z=d(18,N)
 if z in (0,1,p-1,3,p-3):continue
 l=d(12-3*t*t,t**3)
 xs=[(4+l*(t+u))%p for u in v]
 s=(z*z+3)%p;n=((z*z-1)**2)%p
 if 0 in xs:continue
 X=d(-n,xs[1]);Y=d(n*xs[0],xs[1]);Y=(Y+d(s*X+n,2))%p
 A=d(s*s,4);B=d(s*n,2);C=d(n*n,4)
 assert (Y*Y-X**3-A*X*X-B*X-C)%p==0
 def add(U,V):
  if U is None:return V
  if V is None:return U
  x,y=U; X,Y=V
  if x==X and (y+Y)%p==0:return None
  l=d(3*x*x+2*A*x+B,2*y) if U==V else d(Y-y,X-x)
  z=(l*l-A-x-X)%p;w=(l*(x-z)-y)%p
  return (z,w)
 P=(X,Y);Q=P;o=1
 while Q is not None:
  Q=add(Q,P);o+=1
 Npts=1+sum(1+int(legendre_symbol((x**3+A*x*x+B*x+C)%p,p)) for x in range(p))
 print(p,roots[0],z,(X,Y),Npts,o)
