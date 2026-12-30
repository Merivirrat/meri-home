import sympy as S
z,s,k,b,d=S.symbols('z s k b d')
P=k*(z*z+b)**2-s*(z*z+z+d)
cc=S.Poly(S.cancel(S.discriminant(P,z)/s**2),s).all_coeffs()
eq=[S.cancel((2*cc[i]+[19,-24,-169][i-1]*cc[0])/k) for i in range(1,4)]
G=S.groebner(eq,k,b,d)
print(S.factor(G[-1]))
for dd in [S.Rational(-7,4),S.Rational(513,4),S.Rational(1,4)]:
 print(dd,S.solve([e.subs(d,dd) for e in eq],(b,k)))
p1=z**4+(4*s-26)*z*z+8*s*z+169-28*s
p2=(z*z+351)**2+108*s*(z*z+2*z+513)
f=lambda s:-2*s**3+19*s*s-24*s-169
assert S.expand(S.discriminant(p1,z)-2**16*s*s*f(s))==0
assert S.expand(S.discriminant(p2,z)+2**22*3**15*s*s*f(s))==0
g=z*z+2*z-7; N=z*z-13; M=z**3+3*z*z-z+13
F=z**6-6*z**5-11*z**4+164*z**3-381*z*z-1326*z+3991
sc=-N*N/(4*g)
assert S.cancel(f(sc)-M*M*F/(32*g**3))==0
A=-(z*z-6*z-3)*(3*z*z+10*z-5);B=(z*z-17)**2;C=z**3-7*z*z+51*z+307
assert S.expand(A**3+A*A*B-16*A*B*B-32*B**3+2*F*C*C)==0
print("identities verified")

