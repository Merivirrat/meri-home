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
basis={};resbasis={}; units=[];seen=set();accepted=0;ambig=0;rel=0
for i,ln in enumerate(open(__import__('sys').argv[1])):
 *a,N=map(int,ln.split());a=tuple(a)
 if a in seen:continue
 seen.add(a)
 v=val_row(a,N)
 if v is None:ambig+=1;continue
 accepted+=1
 r=eval_row(a);comb={i:1}
 for j,(b,s,C) in basis.items():
  if v[j]:k=int(v[j]);v=(v-k*b)%3;r=(r-k*s)%3;comb_sub(comb,C,k)
 nz=np.flatnonzero(v)
 if len(nz):
  j=int(nz[0]);k=int(v[j]);basis[j]=(v*k%3,r*k%3,{i:c*k%3 for i,c in comb.items()})
  continue
 rel+=1
 for j,(s,C) in resbasis.items():
  if r[j]:k=int(r[j]);r=(r-s*k)%3;comb_sub(comb,C,k)
 nz=np.flatnonzero(r)
 if len(nz):
  j=int(nz[0]);k=int(r[j]);r=r*k%3;comb={i:c*k%3 for i,c in comb.items()};resbasis[j]=(r,comb)
  print('RESIDUAL RANK',len(resbasis),'accepted',accepted,'rel',rel,'constraints',len(basis),'terms',len(comb),'candidate',i,flush=True)
  units.append((r.tolist(),comb))
 if len(resbasis)==6:
  print('DONE!');break
else:print('incomplete',len(resbasis),flush=True)
print('accepted',accepted,'ambig',ambig,'rel',rel,'rank',len(basis),flush=True)
# serialize compact witness (elements and valuations computed independently)
lines=[list(map(int,l.split()))for l in open(__import__('sys').argv[1])]
data={'factor_base':Fs,'residue_test':[(p,b,t,g)for p,b,t,g,*_ in ts],'units':[{'eval':r,'terms':[{ 'c':c,'numer':lines[i][:-1], 'norm':lines[i][-1]}for i,c in comb.items()]}for r,comb in units]}
open(__import__('pathlib').Path(__file__).with_name('relation_units.json'),'w').write(json.dumps(data,indent=2)+'\n')
