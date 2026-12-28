#!/usr/bin/env python3
"""Check the finite genus / class-number / local-descent certificates.
No PARI rank oracle, no GRH, no BSD, no external data files."""
import json,math,itertools
from fractions import Fraction
from pathlib import Path
import local as L
P=Path(__file__).resolve().parent;C=json.loads((P/'certificate.json').read_text())
def kr(a,p):
    if p==2:return 0 if a%2==0 else 1 if a%8 in (1,7) else -1
    if a%p==0:return 0
    return 1 if pow(a%p,(p-1)//2,p)==1 else -1
def genus(P):
    g12=12+math.prod(p-1 for p in P)-3*math.prod(1-kr(-4,p) for p in P)-4*math.prod(1-kr(-3,p) for p in P)
    assert g12%12==0
    return g12//12
def fundamental(D):
    if D%4==1:x=D
    elif D%4==0 and (D//4)%4 in (2,3):x=D//4
    else:return False
    return all(x%(p*p) for p in L.pf(x))
def forms(D):
    out=[]
    for a in range(1,math.isqrt(abs(D)//3)+1):
        for b in range(-a,a+1):
            if (b*b-D)%(4*a):continue
            c=(b*b-D)//(4*a)
            if c<a or ((abs(b)==a or a==c) and b<0) or math.gcd(math.gcd(a,b),c)>1:continue
            out.append([a,b,c])
    return out
ps=[p for p in range(2,114) if L.pf(p)==[p]]
assert math.prod(p-1 for p in ps[:6])>7*2**6
G=sorted([math.prod(A),genus(A)] for r in (2,4) for A in itertools.combinations(ps,r)
         if math.prod(p-1 for p in A)<=7*2**r and genus(A)<=1)
assert G==C['genus_list']==[[6,0],[10,0],[14,1],[15,1],[21,1],[22,0],[33,1],[34,1],[46,1]]
print('Exact genus-zero and one list',G)
# Verify all inclusion-minimal prime hitting sets for these discriminants.
hits=[]; ps0=sorted({p for D,g in G for p in L.pf(D)})
for size in range(1,len(ps0)+1):
    for T in itertools.combinations(ps0,size):
        if all(any(D%p==0 for p in T) for D,g in G) and not any(set(U)<=set(T) for U in hits): hits.append(T)
assert hits==[(2,3),(2,5,7,11),(3,5,7,11,17,23)]
print('Exact minimal splitting-prime hitting sets',hits)
# Theorem 3.4/Table 1 of Gonzalez-Rotger: quartic coefficients.
Q=[[-1,0,13,0,-128],[-3,0,-82,0,-27],[-7,0,94,0,-343],[-3,0,-10,0,-243],[-3,26,-53,-26,-3],[-1,0,45,0,-512]]
for D,(a,b,c,d,e),(a1,a2,a3,a4,a6) in zip(L.Dlist,Q,L.co):
    I=12*a*e-3*b*d+c*c;J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    b2=a1*a1+4*a2;b4=a1*a3+2*a4;b6=a3*a3+4*a6
    c4=b2*b2-24*b4;c6=-b2**3+36*b2*b4-216*b6
    u=6 if D in [14,34,46] else 12
    assert 1296*I==u**4*c4 and 23328*J==u**6*c6
    print('Exact Jacobian invariant isometry',D,'scale',u)
def checkdesc(A,B,ok,rejected):
    assert B and A*A!=4*B
    rejected={int(d):x for d,x in rejected.items()}
    assert set(ok)|set(rejected)==set(L.sfdiv(B)) and not set(ok)&set(rejected)
    for d,x in rejected.items():
        assert B%d==0
        if x=='real':
            assert d<0 and B//d<0 and (A<=0 or A*A<4*B)
        else:
            p,k=x;assert L.pf(p)==[p] and k>=1
            # Independent exhaustive unit-chart check, residue representatives.
            q=p**k;squares={pow(z,2,q) for z in range(q)}
            for u in range(q):assert (d*pow(u,4,q)+A*pow(u,2,q)+B//d)%q not in squares
            for v in range(0,q,p):assert (d+A*pow(v,2,q)+(B//d)*pow(v,4,q))%q not in squares
def check(D,X,T):
    a,b=T['A'],T['B']
    assert (a,b) in [(X*u,X*X*v) for u,v in L.Emodels(L.co[L.Dlist.index(D)])]
    checkdesc(a,b,T['image1'],T['excluded1'])
    checkdesc(-2*a,a*a-4*b,T['image2'],T['excluded2'])
    assert len(T['image1'])*len(T['image2'])==T['upper_product']<=4
for d,T in C['base'].items():check(int(d),1,T)
assert set(map(int,C['base']))==set(L.Dlist)
print('All six rational Jacobians rank zero by two-isogeny descent')
for F in C['fields']:
    X=F['disc'];assert fundamental(X) and F['reduced_forms']==forms(X) and len(forms(X))==F['class_number']>1
    allowed=[D for D,g in G if all(kr(X,p)!=1 for p in L.pf(D))]
    assert allowed==F['allowed_D'] and allowed and all(dict(G)[D]==1 for D in allowed)
    assert sorted(map(int,F['certificates']))==allowed
    assert {str(p):kr(X,p) for p in sorted({p for D,_ in G for p in L.pf(D)})}==F['splitting']
    for D,T in F['certificates'].items():check(int(D),X,T)
    print('VERIFIED',X,'class number',F['class_number'],'allowed genus-one discriminants',allowed)
print('TOTAL',len(C['fields']))
