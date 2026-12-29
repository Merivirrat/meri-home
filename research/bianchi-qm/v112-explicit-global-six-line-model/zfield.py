import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
b,z,x=S.symbols('b z x');F=b**3+172*b-516;h=(181+3*b+b*b)/9
Z=z**4-(4*h+2)*z*z+40*h*z/3+1-4*h
def red(t):return S.rem(S.expand(t),F,b)
disc=red(S.discriminant(Z,z));print('disc',S.factor(disc),flush=True)
Broot=S.CRootOf(F,0);K=S.QQ.algebraic_field(Broot)
P=S.Poly(Z.subs(b,Broot),z,domain=K);print('Z irreducible over F0',P.is_irreducible,flush=True)
print('disc square factors',[(p.degree(),m)for p,m in S.Poly(x*x-disc.subs(b,Broot),x,domain=K).factor_list()[1]],flush=True)
p=S.Poly(Z,z);a,c,d,e=[p.nth(i)for i in [3,2,1,0]]
res=x**3-c*x*x+(a*d-4*e)*x+4*c*e-a*a*e-d*d
res=sum(red(S.Poly(res,x).nth(i))*x**i for i in range(4));print('resolvent',S.factor(res),flush=True)
# exact number field degree9 E0=Q(b,alpha), alpha³+alpha²−14alpha+8
alpha=S.symbols('alpha');R=alpha**3+alpha**2-14*alpha+8
# search factor over F0(alpha) using a primitive generator q=b+alpha; use absolute irreducible resultant and extract b,alpha via subresultants.
q=S.symbols('q');Fabs=S.Poly(S.resultant(F,R.subs(alpha,q-b),b),q,domain=S.QQ);assert Fabs.degree()==9
assert Fabs.is_irreducible
# calculate linear subresultant to express b in q
subs=S.subresultants(F,R.subs(alpha,q-b),b)
lin=next(t for t in subs[::-1]if S.degree(t,b)==1)
bq=S.rem(-lin.subs(b,0)*S.invert(S.Poly(lin,b).nth(1),Fabs.as_expr(),q),Fabs.as_expr(),q)
print('primitive E0 b expression degree',S.degree(bq,q),flush=True)
q0=S.CRootOf(Fabs.as_expr(),0);E0=S.QQ.algebraic_field(q0)
def efrom(poly):
 t=E0.from_sympy(q0);v=E0.zero
 for c in S.Poly(poly,q).all_coeffs():v=v*t+E0(c)
 return v
bb=efrom(bq)
def conv(c):
 P=S.Poly(c,b);v=E0.zero
 for q in P.all_coeffs():v=v*bb+E0(q)
 return v
p=S.Poly.from_list([conv(c)for c in S.Poly(res,x).all_coeffs()],x,domain=E0)
fac=p.factor_list()[1];print('resolvent factors over E0',[(v.degree(),m)for v,m in fac],flush=True)
assert len(fac)==3 and all(v.degree()==1 for v,m in fac)
# q=b+alpha
aa=E0.from_sympy(q0)-bb
def asc(v):
 return [S.Rational(c) for c in ([E0.dom.zero]*(9-len(v.to_list()))+list(v.to_list()))[::-1]]
M=S.Matrix.hstack(*(S.Matrix(asc(bb**i*aa**j))for i in range(3)for j in range(3)))
resroots=[]
for pp,m in fac:
 r0=-pp.monic().rep.to_list()[1]
 rc=list(map(str,M.inv()*S.Matrix(asc(r0))))
 resroots.append(rc)
print('resolvent roots in E0 basis',resroots,flush=True)
(here/'resolvent_E0.json').write_text(json.dumps({'basis':['b^i alpha^j, i=0..2,j=0..2'],'roots':resroots},indent=2)+'\n')
