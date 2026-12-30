from ast import literal_eval
from pathlib import Path
from itertools import combinations_with_replacement
from math import comb
# F9 = F3[i], i²=-1. element encoded a+3b
def add(x,y):return ((x%3+y%3)%3)+3*((x//3+y//3)%3)
def neg(x):return (-x%3)+3*((-(x//3))%3)
def sub(x,y):return add(x,neg(y))
def mul(x,y):
 a,b=x%3,x//3;c,d=y%3,y//3
 return (a*c-b*d)%3+3*((a*d+b*c)%3)
def pow9(x,n):
 r=1
 while n:
  if n&1:r=mul(r,x)
  x=mul(x,x);n//=2
 return r
def inv(x):assert x;return pow9(x,7)
def val(f,x):
 v=0
 for c in f[::-1]:v=add(mul(v,x),c)
 return v
def polyjet(f,x,n):
 return [sumf([mul((c*comb(j,k))%3,pow9(x,j-k)) for j,c in enumerate(f) if j>=k]) for k in range(n)]
def sumf(z):
 v=0
 for x in z:v=add(v,x)
 return v
def productjet(a,b,n):
 return [sumf([mul(a[i],b[k-i]) for i in range(k+1) if i<len(a) and k-i<len(b)]) for k in range(n)]
def jet(f,P,n):
 x,y=P
 if x is None:
  F=polyjet(f[::-1],0,n)
 else:F=polyjet(f,x,n)
 assert y and mul(y,y)==F[0]
 Y=[y]
 for k in range(1,n):Y.append(mul(sub(F[k],sumf([mul(Y[j],Y[k-j]) for j in range(1,k)])),inv(mul(2,y))))
 if x is None:
  out=[[int(i==7-j) for i in range(n)] for j in range(8)]
  for j in range(3):out.append([0]*(2-j)+Y[:max(0,n-(2-j))])
 else:
  out=[polyjet([0]*j+[1],x,n) for j in range(8)]
  for j in range(3):out.append(productjet(out[j],Y,n))
 rows=list(zip(*out));return [[v%3 for v in row] for row in rows]+[[v//3 for v in row] for row in rows]
def rank(M):
 M=[r[:] for r in M];r=0
 for j in range(len(M[0])):
  nxt=next((i for i in range(r,len(M)) if M[i][j]),None)
  if nxt is None:continue
  M[nxt],M[r]=M[r],M[nxt];v=M[r][j];M[r]=[(a*v)%3 for a in M[r]]
  for i in range(r+1,len(M)):
   c=M[i][j]
   if c:M[i]=[(a-c*b)%3 for a,b in zip(M[i],M[r])]
  r+=1
 return r
def conjugate(P):
 x,y=P;return None if x is None else pow9(x,3),pow9(y,3)
def test(f):
 P=[(x,y) for x in range(9) for y in range(1,9) if mul(y,y)==val(f,x)]+[(None,y) for y in range(1,9) if mul(y,y)==f[-1]]
 RP=[p for p in P if conjugate(p)==p];assert len(RP)==4 and len(P)==20
 D=list(combinations_with_replacement(RP,2))
 seen=set(RP)
 for p in P:
  if p in seen:continue
  q=conjugate(p);assert q in P;seen.update((p,q));D.append((p,q))
 assert len(D)==18
 out=[]
 for p,q in D:
  if p[0]==q[0] and p[1]==neg(q[1]):continue # hyperelliptic fiber
  # if repeated point, impose order 14 at it; else order 7 at both
  rows=jet(f,p,14) if p==q else jet(f,p,7)+jet(f,q,7)
  out.append(rank(rows))
 assert len(out)==14
 return out
# generalized jet, including y=0 branch and n=31
from functools import lru_cache
def powjet(X,j,n):
 r=[1]+[0]*(n-1)
 for i in range(j):r=productjet(r,X,n)
 return r
def fjet(f,X,n):
 Y=[0]*n
 for c in f[::-1]:
  Y=productjet(Y,X,n);Y[0]=add(Y[0],c)
 return Y
@lru_cache(None)
def gj(f,P,mult,n,g):
 x,y=P
 if x is None:
  assert len(f)==2*g+3
  F=polyjet(f[::-1],0,mult); assert y and mul(y,y)==F[0]
  Y=[y]
  for k in range(1,mult):Y.append(mul(sub(F[k],sumf([mul(Y[j],Y[k-j]) for j in range(1,k)])),inv(mul(2,y))))
  out=[[int(i==n-j) for i in range(mult)] for j in range(n+1)]
  for j in range(n-g):e=n-g-1-j;out.append(([0]*e+Y)[:mult])
 elif y:
  F=polyjet(f,x,mult);Y=[y]
  for k in range(1,mult):Y.append(mul(sub(F[k],sumf([mul(Y[j],Y[k-j]) for j in range(1,k)])),inv(mul(2,y))))
  out=[polyjet([0]*j+[1],x,mult) for j in range(n+1)]
  for j in range(n-g):out.append(productjet(out[j],Y,mult))
 else:
  X=[x];d=val([j*c%3 for j,c in enumerate(f) if j],x);assert d
  for k in range(1,mult):
   F=fjet(f,X,k+1)
   X.append(mul(sub(int(k==2),F[k]),inv(d)))
  out=[powjet(X,j,mult) for j in range(n+1)]
  for j in range(n-g):out.append(([0]+out[j])[:mult])
 rows=list(zip(*out));return [[v%3 for v in row] for row in rows]+[[v//3 for v in row] for row in rows]
def pts(f,g):
 P=[(x,y) for x in range(9) for y in range(9) if mul(y,y)==val(f,x)]
 if len(f)==2*g+3:P += [(None,y) for y in range(1,9) if mul(y,y)==f[-1]]
 else:P.append((None,0))
 return P
def noncanon(f,g):
 P=pts(f,g);RP=[p for p in P if conjugate(p)==p];D=list(combinations_with_replacement(RP,2));seen=set(RP)
 for p in P:
  if p in seen:continue
  q=conjugate(p);assert q in P;seen.update((p,q));D.append((p,q))
 return [d for d in D if not (d[0][0]==d[1][0] and d[0][1]==neg(d[1][1]))],len(RP),len(P),len(D)
data=literal_eval(Path(__file__).with_name('d122.log').read_text().splitlines()[3]);assert len(data)==2
for f1,f3,f2 in data:
 f1=tuple(f1);f2=tuple(f2);Ds,n3,n9,Nd=noncanon(f2,3);assert (n3,n9,Nd,len(Ds))==(5,17,21,17)
 P=[]
 for p,q in Ds:
  rows=gj(f2,p,62,31,3) if p==q else gj(f2,p,31,31,3)+gj(f2,q,31,31,3)
  r=rank(rows)
  if r<60:P.append((p,q,r))
 print(f1,'31tors candidates',P,flush=True);assert len(P)==6 and all(r==59 for _,_,r in P)
 r=1 if f1[-1]==2 else 2 # tuple1 / tuple2
 assert f1[0]==2 and val(f1,r)==1
 for p,q,z in P:
  assert conjugate(p)==p and conjugate(q)==q
  if p[0]!=q[0]:assert {p[0],q[0]}=={0,r}
  elif p[0] is None:assert p==q
  else:
   assert p==q and p[0]==r and p[1] in (1,2)
 for y in (1,2):
  assert rank(gj(f1,(r,y),6,3,2))==5
 print('double at r fails 3tors, nonsplit f1(0)=2')
