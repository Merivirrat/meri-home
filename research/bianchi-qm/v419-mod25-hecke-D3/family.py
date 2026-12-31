"""Fisher direct 5-congruence family, genuine imaginary-quadratic control."""
import sympy as S
x,y=S.symbols('x y');ii=S.sqrt(-3);w=(1+ii)/2
a,b=S.expand(-3*w/16+S.Rational(17,48)),S.expand(-w/8+S.Rational(109,864))
D=S.Poly(x**12+22*a*x**10*y**2+220*b*x**9*y**3-165*a*a*x**8*y**4-528*a*b*x**7*y**5-220*(a**3+12*b*b)*x**6*y**6+264*a*a*b*x**5*y**7-165*a*(5*a**3+32*b*b)*x**4*y**8-880*b*(3*a**3+20*b*b)*x**3*y**9+22*a*a*(25*a**3+168*b*b)*x**2*y**10+20*(19*a**4*b+128*a*b**3)*x*y**11+(125*a**6+1792*a**3*b*b+6400*b**4)*y**12,x,y,extension=ii)
A=(D.diff((x,2))*D.diff((y,2))-D.diff(x).diff(y)**2).quo_ground(5808)
B=(D.diff(x)*A.diff(y)-D.diff(y)*A.diff(x)).quo_ground(360)
assert (4*A**3+27*B**2-(4*a**3+27*b*b)*D**5).is_zero
def ev(P,x0,y0): return P.as_expr().subs({x:x0,y:y0}).expand()
assert ev(A,1,0)==a and ev(B,1,0)==b
t=w/4
a1,b1=ev(A,t,1),ev(B,t,1)
print("E0",a,b,"E1",a1,b1,"D(w/4)",ev(D,t,1))
print("Norm D(w/4)",S.expand(ev(D,t,1)*S.conjugate(ev(D,t,1))))
def gp(v):
    q=S.expand(v).subs(S.sqrt(3)*S.I,2*S.Symbol("ii")-1).expand()
    return str(q).replace('**','^')

with open('bianchi-mod25-hecke-D3/family.gp','w') as f:
 f.write('CuspD='+gp(D.as_expr().subs(y,1))+';\n')
 f.write('A1='+gp(a1)+'; B1='+gp(b1)+';\n')
