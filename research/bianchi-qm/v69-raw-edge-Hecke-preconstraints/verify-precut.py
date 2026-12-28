#!/usr/bin/env python3
"""Independent exact modular rank certificate for raw-edge preconstraints.
The input rows are generated from publicly reproducible signed edge/face
and Hecke correspondences. This verifier does not call eclib or GP.
An explicit pivot-normalized kernel gives a lower bound on nullity;
separate sparse elimination gives its matching upper bound."""
import collections,hashlib,json,math,pathlib,sys
P=pathlib.Path(sys.argv[1]);K=pathlib.Path(str(P)+".kernel")
def rdrow(line,n,p):
    r=list(map(int,line.split()));assert len(r)==1+2*r[0]
    d={j:v%p for j,v in zip(r[1::2],r[2::2])}
    assert len(d)==r[0] and all(1<=j<=n for j in d)
    return {j:v for j,v in d.items() if v}
with P.open() as f:
    p,n,m=map(int,next(f).split())
    assert p>2 and all(p%d for d in range(2,math.isqrt(p)+1))
    rows=[rdrow(line,n,p) for line in f]
assert len(rows)==m
with K.open() as f:
    p1,n1,d=map(int,next(f).split());assert (p1,n1)==(p,n)
    pivs=list(map(int,next(f).split()));assert len(pivs)==d and len(set(pivs))==d
    basis=[rdrow(line,d,p) for line in f]
assert len(basis)==n
for j,c in enumerate(pivs,1):assert basis[c-1]=={j:1}
for row in rows:
    b={}
    for c,a in row.items():
        for i,v in basis[c-1].items():b[i]=(b.get(i,0)+a*v)%p
    assert not any(b.values()),"kernel witness not in exact raw relation kernel"
# Independent sparse Gaussian elimination; row normalization and elimination
# give distinct triangular pivots, so each inserted row proves another rank.
weight=collections.Counter(j for row in rows for j in row)
piv={}
for row0 in sorted(rows,key=len):
    row=row0.copy()
    while row:
        used=[j for j in row if j in piv]
        if not used:
            j=min(row,key=lambda j:(weight[j],j));iv=pow(row[j],-1,p)
            pivot={i:(v*iv)%p for i,v in row.items()};assert pivot[j]==1
            piv[j]=(len(piv),pivot)
            break
        j=min(used,key=lambda j:piv[j][0]);c=row[j];r=piv[j][1]
        for i,v in r.items():
            y=(row.get(i,0)-c*v)%p
            if y:row[i]=y
            elif i in row:del row[i]
    if len(piv)==n-d:break
assert len(piv)==n-d
print(json.dumps(dict(prime=p,raw_generators=n,rows=m,rank=len(piv),kernel=d,pre_matrix_sha256=hashlib.sha256(P.read_bytes()).hexdigest(),kernel_sha256=hashlib.sha256(K.read_bytes()).hexdigest())))
