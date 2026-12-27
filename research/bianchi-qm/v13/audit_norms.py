"""A shorter independent norm-space certificate:
D183 only real, simple primes3 and61; D1731 only real and prime2;
D932 only the real place. Independent upper bounds + norm lifts.
"""
import sympy as S, json,math
from pathlib import Path
from sympy.polys.numberfields import round_two,prime_decomp
from audit_groups import rank,bit
ROOT=Path(__file__).resolve().parents[1]
x=S.symbols('x');z=S.symbols('z')
def rd(v,f):return json.loads((ROOT/v/f).read_text())
def ev(P,r,p):return int(P.subs(x,r))%p
def support(n,ps):
    n=abs(int(n));assert n
    for p in ps:
        while n%p==0:n//=p
    return n
def v_p(n,p):
    n=abs(int(n));assert n
    k=0
    while n%p==0:n//=p;k+=1
    return k
def lift(f,r,p,n=12):
    u=r
    for j in range(1,n):
        m=p**j
        u=next(u+i*m for i in range(p) if int(f.subs(x,u+i*m))%(m*p)==0)
    return u
for D,ps,f,d,dim in [
    (183,[2,3,61],x**3+x-6,-244,8),
    (1731,[2,3,577],x**3-x*x+3*x+15,-6924,7),
    (932,[2,233],x**3+5*x+4,-932,6)]:
    F=S.Poly(f,x);Z,disc=round_two(F);assert disc==d
    nS=sum(len(prime_decomp(p,T=F,ZK=Z,dK=disc)) for p in ps)
    assert nS==dim-2
    C=S.QQ.algebraic_field(S.CRootOf(f,0));a=C.ext.as_expr()
    if D==183:
        basis=[(-1,0,0),(-1,-2,2),(1,0,1),(-2,0,1),(0,-1,1),(2,1,1),(-1,0,2),(-4,-1,3)]
        v='v10'; N=rd(v,'normspace183.json'); base=x*x/2+x/2
    else:
        v='v11';basis=[b for b,n in rd(v,f'sunit{D}.json')['gens']]
        N=rd(v,f'normspace{D}.json');base=x*x
    def P(b):return b[0]+b[1]*x+b[2]*base
    def norm(p):return int(S.resultant(f,p,x))
    # Minkowski generator verification
    B=math.floor(4/math.pi*6/27*math.sqrt(-d))
    gen={}
    if D!=183:
        J=rd(v,f'cubic_sclass{D}.json')
        for p,r,b,n in J['gens']:
            assert support(norm(P(b)),ps)==p and norm(P(b))==n and ev(P(b),r,p)==0
            gen[p,r]=1
    for p in S.primerange(2,B+1):
        if p in ps:continue
        for t in prime_decomp(p,T=F,ZK=Z,dK=disc):
            if p**t.f>B:continue
            assert t.f==1
        for r in range(p):
            if ev(f,r,p)==0:assert (p,r) in gen
    assert all(support(norm(P(b)),ps)==1 for b in basis)
    # Obtain independent residue character rows for a fresh group basis.
    tests=[]; rows=[]
    for p in S.primerange(5,500):
        if p in ps:continue
        for r in range(p):
            if ev(f,r,p):continue
            row=[bit(int(P(b).subs(x,r)) if D!=183 else
                     (b[0]+b[1]*r+b[2]*(r*r+r)*pow(2,-1,p))%p,p) for b in basis]
            tests.append((p,r));rows.append(row)
            if rank(rows)==dim:break
        if rows and rank(rows)==dim:break
    assert rank(rows)==dim
    # local necessary rows. Norms from a CM quadratic extension are positive
    # at the unique real embedding; over a simple odd ramified prime,
    # divide by norm of sqrt(D) to get unit and test square residue.
    constraints=[[int(norm(P(b))<0) for b in basis]]
    if D==183:
        for p,r in [(3,0),(61,-18%61)]:
            R=lift(f,r,p)
            row=[]
            for b in basis:
                z=P(b).subs(x,R);assert z.is_Integer
                e=v_p(z,p);unit=int(z)//p**e
                row.append(bit(unit*pow(183//p,-e,p),p))
            constraints.append(row)
    elif D==1731:
        assert len(prime_decomp(2,T=F,ZK=Z,dK=disc))==1
        constraints.append([v_p(norm(P(b)),2)%2 for b in basis])
    assert rank(constraints)==dim-5
    # norm lift verification using exact square identities and independent
    # comparison of square classes. For direct lifts check base gcd outside S.
    lifts=N['reps'] if D==183 else N['norm_reps'];masks=[]
    for mask,r in lifts:
        if D==183:
            U,V,b,n=r;u=P(U);v0=P(V)
            normelem=S.rem(u*u+u*v0+46*v0*v0,f,x)
            assert norm(normelem)==n and support(n,ps)==1
        elif r[0]=='conjugate':
            b=r[1];assert norm(P(b))==r[2];normelem=norm(P(b))*P(b)
            # Norm of other conjugate is N_C(b)/b, differing by b²
        elif r[0]=='K':
            u,v0=r[1];normelem=u*u+u*v0+433*v0*v0 if D==1731 else u*u+233*v0*v0
            assert normelem==r[2] and support(normelem,ps)==1
        else:
            U,V,b,n=r;u=P(U);v0=P(V)
            normelem=S.rem(u*u+(u*v0 if D==1731 else 0)+(433 if D==1731 else 233)*v0*v0,f,x)
            assert norm(normelem)==n
            for p in S.factorint(support(n,ps)):
                assert S.gcd(S.gcd(S.Poly(u,x,modulus=p),S.Poly(v0,x,modulus=p)),S.Poly(f,x,modulus=p)).degree()==0
        prod=S.prod(P(b) for i,b in enumerate(basis) if mask>>i&1)
        # D183 norm class identity also exact, not merely rank inference.
        ratio=S.rem(S.sympify(normelem)*S.invert(S.rem(prod,f,x),f,x),f,x)
        rr=C([C.dom.convert(t) for t in S.Poly(ratio,x).all_coeffs()])
        assert not S.Poly.from_list([C.one,C.zero,-rr],z,domain=C).is_irreducible,(D,mask)
        maskv=[(mask>>i)&1 for i in range(dim)]
        assert all(sum(u*v for u,v in zip(maskv,r))%2==0 for r in constraints)
        masks.append(maskv)
    assert rank(masks)==5
    print(D,'dimension base',dim,'S primes',nS,'upper norm rank',dim-rank(constraints),'lower rank',rank(masks),'degree-six dim',dim-1+5,flush=True)
