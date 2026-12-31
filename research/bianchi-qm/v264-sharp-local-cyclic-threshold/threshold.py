from itertools import product
from math import isqrt
primes=[p for p in range(3,200,2) if all(p%d for d in range(2,isqrt(p)+1))]
def allowed(p,a):return abs(a)<=2*p and (a%p!=0 or abs(a)==2*p or abs(a)==p and p%3!=1 or a==0 and p%4!=1)
def matmul(A,B,m):return [[sum(A[i][k]*B[k][j] for k in range(2))%m for j in range(2)] for i in range(2)]
def det(A,m):return (A[0][0]*A[1][1]-A[0][1]*A[1][0])%m
N=0; high=0; low=0
for p in primes:
 for t in (0,p,-p):
  if allowed(p,t):continue
  # Exhaust all residual matrices, and in trace-zero case all compatible mod4 lifts.
  for ent in product(range(4),repeat=4):
   A=[list(ent[:2]),list(ent[2:])]
   if det(A,4)!=p*p%4 or (A[0][0]+A[1][1])%4!=t%4:continue
   if t==0:assert [[x%2 for x in row] for row in A]!=[[1,0],[0,1]]
   else:assert (A[0][0]+A[1][1])%2==1
  for n in range(1,13):
   m=2**n; assert any(allowed(p,a) and (a-t)%m==0 for a in range(-2*p,2*p+1))==(m<=(2*p if t==0 else 3*p))
   if m<=(2*p if t==0 else 3*p):
    a=m if t==0 else (p-m if t>0 else -p+m)
    assert allowed(p,a) and [[0,-p*p%m],[1,a%m]]==[[0,-p*p%m],[1,t%m]];low+=1
   else:high+=1
   N+=1
print('PASS',N,'finite trace/companion comparisons,',low,'positive,',high,'excluded')
