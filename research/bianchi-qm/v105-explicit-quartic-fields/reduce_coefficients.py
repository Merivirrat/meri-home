"""Rewrite quartic coefficients in F=K(b), b³+172b−516=0."""
import sympy as S,json,pathlib
HERE=pathlib.Path(__file__).resolve().parent
RAD=HERE.parent/'v103-exact-degree36-field'/'radicands.json'
if not RAD.exists():RAD=HERE.parent/'bianchi-v103'/'radicands.json'
x,b,a=S.symbols('x b a')
P=x**3-x*x-57*x-249451
B=(4*x*x-175*x-95)/1729
assert S.rem(B**3+172*B-516,P,x)==0
f=b**3+172*b-516
assert S.Poly(f,b).is_irreducible
from sympy.polys.numberfields import round_two
assert S.discriminant(f,b)==-19*1204**2
assert round_two(S.Poly(f,b))[1]==-140524
print('cubic field discriminant -140524',flush=True)
xnew=(461-17*b+4*b*b)/7
assert S.rem(xnew**3-xnew*xnew-57*xnew-249451,f,b)==0
assert S.rem((4*xnew*xnew-175*xnew-95)/1729-b,f,b)==0
G=S.groebner([f,a*a-a+5],b,a,domain=S.QQ)
D=json.loads((HERE/'quartics.json').read_text())
def conv(c):
    old=sum(S.Rational(c[i])*(a if i%2 else 1)*xnew**(i//2) for i in range(6))
    p=S.Poly(G.reduce(S.expand(old))[1],b,a)
    return [str(p.coeff_monomial(b**(i//2)*a**(i%2)))for i in range(6)]
out=[]
for q in D['quartics']:
    v={'shift':q['pairing_shift'],'q2':conv(q['q2']),'q1':q['q1'],'q0':conv(q['q0'])}
    print(v,flush=True);out.append(v)
# Check shifts 1 and 2 conjugate under a→1−a and b→b;
# shift 0 has rational subfield coefficients.
def pol(c):return sum(S.Rational(c[i])*(a if i%2 else 1)*b**(i//2) for i in range(6))
for k in ['q2','q0']:
    assert G.reduce(pol(out[0][k]).subs(a,1-a)-pol(out[0][k]))[1]==0
    assert G.reduce(pol(out[1][k]).subs(a,1-a)-pol(out[2][k]))[1]==0
(HERE/'reduced_quartics.json').write_text(json.dumps({'a_relation':'a^2-a+5=0','b_relation':str(f),'basis':['1','a','b','a*b','b^2','a*b^2'],'theta_in_b':'(461-17*b+4*b^2)/7','quartics':out},indent=2)+'\n')
print('all checks passed')
