"""Independent of PARI and stored factorizations: compute Frobenius orders by modular powering."""
from functools import lru_cache
from math import gcd
P=(521,1951,3041,31,2521,1601,61,241,859,3121,41,769)
N=12480
def poly(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
L=poly([1,0,16],poly(poly([1,3],[1,3]),poly([1,3],[1,3])))
F=poly([1,-1,17,-13],[1,-1,17,-13])
def order(p,z):
    f=[(80*b-z*z*a)%p for a,b in zip(L,F)]
    if not f[-1]:return 0
    f=[v*pow(f[-1],-1,p)%p for v in f]
    def prod(a,b):
        r=poly(a,b)+[0]*11
        for i in range(10,5,-1):
            s=r[i]%p
            for j in range(6):r[i-6+j]-=s*f[j]
        return tuple(v%p for v in r[:6])
    T=(0,1,0,0,0,0);ONE=(1,0,0,0,0,0)
    def pw(a,n):
        r=ONE
        while n:
            if n&1:r=prod(r,a)
            a=prod(a,a);n//=2
        return r
    h=T
    for i in range(1,7):
        h=pw(h,p)
        if h==T:
            n=1
            while pow(p,n,5)!=1:n+=1
            return i//gcd(i,n)
    return 0
G=[0]*(N//2)
for p in P:
    assert p>7 and all(p%d for d in range(2,int(p**0.5)+1))
    sq={a*a%p:a for a in range(p)}; a,b=2,1; bits=[]
    while not bits or (a,b)!=(2,1):
        d=(-a**4+13*a*a-128)%p;h=(a*a+4)%p
        mask=0
        if h and d and d in sq:
            root=sq[d];inv=pow(h,-1,p)
            os=[order(p,2*(7*a+s*root)*inv%p) for s in (-1,1)]
            if all(os):
                mask=(os[0]!=os[1]) + 2*(3 in os) + 4*(5 in os)
        bits.append(mask);a,b=b,(a+b)%p
    q=len(bits);assert N%q==0
    G=[t|bits[(2*i+1)%q] for i,t in enumerate(G)]
print('independent order via T^(p^j) = T for all six roots; total/full:',len(G),G.count(7))
assert min(G)==7
print('PASS')
