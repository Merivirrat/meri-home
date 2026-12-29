"""Exact finite search for two orthogonal D14 splitting nodal cubic axes."""
import itertools,random,numpy as np,sympy as S,json,pathlib,warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
from nodal_cubic_axis import candidates,cross,norm,dot
t=S.symbols('t');mons=[(i,j,3-i-j)for i in range(4)for j in range(4-i)]
here=pathlib.Path(__file__).resolve().parent
def evmon(P,p):
 x,y,z=P;return [pow(x,i,p)*pow(y,j,p)*pow(z,k,p)%p for i,j,k in mons]
def null(A,p):
 A=np.array(A,dtype=np.int64)%p;m,n=A.shape;k=0;pv=[]
 for i in range(n):
  ls=np.flatnonzero(A[k:,i])
  if not len(ls):continue
  j=k+int(ls[0]);A[[k,j]]=A[[j,k]];A[k]=A[k]*pow(int(A[k,i]),-1,p)%p
  for j in range(m):
   if j!=k:A[j]=(A[j]-A[j,i]*A[k])%p
  pv.append(i);k+=1
  if k==m:break
 out=[]
 for i in set(range(n))-set(pv):
  v=np.zeros(n,dtype=np.int64);v[i]=1
  for j,c in enumerate(pv):v[c]=-A[j,i]%p
  out.append(v)
 return np.array(out,dtype=np.int64)
def projective_rows(p,n):
 return np.array([([0]*i+[1]+list(a))for i in range(n)for a in itertools.product(range(p),repeat=n-i-1)],dtype=np.int64)
def restriction(U,V,p):
 # F(s U+t V), coefficient t^j s^(3-j)
 rows=np.zeros((4,10),dtype=np.int64)
 from math import comb
 for idx,(i,j,k)in enumerate(mons):
  for a in range(i+1):
   for b in range(j+1):
    for c in range(k+1):
     cc=a+b+c;coef=comb(i,a)*comb(j,b)*comb(k,c)*U[0]**(i-a)*V[0]**a*U[1]**(j-b)*V[1]**b*U[2]**(k-c)*V[2]**c
     rows[cc,idx]=(rows[cc,idx]+coef)%p
 return rows
def gradient_tables(P,p):
 out=[]
 for r in range(3):
  a=[]
  for m in mons:
   k=m[r]
   if not k:a.append(0);continue
   mm=list(m);mm[r]-=1
   a.append(k*pow(int(P[0]),mm[0],p)*pow(int(P[1]),mm[1],p)*pow(int(P[2]),mm[2],p)%p)
  out.append(a)
 return out
def evalpoly(F,X,Y,Z,p):return S.Poly(sum(int(c)*X**i*Y**j*Z**k for c,(i,j,k)in zip(F,mons)),t,modulus=p)
def cubic_param(F,N,p):
 # invertible basis U,V,N; express F in X,Y,Z with node N.
 e=[(1,0,0),(0,1,0),(0,0,1)]
 U,V=next((a,b)for a,b in itertools.combinations(e,2)if dot(a,cross(b,N,p),p))
 Q=S.Matrix.hstack(S.Matrix(U),S.Matrix(V),S.Matrix(N));Qi=Q.inv_mod(p)
 X,Y,Z=S.symbols('X Y Z')
 coords=[sum(Q[i,j]*q for j,q in enumerate([X,Y,Z]))for i in range(3)]
 f=S.Poly(sum(int(c)*coords[0]**i*coords[1]**j*coords[2]**k for c,(i,j,k)in zip(F,mons)),X,Y,Z,modulus=p)
 assert all(f.coeff_monomial(m)==0 for m in [Z**3,X*Z**2,Y*Z**2])
 q2=S.Poly(sum(f.coeff_monomial(X**i*Y**(2-i)*Z)*t**i for i in range(3)),t,modulus=p)
 q3=S.Poly(sum(f.coeff_monomial(X**i*Y**(3-i))*t**i for i in range(4)),t,modulus=p)
 if S.gcd(q2,q3).degree()>0 or q2.degree()!=2:return None
 roots=[]
 for g,e in S.factor_list(q2)[1]:
  if e!=1:return None
  if g.degree()!=1:return None
  roots.append(int(-g.monic().nth(0))%p)
 if len(roots)!=2:return None
 V0=[t*q2.as_expr(),q2.as_expr(),-q3.as_expr()]
 P=[S.Poly(sum(int(Q[i,j])*V0[j]for j in range(3)),t,modulus=p)for i in range(3)]
 return Q,Qi,P,roots
