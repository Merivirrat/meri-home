from math import isqrt,gcd
from fractions import Fraction
Q=[[(12,-36),(-276,-24),(-792,144)],[(-276,-24),(-696,180),(-144,792)],[(-792,144),(-144,792),(6048,1296)]]
def mul(x,y):a,b=x;c,d=y;return (a*c-11*b*d,a*d+b*c+b*d)
def add(*v):return (sum(x[0] for x in v),sum(x[1] for x in v))
def scale(x,k):return (x[0]*k,x[1]*k)
def sq(x):return mul(x,x)
def root(z):
 a,b=z;nn=a*a+a*b+11*b*b;n=isqrt(nn)
 if n*n!=nn:return None
 tt=2*n+2*a+b
 if tt<0:return None
 t=isqrt(tt)
 if t*t!=tt:return None
 if t==0:
  if b or -4*a<0 or (-4*a)%43:return None
  ss=(-4*a)//43;s=isqrt(ss)
  if s*s!=ss or s%2:return None
 else:
  if b%t:return None
  s=b//t
  if (t-s)%2:return None
 out=((t-s)//2,s)
 return out if sq(out)==z else None
for H in [8,24,64,128,256]:
 count=0
 for x in range(1,H+1):
  lim=H
  for a in range(-lim,lim+1):
   for b in range(-lim,lim+1):
    if gcd(x,a,b)!=1:continue
    y=(a,b);B=scale(add(scale(Q[0][2],x),mul(Q[1][2],y)),2);C=add(scale(Q[0][0],x*x),scale(mul(Q[0][1],y),2*x),mul(Q[1][1],sq(y)));D=add(sq(B),scale(mul(Q[2][2],C),-4));rt=root(D);count+=1
    if rt is None:continue
    # 2Q33 z=rt-B; clear denominators by multiplying coordinate tuple by 2Q33
    z=add(rt,scale(B,-1));X=scale(Q[2][2],2*x);Y=scale(mul(Q[2][2],y),2);W=[X,Y,z];g=gcd(*(p for w in W for p in w));W=[(w[0]//g,w[1]//g) for w in W];assert add(*(mul(Q[i][j],mul(W[i],W[j])) for i in range(3) for j in range(3)))==(0,0);print('PASS',H,count,W,flush=True);quit()
 print('searched',H,count,flush=True)
