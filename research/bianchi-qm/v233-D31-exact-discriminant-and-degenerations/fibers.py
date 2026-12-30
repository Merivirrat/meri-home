import sympy as s,json
u,x,y,z=s.symbols('u x y z')
data=json.load(open('family.json'));p={tuple(c['monomial']):s.Poly(s.sympify(c['polynomial']),u,domain=s.QQ) for c in data['coefficients']}
P=s.Poly(10077696000000*u**9-80705548800000*u**8+156399543360000*u**7-96960150738000*u**6-32349474144000*u**5+69265755212400*u**4-28534081960800*u**3-13464936180*u**2+2659075544880*u-489014528231,u,domain=s.QQ)
Q=s.Poly(10*u**3-1,u,domain=s.QQ)
assert P.is_irreducible and Q.is_irreducible
def red(v):return s.Poly(v,u,domain=s.QQ).rem(P).as_expr()
a=p[(4,0,0)].invert(P).as_expr()
r={m:red(c.as_expr()*a) for m,c in p.items()}
b=red(r[(3,1,0)]/2);c=red(r[(3,0,1)]/2)
d=red((r[(2,2,0)]-b*b)/2);e=red((r[(2,1,1)]-2*b*c)/2);f=red((r[(2,0,2)]-c*c)/2)
conic=x*x+b*x*y+c*x*z+d*y*y+e*y*z+f*z*z
sq=s.Poly(conic**2,x,y,z)
for m,v in sq.terms(): assert red(v-r[m])==0
G=s.Matrix([[1,b/2,c/2],[b/2,d,e/2],[c/2,e/2,f]])
assert red(G.det())!=0
print('P9 fiber: smooth conic squared, all 15 coefficients matched')
assert all(p[m].rem(Q).is_zero for m in [(0,0,4),(0,1,3),(1,0,3)])
node=(4*p[(2,0,2)]*p[(0,2,2)]-p[(1,1,2)]**2).rem(Q)
assert not node.is_zero
print('cubic fiber: ordinary node [0:0:1], Hessian determinant remainder',node.as_expr())
