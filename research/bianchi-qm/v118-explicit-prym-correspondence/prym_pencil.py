"""Exact symbolic reverse Prym pencil; certify generic regularity at a split place."""
import sympy as S,itertools,pathlib,json,warnings
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
here=pathlib.Path(__file__).resolve().parent
a,b,t,l,A,B,C,D,u,v=S.symbols('a b t l A B C D u v')
data=json.loads((here/'global_models.json').read_text())
r=S.sympify(data['r']);beta=S.sympify(data['beta'])
# symbolic conditional pencil: paired remaining intersection coordinates A*t,B*t,C,D
N=(B*t-C)*(D-A*t);den=(B-A)*(D-C)*t
crit=S.discriminant(N-l*den,t)
assert S.expand(crit-((B*D+A*C-l*(B-A)*(D-C))**2-4*A*B*C*D))==0
assert S.cancel((S.diff(N,t)-N/den*S.diff(den,t))**2-crit.subs(l,N/den))==0
print('lambda N/D',S.expand(N),S.expand(den),'critical discriminant',S.factor(crit))
# Use regular split coefficient field at p6047 (v117); verify nondegenerate pencil for ALL 3 cubic embeddings.
def mod(q,p):
 q=S.Rational(q);return int(q.p)%p*pow(int(q.q),-1,p)%p
def ev(f,aa,bb,p):
 return mod(f.subs({a:aa,b:bb}),p)
def roots(P,p):
 z=S.Poly(P,t,modulus=p)
 return [int(-g.monic().nth(0))%p for g,e in S.factor_list(z)[1] if g.degree()==1 for _ in range(e)]
p=6047
br=roots(t**3+172*t-516,p);ar=roots(t**3+t*t-14*t+8,p)
assert len(br)==len(ar)==3
for B0 in br:
 a0=ar[0];ars=[a0,mod(4-S.Rational(3,2)*a0-S.Rational(1,2)*a0*a0,p)]
 ars.append(mod(4-S.Rational(3,2)*ars[-1]-S.Rational(1,2)*ars[-1]**2,p))
 assert set(ars)==set(ar)
 rr=[ev(r,q,B0,p)for q in ars];bb=[ev(beta,q,B0,p)for q in ars]
 z=[next(x for x in range(p)if x*x%p==ri)for ri in rr]
 c=[(bi*(1+zi)%p,bi*(1-zi)%p)for bi,zi in zip(bb,z)]
 A0,B1=c[1];C0,D0=[pow(q,-1,p)for q in c[2]]
 sub={A:A0,B:B1,C:C0,D:D0};n=S.Poly(N.subs(sub),t,modulus=p);de=S.Poly(den.subs(sub),t,modulus=p)
 assert n.degree()==2 and de.degree()==1 and S.gcd(n,de).degree()==0
 us=[int(n.eval(q))*pow(int(de.eval(q))%p,-1,p)%p for q in c[0]]
 cr=S.Poly(crit.subs(sub),l,modulus=p)
 assert cr.degree()==2 and S.gcd(cr,cr.diff()).degree()==0
 assert len(set(us+[0,1]))==4
 assert all(cr.eval(q)!=0 for q in us+[0,1])
 E=S.Poly(cr.as_expr()*(l-us[0])*(l-us[1]),l,modulus=p)
 assert E.degree()==4 and S.gcd(E,E.diff()).degree()==0
 print('b',B0,'a roots',ars,'slopes',c,'u±',us,'critical',cr.as_expr(),'E',E.as_expr(),'regular')
print('all three conjugates admit the same paired-line pencil and satisfy the inverse-Prym open conditions')
