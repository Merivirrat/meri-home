"""Exact rational nonemptiness witnesses for the two branch strata."""
import itertools
import sympy as s
x,y,z,u,v=s.symbols("x y z u v")
C=y*z-x*x
D=y*z-x*x+x*y
M_C=s.hessian(C,(x,y,z))/2
M_D=s.hessian(D,(x,y,z))/2
assert M_C.det()!=0 and M_D.det()!=0
print("conic Hessian determinants",M_C.det(),M_D.det())
# First family: C plus four lines, L0 tangent at [0:0:1].
L=[(0,1,0),(1,1,1),(2,3,5),(3,7,2)]
conicdisc=lambda l,M: (s.Matrix(l).T*M.adjugate()*s.Matrix(l))[0]
def cross(a,b):return tuple(s.Matrix(a).cross(s.Matrix(b)))
def evalq(q,P):return s.expand(q.subs(dict(zip((x,y,z),P)),simultaneous=True))
assert conicdisc(L[0],M_C)==0
P0=(0,0,1)
assert all(sum(a*b for a,b in zip(l,P0))!=0 for l in L[1:])
dd=[conicdisc(l,M_C)for l in L[1:]];assert all(dd)
trip=[s.Matrix([L[i]for i in ids]).det()for ids in itertools.combinations(range(4),3)];assert all(trip)
pair=[evalq(C,cross(a,b))for a,b in itertools.combinations(L,2)];assert all(pair)
print("d2 lines",L,"other tangent discriminants",dd)
print("d2 all triple determinants",trip,"conic at line pair points",pair)
# Second family: C,D meet with intersection polynomial s^3*t under C.
assert s.expand(C.subs({x:u*v,y:u*u,z:v*v},simultaneous=True))==0
assert s.expand(D.subs({x:u*v,y:u*u,z:v*v},simultaneous=True))==u**3*v
P=(0,0,1);R=(0,1,0)
L=[(1,1,1),(2,3,5)]
assert all(sum(a*b for a,b in zip(l,q))!=0 for l in L for q in (P,R))
dd=[conicdisc(l,M)for l in L for M in (M_C,M_D)];assert all(dd)
Q=cross(*L);pair=[evalq(C,Q),evalq(D,Q)];assert all(pair)
print("d3 lines",L,"tangent discriminants on C/D",dd,"intersection values",pair)
print("d3 contact polynomial",s.expand(D.subs({x:u*v,y:u*u,z:v*v},simultaneous=True)))
# Exact quadratic-form identity for A_{2d-1}/2: root lattice
# in <−1/2>^{2d}, complement of all-ones vector of norm−d.
for d in (2,3):
 n=2*d;B=s.zeros(n,n)
 for j in range(n-1):B[j,j]=1;B[j+1,j]=-1
 B[:,n-1]=s.ones(n,1)
 M=B.T*(-s.eye(n)/2)*B
 assert B.det()!=0 and M[n-1,n-1]==-d and all(M[i,n-1]==0 for i in range(n-1))
 expected=-s.eye(n-1)
 for i in range(n-2):expected[i,i+1]=expected[i+1,i]=s.Rational(1,2)
 assert M[:n-1,:n-1]==expected
 T=s.diag(-1,-1)/2;P=s.Matrix([[1,1],[1,-1]])
 assert P.T*T*P==s.diag(-1,-1)
 print("d",d,"A-root scaled Gram",M[:n-1,:n-1],"ones norm",M[n-1,n-1],"basis det",B.det())
print("all rational branch regularity and Gram checks PASS")
