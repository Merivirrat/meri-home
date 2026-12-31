import sympy as s
x,y,h,A,B,D,u=s.symbols('x y h A B D u')
b=(1-9*u)/4
F=y**3-y*y+b*y+u
H=s.resultant(F,x*x-b+(1-2*x)*y,y)
assert s.factor(s.discriminant(F,y)-u*(1+27*u)**2/16)==0
assert s.factor(s.discriminant(H,x)-531441*u**10*(1+27*u)**4/4)==0
quart=s.Poly((x-h)*F.subs(y,x),x); a,b0,c,d,e=quart.all_coeffs()
ii=12*a*e-3*b0*d+c*c;jj=72*a*c*e+9*b0*c*d-27*a*d*d-27*b0*b0*e-2*c**3
assert s.factor(s.rem(ii,h*h-h+b,h)-3*u*(1+27*u)/4)==0
assert s.factor(s.rem(jj,h*h-h+b,h)+27*u*u*(1+27*u)/4)==0
X=-D*(2*x-1)/(6*B)
bruin=-64*A*B/D**3*X**6+64*A/(3*D**2)*X**5+16*A*B/D**2*X**4+224*A/(27*D)*X**3+4*A*B/D*X**2+4*A/3*X-A*B
assert s.factor(bruin-(-64*A*D**3/(729*B**5))*H.subs(u,B*B/D))==0
g=y**3+A*y+B;res=s.factor(s.resultant(g,x*(3*y*y+A)-y*y,y));Dspec=-4*A**3-27*B**2
assert s.factor(res+Dspec*F.subs({y:x,u:B*B/Dspec}))==0
print('PASS generic residual cubic root map, both discriminants, equal quartic invariants, exact affine Bruin–Doerksen (8.3) identity')
