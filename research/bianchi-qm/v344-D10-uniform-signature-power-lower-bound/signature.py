#!/usr/bin/env python3
"""Exact finite Frobenius and global isogeny-signature certificate for k=Q(sqrt(-3)).
No third-party packages. Counts projective hyperelliptic curves over prime fields.
Absolute discriminant nonsingularity is tested directly, including infinity.
"""
from math import gcd, prod
from itertools import product
# Primitive v306 reduced sextic; coefficients constant + linear*s, ascending.
coef=[(1440,-480),(-5760,-1920),(4800,2880),(-13640,-13240),
      (-15060,10500),(-3210,-16110),(-31385,2825)]
def trim(f):
    while f and f[-1]==0:f.pop()
    return f
def rem(f,g,p):
    f=f[:]
    while len(f)>=len(g):
        k=f[-1]*pow(g[-1],-1,p)%p
        for j in range(len(g)):f[len(f)-len(g)+j]=(f[len(f)-len(g)+j]-k*g[j])%p
        trim(f)
    return f
def curves(q,s):
    f=trim([(a+b*s)%q for a,b in coef]); deriv=trim([j*f[j]%q for j in range(1,len(f))])
    h,g=f,deriv
    while g:h,g=g,rem(h,g,q)
    assert len(h)==1 and len(f)>=6
    def ch(n):return {0:0,1:1,q-1:-1}[pow(n%q,(q-1)//2,q)]
    N=q+1+sum(ch(sum(c*x**i for i,c in enumerate(f))) for x in range(q))+(ch(f[6]) if len(f)==7 else 0)
    assert (q+1-N)%2==0
    return N,(q+1-N)//2
def mul(u,v):
    a,b=u;c,d=v;return a*c-3*b*d,a*d+b*c
def pw(u,n):
    r=(1,0)
    for _ in range(n):r=mul(r,u)
    return r
def powertrace(a,q):
    v,w=2,a
    for _ in range(2,25):v,w=w,a*w-q*v
    return w
def res(L,N,M,D):return (L-M)**2*N+(L-M)*(D-N)*L+(D-N)**2
def valrow(q,s,a,m,n):
    x,y=next((i,j) for j in range(-10,11) for i in range(1,12) if i*i+3*j*j==q and (i+j*s)%q==0)
    t,w=mul(pw((x,y),m),pw((x,-y),n))
    return res(powertrace(a,q),q**24,2*t,t*t+3*w*w)
qs=[(13,6,5),(13,7,-3),(19,4,3),(19,15,-2),(37,16,9),(37,21,11)]
for q,s,a in qs:
    assert (s*s+3)%q==0
    A=(4*pow(3,-1,q)+s)%q;B=(2*pow(3,-1,q)-4*s)%q;u=(-2*A*pow(B,-1,q))%q
    assert (u*u+2)%q and curves(q,s)[1]==a
    print('place, slope, count, trace:',q,s,u,*curves(q,s))
sig=(0,8,12,16,24)
support=set()
for m,n in product(sig,repeat=2):
    g=gcd(*(valrow(q,s,a,m,n) for q,s,a in qs))
    assert g>0
    h=g;ex=[]
    for p in (2,3,5):
        while h%p==0:h//=p;ex.append(p)
    assert h==1
    print('signature, gcd:',m,n,g);support.update(ex)
assert support=={2,3,5}
for ell in (3,13,19,37):
    W=[(q,s,a) for q,s,a in qs if q!=ell and pow((a*a-4*q)%ell,(ell-1)//2,ell)==ell-1]
    assert W;print('exception check',ell,'first irreducible Frob',W[0])
# Separately verify the one-prime type 2 / type 3 certificate, retaining Arai N1.
q=13;L=powertrace(-3,q);N=q**24;M=powertrace(2,q);D=N
r2=(q**12)**2-L*q**12+N; r3=res(L,N,M,D)
assert r2==2**8*3**4*5**2*13**12*17**2*43*109**2
assert r3==2**22*3**8*5**4*13**26*71**2*97**2*193**2
s=30;q=43
A=(4*pow(3,-1,q)+s)%q;B=(2*pow(3,-1,q)-4*s)%q;u=(-2*A*pow(B,-1,q))%q
assert (u*u+2)%q and curves(q,s)==(30,7) and (7*7-4*q)%9 in (3,6)
print('seventh place exact 3-cycle:',q,s,u,*curves(q,s))
print('PASS: no prime outside 2,5 admits a K-rational Morita residual line.')
