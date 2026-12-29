"""Experimental period calculation for the finite 12 PPAV graph candidates."""
import sympy as S, mpmath as mp, pathlib,json,itertools,numpy as np
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_decomp
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'numerical_lattices.json').read_text());P0=json.loads((here/'periods.json').read_text());mp.mp.dps=P0['dps']
E=S.Matrix(D['E6']);I0=S.Matrix(D['I6'])
P=mp.matrix([[mp.mpc(*c)for c in row]for row in P0['periods']])
Pprod=mp.matrix(4,8)
for i in range(2):
 for j in range(4):Pprod[i,j]=P[i,j];Pprod[i+2,j+4]=mp.conj(P[i,j])
Eprod=S.diag(E,-E)
# exact basis ker E mod p, enumerate
def kerbasis(p):
 vals=[S.Matrix(v)for v in itertools.product(range(p),repeat=4)if any(v)and all(x%p==0 for x in E*S.Matrix(v))]
 assert len(vals)==p*p-1
 v=vals[0];w=next(z for z in vals if all(z!=i*v for i in [])) # reset below
 w=next(z for z in vals if all(any((z[i]-k*v[i])%p for i in range(4))for k in range(p)))
 M=S.Matrix.hstack(v,w)
 assert (M.T*E*M)[0,1]%p==0
 # action in basis
 Jcols=[]
 for x in (I0*v,I0*w):
  q=next((a,b)for a,b in itertools.product(range(p),repeat=2)if all((x[i]-a*v[i]-b*w[i])%p==0 for i in range(4)))
  Jcols.append(S.Matrix(q))
 return M,S.Matrix.hstack(*Jcols)
A2,I2=kerbasis(2);A3,I3=kerbasis(3)
print('2 basis',A2,'I',I2,'3 basis',A3,'I',I3,flush=True)
gl2=[S.Matrix(2,2,x)for x in itertools.product(range(2),repeat=4)if (x[0]*x[3]-x[1]*x[2])%2==1]
def matmod(M,p):return M.applyfunc(lambda x:x%p)
g3={}
for eps in (1,-1):
 cand=[S.Matrix(2,2,x)for x in itertools.product(range(3),repeat=4)if (x[0]*x[3]-x[1]*x[2])%3==1]
 cand=[T for T in cand if matmod(T*I3-eps*I3*T,3)==S.zeros(2)]
 assert len(cand)==4
 g3[eps]=cand[0]
print('3 representatives',g3,flush=True)
def mpM(M):return mp.matrix([[mp.mpf(str(M[i,j].p))/int(M[i,j].q)for j in range(M.cols)]for i in range(M.rows)])
def smsolve(A,b):
 D,S0,T=smith_normal_decomp(A,domain=S.ZZ)
 c=S0*b;y=S.zeros(A.cols,1);r=0
 for j in range(min(D.shape)):
  if D[j,j]==0:break
  if c[j]%D[j,j]:return None
  y[j]=c[j]/D[j,j];r+=1
 if any(c[j]!=0 for j in range(r,A.rows)):return None
 return T*y
def smkernel(A):
 D,S0,T=smith_normal_decomp(A,domain=S.ZZ)
 r=sum(D[j,j]!=0 for j in range(min(D.shape)))
 return T[:,r:]
