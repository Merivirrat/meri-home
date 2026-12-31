from itertools import product
import sympy as s
x,y,z=s.symbols('x y z')
G=-72*x**3*z+54*x*x*y*y+180*x*x*y*z+294*x*x*z*z-171*x*y*y*z-441*x*y*z*z-343*x*z**3+9*y**3*z+147*y*y*z*z+343*y*z**3
F=s.expand(G.subs(z,3*z)/27)
for u in (x,y,z):
 a=[t for t in (x,y,z) if t!=u]
 I=s.groebner([r.subs(u,1) for r in [F,F.diff(x),F.diff(y),F.diff(z)]],*a,modulus=3)
 assert I.polys[0].as_expr()==1
ev=s.lambdify([x,y,z],F)
pts=[v for v in product(range(3),repeat=3) if v!=(0,0,0) and next(t for t in v if t)==1 and ev(*v)%3==0]
assert set(pts)=={(1,0,0),(0,1,0),(0,0,1),(0,1,1),(1,2,1)}
print("smooth plane quartic, F3 points",pts,"PASS")
