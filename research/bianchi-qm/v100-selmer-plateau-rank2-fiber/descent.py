import itertools as it, sympy as S,sys
from fractions import Fraction as F
from math import prod
PREC=int(sys.argv[1]) if len(sys.argv)>1 else 24
a,T=S.symbols('a T');f=a**3+a*a-14*a+8
theta=598-(93*a*a+19*a)/2
def red(g):return S.rem(g,f,a)
beta=(-10+a+a*a)/2;gamma=(8-3*a-a*a)/2
omega=(a+a*a)/2
# Unit basis mod squares by independent signatures, and three principal
# primes above 2 and 11 (conjugate generators of absolute norm p).
units=[-S.Integer(1),-1+2*omega,9+2*a]
s2=[3-t for t in (a,beta,gamma)]
s11=[-1+2*t for t in (a,beta,gamma)]
s43=3-5*a+a*a
basis=units+s2+s11+[s43]
names=['-1','u1','u2','p20','p21','p22','p110','p111','p112','p43']
norms=[int(S.resultant(f,b,a)) for b in basis]
assert [abs(n) for n in norms]==[1,1,1,2,2,2,11,11,11,43]
print('basis',list(zip(names,basis,norms)))
assert S.Poly(f,a).is_irreducible
from sympy.polys.numberfields import round_two
ZK,dK=round_two(S.Poly(f,a))
assert dK==43**2 and ZK.denom==2
assert S.resultant(f,T-theta,a)==T**3-455*T**2-123904*T+31719424
assert all(pow(p,14,43)!=1 for p in (3,5,7))
assert pow(2,14,43)==1 and pow(11,14,43)==1
# Evaluate on the three distinct p-adic alpha roots, with exact
# integral numerator/2 if necessary.  Work at K=24 precision;
# at p=2 colliding alpha mod2 roots differentiated by high lifts.
def pf(x):return x**3+x*x-14*x+8
def proots(p,K):
 rs=[0];mod=1
 for k in range(K):
  rs=[r+i*mod for r in rs for i in range(p) if pf(r+i*mod)%(p*mod)==0]
  mod*=p
 precision=K-2 if p==2 else K
 # For p=2 actual roots differ by at most one level of Hensel
 # uncertainty since disc(f)=4*43². keep all distinct projections.
 m=p**precision;rr=sorted(set(x%m for x in rs))
 assert len(rr)==3,(p,len(rr),rr)
 for r in rr:
    vp,_=val(pf(r),p);vd,_=val(3*r*r+2*r-14,p)
    assert vp>2*vd and vp-vd>=precision,(p,r,vp,vd,precision)
 return rr,precision
def val(n,p):
 assert n!=0
 v=0
 while n%p==0:v+=1;n//=p
 return v,n
