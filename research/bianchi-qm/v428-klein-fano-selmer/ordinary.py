"""Plane quartic Frobenius and smooth ordinary reduction at 2."""
from itertools import product
from group import rank
basis=[(a,b,c) for a,b,c in product(range(1,4),repeat=3) if a+b+c==4]
assert len(basis)==3
S={(3,1,0),(0,3,1),(1,0,3)}
M=[[int(tuple(2*a[i]-b[i] for i in range(3)) in S) for a in basis] for b in basis]
assert rank([sum(v<<j for j,v in enumerate(r)) for r in M])==3
# The derivative equations in characteristic 2 are x²y+z³=0,
# x³+y²z=0, y³+z²x=0. If a coordinate is zero, all are zero.
# Otherwise they force x³y=y³z=z³x !=0, so F=3*(nonzero)!=0.
print('H^1(O) Cech basis',basis,'Hasse-Witt',M)
print('PASS ordinary smooth standard Klein mod2 (smoothness algebraic proof in README)')
