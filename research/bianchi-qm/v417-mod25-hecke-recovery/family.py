# Directly 5-congruent family formulas from Fisher, Explicit moduli spaces
# for congruences of elliptic curves, Theorem 3.1 proof, case (N,eps)=(5,1).
import sympy as S
x,y=S.symbols('x y')
a,b=-1,1
D=x**12+22*a*x**10*y**2+220*b*x**9*y**3-165*a*a*x**8*y**4-528*a*b*x**7*y**5-220*(a**3+12*b*b)*x**6*y**6+264*a*a*b*x**5*y**7-165*a*(5*a**3+32*b*b)*x**4*y**8-880*b*(3*a**3+20*b*b)*x**3*y**9+22*a*a*(25*a**3+168*b*b)*x**2*y**10+20*(19*a**4*b+128*a*b**3)*x*y**11+(125*a**6+1792*a**3*b*b+6400*b**4)*y**12
A=S.expand((S.diff(D,x,2)*S.diff(D,y,2)-S.diff(D,x,y)**2)/5808)
B=S.expand((S.diff(D,x)*S.diff(A,y)-S.diff(D,y)*S.diff(A,x))/360)
assert S.expand(4*A**3+27*B**2-(4*a**3+27*b*b)*D**5)==0
assert A.subs({x:1,y:0})==a and B.subs({x:1,y:0})==b
print("D=",D.subs(y,1))
print("E0",a,b,"E1",A.subs({x:0,y:1}),B.subs({x:0,y:1}),"D(0)",D.subs({x:0,y:1}))
print("D(0) factors",S.factorint(int(D.subs({x:0,y:1}))))
def gp(expr):return str(expr).replace('**','^')
with open('bianchi-mod25-hecke-recovery/family.gp','w') as f:
 f.write('D='+gp(D.subs(y,1))+';\n')
 f.write('A1='+str(A.subs({x:0,y:1}))+'; B1='+str(B.subs({x:0,y:1}))+';\n')
