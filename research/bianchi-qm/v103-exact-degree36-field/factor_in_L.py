import sympy as S
T,x=S.symbols('T x')
P=T**6+2*T**5+T**4-188*T**3-169*T**2+190*T+9311
D=S.QQ.alg_field if hasattr(S.QQ,'alg_field') else S.QQ.algebraic_field
r=S.CRootOf(P,0);F=D(r);rr=F.from_sympy(r)
A=(rr**3+rr**2+rr-89)/(2*rr+10);assert A*A-A+5==F.zero
w=2*A-1
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
coeffs=[F(aa)+F(bb)*w for aa,bb in pairs]
pol=S.Poly.from_list(coeffs[::-1],gens=x,domain=F)
print('field',F.ext,'K generator',F.to_sympy(A),flush=True)
fl=pol.factor_list();print('degrees',[(g.degree(),m) for g,m in fl[1]],flush=True)
for g,m in fl[1]:
 g=g.monic()
 print('factor',g.as_expr(),flush=True)
 if g.degree()==2:
  a,b,c=g.rep.to_list();D=b*b-4*a*c
  print('disc coefficients',D.to_list(),flush=True)
