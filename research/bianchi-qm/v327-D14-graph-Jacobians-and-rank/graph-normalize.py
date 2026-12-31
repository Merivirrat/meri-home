"""Count smooth normalization points on the two graph curves over small finite fields.
Finite morphism to h-line. Explicit tangent-cone blowups at singular plane points.
Stdlib only. Run with p and monic irreducible modulus specified in database."""
from math import comb
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys,json,subprocess,os
p=int(sys.argv[1]); n=int(sys.argv[2]);q=p**n
pol={(3,2):[1,0,1],(3,3):[1,2,0,1],(11,2):[1,0,1],(11,3):[4,1,0,1],(13,2):[2,0,1],(13,3):[2,0,0,1],(17,2):[3,0,1],(17,3):[1,3,0,1]}.get((p,n),[0,1])
if len(pol)!=n+1 or (p,n)==(17,3):
 # Find a monic irreducible quadratic/cubic by the no-root criterion.
 assert n in (2,3)
 pol=next([*co,1] for co in product(range(p),repeat=n) if co[0] and all((sum(c*(v**i) for i,c in enumerate(co))+v**n)%p for v in range(p)))
assert len(pol)==n+1
def digs(v):
 a=[]
 for i in range(n):v,b=divmod(v,p);a.append(b)
 return a
def enc(v):return sum(b%p*p**i for i,b in enumerate(v))
D=list(map(digs,range(q)))
def am(a,b):return enc([u+v for u,v in zip(D[a],D[b])])
def mm(a,b):
 d=[0]*(2*n-1)
 for i,u in enumerate(D[a]):
  for j,v in enumerate(D[b]):d[i+j]+=u*v
 for i in range(2*n-2,n-1,-1):
  for j in range(n):d[i-n+j]-=d[i]*pol[j]
 return enc(d[:n])
# bounded memory for p^3; finite-field multiplication uses log table
ze=0
def factors(k):
 v=[];j=2
 while j*j<=k:
  if k%j==0:
   v.append(j)
   while k%j==0:k//=j
  j+=1
 if k>1:v.append(k)
 return v
def pow0(a,i):
 z=1
 while i:
  if i&1:z=mm(z,a)
  a=mm(a,a);i>>=1
 return z
g=next(a for a in range(2,q) if all(pow0(a,(q-1)//l)!=1 for l in factors(q-1)))
ep=[1]
for i in range(1,q-1):ep.append(mm(ep[-1],g))
assert len(set(ep))==q-1 and 0 not in ep and mm(ep[-1],g)==1
ll=[0]*q
for i,v in enumerate(ep):ll[v]=i
ep*=2
# Zech logarithm addition for general fields; performance for bounded q
plus=[am(1,ep[i]) for i in range(q-1)]
def mul(a,b):return ep[ll[a]+ll[b]] if a and b else 0
def add(a,b):
 if a==0:return b
 if b==0:return a
 return mul(a,plus[(ll[b]-ll[a])%(q-1)])
if n==1:
 def add(a,b):return (a+b)%p
 def mul(a,b):return a*b%p
@lru_cache(None)
def sh(i,v):
 if not v:return ((i,1),)
 w=1; out=[]
 for j in range(i,-1,-1):
  c=comb(i,j)%p
  if c:out.append((j,mul(c,w)))
  w=mul(w,v)
 return tuple(out)
def shift(F,v,k): # variable index k
 if v==0:return F
 ans={}
 for ij,c in F.items():
  for j,cc in sh(ij[k],v):
   key=(j,ij[1]) if k==0 else (ij[0],j)
   ans[key]=add(ans.get(key,0),mul(c,cc))
 return {u:v for u,v in ans.items() if v}
def hor(f,z):
 a=0
 for c in f[::-1]:a=add(mul(a,z),c)
 return a
def roots(f):return [a for a in range(q) if not hor(f,a)]
def bydeg(m,pairs):
 v=[0]*(m+1)
 for i,c in pairs:v[i]=c
 return v
stats=[0,0]; hist={}
def rec(F,depth=0):
 assert F and (0,0) not in F and depth<65
 m=min(i+j for i,j in F)
 if m==1:return 1
 stats[0]+=1;stats[1]=max(stats[1],depth);hist[m]=hist.get(m,0)+1
 T=bydeg(m,((j,c) for (i,j),c in F.items() if i+j==m))
 H={(i+j-m,j):c for (i,j),c in F.items()}
 tot=sum(rec(shift(H,t,1),depth+1) for t in roots(T))
 if not T[m]:tot+=rec({(i,i+j-m):c for (i,j),c in F.items()},depth+1)
 return tot
P=json.loads((Path(__file__).resolve().parent/"graph-equations.json").read_text())
GPALL=None
if "--gp" in sys.argv:
 co=[[[(c%p) for c in rr] for rr in parity] for parity in P]
 code="C="+str(co)+";p="+str(p)+";n="+str(n)+";q="+str(q)+";pol="+str(pol)+";\n"+r"""
i2z(i)=sum(k=0,n-1,((i\(p^k))%p)*u^k)*u^0;
z2i(z)=sum(k=0,n-1,lift(polcoef(z.pol,k,v))*p^k);
u=ffgen(Mod(1,p)*Polrev(pol,v));for(e=1,2,pp=C[e];Z=vector(61,i,Polrev(pp[i],z));for(h=0,q-1,H=i2z(h);ff=Pol(vector(61,i,subst(Z[i],z,H)*u^0),x);D=deriv(ff,x);L=polrootsmod(ff,u);b=select(z->subst(D,x,z)==0,L);print(e-1," ",h," ",#L," ",Vec(vector(#b,j,z2i(b[j]))))));
"""
 r=subprocess.run([os.getenv("GP","tools-pari/installed/usr/bin/gp"),"-fq"],input=code,text=True,capture_output=True)
 assert not r.stderr,r.stderr
 GPALL=[{},{}]
 for l in r.stdout.splitlines():
  i,h,count,aa=l.split(" ",3);GPALL[int(i)][int(h)]=(int(count),json.loads(aa))
 assert all(len(tab)==q for tab in GPALL)
for ei,coeffs in enumerate(P):
 f={(i,60-n):c%p for n,r in enumerate(coeffs) for i,c in enumerate(r) if c%p}
 # h=infinity, use v=1/h and u=v*S (integral generator); all infinity lies at u=0.
 fi={(60-i-j,j):c for (i,j),c in f.items()}
 assert min(i for i,j in fi)==0 and [(i,j) for i,j in fi if i==0]==[(0,60)]
 inf=rec(fi);N=inf
 for h in range(q):
  if GPALL is None:
   f0=bydeg(60,[(60-j,hor([c%p for c in r],h)) for j,r in enumerate(coeffs)])
   der=[mul(j%p,f0[j]) for j in range(1,len(f0))]
   L=roots(f0);bad=[z for z in L if not hor(der,z)];ct=len(L)
  else:ct,bad=GPALL[ei][h]
  N+=ct-len(bad)
  if bad:
   v=shift(f,h,0)
   N+=sum(rec(shift(v,z,1)) for z in bad)
 print("p,n,parity,N,infinity",p,n,["+", "-"][ei],N,inf,"singular-deep",*stats,flush=True)
