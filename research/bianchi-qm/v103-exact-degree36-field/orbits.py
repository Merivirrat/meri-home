from itertools import combinations,permutations
V=tuple(range(1,7)); edges=list(combinations(V,2));idx={e:i for i,e in enumerate(edges)}
def bits(ee):return sum(1<<idx[tuple(sorted(e))] for e in ee)
star=[1<<15|bits([e for e in edges if i in e]) for i in V]
C={0}
for x in star:C|={v^x for v in C}
def cyc(c):return bits(zip(c,c[1:]+c[:1]))
def coset(v):return min(v^x for x in C)
p1,p2=coset(cyc((1,2,3,4,5))),coset(cyc((1,2,4,5,3)))
def act(p,v):return (v&(1<<15))|bits([tuple(p[i-1] for i in e) for e in edges if v>>idx[e]&1])
A4=[p for p in permutations(V) if coset(act(p,p1))==p1 and coset(act(p,p2))==p2]
S4=[p for p in permutations(V) if {coset(act(p,p1)),coset(act(p,p2))}=={p1,p2}]
print('A4 size',len(A4),'S4 size',len(S4))
def orbit(v,G):return {act(p,v) for p in G}
allpent=set()
for j in V:
 rem=tuple(i for i in V if i!=j)
 for t in permutations(rem[1:]):
  if t[0]>t[-1]:continue
  allpent.add(cyc((rem[0],)+t))
forced={v for v in allpent if coset(v) in [p1,p2]}
print('forced pentagon vertices',len(forced))
for G in [A4,S4]:
 print('G',len(G))
 for st in [forced,{bits([e]) for e in edges},allpent]:
  st=st.copy(); sizes=[]
  while st:
   o=orbit(next(iter(st)),G);sizes.append(len(o));st-=o
  print('orbits',sizes)
# fixed line-invariant sets from bit masks and edges
def canondecode(v):return [e for e in edges if v>>idx[e]&1]
for ax in [p1,p2]:
 st={v for v in forced if coset(v)==ax};print('axis',ax,'pentagons',len(st),[canondecode(v) for v in sorted(st)])
