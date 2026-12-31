"""Verify four rows suffice and fewer than four cannot suffice through these two residue maps."""
from itertools import combinations,product
A5=[1773,2995,3422]
B5=[1773,2995]
A29=[0,7,56,1927,1976,1983,2887,2936,2943,3271,3320,3327]
B29=[7,56,1927,2887]
def lin(B,m):
    a=0
    for k,v in enumerate(B):
        if m>>k&1:a^=v
    return a
assert {lin(B5,m) for m in [1,2,3]}==set(A5)
M5=[1,2,3];M29=[m for m in range(16) if lin(B29,m) in A29]
assert set(range(16))-set(M29)=={3,5,9,12}
assert lin(B5,1)==1773 and lin(B29,3)==63
B2out=[1,2];B4out=[4,5,5,8]
assert lin(B2out,1)==lin(B4out,3)
assert not {lin(B2out,m) for m in M5}&{lin(B4out,m) for m in M29}
# Every map to F2^3 giving disjoint images (0 is among M29) must be injective on the
# first F2^2. Up to postcomposition GL3 it sends b1,b2 to 1,2. The global
# invariant class forces b1 to agree with the image of the second-place vector 3.
n=0
for cols in product(range(8),repeat=4):
    if lin(cols,3)!=1:continue
    n+=1
    assert {lin(cols,m) for m in M29}&{1,2,3}
print(f'PASS four rows separate all {len(M5)*len(M29)} actual local 2-Kummer pairs and agree on the invariant generator; {n} normalized maps to F2^3 all fail already on these pairs.')
