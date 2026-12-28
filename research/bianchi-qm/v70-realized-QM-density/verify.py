#!/usr/bin/env python3
"""Finite exact checks for the illustrative field and genus exceptions."""
from math import isqrt, prod

def legendre(a,p):
    t=pow(a%p,(p-1)//2,p)
    return -1 if t==p-1 else t

def genus(primes):
    e2=prod(1-legendre(-4,p) for p in primes)
    e3=prod(1-legendre(-3,p) for p in primes)
    g12=12+prod(p-1 for p in primes)-3*e2-4*e3
    assert g12 % 12 == 0
    return g12//12

D=-23
forms=[]
for A in range(1,isqrt(abs(D)//3)+1):
    for B in range(-A,A+1):
        if (B*B-D)%(4*A): continue
        C=(B*B-D)//(4*A)
        if A>C or (abs(B)==A or A==C) and B<0: continue
        forms.append((A,B,C))
assert forms==[(1,1,6),(2,-1,3),(2,1,3)]
print("Reduced forms of -23:",forms,"h=3")
for p in [2,3,13]:
    roots=[a for a in range(p) if (a*a-a+6)%p==0]
    assert len(roots)==2
    print("Splitting roots at",p,roots)
    if p==13:
        traces=[]
        for a in roots:
            A,B=1,6*a%p
            disc=-16*(4*A**3+27*B**2)%p
            assert disc
            n=1+sum(1 for x in range(p) for y in range(p)
                    if (y*y-x**3-A*x-B)%p==0)
            t=p+1-n
            traces.append(t)
            print("  (A,B,disc,#E,trace)",A,B,disc,n,t)
        assert traces==[0,2]
        assert legendre(-4*p,5)==-1
for pair in [(5,7),(5,11),(5,13)]:
    g=genus(pair)
    assert g>=2
    print("genus",pair,g)
