from itertools import product
from common import gen
from common import v
def mul(A,B,m=None):
 a,b=A;c,d=B
 z=(a*c-b*d,a*d+b*c+b*d)
 return tuple(k%m for k in z) if m else z
def add(A,B,m):return tuple((a+b)%m for a,b in zip(A,B))
def conj(A):a,b=A;return a+b,-b
def norm(A):a,b=A;return a*a+a*b+b*b
def inv(A,m):return tuple(k*pow(norm(A),-1,m)%m for k in conj(A))
def power(A,n,m):
 R=(1,0)
 for _ in range(n):R=mul(R,A,m)
 return R
def norm1(A,m):return mul(A,inv(conj(A),m),m)
def normalize(A,p):
 k=v(norm(A),p)
 a,b=A
 if p==2:
  assert k%2==0
  z=2**(k//2);assert a%z==b%z==0
  return (a//z,b//z),k
 for _ in range(k):
  assert (a+2*b)%3==(-2*a-b)%3==0
  a,b=(a+2*b)//3,(-2*a-b)//3
 return (a,b),k
def cls(A,p):
 m=2 if p==2 else 9
 C={power(B,3,m) for B in product(range(m),repeat=2) if norm(B)%p}
 return min(mul(A,B,m) for B in C)
def enum(p):
 m=2 if p==2 else 9
 N=p**(3 if p==2 else 5)
 im=set()
 for a,b in [(t,1) for t in range(N)]+[(1,t) for t in range(0,N,p)]:
  A,va=normalize((a-2*b,6*b),p)
  B,vb=normalize((3*a-4*b,6*b),p)
  if (va-vb)%3:continue
  if p==3:
   # norm of pi=3, so compare unit norms mod9
   if norm(A)*pow(norm(B),-1,9)%9 not in (1,8):continue
  im.add((cls(norm1(A,m),p),cls(norm1(B,m),p)))
 return im
V=[(1,1,0,2,2,0),(1,1,2,1,2,2),(2,0,0,0,0,0),(2,0,2,2,0,2)]
for p in (2,3):
 m=2 if p==2 else 9;im=enum(p)
 e7,e31=(norm1(gen[q],m) for q in [7,31])
 def cv(j,e,f):return cls(mul(power((0,1),j,m),mul(power(e7,e,m),power(e31,f,m),m),m),p)
 print(p,'im',im)
 V=[T for T in V if (cv(*T[:3]),cv(*T[3:])) in im]
 print('remain',V)
