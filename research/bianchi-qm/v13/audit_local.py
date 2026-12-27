"""Independent check of every exceptional prime outside the ramification S.
Smooth reductions via exact squarefree tests; compact type certificates
give disjoint charts with separable residual cubics and even scale."""
import json,math
import sympy as S
from pathlib import Path
from audit_points import coeffs,model,chart,divide,vp,cubic,trace
x=S.symbols('x')
disc_out={}
for D in (183,1731,932):
    s=S.sqrt(-D if D!=932 else -233)
    f=S.Poly(sum((a+b*s)*x**i for i,(a,b) in enumerate(coeffs[D])),x,extension=s)
    d=f.discriminant()
    assert d
    fac=S.factorint(S.expand(d*d.conjugate()))
    lam=61-s if D==183 else 10*s if D==1731 else 55*s
    twist=S.factorint(S.expand(lam*lam.conjugate()))
    disc_out[D]={'sextic_discriminant_norm':{int(p):int(v) for p,v in fac.items()},'twist_norm':{int(p):int(v) for p,v in twist.items()}}
    print(D,'discriminant',fac,'twist norm',twist)
assert set(disc_out[183]['sextic_discriminant_norm'])<=set([2,3,61])
assert set(disc_out[1731]['sextic_discriminant_norm'])<=set([2,3,5,577])
assert set(disc_out[932]['sextic_discriminant_norm'])<=set([2,3,5,11,233,487])
def smooth(c,p):
    f=S.Poly.from_list([v%p for v in c[::-1]],x,modulus=p)
    assert f.degree()>=5 and S.gcd(f,f.diff()).degree()==0
    return [int(v) for v in c],trace(c,p)
for p,r in [(3,1),(3,2),(487,232),(487,255)]:
    c=model(932,p,r,True)
    if p==3 and r==1:c=divide(chart(c,2,p),p,6)
    if p==3 and r==2:c=divide(c,p,6)
    if p==487 and r==232:c=divide(chart(c,78,p),p,6)
    red,tr=smooth([v%p for v in c],p)
    print('good curve reduction 932',p,r,red,tr)
# Compact-type finite fields, validate the two residual cubics and their
# cluster structure at 5 (inert in Q(sqrt(-233))) independently using
# integer polynomial substitution, where s is the formal square root.
s=S.sqrt(-233);K=S.QQ.algebraic_field(s)
def poly(c):return S.Poly(sum(K.to_sympy(a)*x**i for i,a in enumerate(c)),x,domain=K)
def chart2(f,b,p):return S.Poly(f.as_expr().subs(x,b+p*x),x,domain=K)
def rev(f):return S.Poly(sum(f.nth(i)*x**(6-i) for i in range(7)),x,domain=K)
def pair(z):
    z=S.expand(z);return int(S.re(z)),int(S.expand(z/S.sqrt(233)/S.I).as_real_imag()[0]) if z!=S.re(z) else 0
def pairs(f):
    ans=[]
    for i in range(7):
        a,b=f.nth(i).as_real_imag()
        ans.append((int(a),int(S.simplify(b/S.sqrt(233)))))
    return ans
f=S.Poly(55*s*sum((a+b*s)*x**i for i,(a,b) in enumerate(coeffs[932])),x,domain=K)
g=chart2(f,2*s,5).mul_ground(S.Rational(1,5**4))
h=chart2(chart2(rev(g),0,5),0,5).mul_ground(S.Rational(1,5**6))
for pol in (g,h):
    assert all(v.is_Integer for ab in pairs(pol) for v in map(S.sympify,ab))
    C=[(a%5,b%5) for a,b in pairs(pol)]
    assert C[3]!=(0,0) and all(u==(0,0) for u in C[4:])
    p=5
    def mul(a,b):return ((a[0]*b[0]-233*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    def add(a,b):return tuple((u+v)%p for u,v in zip(a,b))
    def sc(a,k):return (a[0]*k%p,a[1]*k%p)
    A,B,Cc,E=C[3],C[2],C[1],C[0]
    disc=add(add(mul(mul(B,B),mul(Cc,Cc)),sc(mul(A,mul(Cc,mul(Cc,Cc))),-4)),add(sc(mul(mul(B,mul(B,B)),E),-4),add(sc(mul(mul(A,A),mul(E,E)),-27),sc(mul(mul(A,B),mul(Cc,E)),18))))
    assert disc!=(0,0)
    sq={mul((i,j),(i,j)) for i in range(p) for j in range(p)}
    def val(a):
        z=(0,0)
        for u in C[3::-1]:z=add(mul(z,a),u)
        return z
    def leg(v):return 0 if v==(0,0) else 1 if v in sq else -1
    tr=-sum(leg(val((i,j))) for i in range(p) for j in range(p))
    assert tr==10
    print('inert5 compact type cubic',C[:4],disc,tr)
# Other compact-type cases were independently checked in audit_points.py
Path('audit_ramification.json').write_text(json.dumps(disc_out,indent=2))
