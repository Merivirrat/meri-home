import sympy as s
A,B,k,b,c,d,e,v,z,h=s.symbols('A B k b c d e v z h')
f=k**3+A*k+B
P=k**6+5*A*k**4+20*B*k**3-5*A**2*k**2-4*A*B*k-A**3-8*B**2
C=(A-k*k)**2-8*B*k
B4=3*A*C*C+36*B*f*C-16*A*A*f*f
D=-4*A**3-27*B**2
# eliminate roots; use exact polynomial identities
assert s.expand(s.resultant(f,P,k)-D**3)==0
assert s.expand(s.discriminant(P,k)-2**18*(-D)**5)==0
assert s.expand(s.resultant(P,B4,k)-2**24*D**10)==0
print("PASS generic sextic discriminant, cubic and c4 resultants",flush=True)
# Long cubic x^3+b*x^2+c*x+d; short coordinates k=h+b/3, A,B translated
Al=c-b*b/3;Bl=2*b**3/27-b*c/3+d
Pl=s.Poly(s.expand(P.subs({A:Al,B:Bl,k:h+b/3})),h,b,c,d)
Cl=s.Poly(s.expand(B4.subs({A:Al,B:Bl,k:h+b/3})),h,b,c,d)
assert all(co.q==1 for co in Pl.coeffs()+Cl.coeffs())
print("PASS long cubic cusp polynomial and B4 have integral universal coefficients",flush=True)
# transformation in one pair, reduce by B=−e³−Ae and s²=3e²+A. Eliminate A and B via v=s.
P2=s.expand(P.subs({A:v**2-3*e**2,B:2*e**3-e*v*v}))
lhs=s.Poly(P2,k)
kn=e*(1-z)+v*(1+z);kd=1-z
hom=s.expand(sum(co*kn**ex[0]*kd**(6-ex[0]) for ex,co in lhs.terms()))
rhs=16*v**5*z*((3*e+2*v)-(3*e-2*v)*z**4)
assert s.expand(hom-rhs)==0
print("PASS one-cusp norm-one fourth-power S-unit identity",flush=True)
