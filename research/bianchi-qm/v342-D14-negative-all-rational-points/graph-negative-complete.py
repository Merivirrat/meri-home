"""Certified finite and first-order section-space arithmetic on the negative graph quartic."""
from functools import lru_cache
import numpy as np
from math import comb
import sys
R=int(sys.argv[1]) if len(sys.argv)>1 else 3
p=19 if R==361 else R
F={(3,0,1):-8,(2,2,0):2,(2,1,1):20,(2,0,2):98,(1,2,1):-19,(1,1,2):-147,(1,0,3):-343,(0,3,1):1,(0,2,2):49,(0,1,3):343}
A=(1,0,0); B=(0,1,0); P=(0,0,1); QQ=(3,3,1)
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
  _,_,_,t=chart(P);d=Q[t];J=jetmatrix(V[2],P,12);E=J[:8].copy()
  E[7]=sum(d**k*J[7+k] for k in range(5))%R
 else:E=np.vstack([jetmatrix(V[2],P,7),jetmatrix(V[2],Q,1)])
 W=kernel(E);assert W.shape[1]==6
 return W
WP=wpoint(P);WA=wpoint(A);WB=wpoint(B)
G1=sub(WA,WP);G2=sub(WB,WP)

assert R in (3,19,31,361)

# Scaled conics define the same length-four contact divisor, and remain integral at 3.
qa={(1,0,1):686,(0,2,0):49,(0,1,1):343,(0,0,2):2401}
qb={(1,1,0):-42,(1,0,1):-392,(0,2,0):-14,(0,1,1):98}
cc=[]
for f in [qa,qb]:
 for j in range(3):
  val=np.zeros(S[2],dtype='int64')
  for m,c in f.items():
   mm=tuple(x+(i==j)+(i==2) for i,x in enumerate(m))
   for n,b in reduce(mm).items():val[V[2].index(n)]=(val[V[2].index(n)]+c*b)%R
  cc.append(val)
WT=basis(np.column_stack(cc));assert WT.shape[1]==6 and not zero(WT) and zero(add(WT,WT))
def checkeq(a,b):return zero(sub(a,b))
if p==3:
 assert zero(times(G1,30)) and all(not zero(times(G1,d)) for d in (6,10,15))
 assert checkeq(G2,times(G1,14)) and not checkeq(WT,times(G1,15))
 X=sub(wpoint((0,1,1)),WP);assert checkeq(X,add(times(G1,8),WT))
 print('p=3; ord(G1)=30, G2=14G1, T independent of G1, extra disk = 8G1+T; PASS')
if R in (19,31):
 co,card,ordg,rel={19:(79,18,10,8),31:(161,34,50,38)}[R]
 g=times(G1,co);h=times(G2,co);assert zero(times(g,ordg)) and all(not zero(times(g,ordg//e)) for e in (2,5))
 assert checkeq(add(h,h),times(g,rel))
 pts=[(x,y,1) for x in range(p) for y in range(p) if not evalpoly((x,y,1))]+[A,B];assert len(pts)==card
 if p==19:
  assert checkeq(WT,times(g,5));bad=[times(g,3),add(times(g,9),h)]
 else:bad=[add(h,times(g,6+10*i)) for i in range(5)]
 zeros=[]
 for q in pts:
  v=times(sub(wpoint(q),WP),co)
  if zero(v):zeros.append(q)
  assert not any(checkeq(v,r) for r in bad)
 if p==19:assert set(zeros)=={P,QQ}
 print('p,cofactor,#C,ord(g),2h/g,#forbidden,number hit,zero preimage =',p,co,card,ordg,rel,len(bad),0,zeros,'PASS')
if R==361:
 # A necessary transfer-of-linear-systems test over Z/361. A true equality must pass.
 def transfer(U,VV):
  b=VV[:,0];T22=T[2,2];rows=np.einsum('ijk,kb->ijb',T22,U)%R
  u=np.einsum('ijb,j->ib',rows,b)%R;ids=piv(u.T)[1];assert len(ids)==6
  proj=u@inv(u[ids])%R;mat=np.einsum('ijb,jc->icb',rows,VV)%R;mat=(mat-np.einsum('il,lcb->icb',proj,mat[ids]))%R
  return primker(mat.reshape(-1,6))
 h1=times(G1,6320);h2=times(G2,6320);tP=sub(wpoint(move(P,p)),wpoint(P));tQ=sub(wpoint(move(QQ,p)),wpoint(QQ))
 assert not zero(tP) and not zero(tQ)
 X=[W0];Y=[W0]
 for i in range(1,p):X.append(add(X[-1],h1));Y.append(add(Y[-1],h2))
 assert zero(add(X[-1],h1)) and zero(add(Y[-1],h2))
 for n,h in enumerate((W0,tP,tQ)):
  hits=[]
  for i in range(p):
   pos=sub(h,X[i])
   for j in range(p):
    if transfer(pos,Y[j]):assert checkeq(pos,Y[j]);hits.append((i,j))
  assert hits==([(0,0)] if n==0 else []);print('mod 361 zero/TP/TQ',n,'hits',hits,'PASS',flush=True)
