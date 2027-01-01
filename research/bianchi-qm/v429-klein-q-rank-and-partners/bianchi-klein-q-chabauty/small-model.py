"""Halberstadt--Kraus model, PSS Eq. (7.4), and its exact normalized j-map."""
from pathlib import Path
import sympy as S
x,y,z=S.symbols('x y z');v=(x,y,z)
a=-1;b=1
F=S.Poly(a*x**4+7*b*x**3*z+3*x*x*y*y-3*a*a*x*x*z*z-6*b*x*y*z*z-5*a*b*x*z**3+2*y**3*z+3*a*y*y*z*z+2*a*a*y*z**3-4*b*b*z**4,*v,domain=S.QQ)
def poly(m):return S.Poly(m,*v,domain=S.QQ)
def pp(m):
    q=poly(m);_,q=q.clear_denoms();_,q=q.primitive();return q
hd=S.hessian(F.as_expr(),v);H=pp(hd.det(method='domain-ge'));g=S.Matrix([S.diff(H.as_expr(),t) for t in v])
J=pp(hd.row_join(g).col_join(g.T.row_join(S.zeros(1))).det(method='domain-ge'))
L=pp(S.Matrix([[S.diff(p.as_expr(),t) for t in v] for p in (F,H,J)]).det(method='domain-ge'))
A,B,C=[p.rem(F) for p in (J**3,H**7,L**2)]
mon=sorted(set(A.monoms())|set(B.monoms())|set(C.monoms()))
k,l=S.Matrix([[B.coeff_monomial(m),C.coeff_monomial(m)] for m in mon]).gauss_jordan_solve(S.Matrix([A.coeff_monomial(m) for m in mon]))[0]
assert k and l and (A-B*k-C*l).is_zero
pt={x:0,y:1,z:0};j0=S.cancel(1728*J.as_expr().subs(pt)**3/(k*H.as_expr().subs(pt)**7))
assert j0==S.Rational(-6912,23)
def gp(q):return str(q.as_expr()).replace('**','^')
Path('bianchi-klein-q-chabauty/small-data.gp').write_text(f'Fs={gp(F)};\nHs={gp(H)};\nJs={gp(J)};\nks={k};\n')
print('PASS small direct model invariant identity k,l',k,l,'reference j',j0)
