# Source-only exact local CRT control; no curve-table lookup.
from math import isqrt

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def count(p,a,b):
    square={i*i%p for i in range(p)}
    return 1+sum(1 if (v:=(x*x*x+a*x+b)%p)==0 else 2 if v in square else 0 for x in range(p))
def choose(p,trace):
    for a in range(p):
        for b in range(p):
            if (4*a*a*a+27*b*b)%p and p+1-count(p,a,b)==trace:
                return a,b
    raise AssertionError('missing trace')
def centered(x,p):
    x%=p
    return x-p if x>p//2 else x
def crt(a,b,s,p):
    return centered((a+b)*pow(2,-1,p),p),centered((a-b)*pow(2*s,-1,p),p)
for n in [1,2,3,5,6,7,11,13,17,19,26,31,59,67,163]:
    p=next(p for p in range(14,5000) if prime(p) and p%3==1 and pow(-n%p,(p-1)//2,p)==1)
    s=next(r for r in range(1,p) if (r*r+n)%p==0)
    a1=1 if (1-4*p)%9 else 2
    assert (a1*a1-4*p)%3==0 and (a1*a1-4*p)%9!=0
    a,b=choose(p,3);c,d=choose(p,a1)
    A=crt(a,c,s,p);B=crt(b,d,s,p)
    tr=[]
    for r in (s,-s):
        ar=(A[0]+A[1]*r)%p;br=(B[0]+B[1]*r)%p
        assert (4*ar**3+27*br**2)%p
        tr.append(p+1-count(p,ar,br))
    assert tr==[3,a1]
    print(n,p,s,A,B,tr)
