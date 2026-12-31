from pathlib import Path
from itertools import product, combinations
import ast
rows={tuple(r[1:3]):r[3:] for r in [ast.literal_eval(l) for l in Path("z4-local.log").read_text().splitlines() if l.startswith('["Z4"')]}
places=[(11,0),(11,1),(23,20),(31,5)]
A,T=zip(*(rows[k] for k in places))
def ev(c,M):
    return tuple(sum(c[i]*M[i][j] for i in range(4))%4 for j in range(len(M[0])))
inv={ev(c,A[0])+ev(c,A[1]):c for c in product(range(4),repeat=4)}
assert len(inv)==256
P={tuple((u-v)%4 for u,v in zip(x[2]+x[3],ev(inv[tuple(x[0]+x[1])],A[2])+ev(inv[tuple(x[0]+x[1])],A[3]))) for x in product(*T)}
assert len(P)==3198 and (0,)*6 not in P
characters=[
(3,3,3,3,0,0,0,0,0,1),
(0,3,3,3,0,0,0,1,2,0),
(0,0,1,2,0,0,1,0,0,0),
(3,0,2,0,0,1,0,0,1,0),
(0,0,1,3,1,0,0,0,1,0)]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))%4
for i in range(4):
    v=tuple(z for M in A for z in M[i]);assert all(dot(h,v)==0 for h in characters)
n=0
for vals in product(*T):
    tup=tuple(z for b in vals for z in b)
    assert any(dot(h,tup) for h in characters)
    n+=1
print("PASS five chars separate all", n, "admissible local tuples and annihilate every global generator")
# independent impossibility of <=4 chars: any common kernel contains a free rank-two subgroup.
# Necessary for a free rank-two subgroup with mod-2 image V: each v in V needs an entire coset over 2V avoiding P.
to_bits=lambda x:sum((k%2)<<i for i,k in enumerate(x))
def lift(v,u):return tuple(((v>>i)&1)+2*((u>>i)&1) for i in range(6))
planes={tuple(sorted((0,u,v,u^v))) for u,v in combinations(range(1,64),2)}
assert len(planes)==651
count=0
for V in planes:
    good=True
    for v in V:
        if v==0:
            if any(lift(0,w) in P for w in V):good=False;break
        elif not any(all(lift(v,u^w) not in P for w in V) for u in range(64)):
            good=False;break
    count+=good
assert count==0
print("PASS all 651 possible free rank-two subgroup reductions fail the necessary coset condition; five characters minimal for this fixed test")
