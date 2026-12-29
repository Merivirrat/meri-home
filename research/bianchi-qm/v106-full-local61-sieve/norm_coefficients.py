"""Expand norm cubic for every local p=61 trace hit."""
import csv,sympy as S,pathlib
p=61;HERE=pathlib.Path(__file__).resolve().parent
u,v,w=S.symbols('u v w')
A=S.Matrix([[0,0,-8],[1,0,14],[0,1,-1]])
N=S.expand((u*S.eye(3)+v*A+w*A*A).det())
mon=[(3,0,0),(2,1,0),(2,0,1),(1,2,0),(1,1,1),(1,0,2),(0,3,0),(0,2,1),(0,1,2),(0,0,3)]
def coeff(F):
    f=S.Poly(F,u,v,w)
    return [int(f.coeff_monomial(u**i*v**j*w**k))%p for i,j,k in mon]
def dec(x):return (x%p,x//p%p,x//p//p)
with (HERE/'norm_coefficients.txt').open('w') as f:
    print(*coeff(N),file=f)
    for r in csv.DictReader((HERE/'hits61.csv').open()):
        X=[dec(int(r['M'+str(i)])) for i in range(3)]
        Y=[sum(X[i][j]*z for i,z in enumerate((u,v,w)))for j in range(3)]
        NM=N.subs({u:Y[0],v:Y[1],w:Y[2]},simultaneous=True)
        print(*coeff(S.expand(NM)),file=f)
print('norm cubic',N,'; coefficient rows written')
