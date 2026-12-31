from itertools import product
I=(1,0,0,1);zero=(0,0,0,0)
def mul(a,b,n):return tuple(x%n for x in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def det(a,n):return (a[0]*a[3]-a[1]*a[2])%n
def power(a,k,n):
 r=I
 for _ in range(k):r=mul(r,a,n)
 return r
def plus(a,b):return tuple(x^y for x,y in zip(a,b))
def inv(a,n):
 d=pow(det(a,n),-1,n)
 return tuple(x*d%n for x in (a[3],-a[1],-a[2],a[0]))
def permprod(a,b):return tuple(a[i] for i in b)
def ptype(p):
 seen=set();l=[]
 for i in range(4):
  if i in seen:continue
  j=i;a=0
  while j not in seen:seen.add(j);a+=1;j=p[j]
  l.append(a)
 return tuple(sorted(l))
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
r=(0,3,1,3);s=(0,1,1,0)
section={}
for j in range(3):
 for k in range(2):
  h=mul(power(r,j,4),power(s,k,4),4)
  section[tuple(x%2 for x in h)]=h
assert len(section)==6
F4={(0,0,0,0),I,(0,1,1,1),(1,1,1,0)}
def redv(x):return min(plus(x,y) for y in F4)
V=sorted({redv(v) for v in product(range(2),repeat=4)})
assert len(V)==4
def phi(g):
 g=tuple(x%4 for x in g);h=tuple(x%2 for x in g);ss=section[h]
 u=mul(g,inv(ss,4),4)
 X=redv(tuple(((x-y)//2)%2 for x,y in zip(u,I)))
 return tuple(V.index(redv(plus(X,mul(mul(h,v,2),inv(h,2),2)))) for v in V)
G4=[v for v in product(range(4),repeat=4) if det(v,2)]
assert len({phi(g) for g in G4})==24
assert all(phi(mul(a,b,4))==permprod(phi(a),phi(b)) for a in G4 for b in G4)
def residual2(g):
 h=tuple(x%2 for x in g)
 return power(h,2,2)==I
def good_pair(a,f,q):
 ty=ptype(a)
 assert ty in [(1,1,1,1),(1,1,2),(2,2),(4,)]
 if ty in [(1,1,1,1),(4,)]:return True
 if ty==(1,1,2):
  p=[i for i in range(4) if a[i]==i]
  sw=f[p[0]]==p[1]
  # u split iff not swapped; -2u square iff swap corresponds q mod8 =5,7
  return sw==(q%8 in (5,7))
 p={0,a[0]}
 sw=f[0] not in p
 return sign(f)==((-1 if q%4==3 else 1)*(-1 if sw else 1))
for n in (4,8):
 G=[g for g in product(range(n),repeat=4) if det(g,2) and residual2(g)]
 AA=[a for a in G if det(a,n)==1]
 for q in (1,3,5,7):
  FF=[f for f in G if det(f,n)==q%n]
  ph={}
  for a in AA:
   aq=power(a,q,n)
   for f in FF:
    if mul(f,a,n)==mul(aq,f,n):
     pair=(phi(a),phi(f))
     ph[pair]=good_pair(*pair,q)
  print("mod",n,"q",q,"quartic pairs",len(ph),"bad",sum(not v for v in ph.values()))
  if n==8:assert len(ph)==64 and all(ph.values())
  else:assert len(ph)==88 and sum(not v for v in ph.values())==24
G8=[g for g in product(range(8),repeat=4) if det(g,8)==7 and power(g,2,8)==I]
assert G8 and all(phi(g)!=(0,1,2,3) for g in G8)
print("PASS real lifts:",len(G8),"involutions, nonidentity S4 action")
