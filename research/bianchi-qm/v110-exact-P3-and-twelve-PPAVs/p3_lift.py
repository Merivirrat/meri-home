"""Find P3 torsion at v36 target and lift the Kummer coordinates using p=73.
Exact p-adic arithmetic and rational reconstruction; no analytic endomorphism calculation.
"""
import itertools,math
from fractions import Fraction as F
p=73
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def trim(a):
 while len(a)>1 and a[-1]==0:a.pop()
 return a
def add(a,b,m):
 out=[0]*max(len(a),len(b))
 for i,x in enumerate(a):out[i]+=x
 for i,x in enumerate(b):out[i]+=x
 return trim([x%m for x in out])
def neg(a,m):return [(-x)%m for x in a]
def sub(a,b,m):return add(a,neg(b,m),m)
def mul(a,b,m):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%m
 return trim(out)
def scale(a,k,m):return trim([x*k%m for x in a])
def divmodp(a,b,m):
 a=trim([x%m for x in a]);b=trim([x%m for x in b])
 if len(b)==1 and b[0]==0:raise ZeroDivisionError
 q=[0]*max(1,len(a)-len(b)+1);bi=pow(b[-1],-1,m)
 while len(a)>=len(b) and a!=[0]:
  k=len(a)-len(b);c=a[-1]*bi%m;q[k]=c
  for j,x in enumerate(b):a[k+j]=(a[k+j]-c*x)%m
  trim(a)
 return trim(q),trim(a)
def rem(a,b,m):return divmodp(a,b,m)[1]
def powp(a,k,u,m):
 out=[1]
 while k:
  if k&1:out=rem(mul(a,out,m),u,m)
  a=rem(mul(a,a,m),u,m);k>>=1
 return out
