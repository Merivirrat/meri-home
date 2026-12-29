import itertools,sympy as S,json
# O_T basis 1,u,v,uv, u=(1+t)/2, v=(t²+3)/4, v²=9v−6,u²=u+v−1
t=S.symbols('t');P=t**4-30*t*t-3
u=(1+t)/2;v=(t*t+3)/4
assert S.rem(v*v-9*v+6,P,t)==0 and S.rem(u*u-u-v+1,P,t)==0
from sympy.polys.numberfields import round_two
O,D=round_two(S.Poly(P,t));assert D==-9747
def z(a):a,b,c,d=a;return (a+b,-b,c+d,-d)
def qadd(a,b):return (a[0]+b[0],a[1]+b[1])
def qmul(a,b):return (a[0]*b[0]-6*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+9*a[1]*b[1])
def norm(a):
 a0,a1,a2,a3=a;A=(a0,a2);B=(a1,a3);C=qadd(qadd(qmul(A,A),qmul(A,B)),qmul((1,-1),qmul(B,B)))
 return C[0]**2+9*C[0]*C[1]+6*C[1]**2
# cubic residue rows on good p≡1 modulo3
places=[]
for p in S.primerange(7,400):
 if p==43 or p%3!=1:continue
 for r in range(p):
  if (r**4-30*r*r-3)%p:continue
  g=next(g for g in range(2,p)if pow(g,(p-1)//3,p)!=1);g=pow(g,(p-1)//3,p)
  places.append((int(p),r,g))
def eval(a,p,r):
 U=(1+r)*pow(2,-1,p)%p;V=(r*r+3)*pow(4,-1,p)%p
 return (a[0]+a[1]*U+a[2]*V+a[3]*U*V)%p
def row(a):
 out=[];az=z(a)
 for p,r,g in places:
  a1,a2=eval(a,p,r),eval(az,p,r);assert a1*a2%p
  c=pow(a1*pow(a2,-1,p)%p,(p-1)//3,p)
  out.append([1,g,g*g%p].index(c))
 return out
rank={}
def add(r):
 r=r[:]
 for i in sorted(rank):
  k=r[i]
  if k:r=[(x-k*y)%3 for x,y in zip(r,rank[i])]
 for i,v in enumerate(r):
  if v:
   rank[i]=[x*pow(v,-1,3)%3 for x in r];return True
 return False
w=[]
for R in [2,3,5,8]:
 for a in itertools.product(range(-R,R+1),repeat=4):
  if not any(a) or next(t for t in a if t)<0:continue
  n=abs(norm(a))
  if not n:continue
  for p in (2,3,43):
   while n%p==0:n//=p
  if n!=1:continue
  rr=row(a)
  if add(rr):
   w.append(a);print('unit',a,'norm',norm(a),flush=True)
  if len(w)==4:break
 if len(w)==4:break
assert len(w)==4
# local Hilbert symbols. p2 unram branch v even.
V=0;m=2
for j in range(1,20):
 V+=m*(-(V*V-9*V+6)//m%2);m*=2
 assert (V*V-9*V+6)%m==0
def val2(a):
 a0,a1,a2,a3=a;A=(a0+a2*V)%m;B=(a1+a3*V)%m
 j=0
 while A%2==B%2==0:A//=2;B//=2;j+=1
 assert j<20
 return j,(A%2,B%2)
def h2(a):
 n,r=val2(a);n2,r2=val2(z(a));assert n==n2
 # residue anti a/z(a) in F4, where z=Frob, ratio=r^(-1)=r².
 r3=(r[0]^r[1],r[1]) # frob (constant += B)
 assert r3==r2
 return [(1,0),(0,1),(1,1)].index(r3) # choose u generator, z ratio r²
# 43 branches t=±9,±11
p=43
def lift(r,k=20):
 q=p
 for i in range(1,k):
  f=r**4-30*r*r-3;assert f%q==0
  r+=q*(-f//q*pow((4*r**3-60*r)%p,-1,p)%p);q*=p
  assert (r**4-30*r*r-3)%q==0
 return r,q
roots=[(r,*lift(r))for r in (9,11,32,34)]
g=next(g for g in range(2,p)if pow(g,(p-1)//3,p)!=1);g=pow(g,(p-1)//3,p)
def val(x):
 n=0
 while x%p==0:x//=p;n+=1
 return n,x%p
def h43(a,r,q):
 U=(1+r)*pow(2,-1,q)%q;V=(r*r+3)*pow(4,-1,q)%q
 def ev(a):return (a[0]+a[1]*U+a[2]*V+a[3]*U*V)%q
 na,A=val(ev(a));nb,B=val(ev(z(a)));n=na-nb;ab=A*pow(B,-1,p)%p
 d=(258+602*pow(9,-1,q)*(2*V-9))%q
 nd,du=val(d);assert nd in (1,2)
 c=pow(pow(ab,nd,p)*pow(du,-n,p)%p,(p-1)//3,p)
 return [1,g,g*g%p].index(c)
H=[]
for a in w:
 hs=[h2(a)]+[h43(a,r,q)for _,r,q in roots]
 H.append(hs);print('Hilbert row',a,hs,flush=True)
# Find norm classes all local symbols zero (p2,43).
ker=[c for c in itertools.product(range(3),repeat=4)if all(sum(c[i]*H[i][j]for i in range(4))%3==0 for j in range(5))]
print('kernel',ker)
