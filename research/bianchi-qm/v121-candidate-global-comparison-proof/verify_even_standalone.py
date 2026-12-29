import pathlib
here=pathlib.Path(__file__).resolve().parent
import sympy as S,itertools,numpy as np,json,pathlib
# basis 1,q over quadratic q²=L q−C, q tau=L−q.
def ad(a,b):return(a[0]+b[0],a[1]+b[1])
def sc(a,c):return(a[0]*c,a[1]*c)
def mul(a,b,L,C):return(a[0]*b[0]-C*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+L*a[1]*b[1])
def norm(A,L,C):
 x,y,z=[A[i:i+2]for i in (0,2,4)];m=lambda a,b:mul(a,b,L,C)
 X,Y,Z=m(x,x),m(y,y),m(z,z);h=m(X,x)
 for c,a in [(-22,m(X,z)),(172,m(x,Y)),(86,m(m(x,y),z)),(104,m(x,Z)),(516,m(Y,y)),(1032,m(Y,z)),(1032,m(y,Z)),(558,m(Z,z))]:h=ad(h,sc(a,c))
 return h[0]**2+L*h[0]*h[1]+C*h[1]**2
def tau(A,L):
 out=list(A)
 for i in (0,2,4):out[i]+=L*out[i+1];out[i+1]*=-1
 return out
def smooth(n):
 n=abs(n)
 if not n:return False
 for p in (2,3,43):
  while n%p==0:n//=p
 return n==1
