# exact replay of compact witnesses. No dependence on discovery relation list.
import pathlib
import sympy as S,itertools,json,collections,warnings,numpy as np
from sympy.polys.polytools import factor_list
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
x=S.symbols('x');P=S.Poly(x**12+598*x**10-2064*x**9+149235*x**8-1065024*x**7+18998116*x**6-202020192*x**5+1154530231*x**4-13015790400*x**3+28167557862*x**2+97793804016*x-259279289931,x)
Mb=S.Matrix([[0,-12,30],[1,-8,-16],[0,14,8]])
Mt=S.Matrix([[-1,-2,0,-12],[2,1,0,0],[0,2,-1,16],[0,0,2,1]])
M=S.kronecker_product(Mb,S.eye(4))+S.kronecker_product(S.eye(3),Mt)
cols=[S.eye(12)[:,0]]
for _ in range(11):cols.append(M*cols[-1])
W=S.Matrix.hstack(*cols);assert M.charpoly(x).as_expr()==P.as_expr()
# prime residue maps and exact determinant factor
Sbad={2,3,43};Ps=[int(p)for p in S.primerange(2,200)if p not in Sbad|{7,19}]
Fs=[];idx={};Rm={}
for p in Ps:
 assert int(W.det())%p
 F=S.factor_list(P.set_modulus(p))[1];Wi=W.inv_mod(p)
 for i,(f,e) in enumerate(F):
  assert e==1;idx[p,i]=len(Fs);Fs.append((p,i,f.degree(),str(f.as_expr())))
  rows=[]
  for j in range(f.degree()):
   rows.append([])
  for j in range(12):
   q=S.Poly(sum(int(Wi[k,j])*x**k for k in range(12)),x,modulus=p).rem(f)
   for k in range(f.degree()):rows[k].append(int(q.nth(k))%p)
  Rm[p,i]=np.array(rows,dtype=np.int64)
print('factor base',len(Fs),flush=True)
def az(a):
 h=list(a)
 for i in (0,4,8):h[i]+=h[i+1];h[i+1]*=-1;h[i+2]+=h[i+3];h[i+3]*=-1
 return h
