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
 A,na,da=period(roots,0);B,nb,db=period(roots,1)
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

def compute(D,Ae,Be,re,ui,ud,di,dd,M,filename):
 theta=C(0,sqrt(R(D)));a=(1+theta)/2
 Ae=Ae[0]*a+Ae[1];Be=Be[0]*a+Be[1];re=re[0]*a+re[1]
 u=R(ui)/ud;delta=R(di)/dd;b=(u**3-delta)/27
 c4=u**4-24*u*b;c6=-u**6+36*u**3*b-216*b**2
 Af=-93**2*c4/48;Bf=-93**3*c6/864;rf=93*u**2/12
 A1,B1=choose_basis(Ae,Be,re);A2,B2=conj(A1),-conj(B1)
 A3,B3=choose_basis(Af,Bf,rf,True)
 # Coherent generator for the F 3-line: Tate P=(0,0) maps to short
 # x=93u²/12, y=93^(3/2)*b/2. Fix the sign of A3/3 using wp'.
 tau=B3/A3;qs=exp(2*PI*C(0,1)*tau);qabs=exp(-2*PI*tau.imag)
 ss=C(0,0);Nw=240
 for n in range(1,Nw+1):
  qn=qs**n;ss+=n*n*qn/(1-qn)*sin(2*PI*n/3)
 rt=qabs*(R(Nw+2)/R(Nw+1))**2
 assert hi(rt)<1
 tail=16*PI**3/(1-qabs)*(Nw+1)**2*qabs**(Nw+1)/(1-rt)
 ygen=widen(-2*PI**3*cos(PI/3)/sin(PI/3)**3+16*PI**3*ss,hi(tail))/(2*A3**3)
 desired=93*sqrt(R(93))*b/2
 # One of the two square roots is this point; exclude the wrong sign rigorously.
 if lo(abs(ygen-desired))>0:
  assert lo(abs(ygen+desired))==0
  A3,B3=-A3,-B3
 else:assert lo(abs(ygen+desired))>0
 ts=[B1/A1,B2/A2,B3/A3]
 mi=min(lo(t.imag) for t in ts);assert mi>0
 N=int(m.sqrt(260*m.log(10)/(3*m.pi*mi)))+16
 print('theta N',N,'min v',m.nstr(mi,10))
 from functools import lru_cache
 @lru_cache(None)
 def TM(i,A6,B,kpow):
  A=R(A6)/6;s=C(0,0)
  for k in range(-N,N+1):s+=(-1)**(k*B)*(k+A)**kpow*exp(3*PI*C(0,1)*ts[i]*(k+A)**2)
  c=3*PI*ts[i].imag;low=R(N+1)-abs(A)
  ratio=(1+1/low)**kpow*exp(-c*(2*low+1));assert hi(ratio)<1
  tail=2*(R(N+1)+abs(A))**kpow*exp(-c*low**2)/(1-ratio)
  assert hi(tail)<m.mpf('1e-190')
  return widen(s,hi(tail))
 @lru_cache(None)
 def UM(a,b,kpow):
  A=R(a)/2;N0=36;s=C(0,0);phase=(1j)**(a*b)
  for k in range(-N0,N0+1):s+=(-1)**(k*b)*(k+A)**kpow*exp(-PI*(k+A)**2)
  low=R(N0+1)-abs(A);ratio=(1+1/low)**kpow*exp(-PI*(2*low+1))
  tail=2*(R(N0+1)+abs(A))**kpow*exp(-PI*low**2)/(1-ratio)
  assert hi(tail)<m.mpf('1e-200')
  return phase*widen(s,hi(tail))
 mommons=[(i,j,k) for n in range(5) for i in range(n+1) for j in range(n-i+1) for k in [n-i-j]]
 @lru_cache(None)
 def MV(a,b):
  out={}
  for i,j,k in mommons:
   s=C(0,0)
   for r in range(3):
    A3six=2*r+a[2];phase=(1j)**((b[0]*a[0]+b[1]*a[1]+b[2]*a[2]+2*b[2]*r)%4)
    s+=phase*TM(0,3*a[0]+A3six,b[0],i)*TM(1,3*a[1]+A3six,b[1],j)*TM(2,A3six,(b[2]-b[0]-b[1])%2,k)
   out[(i,j,k)]=s
  return out
 def mul(p,q):return [sum((p[i]*q[n-i] for i in range(n+1)),C(0,0)) for n in range(5)]
 q=exp(-2*PI);Del=q
 for i in range(1,101):Del*=(1-q**i)**24
 logtail=24*q**101/((1-q)*(1-q**101));from mpfi_interval import hull
 Del*=hull(exp(-logtail),R(1))
 det_scaled=-A1*A2*A3/(18*theta*M)
 chars=list(itertools.product(list(itertools.product(range(2),repeat=3)),repeat=2))
 def evalV(X):
  z1=(X[0]+theta*X[1])/A1;z2=(X[0]-theta*X[1])/A2;z3=M*X[2]/A3
  v=[3*z1,3*z2,z1+z2+z3];w=[v[0],v[1],3*v[2]-v[0]-v[1]]
  powers=[[C(1,0)]+[wi**k for k in range(1,5)] for wi in w]
  s8=[C(0,0) for _ in range(5)];s16=[C(0,0) for _ in range(5)]
  for a,b in chars:
   mv=MV(a,b);mc=[C(0,0) for _ in range(5)]
   for i,j,k in mommons:
    n=i+j+k;coeff=math.factorial(n)//(math.factorial(i)*math.factorial(j)*math.factorial(k))
    mc[n]+=coeff*mv[(i,j,k)]*powers[0][i]*powers[1][j]*powers[2][k]
   e=sum(x*y for x,y in zip(a,b))%2
   for a0,b0 in itertools.product(range(2),repeat=2):
    if (e+a0*b0)%2:continue
    ser=[mc[k]*UM(a0,b0,k)/math.factorial(k) for k in range(5)]
    p=mul(ser,ser);p=mul(p,p);p=mul(p,p);p16=mul(p,p)
    for i in range(5):s8[i]+=p[i];s16[i]+=p16[i]
  j=16*s16[4]-mul(s8,s8)[4]
  val=24*(2*PI)**28*j/(Del*det_scaled**8)
  w=int(m.nint(mid(val).real));err=val.real-R(w)
  assert lo(err)>-.5 and hi(err)<.5
  assert lo(val.imag)<=0<=hi(val.imag)
  print(X,w,m.nstr(max(abs(lo(err)),abs(hi(err))),6),flush=True)
  return w
 points=[(i,j,4-i-j) for i in range(5) for j in range(5-i)]
 values=[evalV(X) for X in points]
 import sympy as sy
 mat=sy.Matrix([[math.prod(x**u for x,u in zip(P,I)) for I in points] for P in points])
 coeff=list(mat.inv()*sy.Matrix(values));assert all(c.q==1 for c in coeff)
 g=math.gcd(*[int(c) for c in coeff]);print('weight vector gcd',g)
 co=[int(c)//g for c in coeff]
 print('quartic',list(zip(points,co)))
 import json
 with open(filename,'w') as f:json.dump({'gcd':g,'values':values,'points':points,'primitive_coefficients':co},f)

import sys
for u0 in [int(z) for z in sys.argv[1:]]:
 compute(31,(81648,-2083104),(-70462224,1134930960),(0,1116),u0,1,1,10,60,f"parallel-quartic{u0}.json")
