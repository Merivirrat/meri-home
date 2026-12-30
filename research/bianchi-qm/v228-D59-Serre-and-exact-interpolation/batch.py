import mpmath as m,itertools,math
from mpfi_interval import R,C,PI,sqrt,exp,sin,cos,lo,hi,mid,widen,conj
m.mp.dps=310
def abssq(z):return z.real**2+z.imag**2
def sqrti(z):
 rr=sqrt(abssq(z))
 if mid(z).real>=0:
  a=sqrt((rr+z.real)/2)
  return C(a,z.imag/(2*a))
 b=sqrt((rr-z.real)/2)
 return C(z.imag/(2*b),b)
def roots_cert(A,B):
 roots=m.polyroots([1,0,mid(A),mid(B)],maxsteps=1000,error=False,extraprec=200)
 epsi=R('1e-205');eps=hi(epsi);ans=[]
 for z in roots:
  s,t=m.nstr(z.real,225),m.nstr(z.imag,225);zc=C(R(s),R(t))
  ff=zc**3+A*zc+B;fp=3*zc**2+A
  lhs=abs(fp)*epsi;rhs=abs(ff)+3*abs(zc)*epsi**2+epsi**3
  assert lo(lhs)>hi(rhs)
  ans.append(widen(zc,eps))
 for i,j in itertools.combinations(range(3),2):assert lo(abs(ans[i]-ans[j]))>2*eps
 return ans
def good(a,b):
 u=abs(a-b);v=abs(a+b)
 if hi(u)<lo(v):return b
 if hi(v)<lo(u):return -b
 raise Exception('ambiguous signs')
def period(roots,i):
 r,s,t=roots[i],roots[(i+1)%3],roots[(i+2)%3]
 a=sqrti(r-t);b=good(a,sqrti(r-s))
 for n in range(30):
  d=hi(abs(a-b))
  if d<m.mpf('1e-185'):
   assert d<min(lo(abs(a)),lo(abs(b)))/4
   return PI/widen(a,d),n,d
  a1=(a+b)/2;b1=good(a1,sqrti(a*b));a,b=a1,b1
 raise Exception('AGM failed')
def coord(z,A,B):
 den=A.real*B.imag-A.imag*B.real
 return ((z.real*B.imag-z.imag*B.real)/den,(A.real*z.imag-A.imag*z.real)/den)
def wp(A,B,u,v):
 tau=B/A;z=R(u)/3+R(v)/3*tau
 assert abs(v)<=1
 N=200;rr=exp(-2*PI*(tau.imag-abs(z.imag)));assert hi(rr)<1
 qabs=exp(-2*PI*tau.imag)
 tail=16*PI**2/(1-qabs)*rr**(N+1)*((N+1)-N*rr)/(1-rr)**2
 s=C(0,0)
 for n in range(1,N+1):
  qn=exp(2*PI*C(0,1)*n*tau);cv=cos(2*PI*n*z)
  s+=(n*qn/(1-qn))*(1-cv)
 V=PI**2/(sin(PI*z)**2)-PI**2/3+8*PI**2*s
 return widen(V,hi(tail))/A**2
def choose_basis(Acoef,Bcoef,r,real=False):
 roots=roots_cert(Acoef,Bcoef)
 if real and lo(-4*Acoef**3-27*Bcoef**2)>0:
  # Three real roots: use the two extremes, avoiding the middle equality.
  roots.sort(key=lambda z:mid(z).real)
  assert hi(roots[0].real)<lo(roots[1].real) and hi(roots[1].real)<lo(roots[2].real)
  A,na,da=period(roots,0);B,nb,db=period(roots,2)
 else:A,na,da=period(roots,0);B,nb,db=period(roots,1)
 if hi((B/A).imag)<0:B=-B
 assert lo((B/A).imag)>0
 for i in range(20):
  k=int(m.nint(mid(B/A).real));B=B-k*A
  if hi(abs(B/A))<1:A,B=B,-A
  else:break
 assert lo((B/A).imag)>m.mpf('.8')
 ok=[]
 for u,v in [(1,0),(0,1),(1,1),(1,-1)]:
  x=wp(A,B,u,v)
  if lo(abs(x-r))==0:ok.append((u,v))
  else:assert lo(abs(x-r))>m.mpf('1e-30')
 assert len(ok)==1
 u,v=ok[0]
 for w,t in itertools.product(range(-2,3),repeat=2):
  if u*t-v*w==1:AA=u*A+v*B;BB=w*A+t*B;break
 assert lo((BB/AA).imag)>0
 if real:
  vv=[]
  for k in range(3):
   z=conj(BB+k*AA)+BB+k*AA
   c1,c2=coord(z,AA,BB+k*AA)
   ints=[int(m.nint(mid(C(c1,0)).real)),int(m.nint(mid(C(c2,0)).real))]
   assert lo(c1)>ints[0]-.25 and hi(c1)<ints[0]+.25 and lo(c2)>ints[1]-.25 and hi(c2)<ints[1]+.25
   if all(t%3==0 for t in ints):vv.append(k)
  assert len(vv)==1;BB+=vv[0]*AA
 print('AGM',na,nb,m.nstr(da,4),m.nstr(db,4),'line',ok,'tau',m.nstr(mid(BB/AA),10))
 return AA,BB
