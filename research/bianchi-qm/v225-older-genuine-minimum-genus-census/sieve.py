import ast,math
from collections import Counter
hist=Counter()
def fac(n):
 o=set();k=2
 while k*k<=n:
  if n%k==0:
   o.add(k)
   while n%k==0:n//=k
  k+=1
 if n>1:o.add(n)
 return o
for l in open('moretrace.log'):
 if not l.startswith('['):continue
 D,lab,w,ds=ast.literal_eval(l)
 ds={p:t-u for p,t,u in ds};g=math.gcd(*ds.values());hist[g]+=1
 poss=sorted(l for l in fac(g)|set(ds) if math.gcd(*(v for p,v in ds.items() if p!=l))%l==0)
 print(D,lab,g,poss)
print(hist)
