import itertools
from random import Random
# Ad^0 basis e,h,f
def mul(A,B,p=7):
 return [[sum(A[i][k]*B[k][j] for k in range(2))%p for j in range(2)] for i in range(2)]
def inv(A,p=7):
 a,b=A[0];c,d=A[1];m=pow((a*d-b*c)%p,-1,p);return [[d*m%p,-b*m%p],[-c*m%p,a*m%p]]
def conj(A,B,p=7):return mul(mul(A,B,p),inv(A,p),p)
E=[[0,1],[0,0]];H=[[1,0],[0,6]];F=[[0,0],[1,0]];U=[[1,1],[0,1]]
def coords(A):assert (A[0][0]+A[1][1])%7==0;return [A[0][1],A[0][0],A[1][0]]
print('Ad U basis columns',[coords(conj(U,X)) for X in (E,H,F)])
assert coords(conj(U,F))==[6,1,1]
# result coker(u-1) lower root; t=diag(2,4), action a^-4
T=[[2,0],[0,4]];print('normalizer on root',coords(conj(T,F))[2], 'H1 weight',pow(2,-4,7))
assert pow(2,-4,7)!=1
# brute trace / 7 and discriminant / 7 over mod49 all lifts (for all signs and B)
for sign in (1,-1):
 for B in range(1,7):
  for a,b,c,d in itertools.product(range(7),repeat=4):
   A=sign+7*a;D=sign+7*d;C=7*c;Q=sign*B+7*b
   delta=(A+D)**2-4*(A*D-Q*C)
   assert delta%7==0
   assert (delta//7)*pow(4*B,-1,7)%7==(sign*c)%7
# cocycle lambda equivariance for all mod7 matrices fixing ±e
for eps,B,d in itertools.product((1,6),range(7),range(1,7)):
 M=[[eps,B],[0,d]];det=eps*d%7
 for a,b,c in itertools.product(range(7),repeat=3):
  Z=[[a,b],[c,-a%7]]
  assert conj(M,Z)[1][0]==det*c%7
print('All 28812 mod49 discriminant lifts and 28812 Ad-matrix identities passed')
