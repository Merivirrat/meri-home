"""Check exact Fano stabilizer actions and a wild inertia A4 model."""
import sys
sys.path.insert(0,'bianchi-klein-fano-selmer')
from group import N,U,V,act

def mul(g,h):return tuple(g[i] for i in h)
def inv(g):return tuple(g.index(i) for i in range(8))
I=tuple(range(8))
# Point stabilizer S4; commutator subgroup A4 and its normal V4.
S={g for g in N if act(g,U[0])==U[0]};assert len(S)==24
A={mul(mul(mul(g,h),inv(g)),inv(h)) for g in S for h in S};assert len(A)==12 and all(mul(g,h) in A for g in A for h in A)
W={g for g in A if mul(g,g)==I};assert len(W)==4 and all(mul(g,h) in W for g in W for h in W)
def orbs(G,X):
 L=set(X);O=[]
 while L:o={act(g,min(L)) for g in G};L-=o;O.append(len(o))
 return sorted(O)
assert orbs(A,U)==[1,6] and orbs(A,V)==[3,4]
assert orbs(W,U)==[1,2,2,2] and orbs(W,V)==[1,1,1,4]
assert all({mul(mul(g,h),inv(g)) for g in A}==W-{I} for h in W-{I})
print('PASS A4 and V4 inertia orbits, codimensions 5,3, no intermediate normal wild subgroup')
