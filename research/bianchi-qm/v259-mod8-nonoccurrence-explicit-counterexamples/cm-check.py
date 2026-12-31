from math import isqrt
p=41;j=-960**3;k=j*pow((1728-j)%p,-1,p)%p
A=3*k%p; B=2*k%p
def ap(A,B):
 return -sum((lambda x: -1 if x==p-1 else x)(pow((x**3+A*x+B)%p,20,p)) for x in range(p))
assert (A,B,ap(A,B))==(20,27,11)
assert (27*B**2+4*A**3)%p and ap(9*A,27*B)==-11
b,c,d=-1,-17,38
disc=b*b*c*c-4*c**3-4*b**3*d-27*d*d+18*b*c*d
def h(x):return x**3+b*x*x+c*x+d
assert disc==-43*13**2
assert not any(h(x)==0 for x in range(-38,39) if x and 38%abs(x)==0)
assert [x for x in range(41) if h(x)%41==0]==[9,13,20]
def mul(a,b,n):return ((a[0]*b[0]-a[1]*b[1])%n,(a[1]*b[0]+a[0]*b[1]-a[1]*b[1])%n)
def pw(x,k,n):
 v=(1,0)
 while k:
  if k%2:v=mul(v,x,n)
  x=mul(x,x,n);k//=2
 return v
from itertools import product
def add(x,y,n):return tuple((u+v)%n for u,v in zip(x,y))
for m in [8,16,32,64]:
 es=[x for x in product(range(m),repeat=2) if add(add(pw(x,2,m),(11*x[0],11*x[1]),m),(41,0),m)==(0,0)]
 assert len(es)==2
 ots={tuple(t%2 for t in x):x for x in [(1,0),(0,1),(m-1,m-1)]}
 for x in es:
  v=mul(x,pw(ots[tuple(t%2 for t in x)],2,m),m)
  assert tuple(t%8 for t in v)==(3,0)
 print('mod',m,'two CM Frobenius roots',es,'principal-unit parts',[mul(x,pw(ots[tuple(t%2 for t in x)],2,m),m) for x in es])
assert [(a,41-3*a+9) for a in range(-isqrt(4*41),isqrt(4*41)+1) if a%8==6]==[(-10,80),(-2,56),(6,32)]
print('PASS exact CM reduction, cubic disc and splitting, scalar 3 mod 8, no admissible elliptic trace.')