def hyper(E,I):
 n=E.rows;B=S.eye(n)
 # recurse in integral lattice coordinates
 def core(E,I):
  n=E.rows
  if n==0:return []
  G=E*I;assert G==G.T
  if any(G[j,j]%2 for j in range(n)):raise ValueError('not even hermitian')
  GN=np.array(G.tolist(),dtype='int64')
  for bound in range(1,4):
   VV=np.array(list(itertools.product(range(-bound,bound+1),repeat=n)),dtype='int64') if (2*bound+1)**n<=2_000_000 else None
   if VV is None:break
   vals=np.einsum('ij,jk,ik->i',VV,GN,VV);VV=VV[(vals==0)&np.any(VV!=0,axis=1)]
   VV=sorted(VV.tolist(),key=lambda v:(sum(abs(x)for x in v),v))
   for vv in VV:
    v=S.Matrix(vv)
    A=(v.T*E*I).col_join(v.T*E)
    try:w=smsolve(A,S.Matrix([1,0]))
    except Exception:continue
    if w is None:continue
    h=(w.T*E*I*w)[0];assert h%2==0
    w=w-(h/2)*v
    assert (w.T*E*I*w)[0]==0 and (v.T*E*I*w)[0]==1 and (v.T*E*w)[0]==0
    wc=I*w # h(v,wc)=i, E(v,wc)=1
    A0=(v.T*E).col_join(v.T*E*I).col_join(wc.T*E).col_join(wc.T*E*I)
    C=smkernel(A0)
    if n>4:
     EI=C.T*E*C;II=(EI.inv()*C.T*E*I*C)
     assert all(x.q==1 for x in II)
     try:pairs=core(EI,II)
     except ValueError:continue
     return [(v,wc)]+[(C*a,C*b)for a,b in pairs]
    else:return [(v,wc)]
  raise ValueError('no short hyperbolic pair')
 pairs=core(E,I);a=[x for x,y in pairs];b=[y for x,y in pairs]
 C=S.Matrix.hstack(*(a+[I*x for x in a]+b+[I*x for x in b]))
 assert abs(C.det())==1
 assert C.T*E*C==S.zeros(4).row_join(S.eye(4)).col_join((-S.eye(4)).row_join(S.zeros(4)))
 return C
def quotient(T2,T3,eps):
 U=S.eye(8)*6
 g2=A2.col_join(A2*T2);g3=A3.col_join(A3*T3)
 N=hermite_normal_form(U.row_join(3*g2).row_join(2*g3))/6
 assert N.det()==S.Rational(1,36) or N.det()==-S.Rational(1,36)
 EQ=N.T*Eprod*N;IQ=N.inv()*S.diag(I0,eps*I0)*N
 assert all(v.q==1 for v in EQ)and EQ.det()==1
 assert all(v.q==1 for v in IQ)and IQ*IQ==-S.eye(8)and IQ.T*EQ*IQ==EQ
 C=hyper(EQ,IQ)
 pp=Pprod*mpM(N*C)
 A=pp[:,:4];B=pp[:,4:];Z=A**-1*B
 err=max(abs(Z[i,j]-Z[j,i])for i in range(4)for j in range(4));assert err<mp.mpf('1e-45')
 Y=mp.matrix([[Z[i,j].imag for j in range(4)]for i in range(4)])
 ev=mp.eigsy(Y,eigvals_only=True);assert ev[0]>0
 S0=Z[:2,:2];K=1j*Z[:2,2:];tau=S0+K
 assert max(abs(Z[i+2,j+2]-S0[i,j])for i in range(2)for j in range(2))<mp.mpf('1e-45')
 assert max(abs(Z[i+2,j]+Z[i,j+2])for i in range(2)for j in range(2))<mp.mpf('1e-45')
 return Z,tau,N,C,ev
out=[]
for k,T2 in enumerate(gl2):
 for eps,T3 in g3.items():
  try:Z,tau,N,C,ev=quotient(T2,T3,eps)
  except (ValueError,AssertionError) as e:print('skip',k,eps,str(e),flush=True);continue
  print('case',k,eps,'min Im Z eig',mp.nstr(ev[0],12),'tau',mp.nstr(tau,12),flush=True)
  string=lambda M:[[[mp.nstr(M[i,j].real,mp.mp.dps),mp.nstr(M[i,j].imag,mp.mp.dps)]for j in range(M.cols)]for i in range(M.rows)]
  out.append({'k':k,'eps':eps,'tau':string(tau),'Z':string(Z),'min_eig':mp.nstr(ev[0],40),'N':[[str(x)for x in row]for row in N.tolist()],'C':[[int(x)for x in row]for row in C.tolist()]})
(here/'quotient_periods.json').write_text(json.dumps(out,indent=2)+'\n')
