"""Exact small prime determinant separators for all squarefree division
quaternion discriminants D <= 1000. No external arithmetic library needed."""
import csv
from math import isqrt
from collections import Counter

def primes(n):
    a = bytearray(b'\x01')*(n+1)
    a[0:2] = b'\x00\x00'
    for p in range(2,isqrt(n)+1):
        if a[p]: a[p*p:n+1:p] = b'\x00'*((n-p*p)//p+1)
    return [i for i in range(2,n+1) if a[i]]

P=primes(10000)
def factors(D):
    rem=D; out=[]
    for p in P:
        if p*p>rem: break
        if rem%p==0:
            rem//=p;out.append(p)
            if rem%p==0:return None
    if rem>1:out.append(rem)
    return out

def row(fac,r):
    v=0
    for j,p in enumerate(fac):
        x=pow(p,(r-1)//2,r)
        assert x in (1,r-1)
        v|=(x==r-1)<<j
    return v

def append_basis(basis,v):
    w=v
    while w:
        i=w.bit_length()-1
        if i in basis:w^=basis[i]
        else:basis[i]=w;return True
    return False

def separator(fac):
    basis={};R=[];V=[]
    for r in P:
        if r==2 or r in fac:continue
        v=row(fac,r)
        if append_basis(basis,v):
            R.append(r);V.append(v)
        if len(basis)==len(fac):break
    assert len(basis)==len(fac)
    images={tuple((m&v).bit_count()%2 for v in V) for m in range(1<<len(fac))}
    assert len(images)==1<<len(fac)
    # Independent exhaustive verification using actual divisors' Euler symbols,
    # not the F2 matrix row routine.
    ds=[1]
    for p in fac:ds += [d*p for d in ds]
    actual={tuple(pow(d,(r-1)//2,r)==r-1 for r in R) for d in ds}
    assert len(actual)==len(ds)
    before={}
    for r in P:
        if r>=R[-1]:break
        if r!=2 and r not in fac:append_basis(before,row(fac,r))
    assert len(before)<len(fac)
    return R,V

rows=[]
for D in range(2,1001):
    fac=factors(D)
    if fac is None or (len(fac)%2) or not fac: continue
    R,V=separator(fac)
    rows.append((D,fac,R,V))
with open('legendre-separators.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['D','ramified_primes','minimal_bottleneck_separator_primes','legendre_bit_rows'])
    for D,fac,R,V in rows: w.writerow([D,' '.join(map(str,fac)),' '.join(map(str,R)),' '.join(map(str,V))])
print("discriminants",len(rows),"factors",dict(sorted(Counter(len(fac) for D,fac,R,V in rows).items())))
print("max bottleneck",max(R[-1] for D,fac,R,V in rows),"histogram",dict(sorted(Counter(R[-1] for D,fac,R,V in rows).items())))
for D,fac,R,V in rows:
    if D in {6,10,14,15,22,26,38,58,210,330,462,770}:
        print(D,fac,R,V)
print("PASS all divisor squareclasses separate, exact greedy bottleneck minimality")
