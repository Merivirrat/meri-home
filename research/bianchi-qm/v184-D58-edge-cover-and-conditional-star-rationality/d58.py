import sympy as S
z,t,s,u,j=S.symbols('z t s u j')
G=32*z**3-48*z*z+18*z-29
H=512*z**6-1536*z**5+864*z**4-64*z**3+906*z*z+18*z+29
P=2048*t**3+7680*t*t+9114*t+841
f=2*(6859*s**3-14079*s*s+8189*s-841)
t0=3*z*z-2*z**3; s0=S.Rational(27,19)*t0/(t0-1)
assert S.cancel(f.subs(s,s0)-2*G*H/((z-1)**6*(2*z+1)**3))==0
assert S.Poly(G,z).is_irreducible and S.Poly(H,z).is_irreducible
C=2*z**3-3*z*z+t
assert S.expand(S.resultant(C,H,z)/2**6-P**2/2)==0
r=S.rem(2*H,C,z)
assert S.expand(r-(256*t*t+496*t+324*z*z+(288*t+36)*z+58))==0
char=S.Poly(S.resultant(C,u-r,z)/2**2,z) if False else S.cancel(S.resultant(C,u-r,z)/2**2)
# leading normalization use extracted coefficient
char=S.Poly(char,u).monic().as_expr()
S1=3*(16*t+11)*(16*t+29)
S2=24*(4*t+5)*P
assert S.expand(char-(u**3-S1*u*u+S2*u-4*P*P))==0
quartic=u**4-2*S1*u*u-16*P*u+S1*S1-4*S2
assert S.expand(S.discriminant(quartic,u)+2**18*3**15*t*(t-1)*P*P)==0
print("D58 branch, norm, quartic exactly verified")
print("H6 discriminant",S.factorint(S.discriminant(H,z)))
print("quartic constant",S.factor(S1*S1-4*S2))
F4=S.expand((2*z+1)*G)
a,b,c,d,e=S.Poly(F4,z).all_coeffs()
I=12*a*e-3*b*d+c*c;J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
assert (I,J)==(-29808,1772928)
print("Prym quartic",F4,"I J",I,J)
