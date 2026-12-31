from sympy import *
X,t,u,v,n,d,L=symbols("X t u v n d L",nonzero=True)
C=lambda q:factor(cancel(q))
f=lambda x:-27*x**3+81*x-46
F=lambda x:27*x**2+46*x+27
for eps,x0,A,B,num,den in [(1,3,-234,-135,-33*X-68,18*X+33),(-1,75,-18,-3375,21*X-32,18*X-21)]:
 r=-2*eps
 x=f(r)/(X-r)-x0
 assert C(f(r)**2*(X-r)*f(X)/(X-r)**4-x*(x*x+A*x+B))==0
 M=num/den
 assert C(x.subs(X,M)-B/x)==0
 assert C(-F(t**3)*(t+eps)**2/t**4-((X-r)*f(X)).subs(X,t+1/t))==0
assert C((-33*X-68)*(18*X-21)-(21*X-32)*(18*X+33)+108*(9*X**2+6*X-23))==0
assert C(f(X)+(3*X-2)*(9*X**2+6*X-23))==0
a=symbols("a",nonzero=True)
xa=L*u+1/(L*u);xb=L*a+1/(L*a)
for expr in [xa*xb-(L**2*n+v**2/n-2+L/(d*n)),xa+xb-(L*v+L**2*v/(d*n))]:
 assert C(expr.subs({n:u*a,v:u+a,d:L**3}))==0
for sign in (-1,1):
 t0=(1+sign*2*sqrt(-2))/3
 assert simplify(expand_complex(F(t0**3)))==0
print("PASS: both elliptic quotients and group translations, coincidence divisor, pure-cubic coefficient identities, exceptional conjugate pair.")
