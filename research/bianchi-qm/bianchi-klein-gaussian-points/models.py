"""Small direct and reverse level-7 models over Q(i) (PSS 7.4 and 7.6)."""
from pathlib import Path
import sympy as s
x,y,z=s.symbols('x y z');a=-2-s.I;b=-1-s.I
F=s.expand(a*x**4+7*b*x**3*z+3*x*x*y*y-3*a*a*x*x*z*z-6*b*x*y*z*z-5*a*b*x*z**3+2*y**3*z+3*a*y*y*z*z+2*a*a*y*z**3-4*b*b*z**4)
A=s.expand(-a*a*x**4+a*(3*a**3+19*b*b)*y**4+3*z**4+6*a*a*y*y*z*z+6*a*z*z*x*x-6*(a**3+6*b*b)*x*x*y*y-12*a*b*y*y*z*x+18*b*z*z*x*y+2*a*b*x**3*y-12*b*x**3*z-2*(4*a**3+21*b*b)*y**3*z+2*a*a*b*y**3*x-8*a*z**3*y)
D=Path('bianchi-klein-gaussian-points')
mon=[(i,j,4-i-j) for i in range(5) for j in range(5-i)]
with (D/'models.txt').open('w') as f:
 for P in (F,A):
    q=s.Poly(P,x,y,z)
    for e in mon:
        c=q.coeff_monomial(e);ar,ai=c.as_real_imag();assert ar.is_Integer and ai.is_Integer
        f.write(f'{ar} {ai}\n')
def gp(P):return str(P).replace('**','^').replace('I','ii')
(D/'models.gp').write_text(f'ii=Mod(w,w^2+1);\nFd={gp(F)};\nFa={gp(A)};\n')
print('PASS small models over Q(i)')
