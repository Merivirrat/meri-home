"""Exact rational cover candidates and residual/prym identities."""
import sympy as s
x,t,b,k,z,U,d=s.symbols("x t b k z U d")
c=s.symbols("c")
A=128*c**2-144*c+27
eq=208**2*c**3*(4*c-1)-32*A**2
assert s.expand(eq+32*(2*c-1)*(4*c-9)*(1372*c*c-666*c+81))==0
assert s.discriminant(1372*c*c-666*c+81,c)<0
assert s.cancel(208/A.subs(c,s.Rational(1,2)))==-16
assert s.cancel(208/A.subs(c,s.Rational(9,4)))==s.Rational(16,27)
assert s.factor(s.discriminant(x**4+2*x**3+2*x*x+t,x))==16*t*(16*t*t+13*t+8)
ts=(z+1)**2*(z-1)/(4*z)
assert s.cancel(z**3+z*z-(4*ts+1)*z-1)==0
Dz=(z+1)**2-4/z
assert s.cancel(Dz- (z-1)*(z*z+3*z+4)/z)==0
assert s.cancel((16*ts**2+13*ts+8)-(z*z+3*z+4)*(2*z*z-z+1)**2/(4*z*z))==0
assert s.cancel((z*z+3*z+4).subs(z,1/(1+U*U))*(1+U*U)**2- (4*U**4+11*U*U+8))==0
# Quotient models for even genus-two Prym:
assert s.expand(-16*d**3*(4*U**3+15*U**2+19*U+8)- ((-4*d*U)**3-15*d*(-4*d*U)**2+76*d*d*(-4*d*U)-128*d**3))==0
assert s.expand(-64*d**3*(8*U**3+19*U**2+15*U+4)- ((-8*d*U)**3-19*d*(-8*d*U)**2+120*d*d*(-8*d*U)-256*d**3))==0
print("quartic candidate factorization, discriminant, cubic residual quotient and two Prym elliptic identities PASS")
