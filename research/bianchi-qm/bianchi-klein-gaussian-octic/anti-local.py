#!/usr/bin/env python3
"""Exact Gaussian modulo 4 check, independent of PARI's local digit traversal."""
from itertools import product
M=4
R=list(product(range(M),repeat=2))
def add(a,b):return ((a[0]+b[0])%M,(a[1]+b[1])%M)
def mul(a,b):return ((a[0]*b[0]-a[1]*b[1])%M,(a[0]*b[1]+a[1]*b[0])%M)
def power(a,n):
    b=(1,0)
    for _ in range(n):b=mul(a,b)
    return b
# Exact Fa of the v425/PSS anti HK model.
C={ (4,0,0):(-3,-4), (3,1,0):(2,6), (3,0,1):(12,12),
    (2,2,0):(12,-6), (2,0,2):(-12,-6), (1,3,0):(2,-14),
    (1,2,1):(-12,-36), (1,1,2):(-18,-18), (0,4,0):(17,-4),
    (0,3,1):(16,4), (0,2,2):(18,24), (0,1,3):(16,8), (0,0,4):(3,0)}
def f(P):
    s=(0,0)
    for e,c in C.items():
        b=c
        for a,n in zip(P,e):b=mul(b,power(a,n))
        s=add(s,b)
    return s
nu=[a for a in R if (a[0]+a[1])%2==0]
one=(1,0)
for j,ps in enumerate([[(one,a,b) for a,b in product(R,R)],[(a,one,b) for a,b in product(nu,R)],[(a,b,one) for a,b in product(nu,nu)]],1):
    z=[P for P in ps if f(P)==(0,0)]
    print('chart',j,'primitive normalized pairs',len(ps),'zeros',len(z))
    assert not z
print('PASS no primitive projective solution modulo (1+i)^4=(4)')
