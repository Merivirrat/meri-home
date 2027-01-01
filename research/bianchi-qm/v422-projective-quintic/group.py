from itertools import product, combinations
from collections import defaultdict

def match(s):
    if not s: yield frozenset(); return
    a,*rest=s
    for b in rest:
        for m in match([x for x in rest if x!=b]):
            yield frozenset(set(m)|{tuple(sorted((a,b)))})
M=list(match(list(range(6))))
P=[]
for inds in combinations(range(15),5):
    edges=[e for i in inds for e in M[i]]
    if len(set(edges))==15: P.append(frozenset(M[i] for i in inds))
assert len(M)==15 and len(P)==6
R=[(1,i) for i in range(5)]+[(0,1)]
def line(v):
    a,b=v
    return 5 if a%5==0 else b*pow(a%5,-1,5)%5
def chi(d): return 1 if d%5 in (1,4) else -1
def pentadperm(g):
    a,b,c,d=g
    u=[line(((a*x+b*y)%5,(c*x+d*y)%5)) for x,y in R]
    def pm(m): return frozenset(tuple(sorted((u[i],u[j]))) for i,j in m)
    return tuple(P.index(frozenset(pm(m) for m in p)) for p in P)
def cyc(perm):
    done=set();L=[]
    for i in range(len(perm)):
        if i in done: continue
        n=0;j=i
        while j not in done:
            done.add(j);n+=1;j=perm[j]
        L.append(n)
    return tuple(sorted(L))
G=[g for g in product(range(5),repeat=4) if (g[0]*g[3]-g[1]*g[2])%5]
A=[pentadperm(g) for g in G]
fixed=[i for i in range(6) if all(p[i]==i for p in A)]
assert len(fixed)==1
V=[i for i in range(6) if i!=fixed[0]]
B=[tuple(V.index(p[i]) for i in V) for p in A]
assert len(set(B))==120
tbl=defaultdict(set)
for g,p in zip(G,B):
    a,b,c,d=g; det=(a*d-b*c)%5
    key=((a+d)**2*pow(det,-1,5)%5,chi(det))
    tbl[key].add(cyc(p))
expected={(4,1):{(1,1,1,1,1),(5,)},(1,1):{(1,1,3)},(0,1):{(1,2,2)},
          (0,-1):{(1,1,1,2)},(2,-1):{(1,4)},(3,-1):{(2,3)}}
assert dict(tbl)==expected
print("unique fixed pentad",fixed[0],"faithful 120 permutations")
for k,v in sorted(tbl.items()):print(k,sorted(v))
print("PASS all GL2(F5) elements, quintic cycle/trace/sign table")
# Verify the cyclic generator multiplier alpha=a/d using upper triangular matrices.
# Label affine lines by x in F5 with first-coordinate numerator; translation g0:x->x+1.
for a,b,d in product(range(1,5),range(5),range(1,5)):
    det=a*d%5; alpha=a*pow(d,-1,5)%5
    beta=alpha*pow(det,-1,5)%5
    assert beta in (1,4)
    assert beta*(1 if chi(det)==1 else 4)%5==a*a%5
print("PASS determinant-compensated generator sign is a²")
