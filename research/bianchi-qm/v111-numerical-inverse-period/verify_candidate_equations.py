"""Exact signed-pentagon invariant inverse from numerically reconstructed orbit polynomials.
The PSLQ input remains a candidate until its algebraic branch is verified.
"""
import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
b,l,z,x=S.symbols('b l z x') # l=L6 third coordinate
D=json.loads((here/'agent_orbit_polynomials.json').read_text())
P=S.Poly(S.sympify(D['quartic'],locals={'b':b,'x':x}),x)
Q=S.Poly(S.sympify(D['sextic'],locals={'b':b,'x':x}),x)
scale=S.Integer(D['scale'])
u=l*(z+1)**2;m=l*(z-1)**2;n=l*(z*z+3-u) # s*v=m,s+v=n
A=u*l-m-l+n-u; C=l*(u-1)
E=u*(l-1); F=u*l-m
# [134]=l-v,[146]=l-s; squares pair sum/product.
BWs=(2*l*l-2*l*n+n*n-2*m)
BWp=(l*l-l*n+m)**2
# [124]=s-u,[145]=v-u
DRs=2*u*u-2*u*n+n*n-2*m; DRp=(u*u-u*n+m)**2
# [125]=m-v,[136]=m-s
STs=2*m*m-2*m*n+n*n-2*m; STp=(m*m-m*n+m)**2
four=[1,-BWs,BWp]
def pmul(a,b):
 q=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):q[i+j]+=x*y
 return [S.expand(x)for x in q]
four=pmul(pmul(four,[1,-A*A]),[1,-C*C])
six=pmul(pmul([1,-DRs,DRp],[1,-STs,STp]),[1,-E*E]);six=pmul(six,[1,-F*F])
total=-four[1]-six[1]
# use first moments: trace4 and second coefficient of quartic
f1=S.factor(scale*(-four[1])+P.nth(3)*total)
f2=S.factor(scale**3*four[3]-P.nth(1)*total**3)
print('equations degrees',S.Poly(f1,l,z).total_degree(),S.Poly(f2,l,z).total_degree(),flush=True)
print('f1 fact',S.factor(f1),flush=True)
# l=0 forbidden. Cancel common monomial factors l,z where relevant (z=0 may be allowed)
def primitive_l(f):
 poly=S.Poly(f,l)
 n=min(m[0]for m,c in poly.terms())
 return S.cancel(f/l**n)
f1=primitive_l(f1);f2=primitive_l(f2)
print('deg l',S.degree(f1,l),S.degree(f2,l),'deg z',S.degree(f1,z),S.degree(f2,z),flush=True)
# Exact algebraic branch from the quartic selected by the numerical solution.
F=b**3+172*b-516
Z=z**4+(-4*b*b/9-4*b/3-S.Rational(742,9))*z*z+(40*b*b/27+40*b/9+S.Rational(7240,27))*z-4*b*b/9-4*b/3-S.Rational(715,9)
Z=S.Poly(Z,z,b,domain=S.QQ).as_expr()
G=S.groebner([f1,Z,F],l,z,b,domain=S.QQ,order='lex')
print('G basis degrees',[(q.degree(l),q.degree(z),q.degree(b))for q in G.polys],flush=True)
for n,poly,rr in [(4,P,four),(6,Q,six)]:
 for i in range(1,n+1):
  rem=G.reduce(S.expand(scale**i*rr[i]-poly.nth(n-i)*total**i))[1]
  print('exact coefficient',n,i,'zero?',rem==0,flush=True)
  if rem!=0:raise RuntimeError('not all branch identities')
out={'b':str(F),'z':str(Z),'l_equation':str(f1),'groebner_basis':[str(q.as_expr()) for q in G.polys],'u':'l*(z+1)^2','sum_sv':'l*(z^2+3-u)','product_sv':'l*(z-1)^2'}
(here/'candidate_exact_equations.json').write_text(json.dumps(out,indent=2)+'\n')
