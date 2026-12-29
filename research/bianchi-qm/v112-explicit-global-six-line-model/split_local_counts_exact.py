"""Exact integer correlation counts for split E0/F0 at local primes.
FFT used for convolution, every coefficient rounded with observed small error;
direct reference verified at q=p and for selected rows.
"""
import sympy as S,numpy as np,json,pathlib,math
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'global_models.json').read_text())
a,b=S.symbols('a b');rr=S.sympify(D['r']);bb=S.sympify(D['beta'])
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def evalmod(expr,A,B,p):
 t=S.Rational(expr.subs({a:A,b:B}));return int(t.p)%p*pow(int(t.q)%p,-1,p)%p
def roots(p,poly):return [x for x in range(p)if poly(x)%p==0]
def target(p):
 ts=[]
 for w in roots(p,lambda w:w*w+19):
  c=[2*(a+b*w)%p for a,b in pairs]
  chi=lambda x:0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
  n=p+1+sum(chi(sum(v*x**i for i,v in enumerate(c)))for x in range(p))+chi(c[-1]);ts.append((p+1-n)//2)
 u,v=ts;t=u*v;e2=p*(u*u+v*v)-2*p*p;return t,e2,t*t-2*e2
class Field:
 def __init__(self,p,k):
  self.p=p;self.k=k;self.q=p**k
  self.d=next(x for x in range(2,p)if pow(x,(p-1)//2,p)==p-1)if k==2 else 0
  self.leg=np.array([0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)],dtype=np.int64)
 def add(self,a,b):p=self.p;return (a%p+b%p)%p+p*((a//p+b//p)%p) if self.k==2 else (a+b)%p
 def sub(self,a,b):p=self.p;return (a%p-b%p)%p+p*((a//p-b//p)%p) if self.k==2 else (a-b)%p
 def mul(self,a,b):
  p=self.p
  if self.k==1:return a*b%p
  x,y=a%p,a//p;u,v=b%p,b//p
  return (x*u+self.d*y*v)%p+p*((x*v+y*u)%p)
 def pw(self,a,n):
  r=1
  while n:
   if n&1:r=self.mul(r,a)
   a=self.mul(a,a);n>>=1
  return r
 def chi(self,a):
  p=self.p
  if self.k==1:return int(self.leg[a])
  x,y=a%p,a//p;return int(self.leg[(x*x-self.d*y*y)%p])
 def primitive(self):
  fac=list(S.factorint(self.q-1))
  for g in range(2,self.q):
   if all(self.pw(g,(self.q-1)//int(d))!=1 for d in fac):return g
 def sequence(self):
  g=self.primitive();out=[1]
  for i in range(self.q-2):out.append(self.mul(out[-1],g))
  assert len(set(out))==self.q-1
  return out
# Exact NTT, modulus 998244353 and primitive root 3.
# Inputs are bounded by 1, each cyclic coefficient by q−1,
# so centered residues uniquely recover exact convolution.
MOD=998244353
def ntt(a,inverse=False):
 n=len(a);assert n&(n-1)==0 and (MOD-1)%n==0
 # vectorized bit reversal
 ind=np.arange(n,dtype=np.int64);rev=np.zeros(n,dtype=np.int64)
 for i in range(n.bit_length()-1):rev=(rev<<1)|(ind&1);ind>>=1
 a=np.asarray(a,dtype=np.int64)[rev].copy()%MOD
 size=2
 while size<=n:
  root=pow(3,(MOD-1)//size,MOD)
  if inverse:root=pow(root,-1,MOD)
  powers=np.empty(size//2,dtype=np.int64);v=1
  for i in range(size//2):powers[i]=v;v=v*root%MOD
  mat=a.reshape(-1,size);u=mat[:,:size//2].copy()
  v=mat[:,size//2:]*powers[None,:]%MOD
  mat[:,:size//2]=(u+v)%MOD;mat[:,size//2:]=(u-v)%MOD
  size*=2
 if inverse:a=a*pow(n,-1,MOD)%MOD
 return a
def cyc_exact(A,C):
 d=len(A);n=1<<((2*d-2).bit_length())
 aa=np.zeros(n,dtype=np.int64);cc=aa.copy();aa[:d]=A;cc[:d]=C
 z=ntt(ntt(aa)*ntt(cc)%MOD,True)
 r=z[:d].copy();r[:d-1]=(r[:d-1]+z[d:2*d-1])%MOD
 r=np.where(r>MOD//2,r-MOD,r)
 assert np.max(np.abs(r))<=d
 return r
def count(p,k,r,beta):
 F=Field(p,k);q=F.q;ex=F.sequence()
 def P1(y):
  z=F.sub(y,beta[0]);return F.sub(F.mul(z,z),r[0]*beta[0]**2%p)
 def P2(x):
  z=F.sub(1,F.mul(beta[1],x));return F.sub(F.mul(z,z),F.mul(r[1]*beta[1]**2%p,F.mul(x,x)))
 def P3(t):
  z=F.sub(t,beta[2]);return F.sub(F.mul(z,z),r[2]*beta[2]**2%p)
 A=np.array([F.chi(P1(y))for y in ex]);B=np.array([F.chi(P2(x))for x in ex]);C=np.array([F.chi(P3(z))for z in ex])
 conv=np.fft.ifft(np.fft.fft(A)*np.fft.fft(C));rounded=np.rint(conv.real).astype(np.int64)
 err=max(np.max(abs(conv.real-rounded)),np.max(abs(conv.imag)))
 assert err<1e-5
 exact=cyc_exact(A,C);assert np.array_equal(rounded,exact)
 aff=int(B@exact)
 # axes of affine chart Z=1, line infinity
 y0=F.chi(P1(0))*int(B.sum())
 x0=F.chi(P3(0))*int(A.sum())
 inf=F.chi(beta[1]**2*(1-r[1])%p)*int(C.sum())
 S0=aff+y0+x0+inf
 if k==1:
  direct=sum(F.chi(P1(y))*F.chi(P2(x))*F.chi(F.sub(F.mul(F.sub(x,F.mul(beta[2],y)),F.sub(x,F.mul(beta[2],y))),F.mul(r[2]*beta[2]**2%p,F.mul(y,y))))for x in range(p)for y in range(p))
  direct+=inf;assert direct==S0
 return S0,err
for p in [137,199]:
 bs=roots(p,lambda x:x**3+172*x-516);aa=roots(p,lambda x:x**3+x*x-14*x+8)
 if not bs or len(aa)!=3:continue
 A=aa[0];A1=(A*A+A-10)*pow(2,-1,p)%p;A2=(8-3*A-A*A)*pow(2,-1,p)%p
 print('target',p,target(p),flush=True)
 for B in bs:
  r=[evalmod(rr,z,B,p)for z in [A,A2,A1]];beta=[evalmod(bb,z,B,p)for z in [A,A2,A1]]
  assert math.prod(beta)%p==5*pow(8,-1,p)%p
  S1,e=count(p,1,r,beta);S2,e2=count(p,2,r,beta)
  n=sum(pow(v,(p-1)//2,p)==1 for v in r)
  # split three r or one square and two nonsquares (C2 paired swaps).
  assert n in [1,3]
  # trace of base NS cancels with resolved nodes; conic differences are + at p².
  t2=S2-2*p*p
  t0,e0,t20=target(p)
  print('b',B,'r',r,'beta',beta,'split pairs',n,'S1',S1,'S2',S2,'t2',t2,'match square?',t2==t20,'axis_sum options',[eps for eps in [-2,0,2]if abs(S1-p*eps)==abs(t0)],'FFT err',e2,flush=True)
