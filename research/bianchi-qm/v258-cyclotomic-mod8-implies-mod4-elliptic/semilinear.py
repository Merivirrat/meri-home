from fractions import Fraction as F
from itertools import product,permutations
from collections import deque
# field Q(z), z^4=-1, elements represented exactly as 4 rational coordinates.
class L(tuple):
 def __new__(cls,x=0):
  if isinstance(x,(tuple,list)):return tuple.__new__(cls,tuple(map(F,x)))
  return tuple.__new__(cls,(F(x),F(0),F(0),F(0)))
 def __add__(self,b):return L([x+y for x,y in zip(self,L(b))])
 __radd__=__add__
 def __neg__(self):return L([-x for x in self])
 def __sub__(self,b):return self+-L(b)
 def __rsub__(self,b):return L(b)+-self
 def __mul__(self,b):
  b=L(b);r=[F(0)]*4
  for i,x in enumerate(self):
   for j,y in enumerate(b):r[(i+j)%4]+=x*y*(-1 if i+j>=4 else 1)
  return L(r)
 __rmul__=__mul__
 def __truediv__(self,b):
  assert isinstance(b,(int,F))
  return L([x/F(b) for x in self])
 def __pow__(self,k):
  if k<0:
   assert self==z
   k%=8
  r=L(1)
  for _ in range(k):r=r*self
  return r
 def gal(self,d):
  return sum((v*z**(d*j) for j,v in enumerate(self)),L(0))
z=L((0,1,0,0));i=z**2
assert z**4==L(-1) and z**8==L(1)
I=(1,0,0,1)
def mul(a,b,n=None):
 c=(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
 return tuple(x%n for x in c) if n else c
def det(a,n=None):
 d=a[0]*a[3]-a[1]*a[2]
 return d%n if n else d
def inv(a,n):
 d=pow(det(a,n),-1,n)
 return tuple(x*d%n for x in (a[3],-a[1],-a[2],a[0]))
def power(a,k,n=None):
 r=tuple(L(x) for x in I) if n is None else I
 for _ in range(k):r=mul(r,a,n)
 return r
def galmat(a,d):return tuple(x.gal(d) for x in a)
H=tuple(x*(z-z**3)/2 for x in (1,1,1,-1))
U=(z**5,L(0),L(0),z**7)
assert mul(H,H)==tuple(L(x) for x in I)
S=(0,7,1,0);T=(1,1,0,1)
G={I:tuple(L(x) for x in I)}
todo=deque([I]);checks=0
while todo:
 a=todo.popleft()
 for g,M in [(S,H),(T,U)]:
  b=mul(a,g,8);N=mul(G[a],M)
  if b not in G:G[b]=N;todo.append(b)
  else:assert G[b]==N,(a,g,b)
  checks+=1
assert len(G)==384 and len(set(G.values()))==48 and checks==768
print("PASS exact cyclotomic field homomorphism SL2(Z/8): 384 elements, 768 generator edges, image 48",flush=True)
for d in (1,3,5,7):
 c=G[(d,0,0,d)]
 assert c==tuple(L(x*(1 if d in (1,7) else -1)) for x in I)
 assert galmat(H,d)==mul(c,H)
 assert galmat(U,d)==power(U,d)
 D=(1,0,0,d)
 for g,A in G.items():assert G[mul(mul(D,g,8),D,8)]==galmat(A,d)
print("PASS exact semilinear extension to GL2(Z/8), all 1536 conjugation identities",flush=True)
# Independently construct S4 quotient via affine action on the Cartan quotient.
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
C={(0,0,0,0),I,(0,1,1,1),(1,1,1,0)}
def redv(x):return min(xor(x,y) for y in C)
V=sorted({redv(v) for v in product(range(2),repeat=4)})
r=(0,3,1,3);s=(0,1,1,0)
sec={}
for a in range(3):
 for b in range(2):
  g=mul(power(r,a,4),power(s,b,4),4);sec[tuple(x%2 for x in g)]=g
def phi(g):
 g=tuple(x%4 for x in g);h=tuple(x%2 for x in g)
 u=mul(g,inv(sec[h],4),4)
 X=redv(tuple(((x-y)//2)%2 for x,y in zip(u,I)))
 return tuple(V.index(redv(xor(X,mul(mul(h,v,2),inv(h,2),2)))) for v in V)
# Trace-zero orthogonal coordinates on split quartic algebra: Hadamard columns.
B=[(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]
def sign(p):return (-1)**sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))
def rotation(p):
 # push forward four coordinates along permutation, then multiply sign (projectively invisible).
 invp=[p.index(j) for j in range(4)]
 return tuple(tuple(sign(p)*sum(B[j][k]*B[l][invp[k]] for k in range(4))//4 for l in range(3)) for j in range(3))
def mm3(a,b):return tuple(tuple(sum(a[j][k]*b[k][l] for k in range(3)) for l in range(3)) for j in range(3))
def transpose(a):return tuple(zip(*a))
def invL(g):# determinant ±1 for images, use simple adjugate
 d=det(g)
 assert d==L(1) or d==L(-1)
 u=1 if d==L(1) else -1
 return tuple(x*u for x in (g[3],-g[1],-g[2],g[0]))
P=[(L(0),L(1),L(1),L(0)), (L(0),-i,i,L(0)), (L(1),L(0),L(0),L(-1))]
def rotSpin(g):
 h=invL(g);Q=[mul(mul(g,p),h) for p in P]
 # extract coefficients in Pauli coordinates
 coords=[]
 for a,b,c,d in Q:
  assert d==-a
  coords.append(((b+c)/2,(c-b)*(-i)/2,a))
 for col in coords:
  assert all(x in [L(-1),L(0),L(1)] for x in col)
 return tuple(tuple(int(coords[k][j][0]) for k in range(3)) for j in range(3))
RS,RT=rotSpin(H),rotSpin(U)
# Align the arbitrary ordering of the four affine quotient letters to Pauli coordinates.
fits=[]
for p in permutations(range(3)):
 for ss in product((-1,1),repeat=3):
  B3=tuple(tuple(ss[j] if k==p[j] else 0 for k in range(3)) for j in range(3))
  if mm3(mm3(B3,rotation(phi(S))),transpose(B3))==RS and mm3(mm3(B3,rotation(phi(T))),transpose(B3))==RT:fits.append(B3)
assert fits
Align=fits[0]
def aligned(g):return mm3(mm3(Align,rotation(phi(g))),transpose(Align))
for g,M in G.items():assert aligned(g)==rotSpin(M)
print("PASS exact labeled projective identification on SL2, alignment",Align,flush=True)
Y=(( -1,0,0),(0,1,0),(0,0,-1));Id3=((1,0,0),(0,1,0),(0,0,1))
for d in (1,3,5,7):
 D=(1,0,0,d)
 assert aligned(D)==(Id3 if d%4==1 else Y)
print("PASS all determinant-section actions compensate cyclotomic action on i; full conic descent",flush=True)
