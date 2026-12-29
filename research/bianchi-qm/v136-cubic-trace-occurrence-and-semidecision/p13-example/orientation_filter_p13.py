"""Apply proven v135 orientation and v136 necessary cubic identity to p13 profiles."""
import numpy as np,sympy as S,itertools
p=13;tgt=11;T2=121;T3=-4246
qr=lambda v:int(S.legendre_symbol(int(v)%p,p))
def det(A):return int(S.Matrix(A.tolist()).det())%p
def adj(A):return np.array([np.cross(A[1],A[2]),np.cross(A[2],A[0]),np.cross(A[0],A[1])]).T
# Twice symmetric matrix for each conic. Scaling each form by two
# leaves total squareclass unchanged. D_N factors are also invariant.
C=np.array([[-2,0,0],[0,0,1],[0,1,0]],dtype=np.int64)
def binary(A,l):
 k=next(i for i,x in enumerate(l)if x%p)
 i,j=[i for i in range(3)if i!=k]
 v=np.zeros(3,dtype=np.int64);w=v.copy()
 v[i]=1;v[k]=-l[i]*pow(int(l[k]),-1,p)%p
 w[j]=1;w[k]=-l[j]*pow(int(l[k]),-1,p)%p
 return [int(v@A@v)%p,int(2*v@A@w)%p,int(w@A@w)%p]
def res(A,B,l):
 a,b,c=binary(A,l);d,e,f=binary(B,l)
 return int(S.Matrix([[a,b,c,0],[0,a,b,c],[d,e,f,0],[0,d,e,f]]).det())%p
x=S.symbols('x');n=0;out=[];signs=[0,0]
for ln in open('local_p13_s3_survivors.txt'):
 la,*rest=map(int,ln.split());l,m=np.array(rest[:3]),np.array(rest[3:6]);s1,s2,s3=rest[-3:]
 D=np.array([[2*(8-la),0,10],[0,2,la],[10,la,22]],dtype=np.int64)%p
 z=np.cross(l,m)%p
 h=[det(C),det(D),z@C@z,z@D@z,res(C,D,l),res(C,D,m)]
 nd=[-l0@adj(A)@l0 for A in (C,D)for l0 in (l,m)]
 nd.append(int(S.discriminant(S.Poly((S.Matrix(C.tolist())+x*S.Matrix(D.tolist())).det(),x),x)))
 dH=int(S.prod(int(v)%p for v in h))%p
 dN=int(S.prod(int(v)%p for v in nd))%p
 assert dH and dN
 sign=qr(dH*dN);eps=-sign  # target inert Asai^+ determinant minus
 signs[int(sign==1)]+=1;n+=1
 opts=[]
 for twist in (-1,1):
  d1=s1-twist*tgt;d2=s2-T2;d3=s3-twist*T3
  if d1**3-3*d1*d2+2*d3-6*eps*p*p*d1==0:opts.append(twist)
 if opts:out.append((la,*rest,sign))
print('p13 S1..S3 profile survivors',n,'det_M=(-,+)',signs,'also cubic signed orientation',len(out))
for r in out:print(*r)
with open('p13_orientation_survivors.txt','w')as f:
 for r in out:print(*r,file=f)
