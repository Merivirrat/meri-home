#!/usr/bin/env python3
import math,sys,pathlib,json,hashlib
R=pathlib.Path(sys.argv[1]);K=pathlib.Path(sys.argv[2])
with K.open() as f:
 p,n,d=map(int,next(f).split());assert p>2 and d>=1 and all(p%i for i in range(2,math.isqrt(p)+1))
 free=list(map(int,next(f).split()));assert len(free)==d and len(set(free))==d
 B=[]
 for line in f:
  z=list(map(int,line.split()));assert len(z)==2*z[0]+1
  b=dict(zip(z[1::2],z[2::2]));assert len(b)==z[0] and all(1<=i<=d and 0<v<p for i,v in b.items());B.append(b)
assert len(B)==n
for i,k in enumerate(free,1):assert B[k-1]=={i:1}
with R.open() as f:
 assert tuple(map(int,next(f).split()))[:2]==(p,n)
 f.seek(0);_,_,m=map(int,next(f).split())
 count=0
 for line in f:
  z=list(map(int,line.split()));assert len(z)==2*z[0]+1 and len(set(z[1::2]))==z[0]
  u=[0]*d
  for j,v in zip(z[1::2],z[2::2]):
   assert 1<=j<=n
   for i,a in B[j-1].items():u[i-1]=(u[i-1]+a*v)%p
  assert not any(u);count+=1
 assert count==m
print(json.dumps(dict(prime=p,raw_generators=n,rows=m,nullity=d,identity_pivots=free,
                      raw_sha256=hashlib.sha256(R.read_bytes()).hexdigest(),kernel_sha256=hashlib.sha256(K.read_bytes()).hexdigest())))
