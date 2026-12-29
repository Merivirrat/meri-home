"""Infinitesimal rigidity of each marked nodal cubic for the fixed six lines."""
from pathlib import Path
import json,itertools,sys,numpy as np
from math import comb
here=Path(__file__).resolve().parent
control=sys.argv[1] if len(sys.argv)>1 else 'pair_control.json'
D=json.loads((here/control).read_text());p=D['first']['p'];n=11
# reuse exact dual-number algebra from lift_jacobian, which reads same control then overrides n.
src=(here/'lift_jacobian.py').read_text();exec(src[src.index('class J:'):src.index('sv=[var')])
L0=D['first']['lines'];mons=[(i,j,3-i-j)for i in range(4)for j in range(4-i)]
def cross(a,b):return(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def nz(a):return any(x.v for x in a)
L=[tuple(J(x)for x in li)for li in L0]
F1=[(1 if m==(0,2,1)else -1 if m in [(3,0,0),(2,0,1)]else 0)for m in mons]
for F0,N0,high,low in [(F1,[0,0,1],[0,1,2],[3,4,5]),(D['second']['F'],D['second']['node'],D['high'],D['low'])]:
 i0=next(i for i,x in enumerate(F0)if x%p);j0=next(i for i,x in enumerate(N0)if x%p)
 F=[J(x)if i==i0 else var(x,i-(i>i0))for i,x in enumerate(F0)]
 N=[J(x)if i==j0 else var(x,9+i-(i>j0))for i,x in enumerate(N0)]
 def f(P):return sum(c*P[0]**i*P[1]**j*P[2]**k for c,(i,j,k)in zip(F,mons))
 def grad(P,r):
  out=J(0)
  for c,mm in zip(F,mons):
   if not mm[r]:continue
   ex=list(mm);ex[r]-=1;out+=c*mm[r]*P[0]**ex[0]*P[1]**ex[1]*P[2]**ex[2]
  return out
 def restriction(U,V):
  R=[J(0)for _ in range(4)]
  for f,(i,j,k)in zip(F,mons):
   for a,b,c in itertools.product(range(i+1),range(j+1),range(k+1)):
    R[a+b+c]+=f*comb(i,a)*comb(j,b)*comb(k,c)*U[0]**(i-a)*V[0]**a*U[1]**(j-b)*V[1]**b*U[2]**(k-c)*V[2]**c
  return R
 VV=[cross(L[high[i]],L[high[(i+1)%3]])for i in range(3)]
 UU=[cross(L[i],L[j])for i,j in zip(high,low)]
 eq=[f(P)for P in VV+UU]
 for U,j in zip(UU,low):
  a,b,c=L[j];Vs=[(b,-a,J(0)),(c,J(0),-a),(J(0),c,-b)]
  V=next(V for V in Vs if nz(cross(U,V)));R=restriction(U,V)
  eq.append(R[2]*R[2]-4*R[1]*R[3])
 eq.extend([grad(N,r)for r in range(3)])
 assert len(eq)==12 and all(x.v==0 for x in eq)
 A=np.array([e.g for e in eq],dtype=np.int64);k=0
 for j in range(n):
  ls=np.flatnonzero(A[k:,j])
  if not len(ls):continue
  i=k+int(ls[0]);A[[k,i]]=A[[i,k]];A[k]=A[k]*pow(int(A[k,j]),-1,p)%p
  for i in range(len(A)):
   if i!=k:A[i]=(A[i]-A[i,j]*A[k])%p
  k+=1
 print('marked graph',high,low,'fixed-lines nodal incidence rank',k,'of',n)
 assert k==n
