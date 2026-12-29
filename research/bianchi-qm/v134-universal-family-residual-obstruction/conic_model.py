"""A regular two-conic/two-line model with the v112 A4 intersection quartic."""
import sympy as s,json,pathlib
b,t,x,y,z=s.symbols('b t x y z')
g=b**3+172*b-516
def reduce(f):
 n,d=s.fraction(s.cancel(f)); return s.Poly(n,b,domain=s.QQ).rem(s.Poly(g,b,domain=s.QQ)).mul(s.invert(s.Poly(d,b,domain=s.QQ),s.Poly(g,b,domain=s.QQ))).rem(s.Poly(g,b,domain=s.QQ)).as_expr()
h=(181+3*b+b*b)/9
quart=t**4-(4*h+2)*t*t+(40*h/3)*t+1-4*h
C=y*z-x*x
D=y*y-(4*h+2)*x*x+(40*h/3)*x*z+(1-4*h)*z*z
L=[s.Matrix([1,1,1]),s.Matrix([1,2,3])]
assert s.expand(D.subs({x:t,y:t*t,z:1},simultaneous=True)-quart)==0
A=[s.hessian(Q,(x,y,z))/2 for Q in [C,D]]
vals={'conic determinants':[reduce(a.det())for a in A],'conic intersection discriminant':reduce(s.discriminant(quart,t))}
vals['line-conic dual tangency tests']=[reduce((u.T*a.adjugate()*u)[0])for a in A for u in L]
vals['line-conic intersection resultants']=[reduce(s.resultant(quart,u[0]*t+u[1]*t*t+u[2],t))for u in L]
p=L[0].cross(L[1]);vals['line-pair point values']=[reduce(Q.subs(dict(zip((x,y,z),p)),simultaneous=True))for Q in (C,D)]
for k,v in vals.items():
 v=v if isinstance(v,list) else [v]
 assert all(a!=0 for a in v),(k,v)
 print(k,v)
# Verify square discriminant over F0 independently.
a=reduce(s.discriminant(quart,t));root=(815104*b*b+2334720*b+146870272)/729;assert reduce(a-root**2)==0;print('quartic discriminant',a,'exact square root',root)
print('branch model:',D,'lines',L)
print('Regular exact model with Z(T) intersection. No Picard18 or Galois match is asserted.')