def roots_mod_q(a,u):
 # square roots in F_p[x]/u by split roots or irreducible finite field
 roots=[x for x in range(p) if (x*x+u[1]*x+u[0])%p==0]
 if len(roots)==1:
  r=roots[0];v=lambda x:sum(t*x**i for i,t in enumerate(a))%p
  d=(a[1] if len(a)>1 else 0)%p
  ans=[]
  for R in range(1,p):
   if R*R%p==v(r):
    s=d*pow(2*R,-1,p)%p;ans.append([(R-s*r)%p,s])
  return ans
 if len(roots)==2:
  r,s=roots;v=lambda x:sum(t*x**i for i,t in enumerate(a))%p
  hs=[]
  for R in range(p):
   if R*R%p!=v(r):continue
   for S in range(p):
    if S*S%p!=v(s):continue
    a1=(R-S)*pow((r-s)%p,-1,p)%p;hs.append([ (R-a1*r)%p,a1])
  return hs
 # generic finite field p², Tonelli-Shanks
 Q=p*p
 if a==[0]:return []
 if powp(a,(Q-1)//2,u,p)!=[1]:return []
 n=Q-1;k=0
 while n%2==0:n//=2;k+=1
 z=next([r,s]for s in range(1,p)for r in range(p)if powp([r,s],(Q-1)//2,u,p)!=[1])
 c=powp(z,n,u,p);r=powp(a,(n+1)//2,u,p);t=powp(a,n,u,p);m=k
 while t!=[1]:
  i=1;tt=powp(t,2,u,p)
  while tt!=[1]:i+=1;tt=powp(tt,2,u,p)
  b=powp(c,1<<(m-i-1),u,p)
  r=rem(mul(r,b,p),u,p);c=rem(mul(b,b,p),u,p);t=rem(mul(t,c,p),u,p);m=i
 assert rem(mul(r,r,p),u,p)==a
 return [r,neg(r,p)]
def inverse_q(v,u):
 # invert via 2x2 multiplication matrix even for split u
 x=rem(v,u,p);y=rem(mul(v,[0,1],p),u,p)
 x=x+[0]*(2-len(x));y=y+[0]*(2-len(y));d=(x[0]*y[1]-x[1]*y[0])%p
 if not d:raise ZeroDivisionError
 return [y[1]*pow(d,-1,p)%p,-x[1]*pow(d,-1,p)%p]
def coeff(w,tw,m,k=None):
 c=[2*tw*(a+b*w)%m for a,b in pairs]
 if k is None:return c
 out=[0]*7
 for i,ci in enumerate(c):
  for j in range(i+1):out[6-j]=(out[6-j]+ci*math.comb(i,j)*k**(i-j))%m
 return out
def find(w,tw,k=None):
 f=coeff(w,tw,p,k);out=[]
 for u0 in range(p):
  for u1 in range(p):
   u=[u0,u1,1]
   for v in roots_mod_q(rem(f,u,p),u):
    try:inv=inverse_q(scale(v,2,p),u)
    except ZeroDivisionError:continue
    q,r=divmodp(sub(f,mul(v,v,p),p),u,p);assert r==[0]
    b=rem(mul(rem(q,u,p),inv,p),u,p)
    h=add(v,mul(u,b,p),p);u3=mul(mul(u,u,p),u,p)
    q,r=divmodp(sub(f,mul(h,h,p),p),u3,p)
    if r==[0] and len(q)==1 and q[0]:
     h=h+[0]*(4-len(h));out.append([u0,u1]+h+[q[0]])
 return out
if __name__=='__main__':
 for w,tw in [(28,1),(45,5)]:
  assert pow(tw,(p-1)//2,p)==(1 if tw==1 else p-1)
  pts=find(w,tw,0);print(w,tw,len(pts),pts,flush=True)

def solve_mod(A,b,p):
 A=[[(x%p)for x in r]+[y%p]for r,y in zip(A,b)]
 n=len(A)
 for i in range(n):
  k=next((j for j in range(i,n)if A[j][i]),None)
  if k is None:raise RuntimeError("singular Jacobian")
  A[i],A[k]=A[k],A[i]
  t=pow(A[i][i],-1,p);A[i]=[x*t%p for x in A[i]]
  for j in range(n):
   if j==i:continue
   t=A[j][i];A[j]=[(a-t*b)%p for a,b in zip(A[j],A[i])]
 return [r[-1]for r in A]
def jac(pt):
 u=[pt[0],pt[1],1];h=pt[2:6];c=pt[6];u2=mul(u,u,p);u3=mul(u2,u,p)
 cols=[scale(u2,-3*c,p),[0]+scale(u2,-3*c,p)]+[[0]*i+scale(h,-2,p)for i in range(4)]+[neg(u3,p)]
 return [[col[i] if i<len(col)else 0 for col in cols]for i in range(7)]
def resid(pt,f,m):
 u=[pt[0],pt[1],1];h=pt[2:6];c=pt[6]
 r=sub(sub(f,mul(h,h,m),m),scale(mul(mul(u,u,m),u,m),c,m),m)
 return r+[0]*(7-len(r))
def lift(w,tw,pts,N):
 m=p;Js=[jac(pt)for pt in pts]
 for step in range(1,N):
  mod=m*p;w+=m*((-(w*w+19)//m)*pow(2*w%p,-1,p)%p)
  assert (w*w+19)%mod==0
  f=coeff(w,tw,mod,0)
  for i in range(len(pts)):
   rr=resid(pts[i],f,mod)
   assert all(r%m==0 for r in rr)
   # derivative of residual (-2h, -3cu² etc), need to solve J * d = -residual/m.
   delta=solve_mod(Js[i],[-r//m for r in rr],p)
   pts[i]=[x+m*y for x,y in zip(pts[i],delta)]
   assert resid(pts[i],f,mod)==[0]*7
  m=mod
 return w,m,pts
def interpolate(xs,ys,m):
 out=[0]
 for i,(x,y)in enumerate(zip(xs,ys)):
  t=[1];den=1
  for j,z in enumerate(xs):
   if i==j:continue
   t=mul(t,[-z,1],m);den=den*(x-z)%m
  out=add(out,scale(t,y*pow(den,-1,m),m),m)
 return out+[0]*(len(xs)-len(out))
def reconstruct(x,m):
 # algebraic rational reconstruction under +/- sqrt(m/2) bound
 bnd=math.isqrt(m//2)
 u0,u1=m,x%m;v0,v1=0,1
 while abs(u1)>bnd:
  q=u0//u1;u0,u1=u1,u0-q*u1;v0,v1=v1,v0-q*v1
 if not v1 or abs(v1)>bnd or math.gcd(u1,v1)!=1 or (u1-x*v1)%m:
  raise ValueError("reconstruction failed")
 return F(u1,v1)
def lift_recover(N):
 data=[]
 for w,tw in [(28,1),(45,5)]:
  pts=find(w,tw,0);assert len(pts)==8
  # choose one from each ± pair
  ds={tuple(x[:2]):x for x in pts}
  assert len(ds)==4 and len({x[0]for x in ds})==4
  w,m,pts=lift(w,tw,list(ds.values()),N)
  R=[1]
  for x in pts:R=mul(R,[-x[0],1],m)
  B=interpolate([x[0]for x in pts],[x[1]for x in pts],m)
  C=interpolate([x[0]for x in pts],[x[6]*pow(tw,-1,m)%m for x in pts],m)
  data.append((w,m,R,B,C))
 w,m,*P=data[0];v,m2,*Q=data[1];assert m==m2
 out=[]
 for P0,Q0 in zip(P,Q):
  rs=[]
  for x,y in zip(P0,Q0):
   bb=(x-y)*pow(w-v,-1,m)%m;aa=(x-bb*w)%m
   rs.append([str(reconstruct(aa,m)),str(reconstruct(bb,m))])
  out.append(rs)
 return out
if __name__=='__main__':
 import json,pathlib,sys
 N=int(sys.argv[1])if len(sys.argv)>1 else 24
 out=lift_recover(N)
 print('digits',N,'R,B,C:',out,flush=True)
 pathlib.Path(__file__).with_name('p3_reconstructed.json').write_text(json.dumps({'p':p,'digits':N,'variable':'r=u0 after x=1/z','w_relation':'w^2=-19','R_ascending':out[0],'u1_ascending':out[1],'c_ascending':out[2]},indent=2)+'\n')
