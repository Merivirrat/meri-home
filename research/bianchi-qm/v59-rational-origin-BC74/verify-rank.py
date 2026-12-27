#!/usr/bin/env python3
# Independent modular linear-algebra replay of stacked full Hecke-Euler rows.
import sys,json,hashlib,pathlib
f=pathlib.Path(sys.argv[1]);p=int(sys.argv[2]);t=f.read_text().splitlines();n,k=map(int,t[0].split())
A=[list(map(int,l.split())) for l in t[1:]]; assert len(A)%n==0 and all(len(v)==n for v in A)
m=len(A)//n; assert m<=k
def rank(R,cert=False):
 R=[v[:] for v in R];rows=list(range(len(R)));r=0;cols=[];det=1
 for c in range(n):
  i=next((i for i in range(r,len(R)) if R[i][c]%p),None)
  if i is None:continue
  R[r],R[i]=R[i],R[r];rows[r],rows[i]=rows[i],rows[r]
  z=R[r][c]%p;det=det*z%p;iv=pow(z,-1,p)
  for i in range(r+1,len(R)):
   if R[i][c]%p:
    z=R[i][c]*iv%p
    for j in range(c,n):R[i][j]=(R[i][j]-z*R[r][j])%p
  cols.append(c);r+=1
  if r==len(R):break
 if cert:return r,rows[:r],cols,det
 return r
r,rows,cols,det=rank(A,True);assert r==n-1
# verify selected actual square minor independently
M=[[A[i][j]%p for j in cols] for i in rows];D=1
for j in range(r):
 i=next(i for i in range(j,r) if M[i][j]%p)
 if i!=j:M[i],M[j]=M[j],M[i];D=-D
 z=M[j][j]%p;D=D*z%p
 for i in range(j+1,r):
  v=M[i][j]*pow(z,-1,p)%p
  for k in range(j,r):M[i][k]=(M[i][k]-v*M[j][k])%p
assert D%p==det%p!=0
res=dict(prime=p,dim=n,operators=m,ranks=[rank(A[:(i+1)*n]) for i in range(m)],minor_rows=rows,minor_cols=cols,minor_det=D%p,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
print(json.dumps(res))
