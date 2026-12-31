from math import gcd
from itertools import permutations
from fractions import Fraction
# Factor trace and branch images: at x=infinity, y/x^2 -> ±i,
# x(t_T(P)) -> ±2i from explicit t± = 2(7x±y)/(x²+4).
# F(2i)=-196, and F has four simple roots (polynomial in x²).
assert -16-52-128==-196 and 13**2-4*128==-343
# Check inertia counts on actual finite actions, independently by S5 permutation cycle type.
G=list(permutations(range(5)));H=[a for a in G if sum(a[i]>a[j] for i in range(5) for j in range(i+1,5))%2==0]
def cm(a,b):return tuple(a[b[i]] for i in range(5))
def inverse(a):return tuple(a.index(i) for i in range(5))
unit=tuple(range(5))
u=(1,0,3,2,4);q=(1,0,2,3,4)
assert len(H)==60 and sum(cm(u,a)==cm(a,u) for a in H)==4
for phi in [unit,q]:
    fix=sum(a==cm(cm(phi,inverse(a)),phi) for a in H)
    assert fix in (16,10)
    genus=1+(-2*60+4*(60-fix)//2+2*60//2)//2
    print("graph fixed/genus",fix,genus)
for m,f in [(5,1),(6,2),(10,2)]:
    print("product genus",m,1+m*(m-f-2)//2)
def val2(n):
    if n==0:return 10**6
    a=abs(n);return (a&-a).bit_length()-1
def square2(n):
    v=val2(n);return n!=0 and v%2==0 and n//2**v%8==1
def quartic(a,b):return -a**4+13*a*a*b*b-128*b**4
for a in range(-100,101):
    for b in range(1,101):
        if gcd(a,b)!=1:continue
        # Denominator to fourth power is square.
        bad=val2(a)-val2(b)==1 or (a%2==b%2==1 and a*pow(b,-1,16)%16 in (3,13))
        assert square2(quartic(a,b))==bad
        g=quartic(a,b)%7
        assert g in (3,5,6), (a,b,g)
assert [x for x in range(16) if square2(quartic(x,1))]==[2,3,6,10,13,14]
# primitive parity at p=2: probability v_2(x)>=0 = 2/3
assert Fraction(1,3)+Fraction(2,3)*Fraction(10,16)==Fraction(3,4)
print("local congruences and density PASS")
