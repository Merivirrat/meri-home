import sympy as S,itertools
# basis 1,a,u,a*u; a²=a−5, u²=u−1
def qa(a,b):return (a[0]+b[0],a[1]+b[1])
def qm(a,b):return (a[0]*b[0]-5*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+a[1]*b[1])
def norm(A):
 a,b=(A[0],A[1]),(A[2],A[3]);B=qa(qa(qm(a,a),qm(a,b)),qm(b,b))
 return B[0]**2+B[0]*B[1]+5*B[1]**2
def tau(A):a,b,c,d=A;return (a+c,b+d,-c,-d)
def smooth(n,S):
 if not n:return False
 for p in S:
  while n%p==0:n//=p
 return n==1
Sbad=(2,3,43)
# find generator for p7 outside S, all conjugates (one valuation1).
for A in itertools.product(range(-3,4),repeat=4):
 N=norm(A)
 if N and N%7==0 and smooth(N//7,Sbad):
  print('p7 relation',A,N,flush=True);break
else:raise Exception('no relation')
# p2 pick u Hensel root in residue F4=Z2[a]/.
def lmul(A,B,m):
 C=qm(A,B);return(C[0]%m,C[1]%m)
def ladd(A,B,m):return((A[0]+B[0])%m,(A[1]+B[1])%m)
def lsc(A,n,m):return(A[0]*n%m,A[1]*n%m)
U=(0,1);m=2
for _ in range(19):
 U=next(V for i,j in itertools.product([0,1],repeat=2)if (V:=ladd(U,(i*m,j*m),2*m)) and ladd(ladd(lmul(V,V,2*m),lsc(V,-1,2*m),2*m),(1,0),2*m)==(0,0));m*=2
def ev2(A):
 a,b=(A[0],A[1]),(A[2],A[3]);return ladd(a,lmul(b,U,m),m)
def valu2(A):
 A=list(A);n=0
 while all(x%2==0 for x in A):A=[x//2 for x in A];n+=1
 return n,tuple(x%2 for x in A)
# d =258 + (602/9)(2a−1)(2u−1)
D2=ladd((258,0),lsc(lmul((-1,2),ladd(lsc(U,2,m),(-1,0),m),m),602*pow(9,-1,m),m),m)
nd,du=valu2(D2);print('p2 d',nd,du,'u',U)
Z2=[(1,0),(0,1),(1,1)]
def h2(A):
 n,r=valu2(ev2(A));n2,r2=valu2(ev2(tau(A)))
 # a/z ratio, use logs in F4; d unit after removing powers
 return ((Z2.index(r)-Z2.index(r2))*nd-Z2.index(du)*(n-n2))%3
# p43 lifts of a and u for 4 places.
def lift(r,c):
 p=43;m=p
 for _ in range(19):
  f=r*r-r+c;assert f%m==0
  r+=m*((-f//m)*pow((2*r-1)%p,-1,p)%p);m*=p
 return r,m
AA=[lift(r,5)for r in range(43)if (r*r-r+5)%43==0]
UU=[lift(r,1)for r in range(43)if (r*r-r+1)%43==0]
g=next(pow(g,14,43)for g in range(2,43)if pow(g,14,43)!=1);Z=[1,g,g*g%43]
def val43(x):
 n=0
 while x%43==0:x//=43;n+=1
 return n,x%43
def h43(A,a,u,q):
 def ev(A):return (A[0]+A[1]*a+A[2]*u+A[3]*a*u)%q
 n,aa=val43(ev(A));n2,bb=val43(ev(tau(A)));d=(258+602*pow(9,-1,q)*(2*a-1)*(2*u-1))%q;nd,du=val43(d)
 assert nd in (1,2)
 return Z.index(pow(pow(aa*pow(bb,-1,43)%43,nd,43)*pow(du,-(n-n2),43)%43,14,43))
base={};w=[]
def ins(r):
 r=r[:]
 for j,b in base.items():
  if r[j]:r=[(x-r[j]*0)%3 for x in r] if False else [(x-r[j]*y)%3 for x,y in zip(r,b)]
 for j,v in enumerate(r):
  if v:base[j]=[x*v%3 for x in r];return True
 return False
for A in itertools.product(range(-5,6),repeat=4):
 if not smooth(norm(A),Sbad):continue
 hs=[h2(A)]+[h43(A,a,u,q)for a,q in AA for u,_ in UU]
 if ins(hs):
  w.append((A,norm(A),hs));print('norm symbol',w[-1],flush=True)
 if len(w)==3:break
print('norm rank',len(w));assert len(w)==3
