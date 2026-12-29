# F125=F5(theta), theta^3-theta^2+3theta+1=0.
from itertools import product,combinations
p=5;Q=125
def digits(x):return [x%5,x//5%5,x//25]
def enc(v):return sum((x%5)*5**i for i,x in enumerate(v))
def add(x,y):return enc([a+b for a,b in zip(digits(x),digits(y))])
def neg(x):return enc([-a for a in digits(x)])
def mul(x,y):
 a=digits(x);b=digits(y);z=[0]*5
 for i in range(3):
  for j in range(3):z[i+j]+=a[i]*b[j]
 for i in (4,3):
  z[i-1]+=z[i];z[i-2]-=3*z[i];z[i-3]-=z[i]
 return enc(z[:3])
A=[[add(x,y) for y in range(Q)] for x in range(Q)]
M=[[mul(x,y) for y in range(Q)] for x in range(Q)]
N=[neg(x) for x in range(Q)]
def a(x,y):return A[x][y]
def m(x,y):return M[x][y]
def s(x,y):return a(x,N[y])
def sq(x):return m(x,x)
def cube(x):return m(x,sq(x))
def power(x,n):
 r=1
 while n:
  if n&1:r=m(r,x)
  x=sq(x);n//=2
 return r
inv=[0]+[power(x,Q-2) for x in range(1,Q)]
def d(x,y):
 if not y:raise ZeroDivisionError()
 return m(x,inv[y])
roots=[x for x in range(Q) if a(a(cube(x),sq(x)),a(m(1,x),3))==0] # alpha^3+alpha^2-14alpha+8
assert len(roots)==3
al=roots[0];be=d(s(a(sq(al),al),0),2);ga=d(s(s(3,m(3,al)),sq(al)),2) # beta=(a^2+a-10)/2 gamma=(8-3a-a^2)/2
assert {al,be,ga}==set(roots)
v0=[a(1,m(3,sq(z))) for z in (al,be,ga)] # (-14+45a+3a²)/86
assert a(a(*v0[:2]),v0[2])==0
chi=[-1]*Q;chi[0]=0
for z in range(1,Q):chi[sq(z)]=1
def plus(P,R,gA,gB):
 if P is None:return R
 if R is None:return P
 x,y=P;X,Y=R
 if x==X:
  if a(y,Y)==0:return None
  l=d(a(a(m(3,sq(x)),m(m(2,gA),x)),gB),m(2,y))
 else:l=d(s(Y,y),s(X,x))
 z=s(s(s(sq(l),gA),x),X)
 return z,s(m(l,s(x,z)),y)
def det(L):
 x,y,z=L
 return a(s(m(x[0],s(m(y[1],z[2]),m(y[2],z[1]))),m(x[1],s(m(y[0],z[2]),m(y[2],z[0])))),m(x[2],s(m(y[0],z[1]),m(y[1],z[0]))))
def get(q,sh,mult=4,ordonly=False,pointonly=False):
 v=[N[t] for t in v0] if q==Q else [d(a(m(s(1,m(3,sq(q))),v0[i]),m(m(2,q),s(v0[(i+1)%3],v0[(i+2)%3]))),a(1,m(3,sq(q)))) for i in range(3)]
 n=m(m(v[0],v[1]),v[2]);t=d(n,3);xi=d(3,n) #18 mod5=3
 l=d(s(2,m(3,sq(t))),cube(t)) #12 mod5=2
 x=[a(4,m(l,a(t,z))) for z in v]
 ss=a(sq(xi),3);nn=sq(s(sq(xi),1))
 if not nn or not xi or sq(xi)==4:raise ZeroDivisionError()
 ga2=d(sq(ss),4);gb=d(m(ss,nn),2)
 es=[N[sq(s(xi,1))],N[sq(a(xi,1))],N[d(nn,4)]]
 X=d(N[nn],x[1]);Y=a(d(m(nn,x[0]),x[1]),d(a(m(ss,X),nn),2))
 P=(X,Y)
 if ordonly:
  z=P;o=1
  while z is not None:z=plus(z,P,ga2,gb);o+=1
  return o
 R=None;P0=P
 while mult:
  if mult&1:R=plus(R,P0,ga2,gb)
  P0=plus(P0,P0,ga2,gb);mult//=2
 Z=R if sh<0 else plus(R,(es[sh],0),ga2,gb)
 if Z is None:raise ZeroDivisionError()
 X,Y=Z;YY=s(Y,d(a(m(ss,X),nn),2));x0=N[d(YY,X)];x1=N[d(nn,X)];x2=s(s(ss,x0),x1);x=[x0,x1,x2]
 assert m(m(*x[:2]),x[2])==nn
 if pointonly:return xi,x
 aa=[sq(d(s(3,z),z)) for z in v]
 return exact_x(xi,x,aa)
def exact_x(xi,x,aa):
 cc=[d(x[i],aa[(i+1)%3]) for i in range(3)]
 L=[(1,0,0),(0,1,0),(0,0,1),(aa[0],1,cc[0]),(1,cc[2],aa[2]),(cc[1],aa[1],1)]
 if any(det(l)==0 for l in combinations(L,3)):raise ZeroDivisionError()
 dd=d(1,aa[0]);e=cc[2];f=d(aa[2],cc[0]);ap=d(cc[1],aa[0]);bp=aa[1];cp=d(1,cc[0])
 ss=d(s(f,dd),s(e,dd));b=m(s(ss,1),s(1,d(dd,f)));k=m(ss,s(d(bp,cp),1));la=s(m(s(ss,1),s(d(ap,cp),1)),k)
 a0=d(N[ss],s(ss,b));c0=d(N[b],s(ss,b));A0=d(N[b],s(ss,1));C0=d(N[m(b,ss)],s(ss,1));u=s(m(a0,c0),d(m(b,ss),s(ss,b)));h=d(s(ss,b),s(ss,1));z=d(s(s(k,c0),m(a0,la)),2)
 assert sq(z)==m(u,la) and a(s(s(k,C0),m(A0,la)),m(2,m(h,z)))==0
 delta=d(N[m(m(m(ss,s(ss,1)),f),cp)],m(aa[0],cc[0]))
 c1=chi[m(delta,m(a0,a(a0,1)))];c2=chi[m(delta,m(A0,a(A0,1)))]
 if not c1 or not c2:raise ZeroDivisionError()
 S=0
 for y in range(1,Q):
  m0=a(y,cc[0]);m1=a(m(cc[2],y),aa[2]);m2=a(m(aa[1],y),1)
  S+=chi[y]*sum(chi[x]*chi[a(m(aa[0],x),m0)]*chi[a(x,m1)]*chi[a(m(cc[1],x),m2)] for x in range(1,Q))
 return xi,x,aa,cc,S-Q*(c1+c2)
if __name__=='__main__':
 print('alpha roots', roots,'v0',v0)
 for sh in (0,1):
  good=bad=hits=0
  for q in range(Q):
   try: out=get(q,sh);good+=1
   except ZeroDivisionError:bad+=1;continue
   if abs(out[-1])==308:
    hits+=1;print('MATCH',sh,q,digits(q),out)
  print('summary',sh,good,bad,hits)
