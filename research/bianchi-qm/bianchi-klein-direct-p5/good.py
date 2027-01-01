from itertools import product
import sympy as s
x,y,z=s.symbols('x y z');vs=(x,y,z)
F=-x**4+7*x**3*z+3*x*x*y*y-3*x*x*z*z-6*x*y*z*z+5*x*z**3+2*y**3*z-3*y*y*z*z+2*y*z**3-4*z**4
G=[s.diff(F,v) for v in vs]
assert all(list(s.groebner([f.subs(v,1) for f in [F]+G],*[w for w in vs if w!=v],modulus=5))==[1] for v in vs)
print('PASS small direct plane quartic smooth over F5')
