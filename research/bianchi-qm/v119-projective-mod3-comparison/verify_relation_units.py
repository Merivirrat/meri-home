# exact replay of compact witnesses. No dependence on discovery relation list.
import pathlib
src=pathlib.Path(__file__).with_name("relation_basis.py").read_text()
exec(src.split('basis={};resbasis=')[0])
from sympy.matrices.normalforms import hermite_normal_form
data=json.loads(pathlib.Path(__file__).with_name('relation_units.json').read_text())
assert data['factor_base']==[list(q)for q in Fs]
aa=S.Matrix([33,0,132,0,6,0,24,0,14,0,56,0]);at=S.kronecker_product(S.eye(3),Mt)*aa
H=hermite_normal_form(S.Matrix.hstack(19*S.eye(12),aa,at))
assert H.det()==19**10
Hi=H.inv()
# Independent integrality check for the two fractional generators:
# multiplication by numerator/19 has a monic integer characteristic polynomial.
for num in (aa,at):
 v=W.inv()*num;A=S.zeros(12);m=S.eye(12)
 for c in v:A+=c*m;m=m*M
 assert all(S.Rational(q).q==1 for q in (A/19).charpoly().all_coeffs())
print('integral correction generators verified by monic char polys',flush=True)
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
Sroot=pathlib.Path(__file__).with_name('inert_prime_scan.log')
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
for ln in Sroot.read_text().splitlines():
 if not ln.endswith('PASS'):continue
 pp=ln.split();p,b,af=int(pp[0]),int(pp[1]),int(pp[3]);assert pp[-2]==str(af)
 if p%3!=2:continue
 t=next((t for t in range(1,p)if (t**4-30*t*t-3)%p==0),None);assert t is not None
 # skip non-unit representative (can later compute cubic residue of unit part via Hensel)
 if any(N%p==0 for a,(N,*_) in cache.items()):skip.append((p,b));continue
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
 h=np.array(h,dtype=np.int16)
 # normalized source and target traces mod9; remove factor ±p to make ≡2 mod3.
 a=af*pow(p,-1,9)%9;assert a%3!=0
 if a%3==1:a=-a%9
 n=(a-2)%9;assert n%3==0
 qrow=np.array([(h[i]*h[j])%3 for i in range(6)for j in range(i,6)],dtype=np.int16)
 rankup=add(qrow,qbas);add(h,linbas)
 if rankup:print('quadratic pivot',len(qbas),p,b,t,h.tolist(),'N',n//3,flush=True)
 test.append({'p':p,'b':b,'t':t,'a':af,'row':h.tolist(),'norm':n//3,'pivot':bool(rankup)})
print('inert test rank',len(qbas),'/21, linear',len(linbas),'/6, places',len(test),'skip',skip,flush=True)
assert len(qbas)==21 and len(linbas)==6 and len(test)==34
pathlib.Path(__file__).with_name('norm_test_rows.json').write_text(json.dumps({'rank':len(qbas),'linear_rank':len(linbas),'rows':test,'skipped':skip},indent=2)+'\n')
