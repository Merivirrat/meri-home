from itertools import product
from math import prod
A={5:3,7:0,17:6,19:3,29:2,41:9,43:6,47:6,59:6,61:12,67:14,71:7,73:6}
def tr(p,j):
 k=j*pow((1728-j)%p,-1,p)%p
 a=3*k%p;b=2*k%p
 return -sum(0 if (x*x*x+a*x+b)%p==0 else 1 if pow((x*x*x+a*x+b)%p,(p-1)//2,p)==1 else -1 for x in range(p))
S={2:[1]}
for p,t in A.items():
 S[p]=[j for j in range(p) if j in (0,1728%p) or tr(p,j)**2==t*t]
 print(p,S[p])
# use first six, not all, once modulus large enough. Enumerate CRT residues adaptively.
B=10**10;denoms=[3**k for k in range(0,14)]
for d in denoms:
 P=1;R=[0]
 for p in sorted(S,key=lambda p:len(S[p])/p):
  H=[j*d%p for j in S[p]]
  if P>2*B:
   R=[r for r in R if r%p in H or (r-P)%p in H]
   continue
  inv=pow(P,-1,p)
  R=[r+P*((b-r)*inv%p) for r in R for b in H]
  P*=p
  R=[r for r in R if r<=B or P-r<=B]
 # final exact check (representatives within ±B)
 out=[]
 for r in R:
  for a in [r,r-P]:
   if abs(a)<=B and (d==1 or a%3) and all(a%p*pow(d,-1,p)%p in S[p] for p in S):out.append(a)
 print('denom',d,'candidates',len(out),sorted(set(out))[:70])
