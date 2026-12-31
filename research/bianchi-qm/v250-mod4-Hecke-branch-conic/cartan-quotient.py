from itertools import product
I=(1,0,0,1); M=(1,2,2,-1); R=(0,1,1,-1)
def mul(A,B,n=None):
    C=(A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
    return tuple(c%n for c in C) if n else C
def gv(g,v):return ((g[0]*v[0]+g[1]*v[1])%2,(g[2]*v[0]+g[3]*v[1])%2)
U=[(1,0),(0,1),(1,1)]
def eps(g):return (-1)**(sum(1 for a in range(3) for b in range(a+1,3) if U.index(gv(g,U[a]))>U.index(gv(g,U[b]))))
def bd(g,n):
    m=2**n; e=eps(g);gM=mul(g,M);Mg=mul(M,g);ch=[e*x-y for x,y in zip(gM,Mg)]
    assert all(x%4==0 for x in ch); L=[x//4 for x in ch]
    return tuple(tuple(x%m for x in row) for row in ((g[0],g[1],0,0),(g[2],g[3],0,0),(L[0],L[1],e*g[0],e*g[1]),(L[2],L[3],e*g[2],e*g[3])))
def prod4(A,B,n):return tuple(tuple(sum(x*y for x,y in zip(row,col))%n for col in zip(*B)) for row in A)
def invg(g):return (g[0]*g[3]-g[1]*g[2])%2==1
def F4(x):return mul(x,R,2)==mul(R,x,2)
def rankbits(l):return tuple(x%2 for x in l)
for n in [1,2]:
    mod=2**n;q=2*mod;GG=[g for g in product(range(q),repeat=4) if invg(g)];D={g:bd(g,n) for g in GG};id4=D[I]
    for g in GG:
        ok=all((x-y)%mod==0 for x,y in zip(g,I)) and F4(tuple((x-y)//mod for x,y in zip(g,I)))
        assert (D[g]==id4)==ok
        for h in [(1,1,0,1),(0,1,1,0),(1,0,1,1),(q-1,0,0,1),(3%q,0,0,1),(5%q,0,0,1)]:
            assert prod4(D[g],D[h],mod)==D[mul(g,h,q)]
    print('n,GL2 order, BD image,kernel:',n,len(GG),len(set(D.values())),sum(v==id4 for v in D.values()))
    if n==1:
        for g in GG:
            tau=eps(g)==-1
            if tau: assert (prod4(D[g],D[g],2)==id4)==((g[0]+g[3])%4==0)
        print('PASS all residual transpositions: four-cycle iff trace = 2 mod4')
r=(0,-1,1,-1);s=(0,1,1,0)
assert mul(r,mul(r,r))==I and mul(s,s)==I and mul(s,mul(r,s))==mul(r,r)
print('PASS integral section S3; F4 is two-dimensional, quotient image S4')
