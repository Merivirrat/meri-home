from local5 import *
from collections import Counter
roots=[[] for _ in range(Q)]
for x in range(Q):roots[sq(x)].append(x)
def key(z,x):
 ks=[]
 for i in range(3):
  for j in range(3):ks.append((z,*x[j:],*x[:j]))
  z=power(z,5);x=[power(a,5) for a in x]
 return min(ks)
seen=set();cnt=bad=good=0;hist=Counter()
for xi in range(Q):
 if xi==0 or sq(xi) in [1,4]:continue
 ss=a(sq(xi),3);nn=sq(s(sq(xi),1));aa=[sq(s(xi,1)),1,1]
 for x0 in range(1,Q):
  sm=s(ss,x0);pr=d(nn,x0);disc=s(sq(sm),m(4,pr))
  for root in roots[disc]:
   x1=d(a(sm,root),2);x2=s(sm,x1);x=[x0,x1,x2];assert m(m(x0,x1),x2)==nn
   cnt+=1;k=key(xi,x)
   if k in seen:continue
   seen.add(k)
   try:out=exact_x(xi,x,aa)
   except ZeroDivisionError:bad+=1;continue
   good+=1;hist[out[-1]]+=1
   if abs(out[-1])==308:print('MATCH',xi,x,out,flush=True)
print('summary',cnt,len(seen),good,bad)
print('hist',sorted(hist.items()))
