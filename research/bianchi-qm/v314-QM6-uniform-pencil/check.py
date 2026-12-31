from itertools import permutations
from math import gcd
from fractions import Fraction
def mul(a,b):return tuple(a[i] for i in b)
def inv(a):return tuple(a.index(i) for i in range(5))
def conj(a,b):return mul(mul(a,b),inv(a))
def even(a):return not sum(a[i]>a[j] for i in range(5) for j in range(i+1,5))%2
H=set(filter(even,permutations(range(5))));E=tuple(range(5));U=(1,0,3,2,4);V=(1,2,0,3,4);q=(1,0,2,3,4)
def cyc(g):
    S=set();x=E
    while x not in S:S.add(x);x=mul(x,g)
    return S
def normalizer(g):
    S=cyc(g);return {a for a in H if {conj(a,b) for b in S}==S}
def fix(M,g):
    C={frozenset(mul(a,b) for b in M) for a in H}
    return len(C),sum(frozenset(mul(g,b) for b in c)==c for c in C)
for M,G in zip([{a for a in H if a[0]==0},normalizer((1,2,3,4,0)),normalizer(V)],[6,16,46]):
    m,f2=fix(M,U);_,f3=fix(M,V);N=m*m
    R=-2*N+(N-m)+(N-f2*m)+4*(N-f3*m)//3
    assert R%2==0 and 1+R//2==G
    print('product',m,f2,f3,G)
for a,G in [(E,33),(q,36)]:
    fs=sum(conj(a,inv(x))==x for x in H)
    R=-120+(60-fs)+60+80
    assert 1+R//2==G
    print('graph',fs,G)
def v2(n):
    n=abs(n);return (n&-n).bit_length()-1
def sq2(n):
    v=v2(n);return v%2==0 and (n//(2**v))%8==1
def F(a,b):return -2*(2*a*a-a*b+2*b*b)
for N in range(6,13):
    B=2**N
    # On even t, h(t)/2 is a bijection mod 2^(N-1)
    vals={((2*t*t-t+2)//2)%(B//2) for t in range(0,B,2)}
    assert len(vals)==B//2
    print('resolution',N,'integer exclusion fraction',Fraction(sum(sq2(F(t,1)) for t in range(B)),B))
for a in range(-40,41):
    for b in range(1,41):
        if gcd(a,b)!=1:continue
        assert F(a,b)<0 and F(a,b)==F(b,a)
        assert F(a,b)%3 in (0,2) # never a nonzero square mod 3
        if F(a,b)%3==0:assert F(a,b)%9!=0
assert 1-Fraction(1,2)*Fraction(1,6)==Fraction(11,12)
assert 1-Fraction(2,3)*Fraction(1,6)==Fraction(8,9)
print('PASS')