# independent cubic chars at p=1 mod3 split both Q quadratic fields and F0
ps=[]
for p in S.primerange(200,5000):
 p=int(p)
 if p in (7,19,43)or p%3!=1:continue
 rr=[w for w in range(p)if (w*w+19)%p==0];ss=[s for s in range(p)if (s*s+3)%p==0]
 if not rr or not ss:continue
 w=rr[0];s=ss[0];g=next(pow(g,(p-1)//3,p)for g in range(2,p)if pow(g,(p-1)//3,p)!=1)
 for b in range(p):
  if (b*b*b+172*b-516)%p==0:
   ps.append((p,b,w,s,g))
   if len(ps)>=100:break
 if len(ps)>=100:break
print('indep tests',len(ps),flush=True)
def ev(A,p,b,q):
 d=(b*b+8*b+12)*pow(14,-1,p)%p
 return ((A[0]+A[1]*q)+b*(A[2]+A[3]*q)+d*(A[4]+A[5]*q))%p
def row(A,L,C):
 r=[]
 for p,b,w,s,g in ps:
  q=(L+(w*s if C==6 else s))*pow(2,-1,p)%p
  a=ev(A,p,b,q);az=ev(A,p,b,(L-q)%p);assert a*az%p
  r.append([1,g,g*g%p].index(pow(a*pow(az,-1,p)%p,(p-1)//3,p)))
 return np.array(r,dtype=np.int16)
def add(r,B):
 r=r.copy()
 for j,b in B.items():
  if r[j]:r=(r-r[j]*b)%3
 nz=np.flatnonzero(r)
 if len(nz):j=int(nz[0]);B[j]=r*r[j]%3;return True
 return False

import math
from sympy.matrices.normalforms import hermite_normal_form
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings;warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
x=S.symbols('x');Mb=S.Matrix([[0,-12,30],[1,-8,-16],[0,14,8]])
data=json.loads((here/'even_relation_tests.json').read_text())
allunits=data['units']
for (L,C,D),units in zip([(9,6,4),(1,1,3)],allunits):
 Mq=S.Matrix([[0,-C],[1,L]]);M=S.kronecker_product(Mb,S.eye(2))+S.kronecker_product(S.eye(3),Mq)
 P=S.Poly(M.charpoly(x).as_expr(),x);cols=[S.eye(6)[:,0]]
 for _ in range(5):cols.append(M*cols[-1])
 W=S.Matrix.hstack(*cols);De=int(W.det());Wi0=W.inv()
 ps1=[int(p)for p in S.primerange(2,200)if p not in (2,3,43) and De%p and not(C==6 and p==19)]
 Rm={};Fs=[];idx={}
 for p in ps1:
  F=S.factor_list(P.set_modulus(p))[1];Wi=W.inv_mod(p)
  for i,(f,e) in enumerate(F):
   idx[p,i]=len(Fs);Fs.append((p,i,f.degree()));rows=[[]for _ in range(f.degree())]
   for j in range(6):
    g=S.Poly(sum(int(Wi[k,j])*x**k for k in range(6)),x,modulus=p).rem(f)
    for k in range(f.degree()):rows[k].append(int(g.nth(k))%p)
   Rm[p,i]=np.array(rows,dtype=np.int64)
 if C==6:a=S.Matrix([-297,66,-54,12,-126,28]);H=hermite_normal_form(S.Matrix.hstack(19*S.eye(6),a));assert H.det()==19**5;den=19
 else:H=S.eye(6);den=1
 Hi=H.inv()
 if C==6:
  h=Wi0*a;M0=S.zeros(6);m=S.eye(6)
  for c in h:M0+=c*m;m=m*M
  assert all(S.Rational(q).q==1 for q in (M0/19).charpoly().all_coeffs())
  print('even correction generator integral by monic char polynomial',flush=True)
 def vals(a,N):
  n=abs(N);r=np.zeros(len(Fs),dtype=np.int16);aZ=tau(a,L)
  for p in (2,3,43):
   while n%p==0:n//=p
  for p in ps1:
   if n%p:continue
   e=0
   while n%p==0:n//=p;e+=1
   def vi(A):
    d=[i for pp,i in idx if pp==p and not np.any(Rm[p,i]@A % p)]
    if len(d)==1:
     j=idx[p,d[0]];f=Fs[j][2];assert e%f==0
     return {j:e//f}
    assert sum(Fs[idx[p,i]][2]for i in d)==e
    return {idx[p,i]:1 for i in d}
   u,l=vi(a),vi(aZ)
   for j,c in u.items():r[j]=(r[j]+c)%3
   for j,c in l.items():r[j]=(r[j]-c)%3
  assert n==1
  return r
 B={};cache={}
 for unit in units:
  v=np.zeros(len(Fs),dtype=np.int16);r=np.zeros(len(ps),dtype=np.int16)
  for c,A,N,d in unit:
   assert c in (1,2)and d==den
   A=tuple(A)
   if A not in cache:
    assert all(t.q==1 for t in Hi*S.Matrix(A))
    h=Wi0*S.Matrix(A);MP=S.zeros(6);m=S.eye(6)
    for coeff in h:MP+=coeff*m;m=m*M
    assert MP.det()/den**6==N
    cache[A]=(N,vals(A,N),row(A,L,C))
   NN,vv,rr=cache[A];assert NN==N;v=(v+c*vv)%3;r=(r+c*rr)%3
  assert not np.any(v)
  assert add(r,B)
  print('verified even Kummer class',C,len(B),'terms',len(unit),flush=True)
 assert len(B)==D;print('exact norm determinants',len(cache))
# independent eval on recorded row p,b,w
def m2(a,b,p):return((a[0]*b[0]-3*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def pow2(a,n,p):
 r=(1,0)
 while n:
  if n&1:r=m2(r,a,p)
  a=m2(a,a,p);n>>=1
 return r
def eval2(A,p,b,q):
 d=(b*b+8*b+12)*pow(14,-1,p)%p;a=A[0]+b*A[2]+d*A[4];c=A[1]+b*A[3]+d*A[5]
 return((a+c*q[0])%p,c*q[1]%p)

B1={};B2={}
for q in data['tests']:
 p,b,w=q['p'],q['b'],q['w'];assert S.isprime(p)and p%3==2 and (b*b*b+172*b-516)%p==0 and (w*w+19)%p==0
 RR=[];Z=(-pow(2,-1,p)%p,pow(2,-1,p));zr=[(1,0),Z,m2(Z,Z,p)]
 for (L,C),units in zip([(9,6),(1,1)],allunits):
  u=(L*pow(2,-1,p)%p,(w if C==6 else 1)*pow(2,-1,p)%p)
  for U in units:
   j=0
   for c,A,N,d in U:
    assert N%p
    a=eval2(A,p,b,u);a1=eval2(tau(A,L),p,b,u);q0=m2(a,pow2(a1,p*p-2,p),p);h=pow2(q0,(p*p-1)//3,p);j=(j+c*zr.index(h))%3
   RR.append(j)
 assert RR==q['row']
 a,b=q['traces'];assert a%3==b%3==1
 if a==b:add(np.array(RR,dtype=np.int16),B1)
 elif (a-b)%9!=0:add(np.array(RR,dtype=np.int16),B2)
print('verified equal traces rank',len(B1),'difference val1 rank',len(B2),flush=True)
assert len(B1)==len(B2)==7
