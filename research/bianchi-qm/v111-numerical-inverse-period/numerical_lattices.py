import mpmath as mp, sympy as S, json, pathlib,itertools
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'periods.json').read_text());mp.mp.dps=D['dps']
P=mp.matrix([[mp.mpc(*c)for c in row]for row in D['periods']])
B=mp.matrix(4)
for i in range(2):
 for j in range(4):B[i,j]=P[i,j].real;B[i+2,j]=P[i,j].imag
Istd=mp.matrix([[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]])
J=B**-1*Istd*B
E0=mp.matrix(D['intersection'])
if (E0*J)[0,0]<0:E0=-E0
assert max(abs(x)for x in J*J+mp.eye(4))<mp.mpf('1e-50')
print('J');print(mp.nstr(J,13));print('E0 positivity',mp.nstr(mp.eigsy(E0*J,eigvals_only=True),10))
def lll_kernel(vectors,scale=10**25):
 # Instead of fragile large-integer LLL, numerically project to free
 # coordinates and enumerate small integer values, then exact residuals.
 import numpy as np
 import scipy.linalg as la
 from sympy.matrices.normalforms import hermite_normal_form
 A=np.array([[float(x)for x in row]for row in vectors]).T
 k=len(vectors);N=la.null_space(A,rcond=1e-10);rd=N.shape[1]
 _,_,pivot=la.qr(N.T,pivoting=True);piv=pivot[:rd]
 V=N@np.linalg.inv(N[piv,:])
 candidates=[]
 free=np.array(list(itertools.product(range(-4,5),repeat=rd)))
 X=free@V.T;Y=np.rint(X).astype(int)
 Y=Y[(np.max(np.abs(X-Y),axis=1)<1e-8)&np.any(Y!=0,axis=1)]
 # residual rigorously replayed for reduced generators only
 candidates=Y.tolist()
 print('small solutions',len(candidates),'numeric nullity',rd)
 H=hermite_normal_form(S.Matrix(candidates).T)
 ret=[list(map(int,H[:,j]))for j in range(H.cols)]
 for c in ret:
  err=max(abs(sum(c[i]*vectors[i][j]for i in range(k)))for j in range(len(vectors[0])))
  print('relation',c,'residual',mp.nstr(err,5))
 return ret
Es=[];ix=[]
for i in range(4):
 for j in range(i+1,4):
  a=mp.matrix(4);a[i,j]=1;a[j,i]=-1;Es.append(a);ix.append((i,j))
rels=lll_kernel([list(J.T*e*J-e)for e in Es]);assert len(rels)==3
def sk(c):
 A=S.zeros(4)
 for n,(i,j)in enumerate(ix):A[i,j]=c[n];A[j,i]=-c[n]
 return A
def pf(m):return m[0,1]*m[2,3]-m[0,2]*m[1,3]+m[0,3]*m[1,2]
ns=[sk(r)for r in rels];print('NS candidates',ns)
import numpy as np
polar=[]
abc=np.array(list(itertools.product(range(-12,13),repeat=3)))
mat=np.einsum('ij,jkl->ikl',abc,np.array([m.tolist()for m in ns],dtype='int64'))
ps=mat[:,0,1]*mat[:,2,3]-mat[:,0,2]*mat[:,1,3]+mat[:,0,3]*mat[:,1,2]
for M,coef in zip(mat[np.abs(ps)==6],abc[np.abs(ps)==6]):
 G=M@np.array(J.tolist(),float)
 if np.linalg.eigvalsh((G+G.T)/2)[0]<=0:continue
 m=S.Matrix(M.tolist());polar.append((max(abs(x)for x in m),sum(abs(x)for x in m),tuple(coef),m))
polar.sort(key=lambda row:row[:3]);assert polar
print('degree36 forms',len(polar),'smallest',polar[0]);E=polar[0][3]
print('kernel type Smith?',S.matrices.normalforms if hasattr(S.matrices,'normalforms')else '')
# Enumerate polarized automorphisms using positive definite metric E6 J.
import math
E_np=np.array(E.tolist(),dtype='int64');J_np=np.array(J.tolist(),float)
G=E_np@J_np;G=(G+G.T)/2
lam=np.linalg.eigvalsh(G)[0]
vmax=math.ceil(math.sqrt(max(np.diag(G))/lam))
vv=np.array(list(itertools.product(range(-vmax,vmax+1),repeat=4)),dtype='int64')
vnorm=np.einsum('ij,jk,ik->i',vv,G,vv)
cols=[vv[np.abs(vnorm-G[j,j])<1e-8]for j in range(4)]
print('column counts',[len(c)for c in cols])
def dfs(old):
 j=len(old)
 if j==4:
  M=np.array(old).T
  if np.all(M@M==-np.eye(4,dtype='int64')) and np.max(np.abs(M@J_np-J_np@M))<1e-9:
   yield S.Matrix(M.tolist())
  return
 for v in cols[j]:
  if all(c@E_np@v==E_np[i,j] and abs(c@G@v-G[i,j])<1e-8 for i,c in enumerate(old)):
   yield from dfs(old+[v])
hits=list(dfs([]))
print('polarized order4',hits);assert hits
ends=[]
def out(m):return [[int(m[i,j])for j in range(4)]for i in range(4)]
here.joinpath('numerical_lattices.json').write_text(json.dumps({'J':[[mp.nstr(J[i,j],mp.mp.dps)for j in range(4)]for i in range(4)],'E0':out(E0),'NS_candidates':[out(e)for e in ns],'E6':out(E),'End_candidates':[out(e)for e in ends],'I6':out(hits[0])},indent=2)+'\n')
