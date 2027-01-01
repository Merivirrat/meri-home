from itertools import product
import sympy as s
x,y,z=s.symbols('x y z');vs=(x,y,z)
F=-x**4+7*x**3*z+3*x*x*y*y-3*x*x*z*z-6*x*y*z*z+5*x*z**3+2*y**3*z-3*y*y*z*z+2*y*z**3-4*z**4
G=[s.diff(F,v) for v in vs]
for p in [3,5,11,17]:
 assert all(list(s.groebner([f.subs(v,1) for f in [F]+G],*[w for w in vs if w!=v],modulus=p))==[1] for v in vs)
print('PASS small direct plane quartic smooth over F3,F5,F11,F17')
