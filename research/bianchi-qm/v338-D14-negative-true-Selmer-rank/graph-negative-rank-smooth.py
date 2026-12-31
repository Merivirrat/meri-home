"""At least one Macaulay coefficient matrix for the three cubic partials is onto at each p away from 2,5,7."""
from sympy import symbols, Matrix
from sympy.polys.multivariate_resultants import MacaulayResultant
from math import gcd
x,y,z=symbols("x y z");v=(x,y,z)
F=-8*x**3*z+2*x**2*y**2+20*x**2*y*z+98*x**2*z**2-19*x*y**2*z-147*x*y*z**2-343*x*z**3+y**3*z+49*y**2*z**2+343*y*z**3
g=0
for M in [((1,1,1),(2,1,0),(1,0,1)),((1,2,3),(3,1,2),(1,2,1)),((1,0,1),(1,1,2),(2,1,2))]:
 H=F.subs({k:sum(u*w for u,w in zip(row,v)) for k,row in zip(v,M)},simultaneous=True).expand()
 A=MacaulayResultant(polynomials=[H.diff(t) for t in v],variables=list(v)).get_matrix()
 assert A.shape==(36,36);g=gcd(A.det(method='domain-ge'),g)
assert g==2**48*5**8*7**29
print("three Macaulay determinants gcd = 2^48 * 5^8 * 7^29; good away from 2,5,7")
