"""Independent residue-Frobenius-cubic trace replay at three p13 rows."""
import itertools,numpy as np,sympy as S
p=13;q=p**3;t=S.symbols('t')
coeff=next(c for c in itertools.product(range(p),repeat=3)if c[0] and c!=(11,0,0) and S.Poly(t**3+sum(c[i]*t**i for i in range(3)),t,modulus=p).is_irreducible)
print('independent field polynomial coefficients',coeff)
N=np.arange(q,dtype=np.int32);d=np.array([N//p**i%p for i in range(3)])
A=sum(((v[:,None]+v[None,:])%p)*p**i for i,v in enumerate(d))
R=[np.zeros((q,q),np.int32)for _ in range(5)]
for i in range(3):
 for j in range(3):R[i+j]+=d[i][:,None]*d[j][None,:]
for k in (4,3):
 for j in range(3):R[k-3+j]-=R[k]*coeff[j]
M=sum((R[i]%p)*p**i for i in range(3));del R
chi=np.full(q,-1,dtype=np.int8);chi[0]=0;chi[M[N[1:],N[1:]]]=1
def add(*xs):
 z=xs[0]
 for a in xs[1:]:z=A[z,a]
 return z
def sc(c,x):return M[c%p,x]
def ch(la,l,n,x,y,z):
 xx=M[x,x];yy=M[y,y];zz=M[z,z];xz=M[x,z];yz=M[y,z]
 c=add(yz,sc(-1,xx));D=add(yy,sc(8-la,xx),sc(10,xz),sc(11,zz),sc(la,yz))
 L=add(sc(l[0],x),sc(l[1],y),sc(l[2],z))
 N=add(sc(n[0],x),sc(n[1],y),sc(n[2],z))
 return chi[c]*chi[D]*chi[L]*chi[N]
rows=[list(map(int,l.split()))for l in open('local_p13_s3_counts.txt')]
for k in (0,517,1715):
 la,*rest=rows[k];l=rest[:3];n=rest[3:6];target=rest[-1]
 aff=0
 for i in range(0,q,64):aff+=int(np.sum(ch(la,l,n,N[i:i+64,None],N[None,:],1)))
 inf=int(np.sum(ch(la,l,n,1,N,0)))+int(ch(la,l,n,0,1,0))
 assert aff+inf==target,(k,aff+inf,target)
 print('row',k,'affine',aff,'infinity',inf,'S3',target,flush=True)
