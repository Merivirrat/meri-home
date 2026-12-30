import sympy as S
from itertools import product
from collections import Counter
x=S.symbols("x")
models=[
(35,11,48,2,0,-1,-(x*x+7)*(7*x**6+51*x**4+197*x*x+1),(171,3,3,0)),
(39,19,112,1,1,-1,-(x**4-x**3-x*x+x+1)*(7*x**4-23*x**3+5*x*x+23*x+7),(410,10,6,4)),
(55,23,16,8,1,-1,-(x**4-x**3+x*x+x+1)*(3*x**4+x**3-5*x*x-x+3),(494,8,4,4)),
(87,19,40,1,0,-1,-(x**6-7*x**4+43*x*x+27)*(243*x**6+523*x**4+369*x*x+81),(716,12,4,8)),
(95,17,240,3,1,-1,-(x**8+x**7-x**6-4*x**5+x**4+4*x**3-x*x-x+1)*(7*x**8+19*x**7+21*x**6-13*x**4+21*x*x-19*x+7),(240,12,4,8)),
(111,13,304,2,1,-1,-(19*x**8-44*x**7-16*x**6+55*x**5+37*x**4-55*x**3-16*x*x+44*x+19)*(x**8-3*x**5-x**4+3*x**3+1),(172,12,4,8)),
(119,11,144,1,0,-1,-(7*x**10-171*x**8+758*x**6+3418*x**4+4851*x*x+2401)*(x**10+3*x**8+26*x**6+278*x**4+373*x*x+343),(152,14,2,12)),
(134,29,51,2,1,1,-19*x**14-8*x**13+178*x**12-138*x**11-625*x**10+940*x**9+383*x**8-1486*x**7+383*x**6+940*x**5-625*x**4-138*x**3+178*x*x-8*x-19,(1423,6,6,0)),
(146,17,444,2,1,-1,-11*x**16+82*x**15-221*x**14+214*x**13+133*x**12-360*x**11-170*x**10+676*x**9-150*x**8-676*x**7-170*x**6+360*x**5+133*x**4-214*x**3-221*x*x-82*x-11,(480,8,2,6)),
(159,19,72,1,0,-1,-(81*x**10+207*x**8+874*x**6-130*x**4-11*x*x+3)*(2187*x**10+8389*x**8+8878*x**6+42*x**4-41*x*x+1),(536,14,2,12)),
(194,17,294,9,1,-1,-19*x**20-92*x**19-286*x**18-592*x**17-921*x**16-1016*x**15-872*x**14+460*x**13+1545*x**12+1752*x**11+34*x**10-1752*x**9+1545*x**8-460*x**7-872*x**6+1016*x**5-921*x**4+592*x**3-286*x*x+92*x-19,(566,16,8,8)),
(206,19,78,1,0,-1,-8*x**20+13*x**18+42*x**16+331*x**14+220*x**12-733*x**10-6646*x**8-19883*x**6-28840*x**4-18224*x*x-4096,(268,10,2,8)),
(93,19,64,1,2,1,-(4*x*x+6*x+9)*(3*x**3-7*x*x-3*x-1)*(3*x**3+x*x-3*x-9),(293,1,0,1)),
]
def verify(model):
 D,p,N,a,recip,eps,f,expect=model
 g=int((S.degree(f,x)-2)//2); assert D%p and N%p
 fp=S.Poly(f,x,modulus=p);assert fp.degree()==2*g+2 and S.gcd(fp,fp.diff()).degree()==0 and fp.eval(a)%p==0
 if recip==1: assert S.cancel(f.subs(x,eps/x)*x**(2*g+2)-f)==0
 elif recip==0: assert S.expand(f.subs(x,eps*x)-f)==0
 L=int(fp.diff().eval(a))%p;assert L
 X=S.symbols("X");fo=S.Poly(S.cancel(f.subs(x,a+L/X)*X**(2*g+2))*pow(L,-2,p),X,modulus=p);assert fo.degree()==2*g+1 and fo.LC()==1
 F=tuple(int(c)%p for c in fo.all_coeffs()[::-1])
 inv=[0]+[pow(k,-1,p) for k in range(1,p)]
 def trim(a):
  a=[x%p for x in a]
  while a and a[-1]==0:a.pop()
  return tuple(a)
 def add(a,b):return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
 def sc(a,k):return trim([x*k for x in a])
 def sub(a,b):return add(a,sc(b,-1))
 def mul(a,b):
  if not a or not b:return ()
  o=[0]*(len(a)+len(b)-1)
  for i,x in enumerate(a):
   if x:
    for j,y in enumerate(b):o[i+j]+=x*y
  return trim(o)
 def divmodp(a,b):
  assert b
  a=list(a);q=[0]*max(0,len(a)-len(b)+1)
  while len(a)>=len(b):
   k=len(a)-len(b);v=a[-1]*inv[b[-1]]%p;q[k]=v
   for j,y in enumerate(b):a[k+j]=(a[k+j]-v*y)%p
   while a and a[-1]==0:a.pop()
  return trim(q),trim(a)
 def exact(a,b):
  q,r=divmodp(a,b);assert not r;return q
 def rem(a,b):return divmodp(a,b)[1]
 def monic(a):assert a;return sc(a,inv[a[-1]])
 def egcd(a,b):
  u,v=(1,),();r,s=(),(1,)
  while b:
   q,t=divmodp(a,b);a,b=b,t;u,v=v,sub(u,mul(q,v));r,s=s,sub(r,mul(q,s))
  k=inv[a[-1]] if a else 1
  return sc(a,k),sc(u,k),sc(r,k)
 O=((1,),())
 def plus(A,B):
  u1,v1=A;u2,v2=B
  d0,r1,r2=egcd(u1,u2);d,r,s3=egcd(d0,add(v1,v2))
  s1=mul(r,r1);s2=mul(r,r2)
  U=monic(exact(mul(u1,u2),mul(d,d)))
  V=rem(exact(add(add(mul(mul(s1,u1),v2),mul(mul(s2,u2),v1)),mul(s3,add(mul(v1,v2),F))),d),U)
  while len(U)-1>g:
   U=monic(exact(sub(F,mul(V,V)),U));V=rem(sc(V,-1),U)
  assert not rem(sub(F,mul(V,V)),U)
  return U,V
 def mulN(A):
  R=O;n=N
  while n:
   if n%2:R=plus(R,A)
   n//=2
   if n:A=plus(A,A)
  return R
 # Independent complete enumeration via direct v^2 coefficients mod quadratic u.
 tested=0;ret=[]
 for b in range(p):
  u=(b,1);h=rem(F,u);r=h[0] if h else 0
  for v0 in range(p):
   if v0*v0%p==r:
    A=(u,trim([v0]));tested+=1
    if mulN(A)==O:ret.append(A)
 for a0 in range(p):
  for b0 in range(p):
   u=(b0,a0,1);h=rem(F,u);h0=h[0] if h else 0;h1=h[1] if len(h)>1 else 0
   for c in range(p):
    cc=c*c%p
    for d in range(p):
     if (d*d-b0*cc)%p==h0 and (2*c*d-a0*cc)%p==h1:
      A=(u,trim([d,c]));tested+=1
      if mulN(A)==O:ret.append(A)
 # Finite field Fp^2 via nonsquare e.
 e=next(k for k in range(2,p) if pow(k,(p-1)//2,p)==p-1)
 ff=lambda a:(a%p,0)
 fadd=lambda a,b:((a[0]+b[0])%p,(a[1]+b[1])%p)
 fsc=lambda a,k:(a[0]*k%p,a[1]*k%p)
 fm=lambda a,b:((a[0]*b[0]+e*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
 fi=lambda a:fsc((a[0],-a[1]),inv[(a[0]*a[0]-e*a[1]*a[1])%p])
 def power(a,n):
  v=ff(1)
  while n:
   if n%2:v=fm(v,a)
   a=fm(a,a);n//=2
  return v
 def ev(a,b):
  v=ff(0)
  for c in a[::-1]:v=fadd(fm(v,b),ff(c))
  return v
 def roots(u):
  if len(u)==2:return [ff(-u[0])]
  b,a,_=u;ds=(a*a-4*b)%p
  roots= [ff(j) for j in range(p) if j*j%p==ds]
  if ds==0:roots=[ff(0),ff(0)]
  if not roots:
   r=next(j for j in range(p) if e*j*j%p==ds);roots=[(0,r),(0,-r%p)]
  return [fsc(fadd(ff(-a),r),inv[2]) for r in roots]
 def old(X,Y):
  if X==ff(0):return (None,fsc(Y,pow(L,-g,p)))
  Z=fi(X);return (fadd(ff(a),fsc(Z,L)),fsc(fm(Y,power(Z,g+1)),L))
 def supports(A):
  u,v=A;r=roots(u);P=[old(t,ev(v,t)) for t in r]
  if len(r)==1:P.append((ff(a),ff(0)))
  return Counter(P)
 def act(P,sgn):
  X,Y=P
  if not recip:
   if X is None:return (None,fsc(Y,sgn*eps**(g+1)))
   return (fsc(X,eps),fsc(Y,sgn))
  if X is None:return (ff(0),fsc(Y,sgn))
  if X==ff(0):return (None,fsc(Y,sgn*eps**(g+1)))
  return (fsc(fi(X),eps),fsc(fm(Y,power(fi(X),g+1)),sgn))
 stable=0;wp=0;bad=[]
 for A in ret:
  P=supports(A)
  if recip!=2 and any(Counter({act(q,s):v for q,v in P.items()})==P for s in [-1,1]):stable+=1
  elif plus(A,A)==O:wp+=1
  else:bad.append(A)
 got=(tested,len(ret),stable,wp)
 print(D,"p",p,"N",N,"monic odd F",F,"counts",got,"bad",bad,flush=True)
 assert not bad and got==expect,(D,got,expect)
if __name__=="__main__":
 import sys
 for m in models:
  if len(sys.argv)==1 or str(m[0]) in sys.argv[1:]:verify(m)
