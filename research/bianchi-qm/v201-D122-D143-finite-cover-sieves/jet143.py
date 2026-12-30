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
lines=Path(__file__).with_name('d143.log').read_text().splitlines()
allF=literal_eval(lines[2]);pairs=literal_eval(lines[5]);good={j for j,_ in pairs};assert len(allF)==48 and len(good)==24
survivors=[]
for j,f in enumerate(allF,1):
 ranks=test(f)
 low=[z for z in ranks if z<11]
 print(j,len(ranks),len(low),min(ranks))
 if not low:survivors.append(j)
assert set(survivors)==good
print('Every full-cover survivor has rank 11 at all 14 noncanonical degree-two divisors:',survivors)
