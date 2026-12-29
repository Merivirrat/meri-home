from local5 import *
from math import gcd
from ast import literal_eval
targets=set()
for line in open('full5.log'):
 if not line.startswith('MATCH'):continue
 u=line.split(' ',2);z=int(u[1]);x=literal_eval(u[2].split(']')[0]+']')
 for i in range(3):
  for j in range(3):targets.add((z,*x[j:],*x[:j]))
  z=power(z,5);x=[power(a,5) for a in x]
def mob(z,x,k,sg):
 if sg:z=N[z]
 for i in range(k):
  u=d(4,sq(a(z,1)));z=d(s(z,3),a(z,1));x=[m(u,t) for t in x]
 return z,x
print('k,sg,sh,q,m,period,xi,x0,x1,x2')
seen=0; attempts=0; smooth=0
for q in range(Q+1):
 try:o=get(q,0,ordonly=True)
 except ZeroDivisionError:continue
 smooth+=1
 for sh in (-1,0,1,2):
  for r in range(1%gcd(o,3),o,gcd(o,3)):
   try:z,x=get(q,sh,r,pointonly=True)
   except ZeroDivisionError:continue
   for k in range(3):
    for sg in range(2):
     attempts+=1
     try:z2,x2=mob(z,x,k,sg)
     except ZeroDivisionError:continue
     seen+=1
     if (z2,*x2) in targets:print(k,sg,sh,q,r,o,z2,*x2,sep=',')

import sys
print("target points",len(targets),"smooth seeds",smooth,"attempts",attempts,"regular transformed triples",seen,file=sys.stderr)
