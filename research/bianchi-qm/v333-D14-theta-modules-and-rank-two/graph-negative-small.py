"""An exact 9-bit plane quartic, four rational points, their bitangent relation, and optional finite search."""
from pathlib import Path
from math import gcd, lcm
from fractions import Fraction
import sympy as sp,json,sys,os,subprocess
D=Path(__file__).resolve().parent;x,y,z=sp.symbols('x y z')
P,Q,A,B=map(sp.Matrix,[(1,0,0),(133,-40,0),(33773936,-15838431,777600),(33741302,-15829359,777600)])
cc=[sp.Rational(a) for a in json.loads((D/'graph-quartic-1.json').read_text())]
def f(v):
 X,Y,Z=v;return sum(a*X**i*Y**j*Z**(4-i-j) for a,(i,j) in zip(cc,[(i,j) for i in range(5) for j in range(5-i)]))
V=sp.Matrix.hstack(A,B,P);U=V*sp.diag(*(V.inv()*Q));new=sp.Poly(f(U*sp.Matrix([x,y,z])),x,y,z).clear_denoms()[1].primitive()[1].as_expr()
assert new==-72*x**3*z+54*x**2*y**2+180*x**2*y*z+294*x**2*z**2-171*x*y**2*z-441*x*y*z**2-343*x*z**3+9*y**3*z+147*y**2*z**2+343*y*z**3
assert sp.Poly(new.subs(z,0),x,y).as_expr()==54*x**2*y**2
assert sp.factor(new.subs(y,x))==54*x**3*(x-z)
print('matrix',U.tolist(),'new quartic',new,flush=True);print('bitangent z=0, flex tangent y=x',flush=True)
if len(sys.argv)<2:sys.exit()
H=int(sys.argv[1]);ps=[5,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107]
def co(a,b):
 return (54*a*a*b*b,(9*b-72*a)*b**2*b if False else -72*a**3+180*a*a*b-171*a*b*b+9*b**3,294*a*a-441*a*b+147*b*b,343*(b-a))
allowed={}
for p in ps:
 hits=set()
 for t in range(p+1):
  a,b=(t,1) if t<p else (1,0);F=co(a,b)
  if F[3]%p==0 or any((((F[3]*s+F[2])*s+F[1])*s+F[0])%p==0 for s in range(p)):hits.add(t)
 for b in range(p):
  allowed[p,b]=set(range(p)) if b==0 and p in hits else ({t*b%p for t in hits if t!=p} if b else set())
# Negative x applied exactly, [a:b] unique.
cand=[(1,0)]
for b in range(1,H+1):
 D1=[(p,allowed[p,b%p]) for p in ps]
 for a in range(-H,H+1):
  if gcd(a,b)==1 and all(a%p in au for p,au in D1):cand.append((a,b))
print('line box',H,'finite candidates',len(cand),flush=True)
fields='''
rr(a,b)={my(f=54*a^2*b^2+(-72*a^3+180*a^2*b-171*a*b^2+9*b^3)*z+(294*a^2-441*a*b+147*b^2)*z^2+343*(b-a)*z^3,T=factor(f));for(i=1,matsize(T)[1],if(poldegree(T[i,1],z)==1,r=-polcoef(T[i,1],0,z)/polcoef(T[i,1],1,z);print([a,b,r])));};
'''
prog=fields+'\n'.join(f'rr({a},{b});' for a,b in cand)
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq'],input=prog,text=True,capture_output=True);assert not r.stderr,r.stderr;print(r.stdout,flush=True)
