#!/usr/bin/env python3
"""Independent streamed verification of 1-dimensional displayed kernels.
The rank LOWER bound is established separately by exact hybrid elimination."""
import pathlib,hashlib,sys,json,math
R=pathlib.Path(sys.argv[1]);K=pathlib.Path(sys.argv[2])
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
with K.open() as f:
    p,n,d=map(int,next(f).split());assert d==1 and p>2
    assert all(p%i for i in range(2,math.isqrt(p)+1))
    free=int(next(f));assert 1<=free<=n
    a=[]
    for line in f:
        x=list(map(int,line.split()))
        if x==[0]:a.append(0)
        else:
            assert len(x)==3 and x[0:2]==[1,1];assert 0<x[2]<p
            a.append(x[2])
assert len(a)==n and a[free-1]==1
with R.open() as f:
    p1,n1,m=map(int,next(f).split());assert p1==p and n1==n
    count=0
    for line in f:
        x=list(map(int,line.split()));k=x[0];assert len(x)==2*k+1
        assert len(set(x[1::2]))==k and all(1<=j<=n for j in x[1::2])
        assert sum(a[j-1]*v for j,v in zip(x[1::2],x[2::2]))%p==0
        count+=1
    assert count==m
if len(sys.argv)>3:
    # Independent pivot-order replay: free coordinate may differ.
    with open(sys.argv[3]) as f:
        assert tuple(map(int,next(f).split()))==(p,n,1)
        f2=int(next(f));b=[0 if (x:=list(map(int,l.split())))==[0] else x[2] for l in f]
    assert len(b)==n and b[f2-1]==1 and a[f2-1]!=0
    assert all(x==a[f2-1]*y%p for x,y in zip(a,b))
    print("Alternate pivot order kernel proportional exactly")
print(json.dumps(dict(prime=p,raw_generators=n,rows=m,kernel_nonzero=True,pivot=free,
                      matrix_sha256=h(R),kernel_sha256=h(K))))
