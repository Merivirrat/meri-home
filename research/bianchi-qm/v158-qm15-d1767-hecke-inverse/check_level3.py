"""Exact finite-field tests on the known D1767 geometric model and level curve.
No inference of characteristic-zero equality from a finite match alone.
The level-curve identification is proved in v157; this is independent replay.
"""
import csv
from pathlib import Path
from sympy import primerange, sqrt_mod, Poly, gcd, symbols
x=symbols('x')
F=[(-17199099212589,869898729150),(52792320478140,678927438486),(19643363341101,-755298546750),(-10182744122040,-170917039436),(-1473670658115,43710447330),(176948970300,3825470550),(7296163875,-169177250)]
def leg(a,p):
    a%=p
    if not a: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
def inv(a,p):return pow(a%p,-1,p)
def count(p,w):
    a=(1+w)*inv(2,p)%p
    delta=(-4190*a-59750)%p
    cs=[delta*(A+B*w)%p for A,B in F]
    pol=Poly(sum(a*x**i for i,a in enumerate(cs)),x,modulus=p)
    if pol.degree()!=6 or gcd(pol,pol.diff()).degree()!=0:return None
    sm=sum(leg(sum(v*pow(k,i,p) for i,v in enumerate(cs)),p) for k in range(p))
    n=p+sm+1+leg(cs[-1],p)
    assert (p+1-n)%2==0
    return (p+1-n)//2
out=[];sign_more=set();cube_vec=[];skips=[]
for p in primerange(7,2500):
    if p%3!=1:continue
    ws=sqrt_mod(-1767,p,all_roots=True)
    zs=sqrt_mod(-3,p,all_roots=True)
    if len(ws)!=2:continue
    # fix zeta for exponent coordinates at each rational p
    wi=zs[0];zeta=(-1+wi)*inv(2,p)%p;assert zeta!=1 and pow(zeta,3,p)==1
    cube_root={pow(zeta,i,p):i for i in range(3)}
    for wk in ws:
        a=count(p,wk)
        if a is None:
            skips.append((p,wk,"sextic nonsmooth"));continue
        for wi in zs:
            X=2*wi*(84*wk+wi*45**2)%p
            if any((X-r)%p==0 for r in [82,18,-18]):
                skips.append((p,wk,wi,"special reduction"));continue
            Y=(X*X-324)*inv(2*wi*45,p)%p
            assert (Y*Y-(X-82)*(X-18)*(X+18))%p==0
            sign=leg(X+18,p)
            actual_sign=1 if a%3!=0 else -1
            assert sign==actual_sign,(p,wk,wi,a,sign)
            target_split=(1-a+p)%9==0 or (1+a+p)%9==0
            if sign==-1:
                assert not target_split
                out.append((p,wk,wi,a,sign,"","","","",int(target_split)))
                continue
            Tr=(X-50)*inv(16,p)%p
            trdisc=(Tr*Tr-4)%p
            rt=sqrt_mod(trdisc,p,all_roots=True)
            assert len(rt)==2
            for r in rt:
                t=(Tr+r)*inv(2,p)%p
                assert t not in [0,1,p-1]
                v=Y*inv(64*(1-inv(t*t,p)),p)%p
                assert (v*v-t*(t*t+17*inv(4,p)*t+1))%p==0
                q=(t*t+21*inv(2,p)*t+1+5*v)*inv((t-1)**2,p)%p
                assert q and ( (t-1)**2*(q-1)**2-25*t*q )%p==0
                e1=cube_root[pow(t,(p-1)//3,p)]
                e2=cube_root[pow(q,(p-1)//3,p)]
                geom=(e1==0 and e2==0)
                assert geom==target_split,(p,wk,wi,a,t,q,e1,e2)
                cube_vec.append((p,wk,wi,t,q,e1,e2))
                out.append((p,wk,wi,a,sign,t,q,e1,e2,int(target_split)))
# Two independent cubic residue vectors prove independence of t and q
# in M*/M*³; any relation would vanish at both primes of M.
witness=None
for A in cube_vec:
    for B in cube_vec:
        if (A[-2]*B[-1]-A[-1]*B[-2])%3:
            witness=(A,B);break
    if witness:break
assert witness
assert any(r[4]==-1 for r in out)
with open(Path(__file__).with_name('level3.csv'),'w',newline='') as f:
    wr=csv.writer(f,lineterminator='\n')
    wr.writerow(['p','sqrt_minus1767','sqrt_minus3','trace','sign','t','tprime','cube_t','cube_tprime','complete_split'])
    wr.writerows(out)
print('Prime range 7<=p<2500, p≡1 mod3, split K')
print('Rows',len(out),'prime count',len(set(r[0] for r in out)),'distinct quadratic nonsplit',sum(r[4]==-1 for r in out),'translation checks',len(cube_vec))
print('Full split rows',sum(r[-1] for r in out))
print('Cubic independence witnesses:',witness)
print('Skipped (only nonsmooth sextic or special reduction)',skips)
print('ALL EXACT CHECKS PASS')
