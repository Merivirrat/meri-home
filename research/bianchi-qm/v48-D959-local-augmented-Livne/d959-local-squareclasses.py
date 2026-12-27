"""Independent Q2 squareclass calculation for the fixed global basis."""
from itertools import product
def vunit(x):
    v=0
    while x%2==0:
        x//=2;v+=1
    return v,x%8
for root,expected in [(0,[0,3,9,10]),(1,[0,7,10,13])]:
    a=root
    for k in range(1,64):
        if (a*a-a+240)%(2**(k+1)):
            a+=2**k
        assert (a*a-a+240)%(2**(k+1))==0
    vals=[vunit(x) for x in [-1,a-17,2,182032*a+5957616]]
    assert max(v for v,u in vals)+3<64
    ker=[]
    for m in range(16):
        v=0;u=1
        for j,(vj,uj) in enumerate(vals):
            if m>>j&1:v+=vj;u=u*uj%8
        if v%2==0 and u==1:ker.append(m)
    assert ker==expected
    image=[m for m in range(16) if all((m&k).bit_count()%2==0 for k in ker)]
    assert 11 in image
    print(root,a,vals,ker,image)
