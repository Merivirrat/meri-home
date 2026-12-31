"""Independent direct divisor/residue check of the determinant certificates."""
from itertools import combinations
from math import prod, isqrt
import csv

def isp(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
ps=[p for p in range(2,1001) if isp(p)]
due={}
# Enumerate exactly the two- and four-prime products (six smallest distinct
# prime factors already multiply to 30030 > 1000).

def enumerate_products(k,start,t,n):
    if k==0:
        due[n]=tuple(t);return
    for j in range(start,len(ps)):
        if j+k>len(ps) or n*prod(ps[j:j+k])>1000:break
        enumerate_products(k-1,j+1,t+[ps[j]],n*ps[j])
for k in (2,4): enumerate_products(k,0,[],1)
def bits(d,R):
    return tuple(int(d%p not in {x*x%p for x in range(1,p)}) for p in R)
seen=set(); maxr=0
with open('legendre-separators.csv',newline='') as f:
    for row in csv.DictReader(f):
        D=int(row['D']); F=tuple(map(int,row['ramified_primes'].split()));R=tuple(map(int,row['minimal_bottleneck_separator_primes'].split()))
        assert D in due and due[D]==F and D not in seen
        seen.add(D);maxr=max(maxr,R[-1])
        assert len(R)==len(F) and all(isp(p) and p%2 and D%p for p in R)
        divs=[d for d in range(1,D+1) if D%d==0]
        assert len({bits(d,R) for d in divs})==len(divs)
        prior=[p for p in ps if 2<p<R[-1] and D%p]
        assert len({bits(d,prior) for d in divs})<len(divs)
assert seen==set(due)
print("PASS independent trial-prime recursive products and direct quadratic residue table",len(seen),maxr)
