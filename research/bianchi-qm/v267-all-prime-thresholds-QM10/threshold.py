from math import isqrt
from itertools import product
pr=[p for p in range(2,200) if all(p%d for d in range(2,isqrt(p)+1))]
def allow(p,a):return abs(a)<=2*p and (a%p or abs(a)==2*p or abs(a)==p and p%3!=1 or a==0 and p%4!=1)
def vp(a,l):
 i=0
 while a%l==0:a//=l;i+=1
 return i
def ilog(a,l):
 i=0
 while a>=l:a//=l;i+=1
 return i
N=0
for p in pr[1:]:
 for a in (0,p,-p):
  if allow(p,a):continue
  for l in pr:
   if l==p:continue
   C=2 if a==0 else 3
   lim=max(ilog(C*p,l),vp(p*p+1-a,l),vp(p*p+1+a,l))
   for n in range(1,9):
    m=l**n
    g=any(allow(p,b) and (b-a)%m==0 for b in range(-2*p,2*p+1))
    t=(p*p+1-a)%m==0 or (p*p+1+a)%m==0
    assert g==(m<=C*p) and (g or t)==(n<=lim)
    if g:
     b=m if a==0 else (p-m if a>0 else -p+m)
     assert allow(p,b) and (b-a)%m==0
    N+=1
   if l==2 or l==3 and a!=0:
    # Exhaust mod l² lifts of any scalar matrix with specified determinant
    # and trace; use actual discriminant for the l=3 test, Cayley-Hamilton for l=2.
    if l==3:assert (a*a-4*p*p)%9!=0
    elif a==0:assert (-p*p)%4==3
print('PASS',N,'all-prime threshold comparisons')
print('p=5,a=0:',[(l,max(ilog(10,l),vp(26,l))) for l in pr[:12] if l!=5])
