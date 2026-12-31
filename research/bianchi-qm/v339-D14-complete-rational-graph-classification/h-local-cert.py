from fractions import Fraction as Q
import sympy as s
import json
from pathlib import Path
D=Path('../bianchi-genus-one-qm14')
F=json.loads((D/'graph-equations.json').read_text())[1];V=json.loads((D/'graph-map-rr-1.json').read_text())
if len(V)==2523:V=[V[i*841:(i+1)*841] for i in range(3)]
def v3(x):
 if not x:return 999999
 x=Q(x);a,b=x.numerator,x.denominator;r=0
 while a%3==0:a//=3;r+=1
 while b%3==0:b//=3;r-=1
 return r
def hor(A,x):
 v=Q(0)
 for a in A[::-1]:v=v*x+a
 return v
def polyV(v):
 out=[Q(0)]*57;k=0
 for j in range(57):
  for i in range((56-j)//2+1):
   out[j]+=Q(v[k])*H**i;k+=1
 return out
H=Q(162);G=[hor(r,H) for r in F][::-1]
M=s.Matrix([[Q(12062120,81),Q(-12050465,81),Q(-98,9)],[Q(-3771055,54),Q(3768895,54),0],[Q(24000,7),Q(-24000,7),0]])
mat=s.diag(1,1,Q(1,3))*M.inv();A=mat*s.Matrix([polyV(v) for v in V])
bound=[min(v3(a) for a in A.row(i)) for i in range(3)]
roots=[14626135691904407807489268330,21857167800588169897699188348,40349901085506243500680552065,36222510420458349023439368817]
E=[];Pts=[]
for r in roots:
 vf=v3(hor(G,r));vd=v3(hor([i*G[i] for i in range(1,61)],r))
 assert vf>2*vd
 e=vf-vd;E.append(e)
 p=[hor(A.row(i),r) for i in range(3)]
 m=min(map(v3,p));assert all(b+e>m for b in bound)
 p=[v/Q(3)**m for v in p];j=next(i for i in range(3) if v3(p[i])==0);p=[Q(v/p[j]) for v in p]
 pp=tuple(v.numerator*pow(v.denominator,-1,3)%3 for v in p);Pts.append(pp)
 print("h",H,"approx",r,"vF",vf,"vF'",vd,"correction >=",e,"image",pp)
for i in range(4):
 for j in range(i):assert v3(roots[i]-roots[j])<min(E[i],E[j])
assert Pts==[(0,0,1)]*2+[(0,1,1)]*2
print("distinct roots in each of two disks, h squareclass unit 2, PASS")
