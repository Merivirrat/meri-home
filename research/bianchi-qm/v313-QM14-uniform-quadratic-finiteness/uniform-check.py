"""Independent finite-group and Riemann-Hurwitz calculation, Python standard library."""
from itertools import permutations
def mul(a,b): return tuple(a[i] for i in b)
def inv(a): return tuple(a.index(i) for i in range(5))
def conj(a,b): return mul(mul(a,b),inv(a))
def even(a): return not sum(x>y for i,x in enumerate(a) for y in a[i+1:])%2
e=tuple(range(5)); H=set(filter(even,permutations(e)))
u=(1,0,3,2,4); q=(1,0,2,3,4)
def cyclic(g):
    S=set(); x=e
    while x not in S: S.add(x); x=mul(x,g)
    return S
def norm(g):
    S=cyclic(g)
    return {x for x in H if {conj(x,z) for z in S}==S}
def cosets(M):
    return {frozenset(mul(x,y) for y in M) for x in H}
def genus(d,fs,fu):
    num=-2*d+4*((d-fs)//2)+2*((d-fu)//2)
    assert all((d-f)%2==0 for f in (fs,fu)) and num%2==0
    return 1+num//2
Mset=[{x for x in H if x[0]==0},norm((1,2,3,4,0)),norm((1,2,0,3,4))]
for i,(M,g) in enumerate(zip(Mset,[6,7,31])):
    C=cosets(M); m=len(C)
    f=sum(frozenset(mul(u,x) for x in c)==c for c in C)
    ans=genus(m*m,m,m*f)
    assert ans==g
    print('product: |M|,m,f,#swap_fix,#one_side_fix,g:',len(M),m,f,m,m*f,ans)
for a,g in [(e,15),(q,21)]:
    fs=sum(conj(a,inv(x))==x for x in H)
    fu=sum(mul(u,x)==x for x in H)
    ans=genus(len(H),fs,fu); assert ans==g
    print('graph: #swap_fix,#one_side_fix,g:',fs,fu,ans)
assert -(-4)**2+13*(-4)-128==-196
print('PASS')
