from itertools import product
from ast import literal_eval
from pathlib import Path
from math import gcd,isqrt
D=Path(__file__).resolve().parent
# Use sqrt(-3) coordinates with denominator 2: (a+b*s)/2.
def mul(A,B):
    a,b=A;c,d=B
    u,v=a*c-3*b*d,a*d+b*c
    assert u%2==v%2==0
    return u//2,v//2
def power(A,n):
    u=(2,0)
    for _ in range(n):u=mul(u,A)
    return u
units=[(1,1),(4,0),(0,2),(1,3),(4,6),(-7,3),(11,3)]
# Verify exceptional intersections & prime orientations without resultants.
def P(t):return t*t+2*t+28
def Q(t):return 9*t*t-6*t+28
def R(t):return 3*t*t+2*t-24
def F(t):return -2*(51*t*t-2*t+26)
for p, expected,pi in [(7,0,units[3]),(31,1,units[4]),(19,11,units[5]),(37,10,units[6])]:
    T=[u for u in range(p) if P(u)%p==0 and (R(u)*Q(u))%p==0]
    assert T==[expected]
    # alpha = (2t+2+6s)/2 ; vanishing at the zero of pi mod p
    s=(-pi[0]*pow(pi[1],-1,p))%p
    assert (s*s+3)%p==0 and (2*expected+2+6*s)%p==0
f={}
for exp in product(range(3),range(2),(0,2),*(range(3) for _ in range(4))):
    mu=(2,0)
    for b,e in zip(units,exp):mu=mul(mu,power(b,e))
    # (m+n*s)/2= (m-n)/2+n*w.
    m,n=mu; f[exp]=((m-n)//2,n)
assert len(f)==972
for p in (4,9,7,13,19,31,37,61,73,109):
    def survives(A):
        a,b=A
        for u in range(p):
            for v in range(p):
                val=b*(u**3-v**3)+3*(a+b)*u*u*v+3*a*u*v*v
                if (val-6)%p==0:return True
        return False
    # work by reduced pair, small and verifiably exhaustive
    ok={a for a in {(x%p,y%p) for x,y in f.values()} if survives(a)}
    f={i:(x,y) for i,(x,y) in f.items() if (x%p,y%p) in ok}
    print('remaining',p,len(f))
actual=literal_eval((D/'forms.gp').read_text().strip()[2:-1])
assert sorted([list(k)+list(v) for k,v in f.items()])==sorted(i[:9] for i in actual)
_,forms,N,cand,sol=literal_eval((D/'solve.log').read_text().splitlines()[-1])
assert forms==40 and N==99 and len(cand)==33 and sol==[]
for t in cand:
    assert P(t)*Q(t)==R(t)**2-4*F(t)
    # For w=(R+2s)/(R-2s), Norm w=1. If w=v^3, Norm v=1,
    # hence X=Tr v in Q must solve X^3-3X=Tr w=2(R^2+4F)/(PQ).
    numer=2*(R(t)**2+4*F(t));den=P(t)*Q(t);d=gcd(numer,den);numer//=d;den//=d
    for p in range(5,10000):
        if any(p%i==0 for i in range(2,isqrt(p)+1)) or den%p==0:continue
        if all((den*(u**3-3*u)-numer)%p for u in range(p)):break
    else:raise RuntimeError(t)
    print('no-cube witness',t,p)
print('PASS 972/40 forms and all 33 independent prime obstructions.')
