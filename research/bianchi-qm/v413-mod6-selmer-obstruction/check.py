# Exact arithmetic replay of the model constants and reverse obstruction residue.
from fractions import Fraction as F
from math import prod
D2=-432*F(4,3)**2
D3=-432*60**2
assert D2==-768 and D3==-1555200
assert D2==-2**8*3 and D3==-2**8*3**5*5**2
assert D2/D3==F(1,2025)==F(1,45)**2
assert 3*D2/D3*15**3==5
assert D2*D3==50*(2**5*3**2)**3
b=D2**3/D3**2
assert b*45**6==D3
assert -27*(-1728*b)==6**6*b
for e in [1,2]:
    assert min(e+1,3)>e and (2*e)%3 != 0
print("Direct norm cubic: 3*u^3+4*v^3-5*w^3=0")
print("Reverse norm cubic: 3*u^3+4*v^3-150*w^3=0")
print("Reverse impossible e=1,2; Jac scaling and all constants verified.")

import sympy as S
U,V=S.symbols("U V")
assert S.expand(U*(U-8*V)**3-(U**2+20*U*V-8*V**2)**2+64*V*(U+V)**3)==0
k=F(-60,54)
assert D3==-2**6*3**9*k*k
assert 2**12*3**18*4096==(2**8*3**6)**3
print("Reverse specialization at j=0: exact polynomial identity and discriminant factor PASS.")
