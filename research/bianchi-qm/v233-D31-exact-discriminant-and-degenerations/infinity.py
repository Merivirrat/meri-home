import sympy as s,json
u,v,x,y,z=s.symbols('u v x y z')
d=json.load(open('family.json'))
f=sum(s.sympify(c['polynomial'])*x**c['monomial'][0]*y**c['monomial'][1]*z**c['monomial'][2] for c in d['coefficients'])
g=s.expand(v**4*f.subs({u:1/v,z:v*z}))
assert min(term.as_powers_dict().get(v,0) for term in s.Add.make_args(g))>=0
assert s.expand(g.subs(v,0)+839808000*(x*x+31*y*y)**2)==0
print('infinity fiber',s.factor(g.subs(v,0)))
print('linear coefficient',s.factor(g.coeff(v,1)))
print('discriminant order',4*27+36-129)
