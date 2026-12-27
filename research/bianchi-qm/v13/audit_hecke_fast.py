"""Re-evaluate all classical coefficient certificates with a different
cyclic symbol, general Manin normalization, and independent Heilbronn
enumeration solving for c rather than b. Check left-kernel equations
on full Hecke matrices for the small isolating primes.
Uses the previously implemented rational Manin quotient as input.
"""
import sys,json,math,time
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'v11'))
from manin import Space,heilbronn
from kernel_fast import modkernel
D=int(sys.argv[1])
N,c,p0,k0=(5193,577,5,-4) if D==1731 else (7456,233,3,-1)
M=Space(N,c,-1)
cache=json.loads((ROOT/'v11'/f'left{D}.json').read_text());W=s.Matrix(cache['basis'])
def dense_rank(B):
    d=math.lcm(*[int(v.q) for v in B])
    X=[[int(v*d) for v in row] for row in B.tolist()]
    return len(modkernel(X,1000033)[0])
assert W.shape==(M.dim,4) and dense_rank(W)==4
print('left rank verified',flush=True)
T=M.hecke(p0); print("built T0",flush=True); A=T*T-k0*s.eye(M.dim); assert W.T*A==s.zeros(4,M.dim)
P=s.Matrix(json.loads((ROOT/'v06'/('kernel-5193-5.json' if D==1731 else 'kernel-fast-7456.json')).read_text())['basis'])
print("built T0 and verified left annihilation",flush=True)
assert P.shape[0]==M.dim
assert A*P==s.zeros(M.dim,P.cols) and dense_rank(P)==P.cols
den=[math.lcm(*[int(x.q) for x in row]) for row in A.tolist()]
rows=[[int(x*d) for x in row] for row,d in zip(A.tolist(),den)]
rs,_,_=modkernel(rows,1000033)
assert len(rs)==M.dim-P.cols
print('exact isolating full-kernel dimension independently bounded',P.cols,flush=True)
if D==932:
    T17=M.hecke(17)
    assert W.T*(T17*T17+56*s.eye(M.dim))==s.zeros(4,M.dim)
    piv=P.T.rref()[1];R=P[list(piv),:].inv()*(T17*P)[list(piv),:]
    assert P*R==T17*P and len((R*R+56*s.eye(R.rows)).nullspace())==4
    print('new kernel rank checked using exact full T17',flush=True)
# int-scaled values on all raw symbols
Q=math.lcm(*[int(x.q) for x in W])
tab=[]
for k,sg in M.map:
    v=s.zeros(4,1)
    if sg:
        for j,a in M.expand(k).items():v+=W.T[:,j]*sg*a
    tab.append(v)
q=math.lcm(*[int(x.q) for v in tab for x in v])
tab=[tuple(int(x*q) for x in v) for v in tab]
def matrices(p):
    for v in range(1,p+1):
        for u in range(1,p//v+1):
            t=p-u*v;g=math.gcd(u,v)
            if t%g:continue
            m=v//g
            c0=((t//g)*pow(u//g,-1,m))%m if m>1 else 0
            for cc in range(c0,t//u+1,m):
                b=(t-u*cc)//v
                yield (u+b,b,cc,v+cc)
for p in [2,3,5,7,11,17,37]:
    assert sorted(matrices(p))==sorted(heilbronn(p))
def action(p,j):
    x,y=M.pts[M.free[j]]
    out=[0]*4
    for a,b,c,d in matrices(p):
        k,sg=M.normalize((x*a+y*c)%N,(x*b+y*d)%N)
        v=tab[k]
        for i in range(4):out[i]+=sg*v[i]
    return s.Matrix([s.Rational(z,q) for z in out])
piv=list(W.T.rref()[1])
U=s.Matrix.hstack(*(action(5 if D==1731 else 3,j) for j in piv))*W.T[:,piv].inv()/(2 if D==1731 else 1)
V=s.Matrix.hstack(*(action(11 if D==1731 else 19,j) for j in piv))*W.T[:,piv].inv()/2
assert U*U==-s.eye(4) and V*V==(6 if D==1731 else 14)*s.eye(4) and U*V==V*U
j=max(j for j in range(M.dim) if W.T[:,j]!=s.zeros(4,1))
assert j!=min(j for j in range(M.dim) if W.T[:,j]!=s.zeros(4,1))
v=W.T[:,j];G=s.Matrix.hstack(v,U*v,V*v,U*V*v);assert G.det()
C=json.loads((ROOT/'v11'/f'hecke{D}.json').read_text())
for i,(p,z) in enumerate(sorted(C.items(),key=lambda a:int(a[0]))):
    t=list(G.inv()*action(int(p),j))
    assert t==z,(p,t,z)
    if i%10==0:print('trace replay',D,p,t,flush=True)
print(D,'all',len(C),'coefficients independently re-evaluated at symbol',j,flush=True)
