"""Exact finite group and cyclotomic cusp checks for the mod-25 Kummer reduction."""
from itertools import product
import sympy as S
p=5
def mul(a,b): return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%p for i in range(2) for j in range(2))
def det(a): return (a[0]*a[3]-a[1]*a[2])%p
def inv(a):
    d=pow(det(a),-1,p);return tuple(d*x%p for x in (a[3],-a[1],-a[2],a[0]))
def ad(a,v):
    b=mul(mul(a,(v[0],v[1],v[2],-v[0]%p)),inv(a));return b[0],b[1],b[2]
Vbasis=[(1,0,0),(0,1,0),(0,0,1)]
G=[g for g in product(range(p),repeat=4) if det(g)]
assert len(G)==480

def rank(rows,n):
    piv={}
    for row in rows:
        row=list(row)
        for j in range(n):
            if not row[j]:continue
            if j in piv:
                row=[(a-row[j]*b)%p for a,b in zip(row,piv[j])]
            else:
                c=pow(row[j],-1,p);piv[j]=[a*c%p for a in row];break
    return len(piv)

def h1(gens):
    n=3*len(gens); zero=tuple(tuple(0 for _ in range(n))for _ in range(3));I=(1,0,0,1)
    vals={I:zero};st=[I];rels=[]
    while st:
        a=st.pop()
        adcols=[ad(a,v) for v in Vbasis]
        for k,g in enumerate(gens):
            v=[list(row) for row in vals[a]]
            for j in range(3):
                for i in range(3):v[i][3*k+j]=(v[i][3*k+j]+adcols[j][i])%p
            v=tuple(tuple(row)for row in v);hh=mul(a,g)
            if hh not in vals:vals[hh]=v;st.append(hh)
            else:
                for r,s in zip(v,vals[hh]):rels.append([(x-y)%p for x,y in zip(r,s)])
    z=n-rank(rels,n)
    # Coboundaries have dimension 3 because a trace-zero matrix invariant by
    # both upper and lower unipotent generators is zero.
    return len(vals),z,z-3

T=(1,1,0,1); U=(1,0,1,1); D=(2,0,0,1)
assert h1([T,U])==(120,4,1)
assert h1([T,U,D])==(480,3,0)
print("SL2 order=120, Z1 dim=4, H1 dim=1; GL2 order=480, Z1 dim=3, H1 dim=0")

V=[(a,b)for a in range(5)for b in range(5) if (a,b)!=(0,0) and (a,b)<tuple((-x)%5 for x in (a,b))]
assert len(V)==12
def hdot(h,x):return sum(a*b for a,b in zip(h,x))%5
def bal(x):return (x+2)%5-2
def N(v):
    a,b=v;return (-a*b%5,a*a%5,-b*b%5)
def orbit(h):
    return set(tuple(det(g)*hdot(h,ad(inv(g),v))%5 for v in Vbasis)for g in G)
for h,osize,branches,deg,genus in [((0,0,1),12,10,5,16),((1,0,0),60,8,6,12),
    ((0,1,1),60,8,6,12),((0,1,4),60,8,6,12),((0,1,2),40,12,9,20)]:
    O=orbit(h)
    ee=[bal(hdot(h,N(v))) for v in V]
    assert len(O)==osize and rank(O,3)==3
    assert sum(ee)==0 and sum(x!=0 for x in ee)==branches
    assert sum(x for x in ee if x>0)==deg
    assert 2*(branches-2)==genus
    print("char", h, "orbit",osize,"branch",branches,"degree +,-",deg,"genus",genus)
assert rank([(1,0,0),(0,1,1),(0,1,4)],3)==3

# Verify every intrinsic branch exponent is Galois-stable under the character stabilizer.
for h in ((0,0,1),(1,0,0),(0,1,2)):
    for g in G:
        gh=tuple(det(g)*hdot(h,ad(inv(g),v))%p for v in Vbasis)
        if gh!=h:continue
        d=pow(det(g),-1,p)
        for a,b in V:
            w=(d*(g[0]*a+g[1]*b)%p,d*(g[2]*a+g[3]*b)%p)
            assert hdot(h,N(w))==hdot(h,N((a,b)))
print("All character-stabilizer arithmetic cusp labels PASS")

# Fernández--Lario Proposition 4.1 cusp coordinate values, with upper-half-plane
# vectors (a,c) modulo ±. The intrinsic vanishing vector is (a,-c).
z,s=S.symbols("z s")
phi=z**4+z**3+z**2+z+1
def red(a):return S.rem(S.expand(a),phi,z)
C=[("0",0,1,1+z+z**4),("1",1,1,1+z**3+z**4),
 ("2",2,1,z**2+z**3+z**4),("3",2,4,z+z**2+z**3),
 ("4",1,4,1+z+z**2),("1/2",1,2,1+z**2+z**4),
 ("3/2",2,3,z+z**3+z**4),("5/2",0,2,1+z**2+z**3),
 ("7/2",2,2,z+z**2+z**4),("9/2",1,3,1+z+z**3),
 ("2/5",2,0,0)]
b=red((1+z+z**4)**5)
a=red((1+z**2+z**3)**5)
assert red(a+b)==11 and red(a*b)==-1
P=1;Q=1
for name,m,n,x in C:
    e=bal(-n*n)
    if e==1:P=red(P*(s-x))
    if e==-1:Q=red(Q*(s-x))
assert red(P-(s**5-a))==0 and red(Q-(s**5-b))==0
assert red(a-(11-5*(1+2*(z+z**4)))/2)==0
assert red(b-(11+5*(1+2*(z+z**4)))/2)==0
print("Explicit nilpotent cusp ratio (s^5-a)/(s^5-b) PASS")
