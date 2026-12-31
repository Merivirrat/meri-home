"""Independent finite proof of the leading p-adic QC equation, with no PARI."""
from functools import lru_cache
from fractions import Fraction as F
q=25
class R:
 def __init__(self,a=0,b=0):
  if isinstance(a,R):self.a,self.b=a.a,a.b
  else:
   a=F(a); b=F(b)
   self.a=a.numerator*pow(a.denominator,-1,q)%q; self.b=b.numerator*pow(b.denominator,-1,q)%q
 def __add__(x,y):y=R(y);return R(x.a+y.a,x.b+y.b)
 __radd__=__add__
 def __neg__(x):return R(-x.a,-x.b)
 def __sub__(x,y):return x+-R(y)
 def __rsub__(x,y):return R(y)+-x
 def __mul__(x,y):y=R(y);return R(x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a-x.b*y.b)
 __rmul__=__mul__
 def inv(x):y=R(x.a-x.b,-x.b);return y*pow((x*y).a,-1,q)
 def __truediv__(x,y):return x*R(y).inv()
 def __rtruediv__(x,y):return R(y)*x.inv()
 def __pow__(x,n):
  if n<0:return x.inv()**-n
  if n==0:return R(1)
  a=x**(n//2);return a*a*(x if n%2 else 1)
 def __repr__(x):return str((x.a,x.b))
 def div5(x):assert x.a%5==x.b%5==0;return R(x.a//5,x.b//5)
w=R(0,1);HH=[12*R(1),12*w,12*w*w]
def ev(s,h):return sum(F(u)*h**i for i,u in enumerate(s))
def lu(u):return (u**24-1).div5()/24 # log/5 modulo five
eps=[lu(h*h-2) for h in HH]
wt=[(eps[(i+1)%3]-eps[(i+2)%3])/(w-w*w) for i in range(3)]
def lin(v):
 z=sum(a*b for a,b in zip(wt,v));assert z.b%5==0;return z.a%5
def ch(v):return lin([lu(t) for t in v])
pi2=[h*h+h+1 for h in HH]; cp=ch(pi2)
A=[1,-1,1,-1649,-25391];a1,a2,a3,a4,a6=A
b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6;b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
def eloc(x,y):
 assert ((y*y+x*y+y-(x**3-x*x-1649*x-25391)).a,(y*y+x*y+y-(x**3-x*x-1649*x-25391)).b)==(0,0)
 ps=2*y+x+1
 @lru_cache(None)
 def f(n):
  if n==1:return R(1)
  if n==2:return ps
  if n==3:return 3*x**4+b2*x**3+3*b4*x*x+3*b6*x+b8
  if n==4:return ps*(2*x**6+b2*x**5+5*b4*x**4+10*b6*x**3+10*b8*x*x+(b2*b8-b4*b6)*x+b4*b8-b6*b6)
  m=n//2
  if n%2:return f(m+2)*f(m)**3-f(m-1)*f(m+1)**3
  return f(m)/ps*(f(m+2)*f(m-1)**2-f(m-2)*f(m+1)**2)
 m=27;a,b,c,d,e=[f(i) for i in range(m-2,m+3)]
 X=x*c*c-b*d;Y=(e*b*b-a*d*d)/ps-X*c-c**3
 U=-2*X/Y;T=c*U
 l=T.div5()/m
 return U,T.div5(),l # sigma(log T)/T = 1+T/2 mod25
coords=[
 (['49/4','365/12','-155/36'],['13895/72','-4745/24','2015/72'],[0,3,3],1),
 (['1401583/8464','3302647/25392','2280949/25392'],['-9924148867/2336064','-6919045465/2336064','-4778588155/2336064'],[-30,9,-13],0),
 (['13/4','217/12','155/12'],['1871/24','1085/24','775/24'],[3,0,1],1)]
period=[];heights=[]
for xs,ys,ds,corr in coords:
 P=[eloc(ev(xs,h),ev(ys,h)) for h in HH]; UU,T,ll=zip(*P)
 hp=((ch([u*u/ev(ds,h)**729 for u,h in zip(UU,HH)])+lin(T))*pow(729,-1,5) +corr*cp)%5
 period.append([ll[0].a%5,ll[1].b%5]);heights.append(hp)
assert heights==[0,0,4]
a,b=period[0];c,d=period[1];det=(a*d-b*c)%5;assert det==4
def quas(z):
 y=next(v for v in range(25) if (v*v+243*z**6-286*z**3+27)%25==0)
 LL=[eloc((F(31,3)*h*z/(h*z-1)**2)-20,(F(31,6)*y/(h*z-1)**3)-((F(31,3)*h*z/(h*z-1)**2)-20)/2-F(1,2)) for h in HH]
 U,T,L=zip(*LL)
 hloc=(2*ch(U)+lin(T))*pow(729,-1,5)-2*ch([1-h*z for h in HH])
 i,j=L[0].a,L[1].b
 t1=(d*i-c*j)*pow(det,-1,5)%5;t2=(a*j-b*i)*pow(det,-1,5)%5
 return (hloc-(heights[2]-heights[0]-heights[1])*t1*t2-heights[0]*t1*t1-heights[1]*t2*t2)%5
V=[quas(1+5*u) for u in range(5)]
print('period columns',period,'height/5',heights,'uniformizer/5',cp,'QC/5',V,'centered',[(v-V[0])%5 for v in V])
assert [(v-V[0])%5 for v in V]==[0,2,4,1,3]
assert pow(-243,2,5)==4
L0=[j for j in range(5) if any((k*k+243*j**6-286*j**3+27)%5==0 for k in range(5))];assert L0==[1,2,4]
O={j:[quas(j+5*i) for i in range(5)] for j in L0};print("ALL",O);assert O=={1:[2,4,1,3,0],2:[0,3,4,3,0],4:[1,1,0,3,0]}
