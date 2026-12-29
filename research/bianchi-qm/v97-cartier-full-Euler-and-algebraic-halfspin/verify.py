from itertools import combinations,permutations
from math import isqrt
from fractions import Fraction
p=59;q=p*p;M=p**3
def A(x):return (x%p,x//p)
def e(a,b):return (a%p)+p*(b%p)
def add(x,y):a,b=A(x);c,d=A(y);return e(a+c,b+d)
def mul(x,y):a,b=A(x);c,d=A(y);return e(a*c-19*b*d,a*d+b*c)
def neg(x):a,b=A(x);return e(-a,-b)
def sub(x,y):return add(x,neg(y))
def norm(x):a,b=A(x);return (a*a+19*b*b)%p
def inv(x):a,b=A(x);n=pow(norm(x),-1,p);return e(n*a,-n*b)
def div(x,y):return mul(x,inv(y))
def char(x):
    a=pow(norm(x),(p-1)//2,p)
    return -1 if a==p-1 else a
def det(rows):
    r=0
    for s in permutations(range(3)):
        v=mul(mul(rows[0][s[0]],rows[1][s[1]]),rows[2][s[2]])
        r=add(r,neg(v) if sum(s[i]>s[j] for i in range(3) for j in range(i+1,3))%2 else v)
    return r
lines=[[1,0,0],[0,1,0],[0,0,1],[2824,1,3378],[1,2459,3306],[617,108,1]]
dets=[det(rows) for rows in combinations(lines,3)]
assert all(dets);print('20 minors nonzero:',dets)
a0,a1,a2=2824,108,3306;c0,c1,c2=3378,617,2459
dd=inv(a0);ee=c2;ff=div(a2,c0);ap=div(c1,a0);bp=a1;cp=inv(c0)
s=div(sub(ff,dd),sub(ee,dd))
b=mul(sub(s,1),sub(1,div(dd,ff)))
a=div(neg(s),sub(s,b));aa=div(neg(b),sub(s,1))
delta=div(neg(mul(mul(mul(s,sub(s,1)),ff),cp)),mul(a0,c0))
v=[mul(delta,mul(a,add(a,1))),mul(delta,mul(aa,add(aa,1)))]
assert (s,b,a,aa,delta)==(2146,1116,1897,2619,2714) and v==[316,1154]
assert [norm(x) for x in v]==[31,42] and [char(x) for x in v]==[-1,-1]
assert norm(e(5,4))==34 and char(e(5,4))==-1
print('conic splitting constants',v,'norms',list(map(norm,v)))
# Both signs positive after twist; trace of four-dimensional complement is +256.
# s2 after quadratic extension independent of twist.
t=256
cands=[]
for v0 in range(123):
 for u in range(v0,123):
    if u*u-v0*v0!=4*t or Fraction(u)>2*p+Fraction(t,2*p):continue
    ee=q*(u*u-2*q-2*t)
    t2=t*t-2*ee
    cands.append((u,v0,ee,t2,t2%M))
assert cands==[(32,0,-22452450,44970436,197814),(40,24,-20447394,40960324,89903),(68,60,-9920850,19907236,190852)]
print('u,v,e,t2,mod p^3:',cands)
e2=[row[2] for row in cands if row[-1]==89903]
assert e2==[-20447394]; e2=e2[0]
P=[1,-t,e2,-q*q*t,q**4]
target=[1,-t,-22452450,-q*q*t,q**4]
print('P',P,'target',target,'difference',e2-target[2])
assert t*t-2*e2+2*q*q==65195046
# Normalized root-of-unity exclusions for actual p5 and p59 local polynomials:
# u=T+q²/T has quadratic conjugates, its trace/q is nonintegral.
for q0,t0,e0 in [(125,308,53750),(q,t,e2)]:
  disc=t0*t0-4*(e0-2*q0*q0)
  assert disc>0 and isqrt(disc)**2!=disc and t0%q0!=0
  print('no normalized roots of unity: u discriminant',disc,'trace/q',Fraction(t0,q0))
