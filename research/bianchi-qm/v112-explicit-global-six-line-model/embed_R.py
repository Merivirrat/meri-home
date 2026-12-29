import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent;v105=(here.parent/'v105-explicit-quartic-fields' if (here.parent/'v105-explicit-quartic-fields').exists() else here.parent/'bianchi-v105')
t,u,a=S.symbols('t u a')
G=S.groebner([t**3+t**2+(1-2*a)*t-89-10*a,u**3+u**2+(2*a-1)*u-99+10*a,a*a-a+5],t,u,a,domain=S.QQ,order='lex')
def red(x):return G.reduce(S.expand(x))[1]
def ev(cs,y):return red(sum(S.Rational(c)*y**i for i,c in enumerate(cs)))
v=json.loads((v105/'field_templates.json').read_text())
tt=[t,ev(v['sigma_asc'],t),ev(v['sigma2_asc'],t)]
uu=[u,ev(v['sigma_asc'],u),ev(v['sigma2_asc'],u)]
theta=red(sum(x*y for x,y in zip(tt,uu)))
b=red((4*theta**2-175*theta-95)/1729)
p=red(tt[0]*uu[0]+tt[1]*uu[2]+tt[2]*uu[1]);p2=red(p*p)
mons=[t**i*u**j*a**k for i in range(3)for j in range(3)for k in range(2)]
def vec(x):
 q=S.Poly(red(x),t,u,a);return S.Matrix([q.coeff_monomial(m)for m in mons])
M=S.Matrix.hstack(vec(1),vec(p),vec(p2))
co=M.gauss_jordan_solve(vec(red(p*p2)))[0]
r=S.symbols('r');pol=r**3-co[2]*r*r-co[1]*r-co[0]
print('p minimal polynomial',pol,flush=True)
r0=S.CRootOf(pol,0);L=S.QQ.algebraic_field(r0);rr=L.from_sympy(r0)
x=S.symbols('x');R=S.Poly(x**3+x*x-14*x+8,x,domain=L)
f=R.factor_list()[1];assert len(f)==3 and all(z.degree()==1 for z,m in f)
def evv(v):
 z=S.Integer(0)
 for c in v.to_list():z=red(z*p+S.Rational(c))
 return z
alpha=evv(-f[0][0].monic().rep.to_list()[1])
assert red(alpha**3+alpha**2-14*alpha+8)==0
out={'b':str(b),'alpha':str(alpha),'p':str(p),'p_polynomial':str(pol)}
(here/'E0_embedding.json').write_text(json.dumps(out,indent=2)+'\n')
print('alpha=',alpha,flush=True)
