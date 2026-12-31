from itertools import combinations
basisA=[0b111^(1<<i) for i in range(3)]
basisB=[0b111000^(1<<(i+3)) for i in range(3)]
def norm(v): return min(v,v^63)
def pair(v,w): return (v&w).bit_count()%2
def equiv_check():
    pA=[0,2,1,3,5,4]; pR=[3,5,4,0,2,1]; cyc=[1,2,0,4,5,3]
    def perm(v,q): return norm(sum(1<<q[i] for i in range(6) if v>>i&1))
    for regular,c,d,p in [(False,basisA,basisB,pA),(True,C,D,pR)]:
        for V in (c,d):
            assert all(perm(V[i],cyc)==norm(V[(i+1)%3]) and perm(V[i],p)==norm(V[(-i)%3]) for i in range(3))
        assert all(pair(c[i],c[j])==(not regular and i!=j) and pair(c[i],d[j])==(regular and i!=j) for i in range(3) for j in range(3))
C=[basisA[i]^basisB[i] for i in range(3)]
D=[basisA[(i+1)%3]^basisB[(i-1)%3] for i in range(3)]
equiv_check()
def coords(c,d): return {norm(x^y):(i,j) for i,x in enumerate(c+[0]) for j,y in enumerate(d+[0])}
def matrix(c,d,k):
    Q=coords(c,d); assert len(Q)==16
    def val(v):
        i,j=Q[norm(v)]
        return ((c[k] if i not in (3,k) else 0) ^ (d[k] if j not in (3,k) else 0))
    us=[1<<i|32 for i in range(5)]
    return [pair(val(us[i]),us[j]) for i,j in combinations(range(5),2)]
for name,c,d in [('two-triple',basisA,basisB),('regular',C,D)]:
    print(name)
    cols=[matrix(c,d,k) for k in range(3)]
    for ij,row in zip(combinations(range(1,6),2),zip(*cols)): print(''.join(map(str,ij)),''.join(map(str,row)))
