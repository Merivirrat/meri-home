import sympy as s
x,h,z,U,D=s.symbols('x h z U D')
P=x**3-2*h*x**2+2*x-2*h
assert s.expand(s.discriminant(P,x)+4*(16*h**4-13*h**2+8))==0
H=z*(z*z+2)/(2*(z*z+1))
assert s.cancel(P.subs(h,H)-(x-z)*(x*x*(z*z+1)-x*z+z*z+2)/(z*z+1))==0
assert s.expand(z*z-4*(z*z+2)*(z*z+1)+(4*z**4+11*z*z+8))==0
assert s.expand(64*((x/4+s.Rational(7,4))**3+s.Rational(1,4)*(x/4+s.Rational(7,4))**2-s.Rational(21,2)*(x/4+s.Rational(7,4))+s.Rational(49,4))-x*(x*x+22*x-7))==0
assert s.discriminant(x*x-44*D*x+512*D*D,x)==-112*D*D
assert s.discriminant(x*x+22*D*x-7*D*D,x)==512*D*D
print("Ordered cubic, discriminant, shift and 2-isogeny sign identities verified.")
