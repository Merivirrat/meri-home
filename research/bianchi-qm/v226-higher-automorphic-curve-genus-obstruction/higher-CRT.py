from math import gcd
from itertools import combinations
from functools import lru_cache
from sympy import primerange
from sympy.ntheory.modular import crt
@lru_cache(None)
def leg(p):
 arr=[-1]*p;arr[0]=0
 for t in range(1,p):arr[t*t%p]=1
 return arr
def trace(p,A,B):
 if (4*A**3+27*B**2)%p==0:return None
 ch=leg(p)
 return -sum(ch[(x*x*x+A*x+B)%p] for x in range(p))
def finite(p,t):
 for A in range(p):
  for B in range(p):
   if trace(p,A,B)==t:return A,B
 raise Exception((p,t))
def primitive_root_m(m,p):
 for r in range(2,p):
  if pow(r,m,p)==1 and all(pow(r,k,p)!=1 for k in range(1,m) if gcd(k,m)==k):return r
 raise Exception((m,p))
def interpolate(xs,ys,p):
 # exact finite-field Lagrange interpolation
 d=len(xs);co=[0]*d
 for i,x in enumerate(xs):
  poly=[1];den=1
  for j,z in enumerate(xs):
   if i==j:continue
   nxt=[0]*(len(poly)+1)
   for k,v in enumerate(poly):
    nxt[k]=(nxt[k]-z*v)%p;nxt[k+1]=(nxt[k+1]+v)%p
   poly=nxt;den=(den*(x-z))%p
  t=ys[i]*pow(den,-1,p)%p
  co=[(a+t*b)%p for a,b in zip(co,poly)]
 assert all(sum(t*pow(x,j,p) for j,t in enumerate(co))%p==y for x,y in zip(xs,ys))
 return co
def evalmod(co,r,p):return sum((a%p)*pow(r,j,p) for j,a in enumerate(co))%p
def main(m):
 exps=[i for i in range(1,m) if gcd(i,m)==1];d=len(exps)
 nbits=(d-1).bit_length()
 codes=[]
 for k in range(d):
  b=[(k>>i)&1 for i in range(nbits)];codes.append(b+[sum(b)%2])
 assert all(sum(a!=b for a,b in zip(c,e))>=2 for c,e in combinations(codes,2))
 split=[p for p in primerange(17,10000) if p%m==1]
 ps=split[:nbits+1];modp,modq=[p for p in split if p not in ps and p%5==1][:2]
 ps+= [modp,modq]
 a0=7 if modp%25==1 else 2
 assert (modp+1-a0)%5==0 and (modp+1-a0)%25!=0 and (a0*a0-4*modp)%5==0
 print('m,d,exponents,codes',m,d,exps,codes)
 print('separation primes',ps[:-2],'modularity primes',modp,modq)
 vals={};coeffs={}
 for i,p in enumerate(ps):
  r=primitive_root_m(m,p);xs=[pow(r,e,p) for e in exps]
  if i<nbits+1:ts=[c[i] for c in codes]
  elif p==modp:ts=[a0]*d
  else:ts=[1]*d
  pairs=[finite(p,t) for t in ts]
  coeffs[p]=[interpolate(xs,[pair[j] for pair in pairs],p) for j in (0,1)]
  vals[p]=(xs,ts)
  print('local',p,'roots',xs,'models',pairs,'traces',ts)
 M=1
 for p in ps:M*=p
 ans=[]
 for k in (0,1):
  co=[]
  for j in range(d):
   v=int(crt(ps,[coeffs[p][k][j] for p in ps])[0]);co.append(v if 2*v<=M else v-M)
  ans.append(co)
 if not any(ans[0]):ans[0][0]=M
 # E_n: y²=x³+A x+B+nM; A fixed nonzero
 print('family A ascending',ans[0],'B ascending',ans[1],'B slope',M)
 for p,(xs,ts) in vals.items():
  assert [trace(p,evalmod(ans[0],r,p),evalmod(ans[1],r,p)) for r in xs]==ts
 assert (modq%5==1) and (1-4*modq)%5==2
 print('PASS')
for m in (8,7):main(m)
