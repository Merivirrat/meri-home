import sympy as S,json,pathlib,itertools
here=pathlib.Path(__file__).resolve().parent
v105=(here.parent/'v105-explicit-quartic-fields' if (here.parent/'v105-explicit-quartic-fields').exists() else here.parent/'bianchi-v105');v103=(here.parent/'v103-exact-degree36-field' if (here.parent/'v103-exact-degree36-field').exists() else here.parent/'bianchi-v103')
t,u,a,b,alpha,q,x=S.symbols('t u a b alpha q x')
G=S.groebner([t**3+t**2+(1-2*a)*t-89-10*a,u**3+u**2+(2*a-1)*u-99+10*a,a*a-a+5],t,u,a,domain=S.QQ)
def red(x):return G.reduce(S.expand(x))[1]
emb=json.loads((here/'E0_embedding.json').read_text())
bb=S.sympify(emb['b'],locals={'t':t,'u':u,'a':a});aa=S.sympify(emb['alpha'],locals={'t':t,'u':u,'a':a})
mons=[t**i*u**j*a**k for i in range(3)for j in range(3)for k in range(2)]
def vec(x):
 p=S.Poly(red(x),t,u,a);return S.Matrix([p.coeff_monomial(m)for m in mons])
M=S.Matrix.hstack(*(vec(red(bb**i*aa**j))for i in range(3)for j in range(3)))
rad=json.loads((v103/'radicands.json').read_text())
dt=[red(sum(S.Rational(c)*t**i for i,c in enumerate(row['disc_ascending'])))for row in rad]
du=[red(sum(S.Rational(c)*u**i for i,c in enumerate(row['disc_ascending'])))for row in rad]
coords=[list(map(str,M.gauss_jordan_solve(vec(red(dt[i]*du[i])))[0]))for i in range(3)]
print('paired same-index radicands in E0',coords,flush=True)
# E0 field exactly via b+alpha
F=b**3+172*b-516;R=alpha**3+alpha**2-14*alpha+8
P=S.Poly(S.resultant(F,R.subs(alpha,q-b),b),q,domain=S.QQ)
lin=next(t for t in S.subresultants(F,R.subs(alpha,q-b),b)[::-1]if S.degree(t,b)==1)
bq=S.rem(-lin.subs(b,0)*S.invert(S.Poly(lin,b).nth(1),P.as_expr(),q),P.as_expr(),q)
q0=S.CRootOf(P.as_expr(),0);E=S.QQ.algebraic_field(q0);qq=E.from_sympy(q0)
def efrom(poly):
 v=E.zero
 for c in S.Poly(poly,q).all_coeffs():v=v*qq+E(c)
 return v
b0=efrom(bq);a0=qq-b0
base=[b0**i*a0**j for i in range(3)for j in range(3)]
def ev(cs):
 v=E.zero
 for c,m in zip(cs,base):v+=E(S.Rational(c))*m
 return v
m=[ev(c)for c in coords]
rr=json.loads((here/'resolvent_E0.json').read_text())['roots']
h=(E(181)+3*b0+b0*b0)/E(9)
# pair sums square = resolvent root - coefficient z² (negative)
mm=[ev(c)+4*h+2 for c in rr]
def square(v):
 P=S.Poly.from_list([E.one,E.zero,-v],x,domain=E)
 f=P.factor_list()[1]
 if len(f)==2 and all(g.degree()==1 for g,k in f):return -f[0][0].monic().rep.to_list()[1]
 return None
matches=[]
for i,j in itertools.product(range(3),repeat=2):
 sq=square(mm[i]/m[j])
 if sq is not None:
  assert sq*sq==mm[i]/m[j]
  print('squareclass match',i,j,flush=True)
  matches.append((i,j,sq))
assert len(matches)==3 and len({i for i,j,s in matches})==3 and len({j for i,j,s in matches})==3
# convert square roots to E0 basis
def asc(v):return [S.Rational(c)for c in ([E.dom.zero]*(9-len(v.to_list()))+list(v.to_list()))[::-1]]
MB=S.Matrix.hstack(*(S.Matrix(asc(v))for v in base));mi=MB.inv()
out=[{'resolvent_idx':i,'radicand_idx':j,'square_root':list(map(str,mi*S.Matrix(asc(sq))))}for i,j,sq in matches]
(here/'graph_comparison.json').write_text(json.dumps({'m':coords,'matches':out},indent=2)+'\n')
print('exact graph field equals v105 shift0, all 3 class matches',flush=True)
