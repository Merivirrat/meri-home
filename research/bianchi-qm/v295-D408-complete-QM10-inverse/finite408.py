"""D408 fixed-fiber finite replay, all projective residue parameters at 499."""
def q(x,v):return 3*x*x-2*x*v+3*v*v
def Q(x,v):return 9*x**4+6*x**3*v-5*x*x*v*v+6*x*v**3+9*v**4
def H(x,v):return 4*(117*x**4-354*x**3*v-1001*x*x*v*v-354*x*v**3+117*v**4)
def G(x,v):return 5184*(x-v)*(x+v)*(x*x+3*x*v+v*v)*(3*x*x+4*x*v+3*v*v)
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
def xcoord(P):return P[0] if P is not None else None
from itertools import product
j0=[(1,0),(2,2),(6,3)];jets={((s*i)%7,(s*j)%7) for s in [-1,1] for i,j in j0}
for p in [499]:
 sq={j*j%p:j for j in range(p)};zs=[z for z in range(p) if z**3%p==3];assert len(zs)==3
 data=[]
 for z in zs:
  d=(27+33*z-5*z*z)%p;a=-59*d;b=864*d*d;N=1+sum(1 if k==0 else 2 if k in sq else 0 for i in range(p) for k in [i*(i*i+a*i+b)%p])
  assert N==504
  P=((-432*z*z+648*z+216)%p,(5184*z*z+6912*z+5184)%p)
  R=((468045117*z*z+762926679*z+1050816573)*pow(75625,-1,p)%p,(-26740213661754*z*z-38511037985598*z-55498107178026)*pow(20796875,-1,p)%p)
  for X,Y in [P,R]:assert (Y*Y-X*(X*X+a*X+b))%p==0
  T,S=[mul(N//7,K,a,b,p) for K in [P,R]];assert T is not None and S is not None
  modes={ij:xcoord(add(mul(ij[0],T,a,b,p),mul(ij[1],S,a,b,p),a,b,p)) for ij in jets}
  data.append((z,d,a,b,N//7,modes))
 hits={ij:[] for ij in jets}
 for u,v in [(i,1) for i in range(p)]+[(1,0)]:
  js=jets.copy()
  for z,d,a,b,hc,modes in data:
   if q(z*u,v)*q(z,1)%p not in sq:js.clear();break
   ff=Q(z*u,v)%p
   if ff:
    y2=ff*pow(d,-1,p)%p
    if y2 not in sq:js.clear();break
    Y=sq[y2]
    I=d*(H(z*u,v)*pow(12*ff,-1,p)+59*pow(3,-1,p))%p
    J=G(z*u,v)*pow(24*Y**3,-1,p)%p
    assert (J*J-I*(I*I+a*I+b))%p==0;W=(I,J)
   else:W=None
   xx=xcoord(mul(hc,W,a,b,p));js={k for k in js if modes[k]==xx}
  for k in js:hits[k].append((u,v))
 print(p,zs,[(k,len(v),v[:5]) for k,v in sorted(hits.items())]);jets={k for k,v in hits.items() if v}
 assert jets=={(1,0),(6,0)} and (1,1) in hits[(1,0)]
print('PASS D408 finite sieve incl P1 infinity; both spurious inert-7 disks eliminated.')
