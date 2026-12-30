from math import isqrt
from itertools import product
from sympy import primerange
from sympy.ntheory.modular import crt
def tr(p,A,B):
    if (4*A**3+27*B**2)%p==0:return None
    return -sum(0 if (v:=(x**3+A*x+B)%p)==0 else (1 if pow(v,(p-1)//2,p)==1 else -1) for x in range(p))
def finmodel(p,t):
    for A in range(p):
        for B in range(p):
            if tr(p,A,B)==t:return A,B
    raise ValueError('no model')
def smallint(m,M):
    return m if 2*m<=M else m-M
def make(D):
    # D>0 squarefree, D=3 mod 4: a²-a+(D+1)/4=0
    C=(D+1)//4
    def roots(l):return [r for r in range(l) if (r*r-r+C)%l==0]
    p=next(l for l in primerange(7,100000) if l%25==6 and len(roots(l))==2)
    q=next(l for l in primerange(7,100000) if l!=p and l%5==1 and len(roots(l))==2)
    P={p:(2,1),q:(1,0)}
    def line(l,z1,z2):
        r,s=roots(l);v=((z2-z1)*pow(s-r,-1,l))%l
        return (z1-v*r)%l,v
    coeff={}
    for l in (p,q):
        r,s=roots(l)
        m1,m2=map(lambda t:finmodel(l,t),P[l])
        coeff[l]=[line(l,m1[j],m2[j]) for j in (0,1)]
        print('D,p, roots, local models',D,l,[r,s],m1,m2,P[l])
    M=p*q
    A=tuple(smallint(int(crt([p,q],[coeff[p][0][j],coeff[q][0][j]])[0]),M) for j in (0,1))
    B=tuple(smallint(int(crt([p,q],[coeff[p][1][j],coeff[q][1][j]])[0]),M) for j in (0,1))
    # ensure nonzero slope coefficient if A=0: shift by M; B≠0 likewise.
    if A==(0,0):A=(M,0)
    print('family',D,'A',A,'B',B,'B slope',M)
    for l in (p,q):
        assert tuple(tr(l,(A[0]+A[1]*r)%l,(B[0]+B[1]*r)%l) for r in roots(l))==P[l]
    assert p%25==6 and q%5==1
    print('PASS')
for D in (31,59,23,7):make(D)
