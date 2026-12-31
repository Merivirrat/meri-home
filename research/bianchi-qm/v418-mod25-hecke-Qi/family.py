"""Fisher direct 5-congruence family, genuine imaginary-quadratic control."""
import sympy as S
x,y=S.symbols('x y');ii=S.I
a,b=-2-ii,-1-ii
D=S.Poly(x**12+22*a*x**10*y**2+220*b*x**9*y**3-165*a*a*x**8*y**4-528*a*b*x**7*y**5-220*(a**3+12*b*b)*x**6*y**6+264*a*a*b*x**5*y**7-165*a*(5*a**3+32*b*b)*x**4*y**8-880*b*(3*a**3+20*b*b)*x**3*y**9+22*a*a*(25*a**3+168*b*b)*x**2*y**10+20*(19*a**4*b+128*a*b**3)*x*y**11+(125*a**6+1792*a**3*b*b+6400*b**4)*y**12,x,y,extension=ii)
A=(D.diff((x,2))*D.diff((y,2))-D.diff(x).diff(y)**2).quo_ground(5808)
B=(D.diff(x)*A.diff(y)-D.diff(y)*A.diff(x)).quo_ground(360)
assert (4*A**3+27*B**2-(4*a**3+27*b*b)*D**5).is_zero
def ev(P,x0,y0): return P.as_expr().subs({x:x0,y:y0}).expand()
assert ev(A,1,0)==a and ev(B,1,0)==b
a1,b1=ev(A,-1,1),ev(B,-1,1)
print("E0",a,b,"E1",a1,b1,"D(-1)",ev(D,-1,1))
print("Norm D(-1)",S.expand(ev(D,-1,1)*S.conjugate(ev(D,-1,1))))
def gp(v):return str(v).replace('**','^').replace('I','ii')
with open('bianchi-mod25-hecke-Qi/family.gp','w') as f:
 f.write('CuspD='+gp(D.as_expr().subs(y,1))+';\n')
 f.write('A1='+gp(a1)+'; B1='+gp(b1)+';\n')
