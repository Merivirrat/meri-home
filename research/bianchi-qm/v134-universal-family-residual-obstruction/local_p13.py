"""Exhaustive F13 local screen for the Z-quartic subfamily, exact S1 and S2.
This tests necessary divisor-root-of-unity traces only; it is not an existence proof.
"""
import itertools,numpy as np,sympy as S
p=13;b=12;h=(181+3*b+b*b)*pow(9,-1,p)%p
a=-(4*h+2)%p;be=40*h*pow(3,-1,p)%p;c0=(1-4*h)%p
qr=np.full(p,-1,dtype=np.int8);qr[0]=0
for i in range(1,p):qr[i*i%p]=1
d=next(i for i in range(2,p)if qr[i]==-1);print('p',p,'quadratic nonsquare',d)
# all lines unique projective representatives
L=np.array([(1,a,b)for a,b in itertools.product(range(p),repeat=2)]+[(0,1,a)for a in range(p)]+[(0,0,1)],dtype=np.int64)
I,J=np.triu_indices(len(L),1)
P=np.cross(L[I],L[J])%p
def adj(A):return np.array([np.cross(A[1],A[2]),np.cross(A[2],A[0]),np.cross(A[0],A[1])]).T
AC=np.array([[-2,0,0],[0,0,1],[0,1,0]],dtype=np.int64)
T=S.symbols('T');Z=S.Poly(T**4+a*T*T+be*T+c0,T,modulus=p);assert S.gcd(Z,Z.diff()).degree()==0
good=np.array([(S.gcd(Z,S.Poly(int(l[1])*T*T+int(l[0])*T+int(l[2]),T,modulus=p)).degree()==0 and int(l@adj(AC)@l)%p!=0)for l in L])
# possible trace pairs for four algebraic divisor eigenvalues (root-of-unity multiset rational)
orders=[1,2,3,4,5,6,8,10,12]
def c(n,k):return int(sum(e*S.mobius(n//e)for e in S.divisors(mathgcd(n,k))))
from math import gcd as mathgcd
profiles=set()
def gen(i,m,s1,s2):
 if m==0:profiles.add((s1,s2));return
 for j in range(i,len(orders)):
  n=orders[j];u=int(S.totient(n))
  if u<=m:gen(j,m-u,s1+c(n,1),s2+c(n,2))
gen(0,4,0,0)
print('possible algebraic normalized trace pairs',sorted(profiles))
def char_data(f):
 q=p**f
 if f==1:
  el=np.arange(p);ev=np.zeros(p,dtype=np.int64)
 else:
  el=np.arange(q)%p;ev=np.arange(q)//p
 u=np.concatenate([np.repeat(el,q),np.ones(q,dtype=np.int64),[0]])
 v=np.concatenate([np.repeat(ev,q),np.zeros(q,dtype=np.int64),[0]])
 w=np.concatenate([np.tile(el,q),el,[1]])
 r=np.concatenate([np.tile(ev,q),ev,[0]])
 zz=np.concatenate([np.ones(q*q,dtype=np.int64),np.zeros(q+1,dtype=np.int64)])
 def mul(x,y):return ((x[0]*y[0]+d*x[1]*y[1])%p,(x[0]*y[1]+x[1]*y[0])%p)
 def add(*args):return (sum(z[0]for z in args)%p,sum(z[1]for z in args)%p)
 def sc(k,x):return (k*x[0]%p,k*x[1]%p)
 def chi(x):return qr[(x[0]*x[0]-d*x[1]*x[1])%p] if f==2 else qr[x[0]%p]
 x=(u,v);y=(w,r);z=(zz,np.zeros_like(zz));xx=mul(x,x);yy=mul(y,y);zz2=mul(z,z);xz=mul(x,z);yz=mul(y,z)
 C=add(yz,sc(-1,xx));D=add(yy,sc(a,xx),sc(be,xz),sc(c0,zz2));B=[]
 for l in L:B.append(chi(add(sc(l[0],x),sc(l[1],y),sc(l[2],z))))
 return C,D,np.array(B,dtype=np.int8),chi,add,sc
A1=char_data(1);A2=char_data(2)
t1=11;t2=121
n0=n1=n2=0
passed=[]
for la in range(p):
 AD=np.array([[2*(a-la),0,be],[0,2,la],[be,la,2*c0]],dtype=np.int64)%p
 if np.dot(AD[0],np.cross(AD[1],AD[2]))%p==0:continue
 lg=good&(np.einsum('ij,ij->i',L@adj(AD),L)%p!=0)
 px,py,pz=P.T;cv=(py*pz-px*px)%p;dv=(py*py+a*px*px+be*px*pz+c0*pz*pz+la*cv)%p
 valid=lg[I]&lg[J]&(cv!=0)&(dv!=0)
 ii=I[valid];jj=J[valid];n0+=len(ii)
 C,D,B,chi,add,sc=A1;W=chi(C)*chi(add(D,sc(la,C))); B32=B.astype(np.int16)
 s1=((B32*W)@B32.T)[ii,jj]
 allowed=set([sign*t1+p*k1 for sign in (1,-1)for k1,k2 in profiles]);ok=np.isin(s1,list(allowed));ii=ii[ok];jj=jj[ok];s1=s1[ok];n1+=len(ii)
 # exact integral S2, split batches to avoid excessive RAM
 C,D,B,chi,add,sc=A2;W=chi(C)*chi(add(D,sc(la,C)))
 got=0
 for k in range(0,len(ii),128):
  i=ii[k:k+128];j=jj[k:k+128]
  ss=np.einsum('ij,ij,j->i',B[i],B[j],W,dtype=np.int64)
  valid2=[(int(s),int(t))in {(sign*t1+p*k1,t2+p*p*k2)for sign in (1,-1)for k1,k2 in profiles}for s,t in zip(s1[k:k+128],ss)]
  got+=sum(valid2)
  for l1,l2,s2v,s1v,yes in zip(i,j,ss,s1[k:k+128],valid2):
   if yes:passed.append((int(la),*map(int,L[l1]),*map(int,L[l2]),int(s1v),int(s2v)))
 n2+=got
 print('lambda',la,'regular',int(valid.sum()),'S1 accepted',len(ii),'S2 accepted',got,flush=True)
print('TOTAL',n0,n1,n2)
with open('local_p13_survivors.txt','w') as F:
 for row in passed:print(*row,file=F)
