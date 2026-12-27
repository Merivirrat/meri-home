"""Reproduce v16 field-table calculations using only the Python standard library.
The eighteen input discriminants are the classical class-number-two list.
Enumeration verifies the class numbers of these fields, not list completeness.
"""
import json
from math import gcd, isqrt

D_LIST = [-15, -20, -24, -35, -40, -51, -52, -88, -91, -115,
          -123, -148, -187, -232, -235, -267, -403, -427]

def prime_discriminants(d):
    n, remainder, parts = abs(d), d, []
    for p in range(3, n+1, 2):
        if n % p == 0:
            q = p if p % 4 == 1 else -p
            parts.append(q)
            remainder //= q
            while n % p == 0:
                n //= p
    if remainder != 1:
        assert remainder in (-4, 8, -8)
        parts.append(remainder)
    return parts

def reduced_forms(d):
    result = []
    for a in range(1, isqrt((-d)//3)+1):
        for b in range(-a, a+1):
            if (b*b-d) % (4*a):
                continue
            c = (b*b-d)//(4*a)
            if c < a or (b < 0 and (abs(b) == a or a == c)):
                continue
            if gcd(gcd(a,b),c) == 1:
                result.append([a,b,c])
    return result

def quadratic_symbol(d,p):
    if p==2:
        assert d%2
        return 1 if d%8 in (1,7) else -1
    x=pow(d%p,(p-1)//2,p)
    assert x in (1,p-1)
    return 1 if x==1 else -1

def build():
    out=[]
    for d in D_LIST:
        parts=prime_discriminants(d)
        assert len(parts)==2
        k,plus=min(parts),max(parts)
        assert k<0<plus and k*plus==d
        q=2 if k%2==0 else abs(k)
        p=2 if plus%2==0 else plus
        forms=reduced_forms(d)
        assert len(forms)==2
        s=quadratic_symbol(k,p)
        out.append(dict(d_F=d,d_K=k,d_plus=plus,qm_disc=p*q,
                        reduced_forms=forms,positive_prime=p,K_symbol=s,excluded=s==1))
    assert [x["d_F"] for x in out if x["excluded"]]==[-20,-52,-148]
    return out

if __name__ == "__main__":
    print(json.dumps(build(),indent=2))
