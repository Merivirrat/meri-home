"""Halberstadt--Kraus model, PSS Eq. (7.4), and its exact normalized j-map."""
from pathlib import Path
import sympy as S
x,y,z=S.symbols('x y z');v=(x,y,z)
a=-1;b=1
F=S.Poly(-a*a*x**4+a*(3*a**3+19*b*b)*y**4+3*z**4+6*a*a*y*y*z*z+6*a*z*z*x*x-6*(a**3+6*b*b)*x*x*y*y-12*a*b*y*y*z*x+18*b*z*z*x*y+2*a*b*x**3*y-12*b*x**3*z-2*(4*a**3+21*b*b)*y**3*z+2*a*a*b*y**3*x-8*a*z**3*y,*v,domain=S.QQ)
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
for pt in [{x:-1,y:-1,z:1},{x:12,y:-21,z:20}]:
    assert F.as_expr().subs(pt)==0
    print("anti point",pt,"j",S.cancel(1728*J.as_expr().subs(pt)**3/(k*H.as_expr().subs(pt)**7)))
def gp(q):return str(q.as_expr()).replace('**','^')
Path('bianchi-klein-q-chabauty/anti-jmap-data.gp').write_text(f'Fa={gp(F)};\nHa={gp(H)};\nJa={gp(J)};\nka={k};\n')
print('PASS small anti model invariant identity k,l',k,l)
