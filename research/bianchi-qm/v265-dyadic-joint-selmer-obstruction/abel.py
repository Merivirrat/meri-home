import sympy as s
x,w,t,a,b,c,d=s.symbols('x w w0 a b c d')
f=a*x**4+b*x**3+c*x*x+d*x+t*t
# Monic reciprocal: y1=w/(t*x^2), v=1/x
v=1/x
b1,c1,d1,e1=[h/t**2 for h in (d,c,b,a)]
h0=c1/2-b1*b1/8
u=w/(t*x*x)+v*v+b1*v/2+h0
kc=d1-b1*h0
A2=(b1*b1-16*h0)/4
X=9*t*t*(2*u+A2/3)
Y=27*t**3*(4*u*v+b1*u+kc)
I=12*a*t*t-3*b*d+c*c
J=72*a*c*t*t+9*b*c*d-27*a*d*d-27*b*b*t*t-2*c**3
assert s.cancel(X-(18*t*w+18*t*t+9*d*x+3*c*x*x)/(x*x))==0
z=s.cancel((Y**2-X**3+27*I*X+27*J)*x**6)
assert s.rem(s.together(z).as_numer_denom()[0],w*w-f,w).expand()==0
print("PASS universal binary-quartic pointed Abel map; X−s squareclass formula, arbitrary coefficients.")
