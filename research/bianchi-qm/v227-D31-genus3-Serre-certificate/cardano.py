import sympy as s
a,t,z=s.symbols('a t z')
delta=t**3;B=(a**3-delta)/27
def red(e):
 n,d=s.fraction(s.cancel(e))
 return s.rem(s.expand(n),z*z+z+1,z),s.rem(s.expand(d),z*z+z+1,z)
def eq(e):
 n,d=red(e);assert n==0,(n,d)
def Q(t):return (-(a*a+a*t+t*t)/9,(a-z*t)*(a*a+a*t+t*t)/27)
x,y=Q(t);eq(y*y+a*x*y+B*y-x**3)
eq(x**3+a*a*x*x/3+a*B*x+B**2)
lam=y/x
xx=lam*lam+a*lam-x;yy=-(lam+a)*xx-B
X,Y=Q(z*z*t)
eq(xx-X);eq(yy-Y)
print('PASS symbolic cubic and Q(t)+P=Q(zeta^2*t)')
