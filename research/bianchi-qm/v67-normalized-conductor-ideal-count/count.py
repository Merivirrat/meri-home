#!/usr/bin/env python3
"""Exact ideal-count illustrations independent of automorphic tables.
For quadratic K and p>3, number of primes and residue degrees follow
from the Kronecker symbol. Each prime ideal contributes (1+T^norm)
in the multiplicative Dirichlet-convolution sense."""
import math,json
Y=200000
bounds=[100,1000,10000,100000,200000]
isprime=bytearray([1])*(Y+1);isprime[:2]=b"\0\0"
for p in range(2,math.isqrt(Y)+1):
    if isprime[p]:isprime[p*p:Y+1:p]=b"\0"*(((Y-p*p)//p)+1)
primes=[p for p in range(5,Y+1) if isprime[p]]
def count(D):
    A=[0]*(Y+1);B=[0]*(Y+1);A[1]=B[1]=1
    for p in primes:
        symbol=pow(D%p,(p-1)//2,p)
        if symbol==0:q,m=p,1
        elif symbol==1:q,m=p,2
        else:q,m=p*p,1
        if q>Y:continue
        for i in range(m):
            for x in range(Y//q,0,-1):A[x*q]+=A[x]
            if q%3==1 or q%4==1:
                for x in range(Y//q,0,-1):B[x*q]+=B[x]
    assert all(0<=b<=a for a,b in zip(A,B))
    return [[t,sum(A[:t+1]),sum(B[:t+1])] for t in bounds]
for D in (-19,-107,-356,-4,-3):
    rows=count(D)
    if D in (-4,-3):assert all(a==b for _,a,b in rows)
    print(json.dumps(dict(discriminant=D,columns=["Y","all squarefree ideals prime to 6","allowed"],rows=rows)))
