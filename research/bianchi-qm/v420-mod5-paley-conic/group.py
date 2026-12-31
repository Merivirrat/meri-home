"""Exact finite signed-permutation model for the two icosahedral conics."""
from itertools import product
from sympy import Matrix, eye, sqrt, simplify
p=5
R=[(1,i) for i in range(5)]+[(0,1)]
def sym(v,w): return (v[0]*w[1]-v[1]*w[0])%5
def chi(a): return 0 if a%5==0 else (1 if a%5 in (1,4) else -1)
T=Matrix(6,6,lambda i,j:chi(sym(R[i],R[j])))
assert T.T==T and T*T==5*eye(6) and T.trace()==0
def perm(g):
    a,b,c,d=g
    det=(a*d-b*c)%5
    di=pow(det,-1,5)
    # action f -> f(g^{-1}v)
    U=Matrix.zeros(6)
    for i,(v,w) in enumerate(R):
        r=((d*v-b*w)*di%5,(-c*v+a*w)*di%5)
        for j,(x,y) in enumerate(R):
            for s in range(1,5):
                if (s*x%5,s*y%5)==r: U[i,j]=chi(s)
    assert U.T*U==eye(6)
    return U
cnt=0
for a,b,c,d in product(range(5),repeat=4):
    det=(a*d-b*c)%5
    if not det: continue
    g=(a,b,c,d); U=perm(g)
    assert U*T*U.T==chi(det)*T
    cnt+=1
assert cnt==480
U=perm((1,1,0,1))
for s in [1,-1]:
    tr=simplify(((eye(6)+s*T/sqrt(5))/2*U).trace())
    assert tr==(1+s*sqrt(5))/2
    print("order5 trace",s,tr)
print("Paley T",T)
print("PASS all 480 signed actions and both eigentraces")