def val_row(a,N):
 n=abs(N);aZ=az(a)
 v=np.zeros(len(Fs),dtype=np.int16)
 for p in Ps:
  if n%p:continue
  e=0
  while n%p==0:n//=p;e+=1
  def vi(a):
   d=[i for pp,i in idx if pp==p and not np.any(Rm[p,i]@a % p)]
   if len(d)==1:
    j=idx[p,d[0]];f=Fs[j][2]
    assert e%f==0
    return {j:e//f}
   if sum(Fs[idx[p,i]][2]for i in d)==e:return {idx[p,i]:1 for i in d}
   return None
  u,l=vi(a),vi(aZ)
  if u is None or l is None:return None
  for j,c in u.items():v[j]=(v[j]+c)%3
  for j,c in l.items():v[j]=(v[j]-c)%3
 for p in Sbad:
  while n%p==0:n//=p
 assert n==1,n
 return v
# cubic residue eval on degree1 primes outside factor base
ts=[]
for p in S.primerange(199+1,4000):
 p=int(p)
 if p%3!=1:continue
 g=next(pow(g,(p-1)//3,p)for g in range(2,p)if pow(g,(p-1)//3,p)!=1)
 for b in range(p):
  if (b*b*b+172*b-516)%p:continue
  W0=(b*b+8*b+12)*pow(14,-1,p)%p
  for t in range(p):
   if (t**4-30*t*t-3)%p:continue
   u=(1+t)*pow(2,-1,p)%p;uz=(1-t)*pow(2,-1,p)%p;v=(t*t+3)*pow(4,-1,p)%p
   A=[h*j%p for h in (1,b,W0)for j in (1,u,v,u*v)];AZ=[h*j%p for h in (1,b,W0)for j in (1,uz,v,uz*v)]
   ts.append((p,b,t,g,A,AZ))
   if len(ts)>=100:break
  if len(ts)>=100:break
 if len(ts)>=100:break
print('residue test',len(ts),flush=True)
def eval_row(a):
 r=[]
 for p,b,t,g,A,AZ in ts:
  aa=sum(x*y for x,y in zip(a,A))%p;bb=sum(x*y for x,y in zip(a,AZ))%p;assert aa*bb%p
  u=pow(aa*pow(bb,-1,p)%p,(p-1)//3,p)
  r.append([1,g,g*g%p].index(u))
 return np.array(r,dtype=np.int16)
def comb_sub(a,b,k):
 for i,c in b.items():
  u=(a.get(i,0)-k*c)%3
  if u:a[i]=u
  else:a.pop(i,None)

from sympy.matrices.normalforms import hermite_normal_form
data=json.loads(pathlib.Path(__file__).with_name('relation_units.json').read_text())
assert data['factor_base']==[list(q)for q in Fs]
aa=S.Matrix([33,0,132,0,6,0,24,0,14,0,56,0]);at=S.kronecker_product(S.eye(3),Mt)*aa
H=hermite_normal_form(S.Matrix.hstack(19*S.eye(12),aa,at))
assert H.det()==19**10
Hi=H.inv()
for num in (aa,at):
 h=W.inv()*num;M0=S.zeros(12);m=S.eye(12)
 for c in h:M0+=c*m;m=m*M
 assert all(S.Rational(q).q==1 for q in (M0/19).charpoly().all_coeffs())
print('odd correction generators integral by monic char polynomials',flush=True)
# evaluate multiplication matrix via polynomial in the primitive element x.
Wi=W.inv()
cache={}
def verify_elem(a,N):
 a=tuple(a)
 if a in cache:assert cache[a][0]==N;return cache[a][1:]
 assert all(q.q==1 for q in Hi*S.Matrix(a)), 'nonintegral at19'
 h=Wi*S.Matrix(a);MP=S.zeros(12);m=S.eye(12)
 for c in h:MP+=c*m;m=m*M
 NN=MP.det()/19**12
 assert NN==N,(NN,N)
 v=val_row(a,N);assert v is not None
 r=eval_row(a);cache[a]=(N,v,r)
 return v,r
rows=[];terms_all=[]
for k,U in enumerate(data['units']):
 v=np.zeros(len(Fs),dtype=np.int16);r=np.zeros(len(ts),dtype=np.int16);terms=[]
 for t in U['terms']:
  c,a,N=t['c'],t['numer'],t['norm'];assert c in (1,2)
  vv,rr=verify_elem(a,N);v=(v+c*vv)%3;r=(r+c*rr)%3;terms.append((c,a,N))
 assert not np.any(v);assert r.tolist()==U['eval']
 rows.append(r);terms_all.append(terms)
 print('verified exact Kummer class',k+1,'terms',len(terms),flush=True)
def add(r,basis):
 r=r.copy()
 for j,b in basis.items():
  if r[j]:r=(r-r[j]*b)%3
 nz=np.flatnonzero(r)
 if len(nz):j=int(nz[0]);basis[j]=r*r[j]%3;return True
 return False
basis={}
for r in rows:assert add(r,basis)
assert len(basis)==6
print('independent Kummer classes rank6; exact unique norm dets',len(cache),flush=True)
# inert test places of F0 from v113: t root in Fp at p=2 mod3.
source=json.loads(pathlib.Path(__file__).with_name('norm_test_rows.json').read_text())
def m2(a,b,p):return ((a[0]*b[0]-3*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def pow2(a,n,p):
 r=(1,0)
 while n:
  if n&1:r=m2(r,a,p)
  a=m2(a,a,p);n>>=1
 return r
def eval2(a,p,b,t):
 # s(t)=sqrt(-3)/t; v=(t'^2+3)/4 and u=(1+t')/2.
 tprime=(0,pow(t,-1,p));u=(pow(2,-1,p),pow(2*t,-1,p));v=(-3*pow(t*t,-1,p)+3)*pow(4,-1,p)%p;W0=(b*b+8*b+12)*pow(14,-1,p)%p
 out=[0,0]
 for i,h in enumerate([1,b,W0]):
  rr=(a[i*4]+a[i*4+2]*v)%p;cc=(a[i*4+1]+a[i*4+3]*v)%p
  out[0]=(out[0]+h*(rr+cc*u[0]))%p;out[1]=(out[1]+h*cc*u[1])%p
 return tuple(out)
# evaluate cubic char of s(alpha/zalpha) (relative alpha denominator cancels)
qbas={};linbas={};test=[];skip=[]
for line in source['rows']:
 p,b,af=line['p'],line['b'],line['a'];assert S.isprime(p)and p%3==2 and (b**3+172*b-516)%p==0
 t=next((t for t in range(1,p)if (t**4-30*t*t-3)%p==0),None);assert t is not None
 # skip non-unit representative (can later compute cubic residue of unit part via Hensel)
 assert not any(N%p==0 for a,(N,*_) in cache.items())
 # primitive cube root in Fp² via s=sqrt(-3): (-1+s)/2
 zeta=(-pow(2,-1,p)%p,pow(2,-1,p));zr=[(1,0),zeta,m2(zeta,zeta,p)]
 h=[]
 for terms in terms_all:
  c=0
  for n,a,N in terms:
   A=eval2(a,p,b,t);B=eval2(az(a),p,b,t)
   assert A!=(0,0) and B!=(0,0)
   q=m2(A,pow2(B,p*p-2,p),p);w=pow2(q,(p*p-1)//3,p)
   c=(c+n*zr.index(w))%3
  h.append(c)
 assert h==line['row'] and t==line['t'];h=np.array(h,dtype=np.int16)
 # normalized source and target traces mod9; remove factor ±p to make ≡2 mod3.
 a=af*pow(p,-1,9)%9;assert a%3!=0
 if a%3==1:a=-a%9
 n=(a-2)%9;assert n%3==0 and n//3==line['norm']
 qrow=np.array([(h[i]*h[j])%3 for i in range(6)for j in range(i,6)],dtype=np.int16)
 rankup=add(qrow,qbas);add(h,linbas)
 if rankup:print('quadratic pivot',len(qbas),p,b,t,h.tolist(),'N',n//3,flush=True)
 test.append({'p':p,'b':b,'t':t,'a':af,'row':h.tolist(),'norm':n//3,'pivot':bool(rankup)})
print('inert test rank',len(qbas),'/21, linear',len(linbas),'/6, places',len(test),'skip',skip,flush=True)
assert len(qbas)==21 and len(linbas)==6
# exact norm-form recovery and rank2
R=np.array([[q['row'][i]*q['row'][j]%3 for i in range(6)for j in range(i,6)]+[q['norm']]for q in test],dtype=np.int16);j=0
for i in range(21):
 k=next(k for k in range(j,len(R))if R[k,i]);R[[j,k]]=R[[k,j]];R[j]=R[j]*int(R[j,i])%3
 for k in range(len(R)):
  if k!=j:R[k]=(R[k]-R[k,i]*R[j])%3
 j+=1
assert not np.any(R[21:]);cs=R[:21,-1];Q=np.zeros((6,6),dtype=np.int16);k=0
for i in range(6):
 for j in range(i,6):Q[i,j]=Q[j,i]=cs[k]*(1 if i==j else 2)%3;k+=1
B={}
for r in Q:add(r,B)
assert len(B)==2;print('norm matrix rank2',Q.tolist())
