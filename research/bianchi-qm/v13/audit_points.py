"""Independent finite-point recount, no imported v06-v12 arithmetic routines.
Uses Horner in prime fields, valuations in explicitly lifted embeddings,
and Taylor expansion of binary sextics, not the earlier POLY.eval code.
"""
import json, math
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[1]
def rd(v,fn): return json.loads((ROOT/v/fn).read_text())
def evalpoly(c,x,p):
    y=0
    for u in c[::-1]: y=(y*x+u)%p
    return y
def leg(x,p):
    x%=p
    if not x:return 0
    res=pow(x,(p-1)//2,p)
    assert res in (1,p-1)
    return 1 if res==1 else -1
def trace(c,p,infty=True):
    t=-sum(leg(evalpoly(c,x,p),p) for x in range(p))
    if infty: t-=leg(c[-1],p)
    return t
def vp(x,p):
    if x==0:return 10000
    v=0
    while x%p==0:x//=p;v+=1
    return v
def lift(r,p,D,n=24):
    for _ in range(n-1):
        M=p**(_+1)
        # brute candidate instead of modular derivative
        r=next(r+j*M for j in range(p) if ( (r+j*M)**2-(r+j*M)+((1+D)//4) if D%2 else (r+j*M)**2+D//4)%(M*p)==0)
    return r
def chart(c,b,p):
    return [sum(math.comb(i,k)*c[i]*b**(i-k) for i in range(k,7))*p**k for k in range(7)]
def divide(c,p,e):
    assert all(x%p**e==0 for x in c)
    return [x//p**e for x in c]
def model(D,p,r,prec=False):
    a=lift(r,p,D) if prec else r
    s=2*a-1 if D%2 else a
    lam=61-s if D==183 else 10*s if D==1731 else 55*s
    return [lam*(u+v*s) for u,v in coeffs[D]]
def cubic(c,p):
    assert all(x%p==0 for x in c[4:]) and c[3]%p
    # cubic discriminant, independent of SymPy
    e,d,b,a=[x%p for x in c[:4]]
    disc=b*b*d*d-4*a*d**3-4*b**3*e-27*a*a*e*e+18*a*b*d*e
    assert disc%p
    return trace(c[:4],p,False)
def loc(D,p,r):
    if D==1731 and p==5:
        c=model(D,p,r,True);g=c if r==2 else c[::-1]
        comp=[divide(chart(g,-1,p),p,4), divide(chart(g[::-1],0,p),p,4)]
        assert [min(vp(x,p) for x in v) for v in comp]==[0,0]
        return sum(cubic(v,p) for v in comp)
    if D==932 and p==11:
        c=divide(chart(model(D,p,r,True),9,p),p,4)
        h=divide(chart(chart(c[::-1],0,p),1,p),p,6)
        return cubic(c,p)+cubic(h,p)
    if D==932 and p==487:
        c=model(D,p,r,True)
        if r==232:c=divide(chart(c,78,p),p,6)
        return trace(c,p)
    return trace([z%p for z in model(D,p,r)],p)
coeffs={D:rd('v10' if D==183 else 'v11',f'model{D}.json')['coef_ascending'] for D in (183,1731,932)}
out={}
F=rd('v10','fs_test183.json')
for p,r,t,*_ in F['M_tests']+F['K_tests']:
    a=loc(183,p,r)
    assert a==2*t,(183,p,r,a,t)
    out[(183,p,r)]=[a,t]
for D in (1731,932):
    for p,r,al,t,d,tr,n in rd('v11',f'livne_replay{D}.json'):
        if (D,p,r) in out:continue
        a=loc(D,p,r)
        assert a==2*t,(D,p,r,a,t)
        out[D,p,r]=[a,t]
for D in (183,1731,932):
    print(D,"independent traces",sum(x[0]==D for x in out))
print("exceptional charts:",[(D,p,r,a) for (D,p,r),a in out.items() if D==1731 and p==5 or D==932 and p in (11,487)])
(Path(__file__).with_name('audit_points.json')).write_text(json.dumps([[*k,*v] for k,v in out.items()],indent=2))
