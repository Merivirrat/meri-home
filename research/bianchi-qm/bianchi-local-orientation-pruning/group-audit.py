#!/usr/bin/env python3
"""Exhaustive finite normalizer control for the two local inertia groups."""
from itertools import product
for p in [5,7,11,13,17,19,23]:
    one=(1,0,0,1)
    def red(x):return tuple(t%p for t in x)
    def mm(x,y):
        a,b,c,d=x;e,f,g,h=y
        return red((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h))
    def det(x):a,b,c,d=x;return (a*d-b*c)%p
    def inv(x):a,b,c,d=x;v=pow(det(x),-1,p);return red((v*d,-v*b,-v*c,v*a))
    def neg(x):return red(tuple(-a for a in x))
    def add(x,y):return red(tuple(a+b for a,b in zip(x,y)))
    def scale(x,n):return red(tuple(a*n for a in x))
    def conj(x,y):return mm(mm(x,y),inv(x))
    def genset(gs):
        G={one}; todo=[one]
        while todo:
            x=todo.pop()
            for g in gs:
                y=mm(x,g)
                if y not in G:G.add(y);todo.append(y)
        return G
    I=red((0,-1,1,0));a,b=next((a,b) for a,b in product(range(p),repeat=2) if (a*a+b*b+1)%p==0);J=red((a,b,b,-a));K=mm(I,J)
    assert mm(I,I)==mm(J,J)==neg(one) and mm(J,I)==neg(K)
    Q8=genset([I,J]);c=scale(add(add(add(neg(one),I),J),K),pow(2,-1,p));T=genset([I,J,c]);assert len(Q8)==8 and len(T)==24 and det(c)==1
    tr=add(I,J);assert det(tr)==2%p and conj(tr,I)==J and conj(tr,J)==I
    u=red((0,-1,1,-1));a,b=next((a,b) for a,b in product(range(p),repeat=2) if (a*a+a*b+b*b+1)%p==0);v=red((a,b,a+b,-a));H=genset([u,v]);assert len(H)==12 and mm(v,v)==neg(one) and conj(v,u)==inv(u)
    U=add(u,neg(inv(u)));assert det(U)==3%p and conj(U,u)==u and conj(U,v)==neg(v)
    Gs=[(Q8,[I,J]),(T,[I,J,c]),(H,[u,v])];out=[[] for _ in Gs]
    for x in product(range(p),repeat=4):
        d=det(x)
        if not d:continue
        y=inv(x)
        for j,(G,gs) in enumerate(Gs):
            if all(mm(mm(x,g),y) in G for g in gs):out[j].append(pow(d,(p-1)//2,p))
    expected=[24*(p-1),24*(p-1),12*(p-1)]
    assert [len(o) for o in out]==expected, (p,[len(o) for o in out],expected)
    sig2={1,pow(2,(p-1)//2,p)};sig3={1,pow(3,(p-1)//2,p)}
    assert set(out[0])==set(out[1])==sig2 and set(out[2])==sig3
    print(p,expected,'Q8/binary tetra determinants',sorted(sig2),'binary dihedral determinants',sorted(sig3))
print('PASS exact finite-group normalizer determinant checks')
