import json,pathlib,numpy as np,sympy as S,itertools
here=pathlib.Path(__file__).resolve().parent
data=json.loads((here/'p5_control.json').read_text());D=data['control'];p=5
T,x,y,z=S.symbols('T x y z')
def q(c):return sum(a*b for a,b in zip(c,(x*x,x*y,x*z,y*y,y*z,z*z)))
C=q(D['C']);Q=q(D['D']);H=S.Poly(Q.subs({x:T,y:T*T,z:1},simultaneous=True),T,modulus=p)
assert H.degree()==4 and S.gcd(H,H.diff()).degree()==0
for F in (C,Q):assert S.hessian(F,(x,y,z)).det()%p!=0
for l in D['lines']:
 L=S.Matrix(l)
 for F in (C,Q):assert int((L.T*S.hessian(F,(x,y,z)).adjugate()*L)[0])%p
 assert S.gcd(H,S.Poly(l[1]*T*T+l[0]*T+l[2],T,modulus=p)).degree()==0
R=S.Matrix(D['lines'][0]).cross(S.Matrix(D['lines'][1]))
assert all(int(F.subs(dict(zip((x,y,z),R)),simultaneous=True))%p for F in(C,Q))
print('all regularity checks pass, quartic',H.as_expr())
def count(f):
 n=p**f;N=np.arange(n,dtype=np.int64)
 dig=np.array([N//p**i%p for i in range(f)])
 # choose a different monic irreducible polynomial via descending search
 for c in itertools.product(range(p-1,-1,-1),repeat=f):
  if c[0] and S.Poly(T**f+sum(c[i]*T**i for i in range(f)),T,modulus=p).is_irreducible:break
 print('f',f,'polynomial coefficients',c,flush=True)
 w=np.array([p**i for i in range(f)])
 add=sum(((d[:,None]+d[None,:])%p)*w[i]for i,d in enumerate(dig))
 R=[np.zeros((n,n),dtype=np.int32)for _ in range(2*f-1)]
 for i in range(f):
  for j in range(f):R[i+j]+=dig[i][:,None]*dig[j][None,:]
 for i in range(2*f-2,f-1,-1):
  for j in range(f):R[i-f+j]-=R[i]*c[j]
 mul=sum((R[i]%p)*w[i]for i in range(f))
 sq=mul[N,N];chi=np.full(n,-1,dtype=np.int8);chi[sq[1:]]=1;chi[0]=0
 def a(*v):
  z=v[0]
  for u in v[1:]:z=add[z,u]
  return z
 def m(i,v):return mul[i%p,v]
 def ev(xx,yy,zz):
  x2=mul[xx,xx];y2=mul[yy,yy];z2=mul[zz,zz]
  xy=mul[xx,yy];xz=mul[xx,zz];yz=mul[yy,zz]
  c=a(m(-1,x2),yz)
  d=a(*(m(i,v)for i,v in zip(D['D'],(x2,xy,xz,y2,yz,z2))))
  l=[a(m(i,xx),m(j,yy),m(k,zz))for i,j,k in D['lines']]
  return chi[c]*chi[d]*chi[l[0]]*chi[l[1]]
 aff=int(np.sum(ev(N[:,None],N[None,:],1)))
 inf=int(np.sum(ev(1,N,0)))+int(ev(0,1,0))
 print('affine/infinity',aff,inf,'S',aff+inf,flush=True)
 return aff+inf
t=[count(f)for f in range(1,5)]
assert t==data['traces']
print('all four traces exact')
