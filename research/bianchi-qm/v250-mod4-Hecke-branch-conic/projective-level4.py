"""Independent brute-force finite quotient and centralizer check."""
from itertools import product
I=(1,0,0,1)
G=[v for v in product(range(4),repeat=4) if (v[0]*v[3]-v[1]*v[2])%2]
det=lambda v:(v[0]*v[3]-v[1]*v[2])%4
def mul(v,w): return tuple(x%4 for x in (v[0]*w[0]+v[1]*w[2],v[0]*w[1]+v[1]*w[3],v[2]*w[0]+v[3]*w[2],v[2]*w[1]+v[3]*w[3]))
def inv(v): return next(w for w in G if mul(v,w)==I)
R=(0,1,1,1); F4={(0,0,0,0),I,R,tuple(a^b for a,b in zip(I,R))}
C={tuple((i+2*x)%4 for i,x in zip(I,h)) for h in F4}
N={I,(3,0,0,3)}
qc=lambda v:min(mul(v,c) for c in C)
qn=lambda v:min(mul(v,c) for c in N)
assert len(C)==4 and {c for c in C if det(c)==1}==N
assert len({(qc(g),det(g)) for g in G})==len({qn(g) for g in G})==48
assert all(qn(g)==qn(h) for g in G for h in G if (qc(g),det(g))==(qc(h),det(h)))
assert all(mul(mul(g,c),inv(g)) in C for g in G for c in C)
A=qc((0,3,1,3));B=qc((0,1,1,0))
H={qc(I)}
while True:
 T=H|{qc(mul(g,h)) for g in H for h in [A,B]}
 if T==H:break
 H=T
Q={qc(g) for g in G}
assert len(Q)==24 and len(H)==6
assert [q for q in Q if all(qc(mul(q,h))==qc(mul(h,q)) for h in H)]==[qc(I)]
assert [q for q in Q if all(qc(mul(q,h))==qc(mul(h,q)) for h in Q)]==[qc(I)]
# all lifts in C induce central twists exactly for ±I or ±M, as expected
M=(1,2,2,3)
for c in C:
 z={mul(mul(mul(c,g),inv(c)),inv(g)) for g in G}
 assert z==({I} if c in N else N)
print("PASS quotient |G/{±I}|=48 = |S4×C2|; normal Cartan kernel and projective centralizers of S3,S4; exactly two level-four self-twist classes.")
