"""Exact source-only rational-newspace exclusions and large residual-image
witnesses. Input is the pinned source's rows, not included in artifact."""
import json
from math import isqrt
def isprime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
P=[p for p in range(2,2000) if isprime(p)]
def prime_norms(d,n):
  a=[]
  for p in P:
    if p==2:
      typ=0 if d%2==0 else (1 if d%8==1 else -1)
    else:typ=0 if d%p==0 else (1 if pow(d%p,(p-1)//2,p)==1 else -1)
    a.extend([p]*2 if typ==1 else [p] if typ==0 else [p*p])
  return sorted(a)[:n]
def mm(A,B,r):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%r for i in range(2) for j in range(2))
def order(t,q,r):
  D=(t*t-4*q)%r
  if not D:return None
  split=pow(D,(r-1)//2,r)==1
  A=(0,-q%r,1,t%r);B=(1,0,0,1)
  for i in range(1,r+2):
    B=mm(B,A,r)
    if B[1]==B[2]==0 and B[0]==B[3]:return ("split" if split else "nonsplit",i)
  raise ValueError("order")
data=json.load(open('private-input.json'))
for key,D,target,twists,bad in [('D43',-43,'e','ef',{2}),('D228',-228,'a','abef',{3})]:
  arr={}
  for l in data[key]:
    lab=l.split()[2];arr[lab]=json.loads(l.split()[-1])
  n=len(arr[target]);qs=prime_norms(D,n)
  def good(q,r):return all(q%p!=0 for p in bad|{r})
  print(key,n,"first norms",qs[:12])
  for r in (11,13,17,19,23,29,31,37,41):
    if D%r==0:continue
    vals=[(j,q,t,order(t,q,r)) for j,(q,t) in enumerate(zip(qs,arr[target]),1) if good(q,r)]
    sp=[x for x in vals if x[-1] and x[-1][0]=='split' and x[-1][1]>2]
    ns=[x for x in vals if x[-1] and x[-1][0]=='nonsplit' and x[-1][1]>2]
    ex=[x for x in vals if x[-1] and x[-1][1]>5]
    big=bool(sp and ns and ex)
    rivals={}
    for lab,x in arr.items():
      if lab in twists:continue
      rivals[lab]=next(((j,q,t,ti,t*t-ti*ti) for j,(q,t,ti) in enumerate(zip(qs,arr[target],x),1) if good(q,r) and (t*t-ti*ti)%r),None)
    if big:
      print("r",r,"split",sp[0],"nonsplit",ns[0],"order>5",ex[0],"rival witnesses",rivals)
    else:print("r",r,"not certified")
