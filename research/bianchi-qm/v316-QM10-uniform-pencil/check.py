from itertools import permutations,product
from fractions import Fraction
from math import gcd
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(4))
def even(a):return not sum(a[i]>a[j] for i in range(4) for j in range(i+1,4))%2
H=set(filter(even,permutations(range(4))));E=tuple(range(4));v=(1,2,0,3);u=(1,0,3,2);q=(1,0,2,3)
V={a for a in H if mul(a,a)==E}
C={E,v,mul(v,v)}
chi={mul(c,d):i for i,c in enumerate([E,v,mul(v,v)]) for d in V}
assert len(chi)==12 and all(chi[mul(a,b)]==(chi[a]+chi[b])%3 for a,b in product(H,H))
W=set(product(H,H,range(2)))
def wm(g,h):
    a,b,e=g;c,d,f=h
    if e:c,d=d,c
    return mul(a,c),mul(b,d),(e+f)%2
def left(g,J):return frozenset(wm(g,h) for h in J)
def orbit_count(J,g):
    cos={left(a,J) for a in W}
    unseen=set(cos);cycles=[]
    while unseen:
        c=unseen.pop();z=frozenset(wm(g,h) for h in c);m=1
        while z!=c:unseen.remove(z);z=frozenset(wm(g,h) for h in z);m+=1
        cycles.append(m)
    return len(cos),len(cycles),tuple(sorted(cycles))
types=[('V4 product',{(a,b,e) for a,b,e in W if a in V and b in V},7),('C3 product',{(a,b,e) for a,b,e in W if a in C and b in C},7)]
for sign,g in [(1,3),(-1,2)]:
    types.append(('C3 graph '+str(sign),{(a,b,e) for a,b,e in W if chi[a]==sign*chi[b]%3},g))
for c,g in [(E,9),(q,8)]:
    types.append(('A4 graph '+str(c),{(a,b,e) for a,b,e in W if b==mul(mul(c,a),inv(c))},g))
for name,J,G in types:
    assert all(wm(a,b) in J for a,b in product(J,J))
    d,ns,_=orbit_count(J,(E,E,1));_,n3,_=orbit_count(J,(v,E,0));_,n2,_=orbit_count(J,(u,E,0))
    g=1+(-2*d+2*(d-ns)+4*(d-n3))//2
    assert g==G
    print(name,'degree',d,'swap cycles',ns,'order3 cycles',n3,'genus D10',g,'D22',g+(d-n2))
def F(a,b):return -2*(51*a*a-2*a*b+26*b*b)
assert pow(34,26,53)==52
def is_square5(n):
    if not n:return True
    v=0
    while n%5==0:n//=5;v+=1
    return v%2==0 and n%5 in (1,4)
split=[a for a in range(25) if is_square5(F(a,1))]
assert split==[1,11,16]
for a in range(-100,101):
    for b in range(1,101):
        if gcd(a,b)!=1:continue
        good=b%5!=0 and a*pow(b,-1,25)%25 in split
        assert is_square5(F(a,b))==good
print('split residues mod25',split)
assert 1-Fraction(3,25)==Fraction(22,25)
assert 1-Fraction(5,6)*Fraction(3,25)==Fraction(9,10)
print('PASS')
