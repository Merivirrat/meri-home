# Independent field implementation and direct conic pencil test.
from itertools import combinations,permutations
from random import Random
p=59;q=p*p
def enc(a,b):return a%p+p*(b%p)
def ad(x,y):return enc(x%p+y%p,x//p+y//p)
def ne(x):return enc(-x%p,-(x//p))
def su(x,y):return ad(x,ne(y))
def mu(x,y):a,b=divmod(x,p)[::-1];c,d=divmod(y,p)[::-1];return enc(a*c-19*b*d,a*d+b*c)
def iv(x):
 a,b=x%p,x//p;N=(a*a+19*b*b)%p;r=pow(N,-1,p);return enc(a*r,-b*r)
def dv(x,y):return mu(x,iv(y))
def sq(x):return mu(x,x)
def sm(*a):
 y=0
 for x in a:y=ad(y,x)
 return y
def cr(A,B):return [su(mu(A[(i+1)%3],B[(i+2)%3]),mu(A[(i+2)%3],B[(i+1)%3])) for i in range(3)]
def dot(A,B):return sm(*(mu(x,y) for x,y in zip(A,B)))
def scale(a,A):return [mu(a,x) for x in A]
def va(A,B):return [ad(x,y) for x,y in zip(A,B)]
def disc(lines,cyc,L):
 ps=[cr(lines[i],lines[j]) for i,j in zip(cyc,cyc[1:]+cyc[:1])]
 q1=cr(ps[0],ps[1]),cr(ps[2],ps[3])
 q2=cr(ps[0],ps[2]),cr(ps[1],ps[3])
 c1=mu(dot(q2[0],ps[4]),dot(q2[1],ps[4]))
 c2=mu(dot(q1[0],ps[4]),dot(q1[1],ps[4]))
 idx=next(i for i,l in enumerate(L) if l)
 basis=[]
 for i in range(3):
  if i==idx:continue
  v=[0,0,0];v[i]=L[idx];v[idx]=ne(L[i]);basis.append(v)
 def f(v):return su(mu(c1,mu(dot(q1[0],v),dot(q1[1],v))),mu(c2,mu(dot(q2[0],v),dot(q2[1],v))))
 A,C=map(f,basis);B=su(su(f(va(*basis)),A),C)
 return su(sq(B),mu(4,mu(A,C)))
def reg(L):return all(dot(A,cr(B,C)) for A,B,C in combinations(L,3))
def lines(u,X):
 a=sq(su(u,1));x,y,z=X
 return [[1,0,0],[0,1,0],[0,0,1],[a,1,x],[1,dv(z,a),1],[y,1,1]]
def conditions(u,X):
 x,y,z=X;s2=sq(u);s4=sq(s2);P=sm(mu(x,y),mu(x,z),mu(y,z));n=sq(su(s2,1))
 a=sq(su(u,1))
 ok=s2==4 or mu(4,P)==sm(s4,mu(12,s2),12) or P==ad(s4,3)
 for x in X:
  if x in (ad(1,mu(2,u)),su(1,mu(2,u))):ok=True
  if sm(mu(sq(x),x),ne(mu(ad(mu(4,s2),6),sq(x))),mu(sm(mu(4,s4),mu(12,s2),9),x),ne(mu(4,n)))==0:ok=True
 return ok
def check(u,X):
 L=lines(u,X)
 if not reg(L):return None
 n=0
 for j in range(6):
  all5=[i for i in range(6) if i!=j]
  for t in permutations(all5[1:]):
   if t[0]>t[-1]:continue
   cyc=(all5[0],)+t
   if disc(L,cyc,L[j])==0:n+=1
 assert n>=12,(u,X,n)
 assert (n>12)==conditions(u,X),(u,X,n)
 return n
R=Random(1234);roots={}
for x in range(q):roots.setdefault(sq(x),[]).append(x)
cnt={}
def run(u,x):
 if not x or not u or sq(u)==1:return None
 s=ad(sq(u),3);n=sq(su(sq(u),1));t=su(s,x);v=dv(n,x);d=su(sq(t),mu(4,v))
 for d0 in roots.get(d,[]):
  y=dv(ad(t,d0),2);z=su(t,y);c=check(u,[x,y,z])
  if c is not None:cnt[c]=cnt.get(c,0)+1
for _ in range(250):run(R.randrange(q),R.randrange(1,q))
for _ in range(100):
 u=R.randrange(1,q)
 for x in [ad(1,mu(2,u)),su(1,mu(2,u))]:run(u,x)
for _ in range(20):run(2,R.randrange(1,q))
print('all direct 72-cycle tests match formulas; number of tangent pentagons -> samples',cnt)
