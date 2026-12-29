"""Exact local pair-line valuation checks; reads v112 global_models.json."""
import itertools,json,pathlib,sys
import sympy as S
a,b=S.symbols('a b')
R=a**3+a*a-14*a+8
F=b**3+172*b-516
path=pathlib.Path(sys.argv[1]if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parent/'global_models.json')
D=json.loads(path.read_text());r=S.sympify(D['r']);beta=S.sympify(D['beta'])
G=S.groebner([R,F],a,b,domain=S.QQ)
red=lambda t:G.reduce(S.expand(t))[1]
cyc=[a,(a*a+a-10)/2,(8-3*a-a*a)/2]
rs=[red(r.subs(a,t))for t in cyc];bs=[red(beta.subs(a,t))for t in cyc]
assert red(S.prod(bs))==S.Rational(5,8)
assert red(S.prod(1-z for z in rs))==S.Rational(16,25)
assert red(S.prod(rs)-(b-3)**2/25)==0
Dcross=-S.Rational(113,128)*b*b+S.Rational(183,64)*b-S.Rational(243,256)
assert red(Dcross+19*((3*b*b-452*b+1275)/2128)**2)==0
N=S.resultant(F,Dcross,b)
assert N==-S.Rational(3**10*7**2*19,2**24)
print('cross determinant norm',N)
one=(1,0,0);zero=(0,0,0)
def arithmetic(coeff,power):
 # cubic monic x^3+c2*x^2+c1*x+c0, ring modulo power
 c0,c1,c2=coeff
 def add(x,y):return tuple((u+v)%power for u,v in zip(x,y))
 def sc(c,x):return tuple(c*u%power for u in x)
 def mul(x,y):
  z=[0]*5
  for i,j in itertools.product(range(3),repeat=2):z[i+j]+=x[i]*y[j]
  for i in [4,3]:
   z[i-1]-=c2*z[i];z[i-2]-=c1*z[i];z[i-3]-=c0*z[i]
  return tuple(u%power for u in z[:3])
 def pw(x,n):
  v=one
  while n:
   if n&1:v=mul(v,x)
   x=mul(x,x);n//=2
  return v
 return add,sc,mul,pw
for p,bv,expected in [(7,1,0),(7,5,1),(19,10,1),(19,14,0)]:
 assert int(S.rem(F,b-bv,b))%p==0
 assert S.Poly(R,a,modulus=p).is_irreducible
 add,sc,mul,pw=arithmetic((8,-14,1),p)
 def eval(t):
  P=S.Poly(S.rem(t.subs(b,bv),R,a),a)
  return tuple(int(S.Rational(P.nth(i)).p)*pow(int(S.Rational(P.nth(i)).q),-1,p)%p for i in range(3))
 rr=eval(r);B=eval(beta)
 assert rr not in [zero,one] and B!=zero
 root=next(t for t in itertools.product(range(p),repeat=3)if mul(t,t)==rr)
 C=[pw(B,p**i)for i in range(3)];Z=[pw(root,p**i)for i in range(3)]
 van=[]
 for eps in itertools.product([1,-1],repeat=3):
  q=one
  for c,z,e in zip(C,Z,eps):q=mul(q,mul(c,add(one,sc(e,z))))
  if q==one:van.append(eps)
 assert len(van)==expected
 print('p,b',p,bv,'r,beta,sqrt',rr,B,root,'cross zeros',van)
# Local 5: both F(b), R(a) irreducible cubics over Q5; residue F125 contains all R roots.
p=5;k=10
assert S.Poly(F,b,modulus=p).is_irreducible
assert S.Poly(R,a,modulus=p).is_irreducible
def ring(n):return arithmetic((-516,172,0),n)
def evalR(A,n):
 add,sc,mul,pw=ring(n);return add(add(pw(A,3),pw(A,2)),add(sc(-14,A),(8%n,0,0)))
def deriv(A,n):
 add,sc,mul,pw=ring(n);return add(add(sc(3,pw(A,2)),sc(2,A)),(-14%n,0,0))
def hensel(A):
 q=p
 for i in range(1,k):
  Q=q*p;add,sc,mul,pw=ring(p)
  f=evalR(A,Q);assert all(z%q==0 for z in f)
  d=deriv(A,p);assert d!=zero;dd=pw(d,p**3-2);assert mul(d,dd)==one
  delta=sc(-1,mul(tuple(z//q for z in f),dd))
  A=tuple((u+q*v)%Q for u,v in zip(A,delta))
  q=Q;assert evalR(A,q)==zero
 return A
def val(t,A):
 n=p**k;add,sc,mul,pw=ring(n);bb=(0,1,0)
 P=S.Poly(S.expand(t),a,b);den=int(S.ilcm(*[S.denom(z)for z in P.coeffs()]))
 V=zero
 for (i,j),z in P.terms():V=add(V,sc(int(den*z),mul(pw(A,i),pw(bb,j))))
 vd=0
 while den%p==0:vd+=1;den//=p
 V=sc(pow(den,-1,n),V)
 vr=0
 while all(z%p==0 for z in V):V=tuple(z//p for z in V);vr+=1;assert vr<k
 return vr-vd,tuple(z%p for z in V)
roots=[u for u in itertools.product(range(p),repeat=3)if evalR(u,p)==zero]
assert len(roots)==3
vals=[]
for u in roots:
 A=hensel(u);vr=val(r,A);vb=val(beta,A);vc=val(beta**2*(1-r),A)
 vals.append((vr[0],vb[0],vc[0]))
 print('p5 a mod5',u,'r,beta,product valuations/unit residues',vr,vb,vc)
assert sorted(vals)==[(-2,-1,-4),(0,1,2),(0,1,2)]
print('all exact local valuation tests passed')
