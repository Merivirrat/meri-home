"""Independent finite-field irreducibility certificates and field separation.
Pattern 1+3 and 2+2 exclude every proper factorization.
"""
import sympy as S,json,pathlib,itertools
HERE=pathlib.Path(__file__).resolve().parent
RAD=HERE.parent/'v103-exact-degree36-field'/'radicands.json'
if not RAD.exists():RAD=HERE.parent/'bianchi-v103'/'radicands.json'
D=json.loads((HERE/'reduced_quartics.json').read_text())
z=S.symbols('z')
def mod(q,p):
    q=S.Rational(q)
    return int(q.p)%p*pow(int(q.q)%p,-1,p)%p
def ev(cs,a,b,p):
    return sum(mod(c,p)*pow(b,i//2,p)*(a if i%2 else 1) for i,c in enumerate(cs))%p
def pat(coeff,p):
    f=S.Poly.from_list(coeff,z,modulus=p)
    if S.gcd(f,f.diff()).degree()!=0:return None
    return tuple(sorted(g.degree() for g,m in f.factor_list()[1]))
want=[{}, {}, {}];sep={}
for p in list(S.primerange(7,2200)):
    if p in [7,19,2851] or p==43:continue
    A=[a for a in range(p)if (a*a-a+5)%p==0]
    B=[b for b in range(p)if (b**3+172*b-516)%p==0]
    for a,b in itertools.product(A,B):
        pats=[];polys=[]
        for i,q in enumerate(D['quartics']):
            co=[1,0,ev(q['q2'],a,b,p),mod(q['q1'],p),ev(q['q0'],a,b,p)]
            pa=pat(co,p);pats.append(pa);polys.append(co)
            if pa in [(1,3),(2,2)]and pa not in want[i]:
                want[i][pa]=(p,a,b,co)
        for i,j in itertools.combinations(range(3),2):
            if pats[i] is not None and pats[j] is not None and pats[i]!=pats[j] and (i,j) not in sep:
                sep[i,j]=(p,a,b,pats[i],pats[j])
        if all(len(w)==2 for w in want) and len(sep)==3:break
    else:continue
    break
assert all(len(w)==2 for w in want) and len(sep)==3
print('Irreducibility (prime p, residue a,b, monic polynomial coefficients):')
for i,w in enumerate(want):print(i,w)
print('Pairwise separation via different Frobenius cycle types:')
for ij,w in sep.items():print(ij,w)
