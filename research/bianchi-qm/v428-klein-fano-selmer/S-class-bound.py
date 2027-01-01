#!/usr/bin/env python3
"""Rational lower bound from Weil--Poitou explicit formula; no GRH.
Run after principal.gp. All finite bounds use integer/Fraction arithmetic."""
import ast, sys
from collections import Counter
from fractions import Fraction as Q
S = 10**14

def down(a):
    return a.numerator*S//a.denominator

def up(a):
    return -down(-a)

def atanh_log(v):
    # 1 <= v <= 2; log(v) = 2 atanh((v-1)/(v+1))
    z=(v-1)/(v+1)
    assert 0<=z<=Q(1,3)
    n=20
    t=sum((2*z**(2*k+1)/(2*k+1) for k in range(n)),Q(0))
    return (t,t+2*z**(2*n+1)/((2*n+1)*(1-z*z)))
l2,u2=atanh_log(Q(2))

def log_bounds(q):
    q=Q(q)
    k=0
    while q>=2:
        q/=2;k+=1
    assert q>=1
    l,u=atanh_log(q)
    return (Q(down(l+k*l2),S),Q(up(u+k*u2),S))

def exp_neg_lower(u):
    # (1-u/N)^N <= exp(-u), repeated fixed-point square rounded down.
    N=2**20
    assert 0<=u<N
    a=down(1-u/N)
    for _ in range(20): a=a*a//S
    return Q(a,S)

def lower_bound(norms,discfac,c,mmax):
    # Euler's constant gamma > H_10000-log(10000)-1/10000 by integral test.
    gamma=Q(5771,10000)
    harm=sum(S//k for k in range(1,10001))
    assert Q(harm,S)-log_bounds(10000)[1]-Q(1,10000)>gamma
    # pi>3.14 and sqrt(pi)<1.773 from Archimedes.
    # zeta(3)<1.21, since sum first 10+tail integral upper.
    assert sum(Q(1,n**3) for n in range(1,11))+Q(1,200)<Q(121,100)
    # integral <= log 2+(7/2)*zeta(3)/c^2 < log 2+4.3/c^2.
    # The prime contribution from each q and m:
    # 4/14 * log(q)/(q^m+1) * exp(-(m log(q)/c)^2).
    prime_units=0
    for q,mult in Counter(norms).items():
        l,u=log_bounds(q)
        for m in range(1,mmax+1):
            e=exp_neg_lower((m*u/c)**2)
            prime_units+=mult*down(l*e/(q**m+1))
    prime=Q(4*prime_units,14*S)
    rd_upper=sum((Q(v,14)*log_bounds(p)[1] for p,v in discfac),Q(0))
    margin=gamma+log_bounds(Q(1256,100))[0]-Q(43,10*c*c)+prime-Q(2*c*1773,1000*28)-rd_upper
    print("prime contribution lower",float(prime))
    print("root-discriminant log upper",float(rd_upper))
    print("rational margin numerator,denominator",margin.numerator,margin.denominator)
    print("margin lower",float(margin))
    assert margin>0
    print("PASS S-class group has no nonzero 2-primary part")

if __name__=="__main__":
    from pathlib import Path
    norms=ast.literal_eval(Path("bianchi-klein-fano-selmer/S-principal-norms-big.txt").read_text())
    assert len(norms)==22109 and min(norms)>1 and max(norms)<=250000
    lower_bound(norms,[(2,8),(7,11),(23,12)],12,8)
