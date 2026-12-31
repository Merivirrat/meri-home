import sympy as s
x,k,e,h,z,A,B=s.symbols('x k e h z A B')
F=k**6+5*A*k**4+20*B*k**3-5*A**2*k**2-4*A*B*k-A**3-8*B**2
F=s.expand(F.subs(B,-e**3-A*e)); P=k**2-2*e*k-A-2*e**2
R,rem=s.div(F,P,k); assert s.expand(rem)==0
assert s.expand(R-(k**4+2*e*k**3+6*(A+e**2)*k**2-(6*A*e+4*e**3)*k+A**2+6*A*e**2+4*e**4))==0
co=s.Poly(R,k).all_coeffs(); a,b,c,d,f=co
I=s.expand(12*a*f-3*b*d+c*c); J=s.expand(72*a*c*f+9*b*c*d-27*a*d*d-27*b*b*f-2*c**3)
assert s.expand(I-12*(A+3*e**2)*(4*A+3*e**2))==0 and J==0
D=s.expand((-4*A**3-27*B**2).subs(B,-e**3-A*e));assert s.expand(D+(3*e**2+A)**2*(4*A+3*e**2))==0
assert s.cancel(-27*I-324*D/(3*e**2+A))==0
print('PASS quartic Jacobian invariants and discriminant')
F=F.subs(A,h**2-3*e**2); q=s.expand(sum(c*(e*(1-z)+h*(1+z))**i*(1-z)**(6-i) for (i,),c in s.Poly(F,k).terms()))
assert s.expand(q-16*h**5*z*((3*e+2*h)-(3*e-2*h)*z**4))==0
print('PASS norm sextic one-cusp Mobius identity')
f=x**5-x; rt=s.sqrt(2); u=(x+1)/(x-1)
assert s.cancel((u**5-u)-8*f/(x-1)**6)==0
assert s.cancel(u.subs(x,u)-x)==0
# involution on y scales 2sqrt2/(x-1)^3; its square is identity.
assert s.simplify((2*rt/(u-1)**3)*(2*rt/(x-1)**3))==1
# fixed points x=1±sqrt2, z=(x-(1+sqrt2))/(x-(1-sqrt2))
a1=1+rt; a2=1-rt; N=a1-a2*z; D1=1-z
q=s.expand((N**5*D1-N*D1**5)); assert all(s.simplify(c)==0 for (i,),c in s.Poly(q,z).terms() if i%2)
U=s.symbols('U'); cubic=s.Poly(q,z); cubic=sum(co*U**(i//2) for (i,),co in cubic.terms()); quartic=U*cubic

def quartic_j(g):
 a,b,c,d,e=[s.expand(g).coeff(U,i) for i in [4,3,2,1,0]]
 I=s.simplify(12*a*e-3*b*d+c*c); J=s.simplify(72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3)
 return s.simplify(6912*I**3/(4*I**3-J**2))
assert quartic_j(cubic)==8000 and quartic_j(quartic)==8000
print('PASS both elliptic Bolza quotients j=8000')
# Hessian map to Jacobian for quartic q, formula verified in universal coefficients
A0,A1,A2,A3,A4=s.symbols('A0 A1 A2 A3 A4'); ff=A0+A1*x+A2*x**2+A3*x**3+A4*x**4
I=12*A4*A0-3*A3*A1+A2**2; J=72*A4*A2*A0+9*A3*A2*A1-27*A4*A1**2-27*A3**2*A0-2*A2**3
N=9*s.diff(ff,x)**2-12*ff*s.diff(ff,x,2)
err=s.expand(9*(s.diff(N,x)*ff-N*s.diff(ff,x))**2-N**3+432*I*N*ff**2+1728*J*ff**3);assert err==0
print('PASS universal Hessian quotient map')
