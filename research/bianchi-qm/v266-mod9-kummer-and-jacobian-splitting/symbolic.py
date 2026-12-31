import sympy as s
x,u,t,y,w=s.symbols('x u t y w'); c=2*s.sqrt(-3)
# y^3=(t-1)/(t^2+t+1) ; complete the square in t
P=y**3*t**2+(y**3-1)*t+(y**3+1)
assert s.expand(s.discriminant(P,t)-(1-6*y**3-3*y**6))==0
# after x^3=sqrt(-3)y^3, the hyperelliptic equation is x^6+c x^3+1.
H=x**6+c*x**3+1
assert s.cancel(H.subs(x,1/x)-H/x**6)==0
for eps in [1,-1]:
 U=x+1/x; Q=(u+2*eps)*(u**3-3*u+c)
 assert s.cancel(H*(x+eps)**2/x**4-Q.subs(u,U))==0
 a,b,d,p,z=s.Poly(Q,u).all_coeffs(); I=s.simplify(12*a*z-3*b*p+d*d);J=s.simplify(72*a*d*z+9*b*d*p-27*a*p*p-27*b*b*z-2*d**3)
 jj=s.simplify(6912*I**3/(4*I**3-J**2)); expected=(7317-eps*18981*s.sqrt(-3))/2
 assert s.simplify(jj-expected)==0
 print('PASS quotient',eps,'j=',expected)
r,c4,c6=s.symbols('r c4 c6')
A=c4*r**4+4*c6*r**3+6*c4*c4*r**2+4*c4*c6*r-(3*c4**3-4*c6**2)
B=c6*r**6+6*c4*c4*r**5+15*c4*c6*r**4+20*c6*c6*r**3+15*c4*c4*c6*r**2+6*(3*c4**4-2*c4*c6*c6)*r+9*c4**3*c6-8*c6**3
Q=r**4-6*c4*r*r-8*c6*r-3*c4*c4
assert s.expand(A**3-B**2-(c4**3-c6**2)*Q**3)==0
print('PASS Fisher/Rubin-Silverberg direct Hesse discriminant cusp quartic')
