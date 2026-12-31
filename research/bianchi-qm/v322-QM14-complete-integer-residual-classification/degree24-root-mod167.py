"""Independent finite-field gcd test from GP's derived degree-30 polynomial."""
from pathlib import Path
import ast
import sympy as S
import sys
p=Path(sys.argv[1]).read_text().split('coeffs ')[1].splitlines()[0]
coef=ast.literal_eval(p)
x=S.symbols("x");G=S.Poly.from_list(coef,x,modulus=167)
xp=S.Poly(x,x,modulus=167)
def powmod(f,n,g):
    a=S.Poly(1,x,modulus=167)
    while n:
        if n&1:a=(a*f).rem(g)
        f=(f*f).rem(g)
        n//=2
    return a
T=powmod(xp,167**2,G)
assert G.degree()==30 and S.gcd(T-xp,G).degree()==0
print("degree",G.degree(),"gcd",S.gcd(T-xp,G).as_expr())
print("PASS")
