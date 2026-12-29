"""Bounded exact K-point search on the v36 level-two curve.
Outputs canonical candidate j' modulo equality; NOT a complete point enumeration.
"""
from fractions import Fraction as F
from math import isqrt,gcd
from functools import reduce
import itertools,sys,json,sympy as s
# Pair arithmetic over w^2=-19.
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]-19*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def neg(x):return(-x[0],-x[1])
def sc(x,n):return(x[0]*n,x[1]*n)
def inv(x):
    n=x[0]*x[0]+19*x[1]*x[1];return(F(x[0],n),F(-x[1],n))
def div(x,y):return mul(x,inv(y))
def power(x,n):
    r=(1,0)
    while n:
        if n&1:r=mul(r,x)
        x=mul(x,x);n//=2
    return r
def rat_square(x):
    if x<0:return False
    return isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
def is_square(x):
    a,b=x
    if b==0:return rat_square(F(a))or rat_square(F(-a,19))
    n=a*a+19*b*b
    r=isqrt(n)
    if r*r!=n:return False
    return rat_square(F(a+r,2))and rat_square(F(r-a,38))
# Norm polynomial and characteristic c after a distinguished-point conic parametrization.
J,w,u,v=s.symbols("j w u v")
M=s.Matrix([[0,0,0,J],[1,0,0,-2*J],[0,1,0,0],[0,0,1,0]])
b=4*u*u+3*J*v*v;c=4*u*(3*u-2*v);d=4*v*(3*u-2*v)
R=b*M+c*M**2+d*(M**3+s.Rational(3,2)*J*s.eye(4))
N=s.Poly(s.expand(-R.det()),u,v,J)
C=s.Poly(s.expand(-s.trace(R**3)/3),u,v,J)
basej=(F(-787,1849),F(168,1849))
def coeffs(P,deg,scale=1):
    cs=[(0,0)]*(deg+1)
    for (i,k,m),x in P.terms():
        assert i+k==deg
        cs[i]=add(cs[i],sc(power(basej,m),F(x)*scale))
    return cs
# 1849^5*16 is a rational square. Scale to integral.
scale=1849**5*16
Nco=coeffs(N,8,scale)
assert all(a.denominator==b.denominator==1 for a,b in Nco)
Nco=[tuple(map(int,x))for x in Nco]
Cco=coeffs(C,6)
def hom(co,u,v):
    a=co[-1]; vp=v
    for k in range(len(co)-2,-1,-1):
        a=add(mul(a,u),mul(co[k],vp));vp=mul(vp,v)
    return a
seen=set();hits=[];js={};pairs=0
def check(u,v):
    global pairs
    if v==(0,0):
        if u!=(1,0):return
        key=('infty',)
    else:
        g=reduce(gcd,map(abs,(*u,*v)))
        if g>1:return
        key=div(u,v)
    if key in seen:return
    seen.add(key);pairs+=1
    val=hom(Nco,u,v)
    if not is_square(val):return
    cc=hom(Cco,u,v)
    if val==(0,0)or cc==(0,0):jis='branch or excluded'
    else:
        nv=sc(val,F(1,scale))
        jj=div(power(cc,4),sc(power(nv,3),16))
        if jj==(F(-16,27),0):jis='excluded discriminant-zero'
        else:
            jis=tuple(map(str,jj));js.setdefault(str(jis),0);js[str(jis)]+=1
    hits.append({'u':u,'v':v,'j':jis})
def main():
    B=int(sys.argv[1])if len(sys.argv)>1 else 15
    D=int(sys.argv[2])if len(sys.argv)>2 else 5
    # Rational and quadratic denominators, representatives by sign and primitive coordinates.
    check((1,0),(0,0))
    for a,b in itertools.product(range(-B,B+1),repeat=2):
        for c,d in itertools.product(range(0,D+1),range(-D,D+1)):
            if (c==0 and d<=0):continue
            check((a,b),(c,d))
    print(json.dumps(dict(B=B,D=D,pairs=pairs,hits=hits,distinct_j=js),indent=2))
if __name__=='__main__':main()
