import sympy as S, math, itertools, functools,sys,json
b,x=S.symbols('b x');F=b**3+172*b-516
v=(b*b+8*b+12)/14
from sympy.polys.numberfields import round_two
ZK,dK=round_two(S.Poly(F,b));assert dK==-140524
assert ZK.matrix.to_Matrix()==S.Matrix([[14,0,12],[0,14,8],[0,0,1]]) and ZK.denom==14
# complete multiplication table, independently checked in polynomial quotient
assert S.rem(b*b-(-12-8*b+14*v),F,b)==0
assert S.rem(b*v-(30-16*b+8*v),F,b)==0
assert S.rem(v*v-(48-7*b-6*v),F,b)==0
# gamma=b+v, integral generator good at 7
g=b+v;g2=S.rem(g*g,F,b)
M=S.Matrix([[S.Poly(z,b).nth(i)for z in (1,g,g2)]for i in range(3)])
gc=[M.inv()*S.Matrix([S.Poly(z,b).nth(i)for i in range(3)])for z in (1,b,v)]
GD=S.Poly(S.resultant(F,x-g,b),x);assert S.discriminant(GD)//dK==71**2
assert all(int(z.q)%7 for arr in gc for z in arr)
# Minkowski bound <107 (indeed 106.06)
assert (2*4/(9*math.pi))*math.sqrt(abs(dK))<107
Sbad={2,3,5,7,19,43};primes=list(S.primerange(2,107))
# prime ideals: names (p,f,root in b or gamma or None, ram)
D={}
for p in primes:
 if p==2:D[p]=[(p,1,None,3)]
 elif p==7:D[p]=[(p,1,r,1)for r in (3,4,6)]
 else:
  fs=S.factor_list(S.Poly(F,b, modulus=p))[1]
  assert sum(f.degree()*m for f,m in fs)==3
  D[p]=[(p,f.degree(),int(-f.monic().nth(0))%p if f.degree()==1 else None,m)for f,m in fs]
# class generator list all prime ideals norm<=106 plus S
I=[d for p,ds in D.items()for d in ds if p**d[1]<=106 or p in Sbad]
IDX={d:i for i,d in enumerate(I)};print('disc',dK,'Minkowski generator count',len(I),'S-primes',len([d for d in I if d[0]in Sbad]),flush=True)
print('ideals',I,flush=True)
# modular evaluation of alpha for split prime, solve exact Hensel root
@functools.lru_cache(None)
def lift(p,r,k):
 poly=GD.as_expr() if p==7 else F.subs(b,x)
 coeff=[int(z)for z in S.Poly(poly,x).all_coeffs()]
 def eval(z):
  y=0
  for c in coeff:y=y*z+c
  return y
 d=0
 for j,c in enumerate(coeff[:-1]):d=(d*r+(3-j)*c)%p
 assert d%p
 z=r;m=p
 for j in range(1,k):
  z+=m*(-eval(z)//m*pow(d,-1,p)%p);m*=p
  assert eval(z)%m==0
 return z,m
# if degree1 simple, exact valuation via norm bound n: request lift to n+1
def val_simple(alpha,d,n):
 p,f,r,e=d;assert f==e==1
 z,m=lift(p,r,n+1);A,B,C=alpha
 if p==7:
  coeff=[sum(t*u[i]for t,u in zip(alpha,gc))for i in range(3)]
  w=sum(int(c.p)*pow(int(c.q),-1,m)%m*z**i for i,c in enumerate(coeff))%m
 else:
  w=(A+B*z+C*((z*z+8*z+12)*pow(14,-1,m)%m))%m
 assert w!=0,(alpha,d,n)
 v=0
 while w%p==0:w//=p;v+=1
 assert v<=n
 return v
def norm(alpha):
 A,B,C=alpha
 u=-12*B+30*C;v=A-8*B-16*C;w=14*B+8*C
 r=30*B+48*C;s=-16*B-7*C;t=A+8*B-6*C
 return A*(v*t-s*w)-u*(B*t-s*C)+r*(B*w-v*C)
# valuation exponents from total norm and simple roots
def valuations(alpha,p,n):
 ds=D[p];vs={}
 other=[]
 for d in ds:
  if d[1]==d[3]==1:vs[d]=val_simple(alpha,d,n)
  else:other.append(d)
 rem=n-sum(d[1]*z for d,z in vs.items())
 if other:
  assert len(other)==1
  d=other[0];assert rem%d[1]==0 and rem>=0
  vs[d]=rem//d[1]
 else:assert rem==0
 return vs
def bits(alpha,nn=None):
 nn=abs(norm(alpha))if nn is None else abs(nn)
 if not nn:return None
 fac=[]
 for p in primes:
  if p*p>nn:break
  k=0
  while nn%p==0:nn//=p;k+=1
  if k:fac.append((p,k))
 if nn>1:
  if nn not in D:return None
  fac.append((nn,1))
 bit=0
 for p,k in fac:
  for d,v in valuations(alpha,p,k).items():
   if v%2:
    if d not in IDX:return None
    bit^=1<<IDX[d]
 return bit
from pathlib import Path
root=json.loads((Path(__file__).resolve().parent/'sunit_certificate.json').read_text())
# independent relation parity and rank; no shared root script
def ins(v,basis):
 while v:
  k=v.bit_length()-1
  if k in basis:v^=basis[k]
  else:basis[k]=v;return True
 return False
rel={}
for d in I:
 if d[0] in Sbad:ins(1<<IDX[d],rel)
for alpha,Nv,reported in root['class_relations']:
 assert norm(alpha)==Nv
 v=bits(alpha,Nv);assert v is not None
 assert ins(v,rel)
 # report underlying p-factor-degree and valuation directly (alternative prime basis)
 print('verified relation',alpha,Nv,hex(v),flush=True)
assert len(rel)==len(I)==29
print('independent quotient class rank',len(rel),len(I),flush=True)
# Independent S-unit norm, residue bit-rows and rank.
bs=[];basis={}
for a,Nv,mask in root['Sunit_witnesses']:
 assert norm(a)==Nv
 n=abs(Nv)
 for p in Sbad:
  while n%p==0:n//=p
 assert n==1
 u=0
 for i,(p,r,zero) in enumerate(root['places']):
  assert (r**3+172*r-516)%p==0 and p%3==1 and pow(-19%p,(p-1)//2,p)==1
  k=(r*r+8*r+12)*pow(14,-1,p)%p
  y=(a[0]+a[1]*r+a[2]*k)%p;assert y
  q=pow(y,(p-1)//2,p);assert q in (1,p-1)
  if q==p-1:u|=1<<i
 assert u==int(mask,16)
 assert ins(u,basis)
 print('verified evaluation',a,Nv,hex(u),flush=True)
assert len(basis)==10
# direct target C4 field residue parity using distinct quartic factors
for p,r,zero in root['places']:
 fs=S.factor_list(S.Poly(x**4-30*x*x-3,x,modulus=p))[1]
 ds=sorted(f.degree() for f,m in fs for _ in range(m))
 assert ds==([2,2]if zero else [1,1,1,1])
print('independent evaluations rank',len(basis),'all',len(root['places']),'quartic tests passed',flush=True)
