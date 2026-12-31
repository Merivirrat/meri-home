from itertools import product
I=(1,0,0,1);PS=[(1,0),(0,1),(1,1)]
def tr(a):return (a[0]+a[3])%2
def mul(a,b,n=2):return tuple(i%n for i in [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]])
def gv(g,p):return ((g[0]*p[0]+g[1]*p[1])%2,(g[2]*p[0]+g[3]*p[1])%2)
def ip(p,q):return (p[0]*q[1]+p[1]*q[0])%2
def add(a,b):return tuple(x^y for x,y in zip(a,b))
def lam(x):return x[0]^x[1]^x[2]
def coords(x):return tuple(lam(x)^ip(gv(x,p),p) for p in PS)
G=[a for a in product(range(2),repeat=4) if (a[0]*a[3]+a[1]*a[2])%2]
W=[a for a in product(range(2),repeat=4) if tr(a)==0]
assert len(W)==8 and len(set(map(coords,W)))==8
R=(0,1,1,1)
for h in G:
 hi=next(k for k in G if mul(h,k)==I)
 perm=[PS.index(gv(h,p)) for p in PS]
 sg=sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))%2
 assert add(R,mul(mul(h,R),hi))==(I if sg else (0,0,0,0))
 for x in W:
  xc=mul(mul(h,x),hi)
  assert all(coords(xc)[perm[i]]==coords(x)[i] for i in range(3))
  assert lam(x)==sum(coords(x))%2
  if h==I:expect=0
  elif sg:expect=lam(x)^coords(x)[next(i for i in range(3) if perm[i]==i)]
  else:expect=lam(x)
  assert tr(mul(x,h))==expect
print("PASS 48 residual trace equations, full permutation coordinate isomorphism, scalar discriminant coboundary")
for n in range(2,7):
 N=2**n;m=2*N
 for h in G:
  for v in W:
   lift=tuple((i+N*x)%m for i,x in zip(I,v))
   a=mul(lift,h,m)
   assert ((a[0]+a[3]-h[0]-h[3])//N)%2==tr(mul(v,h))
   assert (lift[0]*lift[3]-lift[1]*lift[2])%m==1
 print(f"PASS 2^{n+1} trace-defect and determinant tested on all residual matrices")
