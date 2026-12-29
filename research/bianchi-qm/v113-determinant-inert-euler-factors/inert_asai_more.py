"""Exact comparison at degree-one F0 primes inert in K, including p13³."""
import sympy as S, numpy as np, pathlib,json,itertools
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'global_models.json').read_text());a,b,U,V,W=S.symbols('a b U V W')
F=S.Poly(S.sympify(D['model_minus']),U,V,W)
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def mod(c,p):
 c=S.Rational(c);return int(c.p)%p*pow(int(c.q)%p,-1,p)%p
class Field:
 def __init__(self,p,k):
  self.p=p;self.k=k;self.q=p**k
  if k==2:self.modp=[-next(d for d in range(2,p)if pow(d,(p-1)//2,p)==p-1),0,1]
  elif k==3:
   R=[8,-14,1,1]
   if any(sum(R[i]*r**i for i in range(4))%p==0 for r in range(p)):
    R=next([bb,aa,0,1]for aa in range(p)for bb in range(1,p)if all((r**3+aa*r+bb)%p for r in range(p)))
   self.modp=R
  else:self.modp=[0,1]
  self.leg=[0]+[1 if pow(x,(p-1)//2,p)==1 else -1 for x in range(1,p)]
 def dec(self,a):
  A=[];p=self.p
  for i in range(self.k):A.append(a%p);a//=p
  return A
 def enc(self,v):return sum((x%self.p)*self.p**i for i,x in enumerate(v))
 def add(self,a,b):return self.enc([x+y for x,y in zip(self.dec(a),self.dec(b))])
 def neg(self,a):return self.enc([-x for x in self.dec(a)])
 def sub(self,a,b):return self.add(a,self.neg(b))
 def mul(self,a,b):
  p=self.p
  if self.k==1:return a*b%p
  A=self.dec(a);B=self.dec(b);c=[0]*(2*self.k-1)
  for i,x in enumerate(A):
   for j,y in enumerate(B):c[i+j]+=x*y
  for i in range(len(c)-1,self.k-1,-1):
   for j in range(self.k):c[i-self.k+j]-=c[i]*self.modp[j]
  return self.enc(c[:self.k])
 def pw(self,a,n):
  r=1
  while n:
   if n&1:r=self.mul(r,a)
   a=self.mul(a,a);n>>=1
  return r
 def chi(self,a):
  if a==0:return 0
  t=self.pw(a,(self.q-1)//2);assert t in [1,self.p-1];return 1 if t==1 else -1
 def ev(self,coef,x):
  v=0
  for c in coef[::-1]:v=self.add(self.mul(v,x),c)
  return v
def local_a(p):
 f=Field(p,2);w=next(x for x in range(p,f.q)if f.mul(x,x)==(-19)%p)
 co=[f.mul(2,f.add(i%p,f.mul(j%p,w)))for i,j in pairs]
 chi=[f.chi(x)for x in range(f.q)]
 n=f.q+1+sum(chi[f.ev(co,x)]for x in range(f.q))+chi[co[-1]]
 assert (f.q+1-n)%2==0
 return (f.q+1-n)//2
def count(p,k,B):
 f=Field(p,k);q=f.q
 coef=[[mod(F.coeff_monomial(U**i*V**j*W**(6-i-j)).subs(b,B),p)for j in range(7-i)]for i in range(7)]
 # direct char sums via eval in finite field; small p only.
 chi=[f.chi(x)for x in range(q)]
 out=0
 for y in range(q):
  c=[f.ev(coef[i],y)for i in range(7)]
  out+=sum(chi[f.ev(c,x)]for x in range(q))
 c=[coef[i][-1]for i in range(7)]
 out+=sum(chi[f.ev(c,x)]for x in range(q))+chi[coef[6][0]]
 return out
# p=13 and p=29 direct q^2 (latter optional)
for p,B in [(13,12)]:
 a0=local_a(p);s=count(p,1,B);s2=count(p,2,B)
 t=s-2*p;t2=s2-2*p*p
 print('p',p,'a_p2',a0,'untwisted t',t,'t2',t2,'target W t2',a0*a0,'e2',(t*t-t2)//2,flush=True)
# Count split triangle over F_(13^3) exactly by cyclic convolution with integer NTT.
MOD=998244353
def ntt(v,inverse=False):
 n=len(v);j=np.arange(n,dtype=np.int64);rev=np.zeros(n,dtype=np.int64)
 for _ in range(n.bit_length()-1):rev=(rev<<1)|(j&1);j>>=1
 v=np.asarray(v,dtype=np.int64)[rev].copy()%MOD;size=2
 while size<=n:
  root=pow(3,(MOD-1)//size,MOD);root=pow(root,-1,MOD)if inverse else root
  powers=np.empty(size//2,dtype=np.int64);r=1
  for i in range(size//2):powers[i]=r;r=r*root%MOD
  mat=v.reshape(-1,size);u=mat[:,:size//2].copy();w=mat[:,size//2:]*powers%MOD
  mat[:,:size//2]=(u+w)%MOD;mat[:,size//2:]=(u-w)%MOD;size*=2
 return v*pow(n,-1,MOD)%MOD if inverse else v
def cyc(A,B):
 d=len(A);n=1<<(2*d-2).bit_length();a=np.zeros(n,dtype=np.int64);b=a.copy();a[:d]=A;b[:d]=B
 v=ntt(ntt(a)*ntt(b)%MOD,True);r=v[:d].copy();r[:d-1]=(r[:d-1]+v[d:2*d-1])%MOD
 return np.where(r>MOD//2,r-MOD,r)
def split_count(p,k,B):
 f=Field(p,k);q=f.q
 alpha=next(x for x in range(q)if f.ev([8%p,-14%p,1,1],x)==0)
 aa=[alpha,f.pw(alpha,p*p),f.pw(alpha,p)] if k==3 and alpha>=p else [x for x in range(p)if f.ev([8%p,-14%p,1,1],x)==0]
 if alpha<p:
  A=aa[0];aa=[A,(8-3*A-A*A)*pow(2,-1,p)%p,(A*A+A-10)*pow(2,-1,p)%p]
 def ev0(s,z):
  P=S.Poly(S.sympify(s).subs(b,B),a);return f.ev([mod(P.nth(i),p)for i in range(P.degree()+1)],z)
 r=[ev0(D['r'],z)for z in aa];beta=[ev0(D['beta'],z)for z in aa]
 assert f.mul(f.mul(*beta[:2]),beta[2])==5*pow(8,-1,p)%p
 chi=None
 def P1(y):return f.sub(f.pw(f.sub(y,beta[0]),2),f.mul(r[0],f.pw(beta[0],2)))
 def P2(x):return f.sub(f.pw(f.sub(1,f.mul(beta[1],x)),2),f.mul(r[1],f.pw(f.mul(beta[1],x),2)))
 def P3(z):return f.sub(f.pw(f.sub(z,beta[2]),2),f.mul(r[2],f.pw(beta[2],2)))
 pr=list(S.factorint(q-1));gen=next(g for g in range(2,q)if all(f.pw(g,(q-1)//int(d))!=1 for d in pr))
 ex=[1]
 for _ in range(q-2):ex.append(f.mul(ex[-1],gen))
 chi=np.zeros(q,dtype=np.int64)
 chi[np.array(ex,dtype=np.int64)]=np.array([1 if i%2==0 else -1 for i in range(q-1)],dtype=np.int64)
 A=np.array([chi[P1(x)]for x in ex],dtype=np.int64);Bv=np.array([chi[P2(x)]for x in ex],dtype=np.int64);C=np.array([chi[P3(x)]for x in ex],dtype=np.int64)
 S1=int(Bv@cyc(A,C))
 S1+=chi[P1(0)]*int(Bv.sum())+chi[P3(0)]*int(A.sum())+chi[f.mul(f.pw(beta[1],2),f.sub(1,r[1]))]*int(C.sum())
 return S1
p=13;B=12
s3=split_count(p,3,B);t3=s3-2*p**3;t=11
print('p13 S3',s3,'trace3',t3,'expected',t**3-3*p*p*t,'e3',(t3-t**3)//3,flush=True)
assert t3==t**3-3*p*p*t
print('p13 full untwisted polynomial (Asai plus)',S.factor(S.Symbol('T')**4-t*S.Symbol('T')**3+p*p*t*S.Symbol('T')-p**4),flush=True)

# For additional R-split inert-K primes, exact convolutions in q=p,p²,p³.
for p,B in [(41,2),(59,4),(97,50),(107,64),(113,75),(127,59)]:
 a0=local_a(p);s1=split_count(p,1,B);s2=split_count(p,2,B)
 t=s1-2*p;t2=s2-2*p*p
 # Only need first two powers when det sign could not be distinguished;
 # compute third for p<=59, otherwise report two powers only.
 if p<=59:
  s3=split_count(p,3,B);t3=s3-2*p**3
 else:t3=None
 sign=1 if pow((-43)%p,(p-1)//2,p)==1 else -1
 print('inert p',p,'b',B,'a_p2',a0,'untwisted trace',t,'trace2',t2,'trace3',t3,'twist sign',sign,'Asai+ trace match',sign*t==a0,'squared match',t2==a0*a0,'third match',t3 is None or sign*t3==a0**3-3*p*p*a0,flush=True)
