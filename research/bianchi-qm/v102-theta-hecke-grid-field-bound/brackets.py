import sympy as S
from itertools import combinations
t,z=S.symbols('t z')
scale=S.symbols('c1:7')
L=[S.Matrix(v) for v in [(0,1,0),(0,1,-1),(1,1,2),(1,0,0),(1,0,-6),(27,-361,-146)]]
def bracket(i,j,k):return S.Matrix.hstack(L[i-1],L[j-1],L[k-1]).det()
def det2(a,b):return a[0]*b[1]-a[1]*b[0]
def data(scaled=False):
 A={};B={}
 for i,j in combinations(range(1,5),2):
  A[i,j]=bracket(5,i,j)
  B[i,j]=bracket(6,i,j)
  if scaled:
   A[i,j]*=scale[4]*scale[i-1]*scale[j-1]
   B[i,j]*=scale[5]*scale[i-1]*scale[j-1]
 D=lambda i,j: A[i,j]*t+B[i,j]*z
 # lambda with sign giving collision values 0,1,infinity.
 N=S.Poly(-D(2,3)*D(1,4),t,z)
 Q=S.Poly(D(1,2)*D(3,4),t,z)
 assert S.expand((Q-N).as_expr()-D(1,3)*D(2,4))==0
 U=[(N.coeff_monomial(m),Q.coeff_monomial(m)) for m in [t*t,t*z,z*z]]
 factors=[A[i,j]*B[k,l]-B[i,j]*A[k,l] for (i,j),(k,l) in [((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))]]
 factors+=[det2(U[i],U[j]) for i,j in combinations(range(3),2)]
 return factors,N,Q
F,N,Q=data();Fs,_,_=data(True)
print('Prym discriminant factors on v88 rational control',F)
assert all(F)
print('lambda on direct homogeneous pencil',S.factor(N.as_expr()/Q.as_expr()))
weights=[]
for f,fs in zip(F,Fs):
 rat=S.cancel(fs/f);powers=tuple(rat.as_powers_dict().get(c,0) for c in scale)
 assert rat==S.prod(c**n for c,n in zip(scale,powers))
 weights.append(powers)
print('multi-degrees',weights)
weight=[sum(v[i] for v in weights) for i in range(6)]
assert weight==[9]*6
print('balanced total weight',weight,'Hecke per direction max zeros',8*9,'grid',(73+1)**2)
