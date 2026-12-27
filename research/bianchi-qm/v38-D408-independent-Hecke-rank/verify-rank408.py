import numpy as np
from pathlib import Path
for name,p in [('rank408-rows.txt',1000003),('rank408-rows-1000033.txt',1000033)]:
    path=Path(__file__).with_name(name)
    with path.open() as f:n,k=map(int,f.readline().split())
    R=np.loadtxt(path,skiprows=1,dtype=np.int64)%p
    if R.shape!=(n*k,n):
        print(name,'pending',R.shape,'of',(n*k,n));continue
    ranks=[]
    for k0 in range(1,k+1):
        M=R[:n*k0].copy()
        r=0
        for c in range(n):
            w=np.flatnonzero(M[r:,c])
            if not len(w):continue
            s=r+int(w[0]);M[[r,s]]=M[[s,r]]
            M[r,c:]=M[r,c:]*pow(int(M[r,c]),-1,p)%p
            M[r+1:,c:]=(M[r+1:,c:]-M[r+1:,c,None]*M[r,c:])%p
            r+=1
        ranks.append(r)
    print(name,'p',p,'rows',R.shape,'ranks',ranks,'nullities',[n-r for r in ranks])
