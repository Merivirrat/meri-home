"""Binary star-code and the only possible 3-part on the 13-node branch set."""
from itertools import combinations
# Coordinates: h (0), 4 Q1-Q2 nodes (1..4), each Q_i-L_j pair (5..12), L1-L2 (13).
nodes=[(0,1)]*4+[(i,j)for i in range(2)for j in range(2,4)for _ in range(2)]+[(2,3)]
C=[int(i>=2)+sum(1<<(k+1)for k,e in enumerate(nodes)if i in e)for i in range(4)]
def parity(x):return x.bit_count()%2
def rank(v):
 B={}
 for a in v:
  while a:
   p=a.bit_length()-1
   if p not in B:B[p]=a;break
   a^=B[p]
 return len(B)
def span(v):
 S={0}
 for a in v:S|={x^a for x in list(S)}
 return S
assert rank(C)==3
Cp=[a for a in range(1<<14)if all(not parity(a&b)for b in C)]
assert len(Cp)==2**11
V=span(C)
assert V.issubset(set(Cp))
# A 3-cycle in conic/conic nodes; all other nodes fixed.
perm=list(range(14));perm[1],perm[2],perm[3]=2,3,1
def act(a):return sum(1<<perm[i]for i in range(14)if a>>i&1)
assert all(act(a)==a for a in C)
rk=rank(C+[a^act(a)for a in Cp])-rank(C)
assert rk==2
print('basic star-code rank',rank(C),'orthogonal dimension',rank(Cp),'quotient dimension',rank(Cp)-rank(C))
print('conic-conic 3-cycle rank(g-1) on quotient',rk,'fixed dimension',8-rk)
print('semisimple F2 action: 6 trivial directions plus one irreducible degree-two C3 module')
