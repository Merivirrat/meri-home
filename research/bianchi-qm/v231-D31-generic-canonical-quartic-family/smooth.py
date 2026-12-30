import sympy as s,json
D=json.load(open('family.json'));x,y,z,u=s.symbols('x y z u')
f=sum(s.sympify(c['polynomial'])*x**c['monomial'][0]*y**c['monomial'][1]*z**c['monomial'][2] for c in D['coefficients'])
g=f.subs(u,-1)
for p in [103,107,109,113,127,131,137,139,149,151,157,163]:
 if all(s.groebner([g.subs(var,1)]+[s.diff(g.subs(var,1),w) for w in [x,y,z] if w!=var],*[w for w in [x,y,z] if w!=var],modulus=p).polys[0].as_expr()==1 for var in [x,y,z]):
  print('smooth u=-1 at p=',p);break
else: raise Exception('no smooth prime')
