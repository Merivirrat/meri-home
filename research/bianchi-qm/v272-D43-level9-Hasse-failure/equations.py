from sympy import symbols, Poly, QQ, expand, rem, LC, prod, lcm, gcd, factorial, resultant
from functools import reduce
a,t,z0,z1,z2,z3=symbols('a t z0 z1 z2 z3')
Z=(z0,z1,z2,z3)
ka=a*a-a+11
f=t**4-(18*a+84)*t**2-(144*a+344)*t-279*a-291
D=((527*a-4029)+(304*a-1431)*t+(17*a-60)*t**2+(-5*a+9)*t**3)/4
Di=((-566*a+2315)+(-305*a+722)*t+(-19*a+19)*t**2+(4*a-1)*t**3)/8
def reduce_f(v):
    return rem(rem(expand(v),f,t),ka,a).expand()
assert reduce_f(D*Di)==1
assert rem(expand(resultant(f,D,t)),ka,a)==-1
print("PASS D inverse and relative norm -1")
# generate cubics independently from fixed reconstruction, not the later quotient
R=reduce_f(Di*(z0+z1*t+z2*t**2+z3*t**3)**3)
for j in (2,3):
    h=Poly(R,t).coeff_monomial(t**j)
    P=Poly(h,a,*Z,domain=QQ)
    L=reduce(lcm,[c.q for c in P.coeffs()],1)
    A=Poly(P.as_expr()*L,a,*Z,domain='ZZ')
    d=reduce(gcd,[abs(v) for v in A.coeffs()])
    A=Poly(A.as_expr()/d,a,*Z,domain='ZZ')
    print(f'Equation coefficient theta^{j}: exact primitive integral cubic (scale {L}/{d})')
    Q=Poly(A.as_expr(),*Z)
    for e,c in Q.terms():
        print(e, c)
    assert Q.total_degree()==3
