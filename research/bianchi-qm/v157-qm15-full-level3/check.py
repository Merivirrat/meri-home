"""Exact identities and D1767 Frobenius calibration; Python 3 + sympy."""
import sympy as S


# Elkies quartic -> elliptic curve and all dual 2-isogenies.
x, y, s, w, t, q, v, h, d, u = S.symbols('x y s w t q v h d u')
roots = (82,18,-18)
E = (x-82)*(x*x-324)
data = []
for r in roots:
    shifted=S.Poly(E.subs(x,t+r),t)
    a=shifted.nth(2); b=shifted.nth(1)
    ap=-2*a; bp=a*a-4*b
    assert shifted.nth(0)==0
    data.append((int(ap),int(bp)))
assert data == [(-328,1296),(56,10000),(272,4096)]
print("All dual-isogeny candidates:",data)
# x=2w(y+ws²), Y=(x²−324)/(2ws); w²=-3.
# Eliminate y, verifying s²*(x-82) = (324-x²)/12.
quartic = (x/(2*w)-w*s*s)**2+3*s**4+82*s*s+27
assert S.expand(S.rem(S.expand(quartic*4*w*w),w*w+3,w)-(12*(x-82)*s*s+x*x-324))==0
# Use simpler u=1/s derivation in note; this is merely exact check.
# Normalized E' and dual map.
P=t*(t*t+S.Rational(17,4)*t+1)
xb=16*(t+1/t)+50
yb=64*v*(1-1/t**2)
assert S.factor((yb*yb-E.subs(x,xb)).subs(v*v,P))==0
N=q*(t-1)**2-t*t-S.Rational(21,2)*t-1
assert S.factor(N*N-25*P) == S.expand((t-1)**2*((t-1)**2*(q-1)**2-25*t*q)) or S.factor(N*N-25*P-(t-1)**2*((t-1)**2*(q-1)**2-25*t*q))==0
# Addition by -Q with Q=(1,5/2).
assert S.factor(S.expand((v+S.Rational(5,2))**2-(t+S.Rational(21,4))*(t-1)**2).subs(v*v,P)-(t*t+S.Rational(21,2)*t+1+5*v))==0
assert P.subs(t,1)==S.Rational(25,4)
slope=S.Rational(5,2)
assert slope*slope-S.Rational(17,4)-2==0
assert -S.Rational(5,2)+slope*(1-0)==0
print("Dual isogeny, translation, bidegree (6,6) equation verified")
# Genus3 quotient normalized.
c=S.Rational(17,4)
z=S.symbols('z')
U=z+1/z
assert S.factor((z**3+z**-3)-(U**3-3*U))==0
assert S.factor((z-1/z)**2-(U**2-4))==0
# Genus5 quotient.
H=h**6-5*h**3+1
assert S.factor(H*H-4*h**6-(h**6-7*h**3+1)*(h**6-3*h**3+1))==0
assert S.factor((h**6-7*h**3+1)*(h**6-3*h**3+1)/h**6-( (h+1/h)**3-3*(h+1/h)-7 )*((h+1/h)**3-3*(h+1/h)-3))==0
polys=[z*(z**6+c*z**3+1),(u*u-4)*(u**3-3*u+c),u**3-3*u+c,(h**6-7*h**3+1)*(h**6-3*h**3+1),(u*u-4)*(u**3-3*u-7)*(u**3-3*u-3),(u**3-3*u-7)*(u**3-3*u-3)]
gens=[]
for f,z0 in zip(polys,[z,u,u,h,u,u]):
    fp=S.Poly(f,z0)
    assert S.gcd(fp,fp.diff()).degree()==0
    gens.append((fp.degree()-1)//2)
assert gens==[3,2,1,5,3,2]
print("Separable quotient genera:",gens)

def leg(x,p):
    x%=p
    if not x:return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
def roots_mod(a,p):return [i for i in range(p) if i*i%p==a%p]
cs=[(-17199099212589,869898729150),(52792320478140,678927438486),(19643363341101,-755298546750),(-10182744122040,-170917039436),(-1473670658115,43710447330),(176948970300,3825470550),(7296163875,-169177250)]
survivors=set(roots)
for p in (13,157,241):
    for wk in roots_mod(-1767,p):
        a=(1+wk)*pow(2,-1,p)%p; delta=(-4190*a-59750)%p
        f=[delta*(A+B*wk)%p for A,B in cs]
        F=S.Poly(sum(co*x**i for i,co in enumerate(f)),x,modulus=p)
        assert F.degree()==6 and S.gcd(F,F.diff()).degree()==0
        n=p+sum(leg(sum(v*pow(i,j,p) for j,v in enumerate(f)),p) for i in range(p))+1+leg(f[-1],p)
        assert (p+1-n)%2==0
        a_rank2=(p+1-n)//2
        sign=1 if a_rank2%3 else -1
        for wi in roots_mod(-3,p):
            xbase=2*wi*(84*wk+wi*45**2)%p
            vals=[leg(xbase-r,p) for r in roots]
            assert all(vals)
            survivors &= {r for r,val in zip(roots,vals) if val==sign}
            print(f"p={p}, wK={wk}, w3={wi}, #C={n}, a={a_rank2}, xbase={xbase}, signs={vals}, desired={sign}")
assert survivors=={-18}
print("Actual sigma3 dual-isogeny kernel:",survivors)
# Compact-type charts of the untwisted D1767 curve at p=7 from v68.
for co in ([0,3,1,6,4],[6,6,3,6],[3,4,0,3,4],[4,4,6,6]):
    p=7
    pol=S.Poly(sum(v*x**i for i,v in enumerate(co)),x,modulus=p)
    assert S.gcd(pol,pol.diff()).degree()==0
    n=p+sum(leg(sum(v*pow(i,j,p) for j,v in enumerate(co)),p) for i in range(p))+(1 if len(co)%2==0 else 1+leg(co[-1],p))
    assert n==8,(co,n)
for wk in roots_mod(-1767,7):
    for wi in roots_mod(-3,7):
        xb=2*wi*(84*wk+wi*45**2)%7
        assert [leg(xb-r,7) for r in roots]==[1,-1,-1]
print("p=7 compact-type trace zero and calibration (-) checked")
print("ALL EXACT CHECKS PASS")
