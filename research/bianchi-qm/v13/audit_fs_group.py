"""Finite group identity underlying the S3 case of Faltings--Serre:
trace deviation nonzero exactly for lifts whose S4 part has order4,
or S3×C2 order6. Verifies it using explicit matrices/permutations."""
from itertools import product,permutations
I=(1,0,0,1);Z=(0,0,0,0)
def plus(x,y):return tuple(a^b for a,b in zip(x,y))
def mm(x,y):
 a,b,c,d=x;e,f,g,h=y
 return ((a*e+b*g)%2,(a*f+b*h)%2,(c*e+d*g)%2,(c*f+d*h)%2)
def tr(x):return x[0]^x[3]
def typ(x):
 y=I
 for n in range(1,10):
  y=mm(y,x)
  if y==I:return n
def inv(x):
 a,b,c,d=x
 return (d,b,c,a)
S=[a for a in product(range(2),repeat=4) if (a[0]*a[3]^a[1]*a[2])==1]
V=[a for a in product(range(2),repeat=4) if tr(a)==0]
W=[Z,(1,1,0,1),(1,0,1,1),(0,1,1,0)]
assert len(S)==6 and len(V)==8
for a in V:
    central=int(a not in W);w=plus(a,I) if central else a
    assert w in W
    for g in S:
        action=[W.index(plus(w,mm(mm(g,u),inv(g)))) for u in W]
        order=1;j=list(range(4))
        while True:
            j=[action[k] for k in j]
            if j==list(range(4)):break
            order+=1
        assert tr(mm(a,g))==int(order==4 or (order==3 and central)),(a,g,action,central)
# D8 over one transposition under S4 -> S3. The permutation orbits
# on 4 letters have one normal Klein four. Enumerate quadratic chars.
P=list(permutations(range(4)));identity=tuple(range(4))
def comp(x,y):return tuple(x[y[i]] for i in range(4))
K4=[p for p in P if p==identity or all(p[i]!=i and p[p[i]]==i for i in range(4))]
trans=(1,0,2,3)
D8=K4+[comp(trans,v) for v in K4]
def order(p):
 z=p;n=1
 while z!=identity:z=comp(z,p);n+=1
 return n
chs=[]
for b in product((0,1),repeat=8):
 if any(b[D8.index(comp(x,y))]!=(b[i]^b[j]) for i,x in enumerate(D8) for j,y in enumerate(D8)):continue
 if all(b[i]==int(order(p)==4) for i,p in enumerate(D8) if p not in K4):chs.append(b)
assert len(chs)==1
print('48 elements: trace-deviation predicate exact; D8 character unique.')
