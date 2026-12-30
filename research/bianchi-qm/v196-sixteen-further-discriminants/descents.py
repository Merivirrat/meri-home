import sympy as S
u,V,X,Y,w,x,y,a,b,k,m,c = S.symbols('u V X Y w x y a b k m c')
# Work polynomially modulo w^2=w2 and V^2=w2+B*u^2+A*u^4
for D,w2,B,A,q,shift,k0 in [(15,-3,-82,-27,324,82,6400),(14,-1,13,-128,512,-13,-343)]:
 G=w2+B*u*u+A*u**4
 X0=2*w*(V+w)/u**2
 Y0=(X0**2-q)*u/(2*w)
 def red(p):
  p=S.cancel(p)
  n,d=S.fraction(p)
  n=S.rem(S.rem(n,V*V-G,V),w*w-w2,w)
  return S.cancel(n/d)
 assert red(Y0**2-(X0**2-q)*(X0-shift))==0
 X1=X0.subs(w,-w); Y1=Y0.subs(w,-w)
 assert red((X1-shift)*(X0-shift)-k0)==0
 assert red((X0-shift)**2*Y1+k0*Y0)==0
 # sign-change AL product u,V -> -u,-V
 assert red((X0.subs({u:-u,V:-V})-shift)*(X0-shift)-k0)==0
 assert red((X0-shift)**2*Y0.subs({u:-u,V:-V})+k0*Y0)==0
 print(D,'quartic-to-elliptic and AL descent identities')
# general descent cocycle identity with b²=a(a²+c*a+k), y²=x(x²+c*x+k)
g=(y-(b/a)*x)/(x-k/a)
gt=g.subs({x:k/x,y:-k*y/x**2},simultaneous=True)
n=S.fraction(S.cancel(g*gt-a))[0]
assert S.rem(S.rem(n,y*y-x*(x*x+c*x+k),y),b*b-a*(a*a+c*a+k),b)==0
print('descent function norm identity')
for D,m,A,B,C in [(21,7,-7,94,-343),(33,9,-3,-10,-243)]:
 F=A*x**4+B*x*x+C
 assert S.cancel(F.subs(x,m/x)*x**4-m*m*F)==0
 assert F.subs(x*x,m)!=0 and F.subs(x*x,-m)!=0
 print(D,'extra translation identities', B-2*A*m)
