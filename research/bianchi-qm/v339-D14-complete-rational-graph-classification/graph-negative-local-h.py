"""Small exact Hensel/mapping certificates for the negative graph at h=-9 and h=3."""
from fractions import Fraction as Q
from math import lcm,gcd
from pathlib import Path
import json
from sympy import Matrix
root=Path(__file__).resolve().parent
P,Q0,A,B=map(Matrix,[(1,0,0),(133,-40,0),(33773936,-15838431,777600),(33741302,-15829359,777600)])
U=Matrix.hstack(A,B,P);U=U*Matrix.diag(*(U.inv()*Q0))*Matrix.diag(1,1,3)
M=U.inv()
V=[Q(s) for s in json.loads((root/'graph-map-rr-1.json').read_text())]
mi=[(i,j) for j in range(57) for i in range(1+(56-j)//2)];n=len(mi)
V=[sum(Q(M[k,j])*V[i+n*j] for j in range(3)) for k in range(3) for i in range(n)]
den=lcm(*(w.denominator for w in V));V=[int(w*den) for w in V];g=gcd(*V);V=[w//g for w in V]
R=json.loads((root/'graph-equations.json').read_text())[1]
def f(h):return [sum(t*h**j for j,t in enumerate(c)) for c in reversed(R)]
def hor(c,x):v=0;return sum(a*x**i for i,a in enumerate(c))
def val(x):
 if not x:return 10**6 # lower bound only
 k=0
 while x%3==0:k+=1;x//=3
 return k
def test(h,s):
 cs=f(h);vf=val(hor(cs,s));vd=val(hor([j*c for j,c in enumerate(cs) if j],s));v=[sum(c*h**i*s**j for (i,j),c in zip(mi,V[k*n:(k+1)*n])) for k in range(3)];vm=min(map(val,v))
 if vf<=2*vd or min(vf-vd,1000)<=vm:return
 v=[t//3**vm%3 for t in v];j=next(t for t in v if t);pt=tuple(t*pow(j,-1,3)%3 for t in v)
 return vf,vd,vf-vd,vm,pt
a,b=0,210
r0=test(-9,a);r1=test(-9,b)
assert r0 and r1 and r0[-1]==r1[-1]==(0,1,1) and val(a-b)<min(r0[2],r1[2])
print("h=-9, integral root centers for two distinct lifts to the extra disk [ordF,ordF',error>=,projective content,point]",[(s,test(-9,s)) for s in (a,b)])
c=f(3);assert c[-1]==1
rr=[j for j in range(27) if hor(c,j)%27==0];assert rr==[10]
rA=test(3,1);assert rA[-1]==(1,0,0) and rA[1]==0 and rr[0]%3==1
print("h=3 has a unique 3-adic root, reducing to A, witnessed by",rr,rA)
print("PASS")
