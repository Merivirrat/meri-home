"""Recompute v36 genus-two local factors at 61, and p61 Picard certificate."""
import sympy as S,json,pathlib,csv
p=61
pairs=[(1434672,618192),(-4424544,1096416),(-6065280,-622080),(600480,-846720),(1162080,-15120),(45126,42786),(-12657,973)]
def chi(x):return 0 if x%p==0 else (1 if pow(x%p,(p-1)//2,p)==1 else -1)
tr=[]
for a in [8,54]:
    assert (a*a-a+5)%p==0
    w=2*a-1
    c=[2*(i+j*w)%p for i,j in pairs]
    x=S.symbols('x')
    F=S.Poly.from_list(list(reversed(c)),x,modulus=p)
    assert F.degree()==6 and S.gcd(F,F.diff()).degree()==0
    n=p+1+sum(chi(sum(v*x**i for i,v in enumerate(c)))for x in range(p))+chi(c[-1])
    t=(p+1-n)//2
    assert (p+1-n)%2==0
    tr.append(t);print('a, #C, half-trace:',a,n,t)
u,v=tr;t=u*v;e2=p*(u*u+v*v)-2*p*p;t2=t*t-2*e2
print('target t,e2,t2',t,e2,t2)
assert (t,e2,t2)==(-45,6832,-11639)
xx=S.symbols('X')
f=xx**4-t*xx**3+e2*xx**2-p*p*t*xx+p**4
print('target',f)
disc=t*t-4*(e2-2*p*p)
assert not S.integer_nthroot(disc,2)[1]
print('reciprocal quadratic discriminator',disc,'nonintegral normalized trace',S.Rational(t,p))
here=pathlib.Path(__file__).resolve().parent
rows=list(csv.DictReader((here/'hits61.csv').open()))
assert len(rows)==24
for row in rows:
    # all matching points are non-scalar, hence independent trace/norm gradients
    assert int(row['x'])>=p
    assert (int(row['T'])-int(row['P']))**2%p==4*int(row['R'])%p
    assert (int(row['T'])-int(row['R']))**2%p==4*int(row['P'])%p
    assert int(row['P'])!=int(row['R'])
print('all 24 matching points: non-scalar x and P != R, so smooth trace–norm lift')
