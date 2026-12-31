"""Self-contained good reduction, two covering disks, finite S and exact exclusions for the positive quartic."""
from itertools import product
from math import gcd
import sympy as s
from sympy.matrices.normalforms import smith_normal_form
x,y,z=s.symbols('x y z')
F=(7*x*x+y*y)**2+z*(-98*x**3-49*x*x*y-28*x*y*y+3*y**3)+z*z*(-49*x*x+49*x*y-14*y*y)+49*x*z**3
Q=[-41*x*x-14*x*y+x*z-13*y*y+24*y*z+16*z*z,35*x*x+18*x*y-7*x*z+7*y*y-12*y*z,-49*x*x-14*x*y+49*x*z-5*y*y]
assert (Q[1]**2-Q[0]*Q[2]+16*F).expand()==0
for u in (x,y,z):
 ax=[a for a in (x,y,z) if a!=u];I=[a.subs(u,1) for a in [F,F.diff(x),F.diff(y),F.diff(z)]];gb=s.groebner(I,*ax,modulus=3);assert gb.polys[0].as_expr()==1
M=[x*x,x*y,x*z,y*y,y*z,z*z];L=[x**i*y**j*z**(4-i-j) for i in range(5) for j in range(5-i)];A=s.Matrix([[s.Poly(q0*m,x,y,z).coeff_monomial(l) for q0 in Q for m in M] for l in L]);SN=smith_normal_form(A,domain=s.ZZ);dis=[abs(int(SN[i,i])) for i in range(15)];assert dis[-1] and set(s.factorint(dis[-1]))=={2,7};print('Smith factors',dis)
f=s.lambdify((x,y,z),F,'math');q1=s.lambdify((x,y,z),Q[0],'math');q3=s.lambdify((x,y,z),Q[2],'math')
def charts(p):
 for idx in range(3):
  jj=[r for r in range(3) if r!=idx]
  for vv in product(*(range(p) if c>idx else [0] for c in jj)):
   a=[0]*3;a[idx]=1
   for c,v in zip(jj,vv):a[c]=v
   yield idx,tuple(a)
P3=[a for _,a in charts(3) if f(*a)%3==0];assert P3==[(0,0,1)] and q1(*P3[0])==16 and q3(*P3[0])==0;print('smooth F3 fiber',P3,'lifts u=+/-4,v=0')
cands=[d for d in [-14,-7,-2,-1,1,2,7,14] if d%3==1];assert cands==[-14,-2,1,7]
def ok7(a,delta,n):
 def leg(x):
  if x==0:return 0,0
  v=0
  while x%7==0:v+=1;x//=7
  return v,pow(x,3,7)
 if f(*a)%7**n:return False
 for val in [q1(*a),q3(*a)]:
  if val==0:continue
  v,u=leg(val);v0,u0=leg(delta)
  if v<n and (v%2!=v0%2 or u!=u0):return False
 return True
for d in [-14,-2,7]:
 A=[(idx,a) for idx,a in charts(7) if ok7(a,d,1)];counts=[len(A)]
 for n in range(2,7):
  B=[];delta0=7**(n-1)
  for idx,a in A:
   i,j=[c for c in range(3) if c!=idx]
   for h,k in product(range(7),repeat=2):
    b=list(a);b[i]+=delta0*h;b[j]+=delta0*k
    if ok7(b,d,n):B.append((idx,tuple(b)))
  A=B;counts.append(len(A))
  if not A:break
 assert not A,(d,counts)
 print('p7 delta',d,'survivors per depth',counts,flush=True)
print('only global twist 1; represented by P. PASS')
