"""Exact classical ternary covariants and j-normalization on both compact Klein curves."""
from pathlib import Path
import ast
import sympy as S
D=Path('bianchi-mod7-axis-quartic')
data={}
for ln in (D/'compact-data.gp').read_text().splitlines():
    k,v=ln.rstrip(';').split('=',1);data[k]=ast.literal_eval(v)
x,y,z=S.symbols('x y z');v=(x,y,z)
def poly(m):return S.Poly(m,*v,domain=S.QQ)
def pp(m):
    q=poly(m);_,q=q.clear_denoms();_,q=q.primitive();return q
def gp(p):return str(p.as_expr()).replace('**','^')
out=[]
for i in (1,2):
    F=poly(sum(c*x**a*y**b*z**d for c,(a,b,d) in zip(data['co'+str(i)],data['mon'])))
    hd=S.hessian(F.as_expr(),v)
    H=pp(hd.det(method='domain-ge'))
    gradH=S.Matrix([S.diff(H.as_expr(),t) for t in v])
    bordered=hd.row_join(gradH).col_join(gradH.T.row_join(S.zeros(1)))
    J=pp(bordered.det(method='domain-ge'))
    M=S.Matrix([[S.diff(p.as_expr(),t) for t in v] for p in (F,H,J)])
    L=pp(M.det(method='domain-ge'))
    assert [q.total_degree() for q in (F,H,J,L)]==[4,6,14,21]
    # Homogeneous reductions in lex order modulo F.
    def rem(p): return p.rem(F)
    assert all(not rem(p).is_zero for p in (H,J,L))
    a=rem(J**3);b=rem(H**7);c=rem(L**2)
    mon=sorted(set(a.monoms())|set(b.monoms())|set(c.monoms()))
    r=S.Matrix([[b.coeff_monomial(m),c.coeff_monomial(m)] for m in mon])
    w=S.Matrix([a.coeff_monomial(m) for m in mon])
    k,l=r.gauss_jordan_solve(w)[0]
    assert k and l and (a-b*k-c*l).is_zero
    print("orientation",i,"covariant degrees",[q.total_degree() for q in (F,H,J,L)],"k=",k,"l=",l,flush=True)
    out += [f"F{i}={gp(F)};",f"H{i}={gp(H)};",f"J{i}={gp(J)};",f"k{i}={k};"]
(D/'jmap-data.gp').write_text('\n'.join(out)+'\n')
print("PASS exact ternary Klein j-map normalization on both models")
