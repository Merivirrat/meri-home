import sympy as sp
from fractions import Fraction
C=[(-12750385648,752242904),(3549580776,-873176472),(-2680387220,937597360),(-826728980,-308070840),(266808430,96632410),(-183303414,1347108),(913132,-2951961)]
# Solve f = b H^2 + c U^3, H and U monic, all coefficients ascending.
def mul(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def calc(v):
 b,c,u0,u1,h0,h1,h2=v
 U=[u0,u1,1];H=[h0,h1,h2,1]
 q=mul(mul(U,U),U);r=mul(H,H)
 return [b*x+c*y for x,y in zip(r,q)]
def jac(v):
 b,c,u0,u1,h0,h1,h2=v
 U=[u0,u1,1];H=[h0,h1,h2,1]
 q=mul(U,U);r=mul(H,H);z=[q*3*c for q in q]
 cols=[r,mul(q,U),z+[0,0],[0]+z+[0],[2*b*x for x in H]+[0]*3,[0]+[2*b*x for x in H]+[0]*2,[0]*2+[2*b*x for x in H]+[0]]
 return sp.Matrix(7,7,lambda i,j:cols[j][i])
# exact K arithmetic on pairs of fractions
def km(a,b):return (a[0]*b[0]-29*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def ka(a,b):return (a[0]+b[0],a[1]+b[1])
def kp(a,n):
 r=(Fraction(1),Fraction(0))
 for _ in range(n):r=km(r,a)
 return r
def kpoly(a,b):
 out=[(Fraction(0),Fraction(0))]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]=ka(out[i+j],km(x,y))
 return out
def exact(v):
 b,c,u0,u1,h0,h1,h2=v
 U=[u0,u1,(1,0)];H=[h0,h1,h2,(1,0)]
 q=kpoly(kpoly(U,U),U);r=kpoly(H,H)
 return [ka(km(b,x),km(c,y)) for x,y in zip(r,q)]==C
def recon(v,s,m):
 # lattice of exact congruences a+b*s-c*v=0; shortest plausible projective vector
 A=sp.Matrix([[m,0,0],[-s,1,0],[v,0,1]]).lll()
 for a,b,c in A.tolist():
  if c and (a+b*s-c*v)%m==0:
   return Fraction(int(a),int(c)),Fraction(int(b),int(c))
 return None
def search(p,s):
 co=[(a+b*s)%p for a,b in C];sol=[]
 for u0 in range(p):
  for u1 in range(p):
   u=[u0,u1,1];q=mul(mul(u,u),u)
   for c in range(1,p):
    b=(co[6]-c)%p
    if not b:continue
    r=[(x-c*y)*pow(b,-1,p)%p for x,y in zip(co,q)]
    h2=r[5]*pow(2,-1,p)%p
    h1=(r[4]-h2*h2)*pow(2,-1,p)%p
    h0=(r[3]-2*h1*h2)*pow(2,-1,p)%p
    if [x%p for x in mul([h0,h1,h2,1],[h0,h1,h2,1])]!=r:continue
    v=[b,c,u0,u1,h0,h1,h2]
    J=jac(v)
    if J.det()%p: sol.append((v,J.inv_mod(p)))
 print("p",p,"s",s,"nonsingular solutions",len(sol),flush=True)
 for v,Jiv in sol:
  m=p;ss=s
  for k in range(1,175):
   ss+=m*(-((ss*ss+29)//m)*pow(2*ss,-1,p)%p)
   co=[a+b*ss for a,b in C]
   diff=[(x-y)//m%p for x,y in zip(co,calc(v))]
   cor=Jiv*sp.Matrix(diff);v=[a+m*(int(b)%p) for a,b in zip(v,cor)];m*=p
   if k%10==0 and k>=20:
    try:z=[recon(a,ss,m) for a in v]
    except Exception:continue
    if all(z) and exact(z):
     print("EXACT K solution",z,flush=True);break
for p in [11,19,31,47,53]:
 for s in range(p):
  if (s*s+29)%p==0:
   search(p,s)
   break
