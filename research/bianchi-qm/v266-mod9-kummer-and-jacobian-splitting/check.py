from itertools import product
from math import isqrt
F3=range(3);lines=[(1,0),(0,1),(1,1),(1,2)]
def T(v):return ((-v[0]*v[1])%3,v[0]*v[0]%3,-v[1]*v[1]%3,v[0]*v[1]%3)
def det(a):return (a[0]*a[3]-a[1]*a[2])%3
def mm(a,b):return tuple(sum(a[2*i+k]*b[2*k+j] for k in (0,1))%3 for i in (0,1) for j in (0,1))
def mv(a,v):return ((a[0]*v[0]+a[1]*v[1])%3,(a[2]*v[0]+a[3]*v[1])%3)
def trace(a):return (a[0]+a[3])%3
def cross(v,w):return (v[0]*w[1]-v[1]*w[0])%3
def normline(v):return v if next(x for x in v if x)!=2 else tuple(2*x%3 for x in v)
N=[T(v) for v in lines]
A=[x for x in product(F3,repeat=4) if sum(x)%3==0]
def to_matrix(x):return tuple(sum(x[i]*N[i][j] for i in range(4))%3 for j in range(4))
assert len(set(map(to_matrix,A)))==27
# All 48 determinant actions, 27 cocycles, and trace orbit formula.
checks=0
for g in product(F3,repeat=4):
 d=det(g)
 if not d:continue
 perm=[lines.index(normline(mv(g,v))) for v in lines]
 gi=tuple(d*x%3 for x in (g[3],-g[1],-g[2],g[0]))
 Xs=[mm(mm(g,n),gi) for n in N]
 assert all(Xs[i]==tuple(d*x%3 for x in N[perm[i]]) for i in range(4))
 lam=[cross(v,mv(g,v)) for v in lines]
 for x in A:
  got=trace(mm(to_matrix(x),g));seen=set();rhs=0
  for i in range(4):
   if i in seen:continue
   orbit=[i];j=perm[i]
   while j!=i:orbit.append(j);j=perm[j]
   seen.update(orbit);l=len(orbit)
   if pow(d,l,3)==2:
    assert lam[i]==0;continue
   k=sum(pow(d,r,3)*x[orbit[(-r)%l]] for r in range(l))%3
   rhs+=lam[i]*k
  assert rhs%3==got,(g,x,rhs,got)
  checks+=1
print('PASS',checks,'GL2(F3)/augmentation/trace-orbit identities')
# Lines of the dual of the deck group: four branch exponents summing to 0,
# modulo simultaneous inversion. Disjoint 6/4/3 genus split.
chars=[x for x in A if any(x) and next(z for z in x if z)==1];assert len(chars)==13
from collections import Counter
assert Counter(sum(z!=0 for z in x)-2 for x in chars)=={0:6,1:4,2:3}
print('PASS 13 quotient lines: six genus 0, four genus 1, three genus 2')

def roots3(z,p):return 1 if z%p==0 else 3 if pow(z,(p-1)//3,p)==1 else 0
pr=[p for p in range(7,146) if p%3==1 and p!=7 and all(p%d for d in range(2,isqrt(p)+1))]
for p in pr:
 z=next(x for x in range(2,p) if (x*x+x+1)%p==0)
 th=[0,(-1)%p,pow(z-2,-1,p),pow(z*z-2,-1,p)]
 assert len(set(th))==4
 s0=-pow(2,-1,p)%p
 for D in ([1]*4,[2,1,1,4],[1,2,3,36]):
  lead=[D[i]*pow(s0-th[i],-1,p)%p for i in range(4)]
  nX=0;Q=[0]*len(chars)
  for t in [None]+list(range(p)):
   g=[lead[i]*(1 if t is None else t-th[i])%p for i in range(4)]
   ref=next(i for i in range(4) if g[i]!=0)
   v=1
   for i in range(4):
    if i!=ref:v*=roots3(g[i]*pow(g[ref],-1,p)%p,p)
   nX+=v
   for j,x in enumerate(chars):
    if any(g[i]==0 and x[i]!=0 for i in range(4)):Q[j]+=1;continue
    k=1
    for i,b in enumerate(x):
     if b:k=k*pow(g[i],b,p)%p
    Q[j]+=roots3(k,p)
  aX=p+1-nX; aq=[p+1-n for n in Q]
  assert all(aq[j]==0 for j,x in enumerate(chars) if sum(v!=0 for v in x)==2)
  assert aX==sum(aq),(p,D,aX,aq)
  print('PASS finite cover',p,D,aX,aq)
