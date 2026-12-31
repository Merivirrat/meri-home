from itertools import product
I=(1,0,0,1)
def mat(a,b):
 return tuple(x%4 for x in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def act(a,p):return ((a[0]*p[0]+a[1]*p[1])%4,(a[2]*p[0]+a[3]*p[1])%4)
def det(a):return (a[0]*a[3]-a[1]*a[2])%4
G=[a for a in product(range(4),repeat=4) if det(a)%2]
Q=[(1,0),(0,1),(1,1)]
ev=[(a,b,a^b) for a in range(2) for b in range(2)]
perms={}
for g in G:
 im=[act(g,q) for q in Q]
 p=[Q.index((u%2,v%2)) for u,v in im]
 parity=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2
 s=[int(im[i] not in (Q[j],tuple(-x%4 for x in Q[j])))^parity^(det(g)//2) for i,j in enumerate(p)]
 assert sum(s)%2==0
 P=[]
 for v in ev:
  w=[0]*3
  for i,j in enumerate(p):w[j]=v[i]^s[i]
  P.append(ev.index(tuple(w)))
 perms[g]=tuple(P)
 assert (P==list(range(4)))==(g in {((1+2*a)%4,2*(a^d),2*(a^d),(1+2*d)%4) for a in range(2) for d in range(2)})
assert len(set(perms.values()))==24
for g in G:
 for h in G:assert tuple(perms[g][j] for j in perms[h])==perms[mat(g,h)]
print('PASS all 96 elliptic half-point sign maps, 9216 products, even flips and exact Cartan kernel. Valid for every residual subgroup.')
