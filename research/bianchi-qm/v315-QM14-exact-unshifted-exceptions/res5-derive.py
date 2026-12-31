import sympy as S
h,d,z=S.symbols('h d z')
red=lambda F:S.Poly(S.expand(F),d).rem(S.Poly(d*d+7,d)).as_expr()
p=2*h-7/h+d;q=h*h+h*d;r=7/h-h+2*d
alpha=(-13+7*d)/32
R=red((z-r)*(z*z+p*z+q)**2)
A=S.factor(-7/(32*R.expand().coeff(z,1).coeff(d,1)))
E=S.factor(red(A*R+alpha*z))
assert not E.has(d)
V=red((z*z+p*z+q)*(z*z+p.xreplace({d:-d})*z+q.xreplace({d:-d})))
W=S.factor((z*E.diff(z)-E)/V)
zc=S.factor(-W.subs(z,0)/W.diff(z)); condition=S.factor(E.subs(z,zc))
print('A=',A,'zc=',zc,'condition=',condition,flush=True)
print('E=',E)
f5=S.factor(E.subs(h,-S.Rational(7,5)))
print('f5/z=',f5,'/z')
print('discriminant=',S.factor(S.discriminant(f5-S.Symbol('t')*z,z)))
