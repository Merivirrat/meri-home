#!/usr/bin/env python3
"""Independently certify the nested projected outer spaces from their exact
shifted matrices and kernel bases. NumPy int64 is safe: before reduction an
inner product has at most ambient dimension terms < p², and p~10^6."""
import numpy as np,sys,json,pathlib,math,hashlib
f=pathlib.Path(sys.argv[1]);L=iter(f.read_text().splitlines());p,N=map(int,next(L).split())
assert p>3 and all(p%d for d in range(2,math.isqrt(p)+1))
assert N*p*p < 2**62
S=np.eye(N,dtype=np.int64);piv=np.arange(N);stages=[]
def rankminor(A):
    R=A.copy()%p;n=R.shape[1];order=np.arange(len(R));r=0;cols=[];D=1
    for j in range(n):
        found=np.flatnonzero(R[r:,j])
        if not len(found):continue
        k=r+int(found[0]);R[[k,r]]=R[[r,k]];order[[k,r]]=order[[r,k]]
        z=int(R[r,j]);D=D*z%p;iv=pow(z,-1,p)
        if r+1<len(R):
            factors=(R[r+1:,j]*iv)%p
            R[r+1:,j:]=(R[r+1:,j:]-factors[:,None]*R[r,j:])%p
        cols.append(j);r+=1
        if r==len(R):break
    rows=order[:r].tolist()
    # independent determinant of the selected actual minor in pivot order
    B=A[np.ix_(rows,cols)].copy()%p;D2=1
    for j in range(r):
        found=np.flatnonzero(B[j:,j]);assert len(found)
        k=j+int(found[0])
        if k!=j:B[[j,k]]=B[[k,j]];D2=-D2
        z=int(B[j,j]);D2=D2*z%p
        if j+1<r:B[j+1:,j:]=(B[j+1:,j:]-(B[j+1:,j]*pow(z,-1,p)%p)[:,None]*B[j,j:])%p
    assert D2%p==D%p!=0
    return r,rows,cols,D%p
for line in L:
    typ,n=line.split();assert typ=='SIZE';n=int(n)
    assert S.shape==(N,n) and np.array_equal(S[piv,:],np.eye(n,dtype=np.int64))
    A=np.array([list(map(int,next(L).split())) for _ in range(n)],dtype=np.int64)%p
    assert A.shape==(n,n)
    rank,rows,cols,det=rankminor(A)
    typ,nn,k=next(L).split();assert typ=='KERNEL' and int(nn)==n
    k=int(k);vp=np.array(list(map(int,next(L).split())),dtype=np.int64)-1
    V=np.array([list(map(int,next(L).split())) for _ in range(n)],dtype=np.int64)%p
    assert V.shape==(n,k) and k==n-rank and len(vp)==k
    assert np.array_equal(V[vp,:],np.eye(k,dtype=np.int64)) and not np.any(A@V%p)
    S=S@V%p;piv=piv[vp]
    assert np.array_equal(S[piv,:],np.eye(k,dtype=np.int64))
    stages.append(dict(size=n,rank=rank,kernel=k,minor_rows=rows,minor_cols=cols,minor_det=det,pivots=vp.tolist()))
assert S.shape==(N,1)
print(json.dumps(dict(prime=p,ambient_dim=N,stages=stages,sha256=hashlib.sha256(f.read_bytes()).hexdigest())))
