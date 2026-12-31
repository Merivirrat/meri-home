"""Order test for 9(K-4P) via the complete 9-canonical system at P."""
p=11;L=36
Z=[0]*L;one=Z.copy();one[0]=1;b=Z.copy();b[1]=1
def lin(*ts):return [sum(c*v[i] for c,v in ts)%p for i in range(L)]
def mul(x,y):return [sum(x[i]*y[n-i] for i in range(n+1))%p for n in range(L)]
def fun(a):
 aa,ab,bb=mul(a,a),mul(a,b),mul(b,b)
 Q=lin((-102,bb),(4,ab),(-52,aa));R=lin((3,bb),(2,ab),(-24,aa))
 return lin((2,a),(6,mul(a,Q)),(-3,R),(-1,mul(Q,R)))
a=Z.copy()
for i in range(1,L):a[i]=-fun(a)[i]*pow(2,-1,p)%p
assert not any(fun(a));q={(0,0):one}
for i in range(10):
 for j in range(min(3,9-i)+1):
  if i+j:q[i,j]=mul(q[i-1,j],a) if i else mul(q[i,j-1],b)
# Gaussian elimination on jet columns.
piv={}
for vec in q.values():
 v=vec.copy()
 for i,r in sorted(piv.items()):
  if v[i]:v=lin((1,v),(-v[i],r))
 z=next((i for i,c in enumerate(v) if c%p),None)
 if z is not None:piv[z]=lin((pow(v[z],-1,p),v))
print('jet pivots',len(piv),sorted(piv));assert len(q)==len(piv)==34
