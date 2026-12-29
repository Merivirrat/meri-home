"""Expand the three degree-four field templates over a common explicit F.
Requires only SymPy; coefficients are exact rational.
"""
import sympy as S,json,pathlib
HERE=pathlib.Path(__file__).resolve().parent
RAD=HERE.parent/'v103-exact-degree36-field'/'radicands.json'
if not RAD.exists():RAD=HERE.parent/'bianchi-v103'/'radicands.json'
t,u,a=S.symbols('t u a')
G=S.groebner([t**3+t**2+(1-2*a)*t-89-10*a,
              u**3+u**2+(2*a-1)*u-99+10*a,a*a-a+5],t,u,a,domain=S.QQ,order='lex')
assert set(G.polys[0].gens)=={t,u,a}
def red(x):return G.reduce(S.expand(x))[1]
def ev(cs,y):return red(sum(S.Rational(c)*y**i for i,c in enumerate(cs)))
A=(HERE/'field_templates.json')
if not A.exists():raise SystemExit('run explicit_fields.py first')
data=json.loads(A.read_text());D=json.loads(RAD.read_text())
assert red(ev(data['a_asc'],t)-a)==0 and red(ev(data['a_asc'],u)-(1-a))==0
tt=[t,ev(data['sigma_asc'],t),ev(data['sigma2_asc'],t)]
uu=[u,ev(data['sigma_asc'],u),ev(data['sigma2_asc'],u)]
theta=red(sum(x*y for x,y in zip(tt,uu)))
print('theta =',theta,flush=True)
mons=[t**i*u**j*a**k for i in range(3) for j in range(3) for k in range(2)]
def vec(x):
    p=S.Poly(red(x),t,u,a,domain=S.QQ)
    return S.Matrix([p.coeff_monomial(m) for m in mons])
basis=[S.Integer(1),a,theta,red(a*theta),red(theta**2),red(a*theta**2)]
B=S.Matrix.hstack(*(vec(x) for x in basis)); assert B.rank()==6
def coords(x):
    c=B.gauss_jordan_solve(vec(x))[0]
    assert red(sum(ci*bi for ci,bi in zip(c,basis))-x)==0
    return list(map(str,c))
cub=coords(red(theta**3));print('theta^3 coordinates [1,a,theta,a theta,theta²,a theta²]',cub,flush=True)
dt=[ev(row['disc_ascending'],t) for row in D]
du=[ev(row['disc_ascending'],u) for row in D]
s=S.Rational(data['s_all_pairings'])
out=[]
for j in range(3):
    m=[red(dt[i]*du[(j+i)%3]) for i in range(3)]
    assert red(m[0]*m[1]*m[2]-s*s)==0
    e1=red(sum(m));e2=red(m[0]*m[1]+m[1]*m[2]+m[2]*m[0])
    q2=coords(-2*e1);q0=coords(red(e1**2-4*e2))
    out.append({'pairing_shift':j,'q2':q2,'q1':str(-8*s),'q0':q0,'e1':coords(e1),'e2':coords(e2),'m_tu_repr':str(m[0])})
    print('pairing',j,'q2',q2,'q1',-8*s,'q0',q0,flush=True)
dataout={'basis':['1','a','theta','a*theta','theta^2','a*theta^2'],
         'a_relation':'a^2-a+5=0','theta_tu_representation':str(theta),'theta_cubed':cub,
         'quartics':out}
(HERE/'quartics.json').write_text(json.dumps(dataout,indent=2)+'\n')
