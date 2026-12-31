"""GRH-conditioned finite bound; exact integer sieve within 10^6."""
from math import isqrt
from fractions import Fraction
import ast
Ds=[-15,-20,-23,-24,-31,-35,-39,-40,-47,-51]
N=10**6
P=bytearray(b'\x01')*(N+1);P[:2]=b'\x00\x00'
for p in range(2,isqrt(N)+1):
    if P[p]:P[p*p:N+1:p]=b'\x00'*((N-p*p)//p+1)
pr=[i for i in range(N+1) if P[i]]
def k(a,p):
    if p==2:return 0 if a%2==0 else (1 if a%8 in(1,7) else -1)
    c=pow(a%p,(p-1)//2,p)
    return 0 if not c else 1 if c==1 else -1
import pathlib
from bisect import bisect_left
base={}
for l in pathlib.Path('arai.log').read_text().splitlines():
    if l.startswith('["result"'):
        r=ast.literal_eval(l);base[r[1]]=r[-1]
for D in Ds:
    splits=[p for p in pr if p>2 and k(D,p)==1]
    surv=[]
    for p in pr:
        if p%4!=1 or k(D,p)==1:continue
        if all(4*l>=p or k(p,l)!=1 for l in splits[:32]):
            if not any(k(p,l)==1 for l in splits[:bisect_left(splits,(p+3)//4)]):surv.append(p)
    cut=sorted(set(surv)|set(base[D]))
    print('conditional',D,'Nprime nonsplit',surv,'total allowed',cut)
