"""Compact cyclic quartic generator, algebraic proof by exact change of basis."""
import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'p3_reconstructed.json').read_text())
r,w,t=S.symbols('r w t')
def poly(cs):return sum((S.Rational(a)+S.Rational(b)*w)*r**i for i,(a,b)in enumerate(cs))
R=poly(D['R_ascending']);B=poly(D['u1_ascending']);C=poly(D['c_ascending'])
G=S.groebner([R,w*w+19],r,w,domain=S.QQ,order='lex')
def red(x):return G.reduce(S.expand(x))[1]
t0=(1996815260373-225959638197*w)/S.Integer(42881814500)+(9088507941426-751132519614*w)*r/S.Integer(10720453625)+(58577751850896+364112853696*w)*r*r/S.Integer(10720453625)+(S.Rational(18247304682288,2144090725)+S.Rational(13385500969104,10720453625)*w)*r**3
assert red(t0**4-30*t0**2-3)==0
basis=[r**i*w**j for i in range(4)for j in range(2)]
def vec(x):
 p=S.Poly(red(x),r,w)
 return S.Matrix([p.coeff_monomial(m)for m in basis])
basis2=[red(t0**i*w**j)for i in range(4)for j in range(2)]
mat=S.Matrix.hstack(*(vec(m)for m in basis2))
assert mat.det()!=0
IV=mat.inv()
def coords(x):return list(map(str,IV*vec(x)))
out={'equation':'t^4-30t^2-3=0','basis':['1','w','t','wt','t²','wt²','t³','wt³'],
     'r':coords(r),'u1':coords(B),'C':coords(C)}
print('small quartic generator change of basis:',out,flush=True)
(here/'p3_small_field.json').write_text(json.dumps(out,indent=2)+'\n')
