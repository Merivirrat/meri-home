"""Exact characteristic-zero conic identities, and independent finite prime checks. Python >=3.10 + SymPy."""
import sympy as sp
from math import isqrt
import warnings
warnings.filterwarnings('ignore',category=sp.utilities.exceptions.SymPyDeprecationWarning)
X,s,y=sp.symbols('X s y')
def quart(Y):return X**4+30*X**2-16*Y*X+225+48*Y
assert sp.factor(sp.discriminant(quart(y),X))==-2**16*3**3*y**2*(y-50)*(y+4)
def normmod(a,p):return int(a.p%p*pow(int(a.q),-1,p)%p)
def cyc(t,p):
 Y=(108*pow(t,-1,p)-4)%p;F=sp.Poly(quart(Y),X,modulus=p)
 ff=F.factor_list()[1]
 assert all(e==1 for _,e in ff)
 return sorted(h.degree() for h,e in ff),[h.as_expr() for h,e in ff]
D3=((4+3*s)/3,(2-12*s)/3,(232+24*s)/9)
D43=((40+15*s)/11,(120-10*s)/11,(-4808+1200*s)/121)
for d,(A,B,t) in [(3,D3),(43,D43)]:
 red=lambda P:sp.rem(sp.expand(P),s*s+d,s)
 assert red(A*A-t+27)==red(B*B-4+2*t)==0
 assert t.coeff(s) or sp.diff(t,s)!=0
 tup=[]
 for r in sp.sqrt_mod(-d,13,all_roots=True):
  tv=normmod(t.subs(s,r),13);S,F=cyc(tv,13);tup.append(S)
  print("K=",d,"r=",r,"star=",tv,"factors=",F,"pattern=",S)
 assert sorted(tup)==[[1,3],[2,2]]
# Schembri, Res. Number Theory 4 (2018), Sections 5.2/5.3: known QM10 models.
f2=X**6+(-2*s-10)*X**5+(10*s+30)*X**4+(-8*s-32)*X**3+(-4*s+16)*X**2+(-16*s-12)*X-4*s+16
f3=(104*s-75)*X**6+(528*s+456)*X**4+(500*s+1044)*X**3+(-1038*s+2706)*X**2+(-1158*s+342)*X-612*s-1800
def leg(z,p):return 0 if z%p==0 else 1 if pow(int(z%p),(p-1)//2,p)==1 else -1
def redtr(P,p):
 f=sp.Poly(P,X,modulus=p)
 if f.degree()!=6 or int(f.discriminant())%p==0:return None
 Tr=-leg(int(f.LC()),p)-sum(leg(int(f.eval(n)),p) for n in range(p))
 assert Tr%2==0
 return Tr//2
for k,f in [(2,f2),(3,f3)]:
 targets=[1,1]
 for p in sp.primerange(7,1000):
  if all(b==0 for b in targets):break
  rr=sp.sqrt_mod(-3,p,all_roots=True)
  if len(rr)!=2: continue
  ts=[normmod(D3[2].subs(s,r),p) for r in rr]
  if any(t in {0,2,27%p} for t in ts):continue
  cycles=[cyc(t,p)[0] for t in ts]
  tr=[redtr(f.subs(s,r),p) for r in rr]
  if any(t is None for t in tr):continue
  for i,trs in enumerate([tr,tr[::-1]]):
   if not targets[i]:continue
   if any((c==[2,2])!=(b%3==0) for c,b in zip(cycles,trs)):
    print("Schembri C",k,"conjugated" if i else "original","excluded projectively at p=",p,"sqrt(-3)=",rr,"our cycles=",cycles,"their reduced traces=",trs)
    targets[i]=0
 assert targets==[0,0]
print("PASS: both nonrational marked controls, tetrahedral conjugate discrepancy; D3 seed excludes known C2,C3 and their conjugates even after quadratic twist.")
