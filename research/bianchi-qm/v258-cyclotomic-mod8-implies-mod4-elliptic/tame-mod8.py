"""Exhaust all possible cyclotomic tame mod8 pairs after odd-degree restriction.
Also tests coarser mod4 as a negative control; residue q runs over all units mod8."""
from itertools import product
from collections import Counter
I=(1,0,0,1);T=(0,1,1,0);R=(0,3,1,3)
def mul(x,y,m):return tuple(i%m for i in (x[0]*y[0]+x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[2]*y[1]+x[3]*y[3]))
def det(x,m):return (x[0]*x[3]-x[1]*x[2])%m
def red(x,m):return tuple(i%m for i in x)
def close(G,m):
 s={I}
 while True:
  v=s|{mul(x,y,m) for x in s for y in G}
  if len(v)==len(s):return s
  s=v
C={tuple((a+2*b)%4 for a,b in zip(I,x)) for x in product(range(2),repeat=4) if mul(R,x,2)==mul(x,R,2)}
G4={x for x in product(range(4),repeat=4) if det(x,2)}
H=close([R,T],4);H={mul(x,y,4) for x in H for y in C};assert len(H)==24
cosets={frozenset(mul(g,h,4) for h in H) for g in G4}
assert len(cosets)==4
cosets=sorted(cosets,key=min)
def pi(g):return tuple(next(i for i,V in enumerate(cosets) if mul(g,min(U),4) in V) for U in cosets)
perms={g:pi(g) for g in G4}
def cyc(s):
 l=[];t=set(range(4))
 while t:
  e=min(t);i=e;c=set()
  while i in t:t.remove(i);c.add(i);i=s[i]
  l.append(c)
 return l
def shape(a):return tuple(sorted(map(len,cyc(a))))
def sgn(f):return sum(f[i]>f[j] for i in range(4) for j in range(i+1,4))%2
def isotropic(a,f,q):
 sh=shape(a)
 if sh== (1,1,1,1) or sh==(4,):return True
 if sh==(1,1,2):
  return (f in (tuple(range(4)),a))==(q in (1,3))
 assert sh==(2,2);v=cyc(a)[0];swap=f[min(v)] not in v
 return sgn(f)==((q%4==3)^swap)
def goodpairs(m):
 G=[x for x in product(range(m),repeat=4) if det(x,2)]
 As=[x for x in G if det(x,m)==1 and mul(red(x,2),red(x,2),2)==I]
 ans={}
 for q in [1,3,5,7]:
  Fs=[x for x in G if det(x,m)==q%m and mul(red(x,2),red(x,2),2)==I]
  pairs={}
  for a in As:
   ab=red(a,2);aq=I
   for _ in range(q):aq=mul(aq,a,m)
   for f in Fs:
    fb=red(f,2)
    if ab!=I and fb not in (ab,I):continue
    if mul(f,a,m)!=mul(aq,f,m):continue
    x,y=perms[red(a,4)],perms[red(f,4)];pairs.setdefault((x,y),(a,f))
  bad=[(a,f,pairs[a,f]) for a,f in pairs if not isotropic(a,f,q)]
  print('level',m,'q',q,'image pairs',len(pairs),'anisotropic',len(bad),'type',dict(Counter(shape(i[0]) for i in bad)))
  if bad:print(' example: permA permF; actual lifts',bad[0])
  ans[q]=bad
 return ans
bad4=goodpairs(4);bad8=goodpairs(8)
