from itertools import product
import sympy as s
x,y,z=s.symbols('x y z');vs=(x,y,z)
F=-x**4+(-2*y-12*z)*x**3+(-30*y*y-6*z*z)*x*x+(2*y**3+12*z*y*y+18*z*z*y)*x-16*y**4-34*z*y**3+6*z*z*y*y+8*z**3*y+3*z**4
G=[s.diff(F,v) for v in vs]
for p in [5,11]:
 assert all(list(s.groebner([f.subs(v,1) for f in [F]+G],*[w for w in vs if w!=v],modulus=p))==[1] for v in vs)
print('PASS small anti plane quartic smooth over F5 and F11')
