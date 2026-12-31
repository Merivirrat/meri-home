from itertools import product
I=(1,0,0,1)
def mul(a,b):return tuple(i%4 for i in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def det(a):return (a[0]*a[3]-a[1]*a[2])%4
def act(g,q):return ((g[0]*q[0]+g[1]*q[1])%4,(g[2]*q[0]+g[3]*q[1])%4)
def sgn(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
Q=[(1,0),(0,1),(1,1)]
G=[g for g in product(range(4),repeat=4) if det(g)%2]
W=[s for s in product((1,-1),repeat=3) if s[0]*s[1]*s[2]==1]
def signed(g):
 p=[Q.index(tuple(x%2 for x in act(g,q))) for q in Q]
 fac=sgn(p)*(1 if det(g)==1 else -1);flip=[]
 for q,j in zip(Q,p):
  z=act(g,q);qj=Q[j];a=1 if z in [qj,tuple((-x)%4 for x in qj)] else -1
  flip.append(fac*a)
 assert flip[0]*flip[1]*flip[2]==1
 def on(w):
  s=[0,0,0]
  for k,j in enumerate(p):s[j]=w[k]*flip[k]
  return W.index(tuple(s))
 return tuple(on(w) for w in W)
P={g:signed(g) for g in G}
assert len(set(P.values()))==24
assert all(P[mul(g,h)]==tuple(P[g][l] for l in P[h]) for g in G for h in G)
C={tuple((i+2*x)%4 for i,x in zip(I,h)) for h in [(0,0,0,0),I,(0,1,1,1),(1,1,1,0)]}
assert {g for g,p in P.items() if p==(0,1,2,3)}==C
assert len({(P[g],det(g)) for g in G})==48
assert {g for g in G if P[g]==(0,1,2,3) and det(g)==1}=={I,(3,0,0,3)}
print("PASS universal half-point even-sign action on 96 matrices and 9,216 products; Cartan kernel, S4 quotient, projective-plus-det central kernel.")
