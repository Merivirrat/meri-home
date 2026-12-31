from fractions import Fraction
from math import gcd
A=440001;Q=440005
assert A==1+11*200**2 and Q==A+4 and 55*A-4400**2==11*Q
assert pow(3*A,2,5)==4 and Q%25==5
assert (-11*Q)%8==1
def F(a,b):return -(A*a*a-8800*a*b+55*b*b)
def sq2(n):
    n=abs(n) if n==0 else n
    v=0
    while n%2==0:n//=2;v+=1
    return v%2==0 and n%8==1
for n in range(4,15):
    B=2**n
    wrong=sum(sq2(F(i,1)) for i in range(B))
    print(n,'split sample',str(Fraction(wrong,B)))
for a in range(-40,41):
    for b in range(1,41):
        if gcd(a,b)!=1:continue
        assert F(a,b)<0
        if b%2==0:assert not sq2(F(a,b))
        elif a%4==0:assert sq2(F(a,b))
        elif a%4==2:assert not sq2(F(a,b))
assert 1-(Fraction(1,4)+Fraction(1,2)*Fraction(1,12))==Fraction(17,24)
assert 1-Fraction(2,3)*Fraction(7,24)==Fraction(29,36)
print('PASS')