def sqclass(n,p):
 v,u=val(n,p)
 if p==2:return (v%2,(u%8 in (3,7)),(u%8 in (3,5))) # -1,5 bits
 return (v%2,pow(u%p,(p-1)//2,p)==p-1)
def clsrat(q,p):
 q=F(q)
 return tuple(x^y for x,y in zip(sqclass(q.numerator,p),sqclass(q.denominator,p)))
def ev_poly(g,A,p,K):
 # Polynomial rational denominator; exact evaluation of numerator.
 q=S.Poly(g,a);d=int(S.lcm([v.q for v in q.all_coeffs()]));n=int(S.Poly(q*d,a).eval(A));assert d in (1,2)
 # evaluate approximate residue then divide; safe for valuation<=precision-4.
 mod=p**K;n%=mod
 if n==0:return None
 v,_=val(n,p);assert v<K-4,(g,p,A,n,v)
 return clsrat(F(n,d),p)
def xor(*vals):
 r=[0]*len(vals[0])
 for v in vals:r=[a^b for a,b in zip(r,v)]
 return tuple(r)
def flatten(vs):return tuple(x for v in vs for x in v)
def evalbits(g,p,rr,K):return flatten([ev_poly(g,r,p,K) for r in rr])
def poly(x):return x**3-455*x*x-123904*x+31719424
def localcls_x(x,p,rr,K):
 if x is None:return (0,)*(9 if p==2 else 6)
 x=F(x);fx=poly(x)
 if fx==0 or any(clsrat(fx,p)):return None
 out=[]
 for A in rr:
  # theta = numerator / 2, denominator clearing.
  n=(2*x.numerator-(1196-93*A*A-19*A)*x.denominator)%(p**K)
  if n==0:return None
  v,_=val(n,p)
  if v>=K-4:return None
  out+=list(clsrat(F(n,2*x.denominator),p))
 return tuple(out)
def local_image(p,rr,K):
 expected=8 if p==2 else 4
 D={localcls_x(None,p,rr,K):None}
 for i in range(200000):
  for x in (F(i),F(-i),F(i,p*p),F(-i,p*p)):
   c=localcls_x(x,p,rr,K)
   if c is not None and c not in D:D[c]=x
   if len(D)==expected:return D
 raise ValueError(('not complete',p,D))
# Real signs using isolating intervals rather than floating guesses.
intervals=S.Poly(f,a).intervals(eps=S.Rational(1,10**12))
ar=[(ab[0],ab[1]) for ab,m in intervals]
def interval_eval(g,ab):
    lo,hi=0,0
    for c in S.Poly(g,a).all_coeffs():
        vs=[lo*ab[0],lo*ab[1],hi*ab[0],hi*ab[1]]
        lo,hi=min(vs)+c,max(vs)+c
    return lo,hi
def neg_sign(g,ab):
    lo,hi=interval_eval(g,ab);assert lo*hi>0
    return int(bool(hi<0))
signs=[tuple(neg_sign(g,ab) for ab in ar) for g in basis]
theta_int=[interval_eval(theta,ab) for ab in ar]
theta_real=[(lo+hi)/2 for lo,hi in theta_int]
mi=theta_real.index(min(theta_real));assert theta_int[mi][1]<min(theta_int[j][0] for j in range(3) if j!=mi)
print('unit signs',signs[:3],'theta real',theta_real)
assert len({xor(*(signs[i] if mask>>i&1 else (0,0,0) for i in range(3))) for mask in range(8)})==8
real_image={(0,0,0),tuple(int(bool(x!=min(theta_real))) for x in theta_real)}
locals={}
for p in (2,11):
 rr,K=proots(p,PREC)
 # Norm p generators must have distinct valuation-one components:
 gen=s2 if p==2 else s11
 vs=[]
 for g in gen:
  vv=[ev_poly(g,r,p,K)[0] for r in rr];vs.append(tuple(vv))
 assert set(vs)=={(1,0,0),(0,1,0),(0,0,1)}
 D=local_image(p,rr,K)
 print('p',p,'roots',rr,'precision',K,'local Kummer image',D)
 locals[p]=D,[evalbits(g,p,rr,K) for g in basis]
# Enumerate all global S-unit classes with norm square. Since class
# number one and outside S prime valuations even, this includes all Sel_2.
ok=[]
for mask in range(1<<len(basis)):
 ids=[i for i in range(len(basis)) if mask>>i&1]
 n=prod(norms[i] for i in ids)
 if n<0 or not S.integer_nthroot(n,2)[1]:continue
 bits=[int(mask>>i&1) for i in range(len(basis))]
 sg=xor(*(signs[i] if bits[i] else (0,0,0) for i in range(len(basis))))
 if sg not in real_image:continue
 if any(xor(*(b if bits[i] else (0,)*len(b) for i,b in enumerate(B))) not in D for D,B in locals.values()):continue
 ok.append(mask)
 print('Selmer upper class',mask,[names[i] for i in ids])
assert ok==[0,29,198,219]
print('upper Selmer order',len(ok))
assert len(ok)&(len(ok)-1)==0
from math import isqrt
pts=[]
for den in range(1,41):
 for x in range(-500*den*den,1500*den*den+1):
  if S.gcd(x,den)!=1:continue
  n=x**3-455*x*x*den**2-123904*x*den**4+31719424*den**6
  if n>=0 and isqrt(n)**2==n:pts.append((F(x,den**2),F(isqrt(n),den**3)))
 if den>=1:break
print('integer points',pts[:100])
# exact local Kummer tuple witnesses
for P in [(F(576),F(704)),(F(0),F(5632))]:
 x,y=P;assert poly(x)==y*y
 print('P',P,'local classes',[localcls_x(x,p,*proots(p,PREC)) for p in (2,11)])
for x,y in pts:
 print('integer',x,y,'classes',[localcls_x(x,p,*proots(p,PREC)) for p in (2,11)])

P0,P1=(F(0),F(5632)),(F(-168),F(5912))
for x,y in [P0,P1]:assert poly(x)==y*y
l0,l1=[localcls_x(P[0],11,*proots(11,PREC)) for P in [P0,P1]]
assert any(l0) and any(l1) and l0!=l1
# Point classes independent; exact equality with the upper bound.
print('rank=2, Selmer order=4, Sha[2]=0; quotient B1 by both point classes=0')
m=(3*P0[0]**2+2*(-455)*P0[0]-123904)/(2*P0[1]);xx=m*m+455-2*P0[0];yy=m*(P0[0]-xx)-P0[1]
assert (xx,yy)==(576,704);print('seed=2*P0')
