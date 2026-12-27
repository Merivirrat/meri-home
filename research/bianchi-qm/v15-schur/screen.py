"""Reproduce finite Frobenius tests for Schur-index candidates.
Only good degree-one places, smooth sextic models, primes p>=5.
No Bianchi catalogue required; curves are from the v13 release.
"""
from sympy import primerange, sqrt_mod, kronecker_symbol, Poly, Symbol
import json
from pathlib import Path
X=Symbol('x')
COEFFS={
183: [(107360,52512),(-1390800,45840),(-772260,-67596),(224480,-24672),(43005,2175),(-7320,168),(305,-3)],
1731:[(-4626963,-3150576),(-323046144,731187),(50616171,7953552),(180342504,-919275),(-14997384,-1325592),(-8973504,71808),(240032,14586)],
932:[(-427855459558,-12802409005),(-22119162990,21618447456),(247853746272,-25777802490),(-243363374000,-736632656),(117117925320,5323591020),(-1159920600,-2708095200),(-6617200000,562415000)]}
EXPECTED={183:[3,5],1731:[2,3],932:[2,7]}
def square_nonzero(x,l):
    if x==0:return False
    v=0
    while x%l==0:x//=l;v+=1
    return v%2==0 and (x%8==1 if l==2 else pow(x%l,(l-1)//2,l)==1)

def traces(D,limit):
    rows=[]
    for p in primerange(5,limit+1):
        if kronecker_symbol(-D,p)!=1:continue
        for s in sqrt_mod(-D if D!=932 else -233,p,all_roots=True):
            k=61-s if D==183 else 10*s if D==1731 else 55*s
            c=[int(k*(u+v*s)%p) for u,v in COEFFS[D]]
            if not c[-1]:continue
            f=Poly(sum(ci*X**i for i,ci in enumerate(c)),X,modulus=p)
            if f.gcd(f.diff()).degree():continue
            squares={x*x%p for x in range(1,p)}
            def chi(y):return 0 if y%p==0 else 1 if y%p in squares else -1
            def val(x):
                y=0
                for ci in c[::-1]:y=(y*x+ci)%p
                return y
            trace=-sum(chi(val(x)) for x in range(p))-chi(c[-1])
            assert trace%2==0
            a=trace//2
            assert a*a<=4*p
            rows.append((int(p),int(s),a))
    return rows

def screen(D,rows,bound):
    survivors=[]; witness={}
    for l in primerange(2,bound+1):
        if kronecker_symbol(-D,l)==1:
            witness[str(l)]={'reason':'split in K'}
            continue
        w=next(((p,s,a) for p,s,a in rows if p!=l and square_nonzero(a*a-4*p,l)),None)
        if w is None: survivors.append(int(l))
        else:witness[str(l)]={'reason':'two distinct local roots','p_s_a':w}
    assert set(EXPECTED[D]).issubset(survivors)
    return survivors,witness

if __name__=='__main__':
    records={}
    for D in COEFFS:
        rows=traces(D,2000)
        remaining,witnesses=screen(D,rows,100000)
        print(f'D={D}  smooth split places={len(rows)}  candidates <=100000: {remaining}')
        records[str(D)]=dict(traces=rows,remaining=remaining,excluded=witnesses)
    Path(__file__).with_name('certificate.json').write_text(json.dumps(records,indent=2)+'\n')