from functools import lru_cache
from fractions import Fraction
import json,sys
def interval_value(D,A1,B1,u0,delta0,d0):
 theta=C(0,sqrt(R(D)));u0=Fraction(u0);delta0=Fraction(delta0)
 b0=(u0**3-delta0)/27
 A0= -d0*d0*(u0**4-24*u0*b0)/48
 B0= -d0**3*(-u0**6+36*u0**3*b0-216*b0**2)/864
 r0=d0*u0*u0/12
 def rf(q):return R(q.numerator)/q.denominator
 M=6*u0.denominator*delta0.denominator
 assert (M**4*A0).denominator==1 and (M**6*B0).denominator==1
 Af,Bf,rr=map(rf,(A0,B0,r0))
 A2,B2=conj(A1),-conj(B1)
 A3,B3=choose_basis(Af,Bf,rr,True)
 ts=[B1/A1,B2/A2,B3/A3]
 mi=min(lo(t.imag) for t in ts);assert mi>0
 N=int(m.sqrt(220*m.log(10)/(3*m.pi*mi)))+15
 @lru_cache(None)
 def T(i,A6,B):
  A=R(A6)/6;s=C(0,0)
  for k in range(-N,N+1):s+=(-1)**(k*B)*exp(3*PI*C(0,1)*ts[i]*(k+A)**2)
  c=3*PI*ts[i].imag;low=R(N+1)-abs(A)
  tail=2*exp(-c*low**2)/(1-exp(-c*(2*low+1)))
  assert hi(tail)<m.mpf('1e-180')
  return widen(s,hi(tail))
 prod=C(1,0)
 for a in itertools.product(range(2),repeat=3):
  for b in itertools.product(range(2),repeat=3):
   if sum(x*y for x,y in zip(a,b))%2:continue
   t=C(0,0)
   for r in range(3):
    A3six=2*r+a[2]
    phase=(1j)**((b[0]*a[0]+b[1]*a[1]+b[2]*a[2]+2*b[2]*r)%4)
    t+=phase*T(0,3*a[0]+A3six,b[0])*T(1,3*a[1]+A3six,b[1])*T(2,A3six,(b[2]-b[0]-b[1])%2)
   prod*=t
 det=(-2*theta)*A1*A2*A3/9
 raw=(2*PI)**54*prod/det**18
 scale=(2*D*M)**18
 val=raw*scale
 want=int(m.nint(mid(val).real))
 err=val.real-R(want)
 assert lo(err)>-.5 and hi(err)<.5
 assert lo(val.imag)<=0<=hi(val.imag)
 return [str(u0),want,scale,str(Fraction(want,scale)),m.nstr(max(abs(lo(err)),abs(hi(err))),8),N,M]
cases={
 '31-5050.10-c':(31,81648,-2083104,-70462224,1134930960,0,1116,Fraction(1,10),93),
 '59-1044.1-a':(59,-825,4650,10160,119686,-5,11,Fraction(2),177),
}
for name,(D,Aa,A0,Ba,B0,ra,r0,delta,d0) in cases.items():
 theta=C(0,sqrt(R(D)));a=(1+theta)/2
 A1,B1=choose_basis(Aa*a+A0,Ba*a+B0,ra*a+r0)
 vals=[]
 from pathlib import Path
 import ast
 for l in Path("batch-initial.log").read_text().splitlines():
  if l.startswith("VALUE "+name+" "):vals.append(ast.literal_eval(l[len("VALUE "+name+" "):]))
 done=set(Fraction(v[0]) for v in vals)
 for u in range(-15,41):
  if Fraction(u) in done:continue
  try:
   ans=interval_value(D,A1,B1,Fraction(u),delta,d0);vals.append(ans);print('VALUE',name,ans,flush=True)
  except Exception as e:
   print('SKIP',name,u,type(e).__name__,str(e),flush=True)
  if len(vals)==19:break
 assert len(vals)==19
 with open(name+'-samples.json','w') as f:json.dump(vals,f)
