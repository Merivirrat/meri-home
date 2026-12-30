import sympy as s
from pathlib import Path
x,u=s.symbols('x u')
P=s.sympify(Path('/tmp/v228-root/31-5050.10-c-dual-squareclass.txt').read_text(),locals={'u':x})/(-3131)
F=s.Poly(101*P,x)
H=s.Poly(F.as_expr()-F.LC()*(x-u)**9,x)
h8=s.factor(H.nth(8));print('h8',h8)
g=x**4
for k in range(3,-1,-1):
 g+=s.factor((H.nth(k+4)/h8-s.Poly(g*g,x).nth(k+4))/2)*x**k
G=[s.fraction(s.factor(s.together(H.nth(k)-h8*s.Poly(g*g,x).nth(k))))[0] for k in range(4)]
print('residual degrees',[s.degree(t,u) for t in G]);print('gcd',s.gcd_list(G));assert s.gcd_list(G)==1
roots=s.solve(h8,u);assert len(roots)==1
for r in roots:
 Q=s.Poly(H.as_expr().subs(u,r),x);print('h8=0 at',r,'degree',Q.degree());assert Q.degree()%2==1
print('PASS')