def hroot(P,L,p):
 f=S.Poly(S.prod(sum(int(a)*q.as_expr()for a,q in zip(li,P))for li in L),t,modulus=p)
 c,fac=S.factor_list(f)
 if any(e%2 for q,e in fac):return None
 h=S.Poly(S.prod(q.as_expr()**(e//2)for q,e in fac),t,modulus=p)
 return h,int(c)%p
def test_pair(first,F,N,p):
 L=first['lines'];par=cubic_param(F,N,p)
 if par is None:return None
 Q,Qi,P,roots=par;hh=hroot(P,L,p)
 if hh is None:return None
 h2,c2=hh
 # evaluate relative nodal sign by projective scaling to N
 idx=next(i for i,v in enumerate(N)if v)
 a=[]
 for r in roots:
  ss=int(P[idx].eval(r))*pow(int(N[idx]),-1,p)%p
  if not ss or not int(h2.eval(r))%p:return None
  a.append(int(h2.eval(r))*pow(ss,-3,p)%p)
 if a[0]!=(-a[1])%p:return None
 P1=[S.Poly(t*t-1,t,modulus=p),S.Poly(t*(t*t-1),t,modulus=p),S.Poly(1,t,modulus=p)]
 h1,c1=hroot(P1,L,p)
 # intersections of cubic F with first cubic. Remove shared spokes (or other known branch crossings).
 I=evalpoly(F,*[q.as_expr()for q in P1],p)
 if I.degree()!=9 or S.gcd(I,I.diff()).degree()>0:return None
 for s in list(first['xyz'])+list(first['U'])+list(first['T']):
  if I.eval(s)==0:
   pt=[int(q.eval(s))%p for q in P1]
   Inc=sum(dot(li,pt,p)==0 for li in L)
   # If an intersection at a tangency, leave this case for later.
   if Inc!=2:return None
   I=I.exquo(S.Poly(t-s,t,modulus=p))
 if I.degree()%2 or I.degree()==0:return None
 # all remaining intersections off branch. Determine second normalized coordinate s'=X/Y and scale in quotient Fp[t]/I.
 coords=[S.Poly(sum(int(Qi[i,j])*P1[j].as_expr()for j in range(3)),t,modulus=p).rem(I)for i in range(3)]
 def rem(f):return f.rem(I)
 def inv(f):return S.invert(f,I)
 try:
  s=rem(coords[0]*inv(coords[1]))
  def compose(f):
   q=S.Poly(0,t,modulus=p)
   for a in f.all_coeffs():q=rem(q*s+S.Poly(a,t,modulus=p))
   return q
  # Param P2(s')=scale*P1(t), use third component (P1[2]=1).
  sc=compose(P[2]);hr=compose(h2)
  ratio=rem(rem(h1*rem(sc**3))*inv(hr))
  const=rem(ratio*ratio)
  if const.degree()!=0 or int(const.nth(0))*c1%p!=c2:return None
 except (S.NotInvertible,ZeroDivisionError):return None
 rootsc=S.sqrt_mod(int(const.nth(0))%p,p,all_roots=True)
 if not rootsc:equal=I.degree()//2
 else:equal=S.gcd(I,ratio-S.Poly(int(rootsc[0]),t,modulus=p)).degree()
 if equal*2!=I.degree():return None
 eps=[int(S.legendre_symbol(c1,p)),int(S.legendre_symbol(c2,p))]
 disc=1
 for aa,bb,cc in itertools.combinations(L,3):disc=disc*dot(aa,cross(bb,cc,p),p)%p
 det=int(S.legendre_symbol(disc,p))*eps[0]*eps[1]
 if det!=1:return None
 leg=[0]+[int(S.legendre_symbol(i,p))for i in range(1,p)]
 def eval1(a,b,z):
  h=1
  for li in L:h=h*dot(li,(a,b,z),p)%p
  return leg[h]
 S1=sum(eval1(a,b,1)for a,b in itertools.product(range(p),repeat=2))+sum(eval1(a,1,0)for a in range(p))+eval1(1,0,0)
 t1=S1-p*sum(eps)
 q=p*p;ns=next(i for i in range(2,p)if leg[i]==-1)
 def mul(a,b):
  x,y=a%p,a//p;u,v=b%p,b//p;return (x*u+ns*y*v)%p+p*((x*v+y*u)%p)
 def eval2(a,b,z):
  h=1
  for i,j,k in L:
   a0,a1=a%p,a//p;b0,b1=b%p,b//p
   h=mul(h,(i*a0+j*b0+k*z)%p+p*((i*a1+j*b1)%p))
  return leg[((h%p)**2-ns*(h//p)**2)%p]
 S2=sum(eval2(a,b,1)for a,b in itertools.product(range(q),repeat=2))+sum(eval2(a,1,0)for a in range(q))+eval2(1,0,0)
 t2=S2-2*q;e2=(t1*t1-t2)//2
 x=S.symbols('x');P0=x**4-t1*x**3+e2*x*x-p*p*t1*x+p**4
 Pnorm=S.Poly(S.expand(P0.subs(x,p*x)/p**4),x,domain=S.QQ)
 bad=[n for n in range(1,40)if S.totient(n)<=4 and S.gcd(Pnorm,S.Poly(S.cyclotomic_poly(n,x),x,domain=S.QQ)).degree()>0]
 print('orthogonal pair p',p,'trace',t1,t2,'cyclo',bad,flush=True)
 if bad:return None
 return {'F':list(map(int,F)),'node':list(map(int,N)),'remaining_intersections':str(I.as_expr()),'equal_sign_count':equal,'deg':I.degree(),'ratio_squareclass':int(const.nth(0))%p,'eps':eps,'det':det,'S1':S1,'S2':S2,'poly':str(P0)}
for p in [31,37,41,43]:
 Pts=projective_rows(p,3);GT=np.array([gradient_tables(P,p)for P in Pts],dtype=np.int64)
 params=projective_rows(p,4)
 count=0;nodal=0
 for first in candidates(p):
  count+=1
  # Search opposite triangle with permutations of the low index matching. 
  L=first['lines']
  for perm in itertools.permutations(range(3)):
   high=[3,4,5];low=list(perm)
   VV=[cross(L[high[i]],L[high[(i+1)%3]],p)for i in range(3)]
   U=[cross(L[i],L[j],p)for i,j in zip(high,low)]
   if len(set(norm(x,p)for x in VV+U))<6:continue
   B=null([evmon(P,p)for P in VV+U],p)
   if len(B)!=4:continue
   rr=params;valid=np.ones(len(rr),dtype=bool)
   for U0,j in zip(U,low):
    W=next(x for x in Pts if dot(L[j],x,p)==0 and cross(U0,x,p)!=(0,0,0))
    R=restriction(U0,W,p)@B.T%p;assert not np.any(R[0])
    vals=rr@R[1:].T%p;ok=(vals[:,1]**2-4*vals[:,0]*vals[:,2])%p==0;ok&=vals[:,0]!=0
    rr=rr[ok]
    if not len(rr):break
   for row in rr:
    F=row@B%p;g=GT@F%p;nodes=np.flatnonzero(np.all(g==0,axis=1))
    if len(nodes)!=1:continue
    N=Pts[nodes[0]]
    if any(dot(li,N,p)==0 for li in L):continue
    nodal+=1
    res=test_pair(first,F,N,p)
    if res:
     output={'first':first,'second':res,'high':high,'low':low,'tested':count,'nodal':nodal}
     print('FOUND finite D14 pair',output,flush=True)
     (here/'pair_rank18_control_more.json').write_text(json.dumps(output,indent=2)+'\n');raise SystemExit
  if count%100==0:print('p',p,'tested',count,'nodal candidates',nodal,flush=True)
  if count>=1200:break
 print('done p',p,'count',count,'nodal',nodal,flush=True)
