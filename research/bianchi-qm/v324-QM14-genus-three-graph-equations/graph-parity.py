from itertools import permutations
from math import isqrt
P=list(permutations(range(5)))
sg=lambda a: (-1)**sum(a[i]>a[j] for i in range(5) for j in range(i+1,5))
e=tuple(range(5))
inv=lambda a:tuple(a.index(i) for i in range(5))
c=320000000000000000000000000
h=isqrt(c//80)
assert h*h*80==c and h==2000000000000
for s,f0,f1,g,gq in [(1,16,10,15,3),(-1,10,16,21,3)]:
    eq=sum(inv(a)==a for a in P if sg(a)==s)
    rev=sum(inv(a)==a for a in P if sg(a)==-s)
    assert (eq,rev)==(f0,f1)
    assert 2*g-2==-120+4*(60-eq)//2+2*30
    assert 2*g-2==2*(2*gq-2)+2*rev
    print("relative parity",s,"w inertia fixed",eq,"v at both ends fixed",rev,"g",g,"g/sign",gq)
print("PASS")
