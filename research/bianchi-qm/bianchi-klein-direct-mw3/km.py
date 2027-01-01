"""Section-space arithmetic on the direct Klein plane quartic, over Z/11^k."""
from functools import lru_cache
import numpy as np
from math import comb
import sys
R=int(sys.argv[1]) if len(sys.argv)>1 else 121
p=int(sys.argv[2]) if len(sys.argv)>2 else 11
F={(4,0,0):-1,(3,0,1):7,(2,2,0):3,(2,0,2):-3,(1,1,2):-6,(1,0,3):5,(0,3,1):2,(0,2,2):-3,(0,1,3):2,(0,0,4):-4}
P=(0,1,0); Q=(3,-7,2)
def piv(A):
 M=np.array(A,dtype='int64',copy=True)%R
 ps=[];r=0
 for j in range(M.shape[1]):
  ids=np.flatnonzero(M[r:,j]%p)
  if not len(ids):continue
  i=r+ids[0];M[[i,r]]=M[[r,i]]
  M[r]=M[r]*pow(int(M[r,j]),-1,R)%R
  c=M[:,j].copy();c[r]=0;M=(M-c[:,None]*M[r])%R
  ps.append(j);r+=1
  if r==M.shape[0]:break
 return M,ps
def inv(A):
 n=len(A);rr,ps=piv(np.column_stack([A,np.eye(n,dtype='int64')]))
 assert ps==list(range(n));return rr[:,n:]
def rank(A):return len(piv(A)[1])
def basis(A):
 B=A[:,piv(A)[1]]
 if B.shape[1]:
  ids=piv(B.T)[1];C=B@inv(B[ids])%R
  assert not np.any((A-C@A[ids])%R)
 return B
def kernel(A):
 M,ps=piv(A);free=[j for j in range(A.shape[1]) if j not in ps];K=np.zeros((A.shape[1],len(free)),dtype='int64')
 for n,j in enumerate(free):
  K[j,n]=1
  for i,jp in enumerate(ps):K[jp,n]=-M[i,j]%R
 assert not np.any((A@K)%R)
 return K
def primker(A):
 if R==p:return rank(A)<A.shape[1]
 M,ps=piv(A);m=len(ps)
 # Here zero test possible primitive solution iff reduction kernel's line lifts.
 free=[j for j in range(A.shape[1]) if j not in ps]
 if not free:return False
 assert len(free)<=1
 j=free[0];v=np.zeros(A.shape[1],dtype='int64');v[j]=1
 for i,jp in enumerate(ps):v[jp]=-M[i,j]%R
 return not np.any((A@v)%R)
def evalpoly(x):
 return sum(c*int(x[0])**a*int(x[1])**b*int(x[2])**d for (a,b,d),c in F.items())%R
def dpoly(X,j):
 return sum(c*e[j]*int(X[0])**(e[0]-(j==0))*int(X[1])**(e[1]-(j==1))*int(X[2])**(e[2]-(j==2)) for e,c in F.items() if e[j])%R
def normpoint(Q):
 j=next(k for k in range(3) if Q[k]%p)
 return tuple(x*pow(int(Q[j]),-1,R)%R for x in Q)
def chart(Q):
 T=normpoint(Q); q=next(i for i in range(3) if T[i]%p)
 d=next(i for i in range(3) if i!=q and dpoly(T,i)%p)
 t=next(i for i in range(3) if i not in (q,d))
 return T,q,d,t
def move(Q,delta):
 T,q,d,t=chart(Q);T=list(T);T[t]=(T[t]+delta)%R
 for _ in range(5):T[d]=(T[d]-evalpoly(T)*pow(dpoly(T,d),-1,R))%R
 assert evalpoly(T)==0
 return tuple(T)
def jetmatrix(V,Q,n):
 T,q,d,t=chart(Q);assert evalpoly(T)==0
 a=[np.zeros(n,dtype='int64') for _ in range(3)]
 for j in range(3):a[j][0]=T[j]
 if n>1:a[t][1]=1
 def mul(A,B):return np.convolve(A,B)[:n]%R
 def pw(A,k):
  r=np.zeros(n,dtype='int64');r[0]=1
  for _ in range(k):r=mul(r,A)
  return r
 def mon(e):return mul(mul(pw(a[0],e[0]),pw(a[1],e[1])),pw(a[2],e[2]))
 d0=dpoly(T,d)
 for j in range(1,n):a[d][j]=-sum(c*mon(e)[j] for e,c in F.items())*pow(d0,-1,R)%R
 assert not np.any(sum(c*mon(e) for e,c in F.items())%R)
 return np.column_stack([mon(e) for e in V])
# homogeneous coordinate ring
lm=max(k for k,v in F.items() if v%p);red={k:(-c*pow(F[lm],-1,R))%R for k,c in F.items() if k!=lm}
# ensure all larger monomials absent: coefficient highest x^3z unit
assert lm==max(F)
def plus(a,b):return tuple(i+j for i,j in zip(a,b))
def minus(a,b):return tuple(i-j for i,j in zip(a,b))
@lru_cache(None)
def reduce(k):
 v=minus(k,lm)
 if min(v)<0:return {k:1}
 out={}
 for i,c in red.items():
  for j,d in reduce(plus(i,v)).items():out[j]=(out.get(j,0)+c*d)%R
 return out
