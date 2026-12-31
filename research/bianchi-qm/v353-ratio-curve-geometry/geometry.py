"""Good reduction, Frobenius quotient non-torsion, absolute simplicity."""
from sympy import symbols,groebner,Poly,diff,resultant
a,b,h,x,z=symbols('a b h x z')
Q=-2*(51*b*b-2*a*b+26*a*a);R=3*b*b+2*a*b-24*a*a;G=2*a*h**3+6*a*Q*h-3*R*h*h-Q*R
def smooth(p):
 for d in (a,b,h):
  basis=groebner([diff(G,c).subs(d,1) for c in (a,b,h)],*[c for c in (a,b,h) if c!=d],modulus=p)
  assert list(basis)==[1]
F=[x**6+3*x**4-45*x**3+33*x**2+1331,x**6+18*x**4+7*x**3+234*x**2+2197]
for p,f in zip((11,13),F):
 smooth(p);assert Poly(f,x).is_irreducible
 RR=Poly(resultant(f,f.subs(x,x*z),x),z)
 fs=RR.factor_list()[1]
 print(p,'factor (degree,leading coeff,mult)',[(P.degree(),P.LC(),n) for P,n in fs])
 for P,n in fs:
  assert (P.as_expr()==z-1 and n==6) or P.LC()>1
 print('irreducible and pairwise non-torsion ratios PASS')
smooth(23)
print('good 23: PASS')
