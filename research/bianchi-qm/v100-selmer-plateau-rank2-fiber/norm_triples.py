from fractions import Fraction as F
import sympy as S
A=-455;B=-123904;Cc=31719424
O=None
def add(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;u,v=Q
 if x==u:
  if y+v==0:return None
  l=(3*x*x+2*A*x+B)/(2*y)
 else:l=(v-y)/(u-x)
 X=l*l-A-x-u;Y=l*(x-X)-y
 assert Y*Y==X**3+A*X**2+B*X+Cc
 return X,Y
def neg(P):return None if P is None else (P[0],-P[1])
P0=(F(0),F(5632));P1=(F(-168),F(5912));P2=add(P0,P1);seed=(F(576),F(704))
c=F(-3);n=F(-22,43)
t0=-3*n/(2*c);D=lambda t:n-2*c*t-8*t**3;G=6*c*D(t0)
s=F(18,43)
def orig(P):return (P[0]*s**2,P[1]*s**3)
a=S.symbols('a');f=a**3+a*a-14*a+8;v0=(-14+45*a+3*a*a)/86
def red(x):return S.rem(S.cancel(x),f,a)
def mul(x,y):return red(x*y)
def inv(x):return S.invert(x,f,a)
def div(x,y):return mul(x,inv(y))
def norm(x):return S.resultant(f,red(x),a)
def tr(x):
 b=(-10+a+a*a)/2;g=(8-3*a-a*a)/2
 return red(x+red(x.subs(a,b))+red(x.subs(a,g)))
def recover(P):
 X,Z=orig(P)
 if not X:raise ZeroDivisionError('boundary')
 t=t0+G/X
 if D(t)==0:raise ZeroDivisionError('boundary D')
 Y=G*Z/X**2;z=Y/D(t)
 if z*z in [0,1,9]:raise ValueError('boundary z')
 x=red((4*n-8*t**3-4*(3*t*t+c)*v0)/D(t))
 assert tr(x)==z*z+3 and norm(x)==(z*z-1)**2
 return t,z,x
# E original coordinates Q0=(-v,D(-v)), Q∞=(v/2,0)
def quartic_to_W(t,y):
 X=div(G,red(t-t0)); Z=div(G*y,mul(red(t-t0),red(t-t0)));return X,Z
W0=quartic_to_W(-v0,red(D(-v0)))
Wi=quartic_to_W(v0/2,0)
gA=6*c*(-2*c-24*t0*t0);gB=G*6*c*(-24*t0)
def line(P,Q,W):
 x,y=orig(P);u,v=orig(Q);X,Z=W
 slope=(3*x*x+2*gA*x+gB)/(2*y) if P==Q else (v-y)/(u-x)
 return red(Z-y-slope*(X-x))
def miller_g(P,W):
 # divisor 3P + [-3]P - 4O
 P2=add(P,P)
 return div(mul(line(P,P,W),line(P,P2,W)),red(W[0]-orig(P2)[0]))
def triple(P):
 _,zP,xP=recover(P)
 R=neg(add(add(P,P),P))
 t,z,x=recover(R)
 R0=miller_g(P,W0);Ri=miller_g(P,Wi)
 B0=div(div(R0,Ri),zP-1)
 assert norm(B0)==z-1
 A0=mul(B0,B0);sigmaA=red(A0.subs(a,(-10+a+a*a)/2));C0=div(x,sigmaA)
 assert norm(A0)==(z-1)**2 and norm(C0)==(z+1)**2
 beta=(-10+a+a*a)/2; gamma=(8-3*a-a*a)/2
 sigma=lambda q:red(q.subs(a,beta));sig2=lambda q:red(q.subs(a,gamma))
 # Check all minors in actual split line arrangement over R using ring reduction.
 import itertools as it
 lines=[S.Matrix(v) for v in [(1,0,0),(0,1,0),(0,0,1),(A0,1,C0),(1,sig2(C0),sig2(A0)),(sigma(C0),sigma(A0),1)]]
 assert all(red(S.Matrix.vstack(*[v.T for v in comb]).det())!=0 for comb in it.combinations(lines,3))
 d=inv(A0);ee=sig2(C0);ff=div(sig2(A0),C0)
 ap=div(sigma(C0),A0);bp=sigma(A0);cp=inv(C0)
 s0=div(red(ff-d),red(ee-d));b=mul(s0-1,red(1-div(d,ff)))
 k=mul(s0,red(div(bp,cp)-1));lam=red(mul(s0-1,div(ap,cp)-1)-k)
 a0=div(-s0,s0-b);c0=div(-b,s0-b);A1=div(-b,s0-1);C1=div(-mul(b,s0),s0-1)
 u=red(mul(a0,c0)-div(mul(b,s0),s0-b));h=div(s0-b,s0-1)
 zz=red((k-c0-mul(a0,lam))/2)
 assert red(mul(zz,zz)-mul(u,lam))==0
 assert red(k-C1-mul(A1,lam)+2*mul(h,zz))==0
 print('signed conics and 20 line determinants verified')

 print('P',P,'-3P',R,'z',z,'x',x,'B',B0,'A',A0,'C',C0)
 return R,B0
for P in [P1,P2,seed]:
 print('candidate base',P)
 try:triple(P)
 except (ZeroDivisionError,ValueError) as e:print('boundary',e)
