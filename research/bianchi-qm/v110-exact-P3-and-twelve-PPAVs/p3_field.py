import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'p3_reconstructed.json').read_text())
r,w,z=S.symbols('r w z')
def poly(cs):return sum((S.Rational(a)+S.Rational(b)*w)*r**i for i,(a,b)in enumerate(cs))
R=poly(D['R_ascending']);B=poly(D['u1_ascending']);C=poly(D['c_ascending'])
P=S.Poly(S.resultant(R,w*w+19,w),r,domain=S.QQ).monic()
# R=R0+w R1, hence w=-R0(r)/R1(r), exact in absolute field
R0=S.expand(R).subs(w,0);R1=S.expand(R).coeff(w,1)
winv=S.invert(R1,P.as_expr(),r)
wr=S.rem(-R0*winv,P.as_expr(),r);assert S.rem(wr*wr+19,P.as_expr(),r)==0
root=S.CRootOf(P.as_expr(),0);L=S.QQ.algebraic_field(root);t=L.from_sympy(root)
def fromexpr(f):
 out=L.zero
 for c in S.Poly(f,r).all_coeffs():out=out*t+L(c)
 return out
W=fromexpr(wr)
def conv(expr):return fromexpr(S.rem(expr.subs(w,wr),P.as_expr(),r))
def ev(v,y):
 o=L.zero
 for c in v.to_list():o=o*y+L(c)
 return o
rco=S.Poly(R,r).all_coeffs()
p=S.Poly.from_list([conv(c)for c in rco],z,domain=L)
fac=p.factor_list()[1];print('relative factors',[(f.degree(),m)for f,m in fac],flush=True)
if all(f.degree()==1 for f,m in fac):
 roots=[-f.monic().rep.to_list()[1]for f,m in fac]
 print('roots all in L',len(roots),flush=True)
 assert all(ev(W,x)==W for x in roots)
 cyc=None
 for x in roots:
  xx=ev(x,x)
  if xx==t:continue
  xxx=ev(x,xx)
  if ev(x,xxx)==t:cyc=x;break
 assert cyc is not None
 print('cyclic order4 generator',list(map(str,cyc.to_list())),flush=True)
# D0 coefficient square: use exact f6−C
D0=conv(2*(1434672+618192*w)-C)
p2=S.Poly.from_list([L.one,L.zero,-D0],z,domain=L)
fs=p2.factor_list()[1]
print('D0 square test degrees',[(f.degree(),m)for f,m in fs],flush=True)
assert len(fs)==1 and fs[0][0].degree()==2
ratio=ev(D0,cyc)/D0
rf=S.Poly.from_list([L.one,L.zero,-ratio],z,domain=L).factor_list()[1]
assert len(rf)==2 and all(q.degree()==1 for q,m in rf)
b=-rf[0][0].monic().rep.to_list()[1]
assert b*b==ratio
bb=b
for _ in range(3):bb=b*ev(bb,cyc)
assert bb==-L.one # full order eight lift
print('sigma lift multiplier norm = -1, full torsion field cyclic8',flush=True)
def asc(v):return [S.Rational(c) for c in ([L.dom.zero]*(8-len(v.to_list()))+list(v.to_list()))[::-1]]
basis=[t**i*W**j for i in range(4)for j in range(2)]
mat=S.Matrix.hstack(*(S.Matrix(asc(v))for v in basis))
def relative(v):return [str(c)for c in mat.inv()*S.Matrix(asc(v))]
out={'R_basis':['1','w','r','w*r','r²','w*r²','r³','w*r³'],
     'sigma_r':relative(cyc),'sigma_h3_over_h3':relative(b)}
(here/'p3_automorphisms.json').write_text(json.dumps(out,indent=2)+'\n')
print('relative expressions',out,flush=True)
