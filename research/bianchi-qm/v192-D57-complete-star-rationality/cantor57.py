import sympy as S
from itertools import product
from collections import Counter
x=S.symbols("x")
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
 print("complete 4-torsion survivors",ret); stable=0;wp=0;bad=[]
 for A in ret:
  P=supports(A)
  if recip!=2 and any(Counter({act(q,s):v for q,v in P.items()})==P for s in [-1,1]):stable+=1
  elif plus(A,A)==O:wp+=1
  else:bad.append(A)
 got=(tested,len(ret),stable,wp)
 print(D,"p",p,"N",N,"monic odd F",F,"counts",got,"bad",bad,flush=True)
 if expect is not None:assert not bad and got==expect,(D,got,expect)

f57=-(4*x*x-2*x+1)*(3*x+1)*(3*x**3+11*x*x+17*x+1)
verify((57,11,4,7,2,1,f57,None))
