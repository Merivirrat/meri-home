from second5 import *
from collections import deque
target=set();z=30;x=[28,10,17]
for i in range(3):
 for j in range(3):target.add((z,*x[j:],*x[:j]))
 z=power(z,5);x=[power(a,5) for a in x]
def step0(st,op):
 z,x=st[0],list(st[1:])
 try:
  w,y=neg2(z,x) if op==8 else first(z,x,(op%4)-1,(-2 if op<4 else 4))
  if w==0 or sq(w) in (1,4):return None
  return (w,*y)
 except ZeroDivisionError:return None
ids={};states=[];seeds={}
def add(s):
 if s not in ids:ids[s]=len(states);states.append(s)
 return ids[s]
for q in range(Q+1):
 try:z,x,B=seed(q);seeds[add((z,*x))]=q
 except ZeroDivisionError:pass
print('id,seed,target,t0,t1,t2,t3,t4,t5,t6,t7,t8')
i=0
while i<len(states):
 st=states[i];ar=[]
 for op in range(9):
  u=step0(st,op);ar.append(add(u) if u is not None else -1)
 print(i,seeds.get(i,-1),int(st in target),*ar,sep=',')
 i+=1
