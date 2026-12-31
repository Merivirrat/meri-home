"""An exact 9-bit plane quartic, four rational points, their bitangent relation, and optional finite search."""
from pathlib import Path
from math import gcd, lcm
from fractions import Fraction
import sympy as sp,json,sys,os,subprocess
D=Path(__file__).resolve().parent;x,y,z=sp.symbols('x y z')
cc=list(map(sp.Rational,json.loads((D/'graph-quartic-0.json').read_text())))
a=sp.Rational(-31624560000,2645215029691);b=sp.Rational(962530800,15652159939);u0=sp.Rational(-67166658481,29578128525);u1=sp.Rational(-203478079207,207046899675)
X0=8631*x-1144*y;Y0=8008*x+8631*y;XX=u0*X0+u1*Y0+sp.Rational(399854,75)*z;YY=X0;ZZ=a*(u0*X0+u1*Y0)+b*X0
T=sp.Matrix([XX,YY,ZZ]).jacobian([x,y,z])
new=sp.Poly(sum(v*XX**i*YY**j*ZZ**(4-i-j) for v,(i,j) in zip(cc,[(i,j) for i in range(5) for j in range(5-i)])),x,y,z).clear_denoms()[1].primitive()[1].as_expr()
assert new==49*x**4-98*x**3*z+14*x**2*y**2-49*x**2*y*z-49*x**2*z**2-28*x*y**2*z+49*x*y*z**2+49*x*z**3+y**4+3*y**3*z-14*y**2*z**2
print('matrix',T.tolist(),'new quartic',new,flush=True);assert T.det()!=0
assert sp.factor(new.subs(z,0))==(7*x**2+y**2)**2
if len(sys.argv)<2:sys.exit()
H=int(sys.argv[1]);ps=[5,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107]
def co(a,b):
 return ((7*a*a+b*b)**2,-98*a**3-49*a*a*b-28*a*b*b+3*b**3,-49*a*a+49*a*b-14*b*b,49*a)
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
rr(a,b)={my(f=(7*a^2+b^2)^2+(-98*a^3-49*a^2*b-28*a*b^2+3*b^3)*z+(-49*a^2+49*a*b-14*b^2)*z^2+49*a*z^3,T=factor(f));for(i=1,matsize(T)[1],if(poldegree(T[i,1],z)==1,r=-polcoef(T[i,1],0,z)/polcoef(T[i,1],1,z);print([a,b,r])));};
'''
prog=fields+'\n'.join(f'rr({a},{b});' for a,b in cand)
r=subprocess.run([os.getenv('GP','tools-pari/installed/usr/bin/gp'),'-fq'],input=prog,text=True,capture_output=True);assert not r.stderr,r.stderr;print(r.stdout,flush=True)