V=[None]+[[(i,j,2*n-i-j) for i in range(2*n+1) for j in range(2*n-i+1) if min(minus((i,j,2*n-i-j),lm))<0] for n in range(1,6)]
S=[None]+list(map(len,V[1:]))
T={}
for n,m in [(1,1),(2,2),(1,3),(2,3)]:
 out=np.zeros((S[n+m],S[n],S[m]),dtype='int64')
 for i,a in enumerate(V[n]):
  for j,b in enumerate(V[m]):
   z=reduce(plus(a,b))
   out[:,i,j]=[z.get(k,0) for k in V[n+m]]
 T[n,m]=out
def prodspace(A,B,T):
 Z=np.einsum('ijk,ja,kb->iab',T,A,B).reshape(T.shape[0],-1)%R
 return basis(Z)
def conditions(n,B,C,T,left):
 ids=piv(C.T)[1];proj=(C@inv(C[ids]))%R
 out=[]
 for b in B.T:
  X=np.einsum('ijk,k->ij',T,b) if left else np.einsum('ijk,j->ik',T,b)
  X%=R;out.append((X-proj@X[ids])%R)
 return np.vstack(out)
def pre(n,B,C,T,left):return kernel(conditions(n,B,C,T,left))
I1=np.eye(S[1],dtype='int64');I2=np.eye(S[2],dtype='int64')
W0=prodspace(I1[:,:1],I1,T[1,1])
def zero(A):return primker(conditions(S[1],I1,A,T[1,1],True))
def flip(A,B):
 W=prodspace(A,B,T[2,2]);assert W.shape[1]==14
 U=pre(S[3],I1,W,T[1,3],False);assert U.shape[1]==6
 uv=prodspace(I2,U[:,:1],T[2,3]);C=pre(S[2],U,uv,T[2,3],True);assert C.shape[1]==6
 return C
def neg(A):return flip(A,W0)
def add(A,B):return neg(flip(A,B))
def sub(A,B):return add(A,neg(B))
def times(A,n):
 if n<0:return times(neg(A),-n)
 B=W0
 while n:
  if n%2:B=add(B,A)
  n//=2
  if n:A=add(A,A)
 return B
def wpoint(Q):
 Q=normpoint(Q)
 if Q==P:E=jetmatrix(V[2],P,8)
 elif tuple(t%p for t in Q)==P:
  # D=7P+Q, last jet conditions by remainder mod t^7(t-delta)
  _,_,_,t=chart(P);d=(Q[t]-P[t])%R;J=jetmatrix(V[2],P,12);E=J[:8].copy()
  E[7]=sum(d**k*J[7+k] for k in range(5))%R
 else:E=np.vstack([jetmatrix(V[2],P,7),jetmatrix(V[2],Q,1)])
 W=kernel(E);assert W.shape[1]==6
 return W
WP=wpoint(P);WQ=wpoint(Q);G1=sub(WQ,WP)
# Exact affine degree3 R: 5x^3+x-4=0, y=x^2, z=1.
def redpow(k):
 a=np.zeros(3,dtype='int64');a[0]=1
 for _ in range(k):
  b=int(a[2]);a=np.array([b*4*pow(5,-1,R),int(a[0])-b*pow(5,-1,R),int(a[1])],dtype='int64')%R
 return a
if p==5:
 def redpowrec(k):
  a=np.zeros(3,dtype='int64');a[0]=1
  for _ in range(k):
   b=int(a[2]);a=np.array([b*5*pow(4,-1,R),int(a[0]),int(a[1])+b*pow(4,-1,R)],dtype='int64')%R
  return a
 ER=np.column_stack([redpowrec(i+2*k) for i,j,k in V[2]])
 WR=kernel(np.vstack([jetmatrix(V[2],Q,5),ER]));WB=kernel(np.vstack([jetmatrix(V[2],Q,5),jetmatrix(V[2],P,3)]))
else:
 ER=np.column_stack([redpow(i+2*j) for i,j,k in V[2]])
 WR=kernel(np.vstack([jetmatrix(V[2],P,5),ER]));WB=WP
assert WR.shape[1]==6 and WB.shape[1]==6
G0=sub(WR,WB)
# Exact global 3-division: 2G0=3(H−4P0), so G0'=G0−(H−4P0).
V3=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
K3=kernel(jetmatrix(V3,P,4));assert K3.shape[1]==6
Z3=np.zeros((S[2],len(V3)),dtype='int64')
for j,e in enumerate(V3):
 d=reduce(plus(e,(0,0,1)));Z3[:,j]=[d.get(v,0) for v in V[2]]
WH=Z3@K3%R;assert WH.shape[1]==6
D2=sub(WH,WP);G0old=G0;G0=sub(G0old,D2)
assert zero(sub(times(G0,3),G0old))
# self checks over both rings
assert zero(W0)
assert zero(sub(G0,G0)) and zero(sub(G1,G1))
if R==p:
 N={3:28,5:156,11:1400,17:4914,19:7240,29:28672,31:29792,37:58608,41:68922,43:79688,47:106080,53:148288,59:216000,61:230764}[p]
 assert zero(times(G0,N)) and zero(times(G1,N))
 print('PASS reduction group annihilation')
