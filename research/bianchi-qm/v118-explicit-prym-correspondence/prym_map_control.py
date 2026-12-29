"""Exact function-field test of the C×C -> candidate double-plane squareclass at p137."""
import sympy as S,json,pathlib,itertools,warnings
from sympy.polys.fields import field
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
here=pathlib.Path(__file__).resolve().parent
data=json.loads((here/'finite_control.json').read_text());p=data['p'];k=data['k'];kap=data['kap'];(rplus,rminus)=data['crit'];u1,u2=data['us'];c0,c1,c2=data['slopes'];Ps=[tuple(v)for v in data['Ps']];Q=tuple(data['Q'])
K,t=field('t',S.GF(p));A0,B0=c1;C0,D0=[pow(c,-1,p)for c in c2];den=(B0-A0)*(D0-C0)%p
N=(B0*t-C0)*(D0-A0*t);D=den*t;l=N/D;F=(N-u1*D)*(N-u2*D)
# pair a+b*v, v²=F.
class E:
 def __init__(self,a=0,b=0):
  if isinstance(a,E):self.a=a.a;self.b=a.b
  else:self.a=K(a);self.b=K(b)
 def __add__(s,o):
  o=E(o);return E(s.a+o.a,s.b+o.b)
 __radd__=__add__
 def __neg__(s):return E(-s.a,-s.b)
 def __sub__(s,o):return s+-E(o)
 def __rsub__(s,o):return E(o)+-s
 def __mul__(s,o):
  o=E(o);return E(s.a*o.a+s.b*o.b*F,s.a*o.b+s.b*o.a)
 __rmul__=__mul__
 def norm(s):return s.a*s.a-F*s.b*s.b
 def inv(s):
  n=s.norm();return E(s.a/n,-s.b/n)
 def __truediv__(s,o):return s*E(o).inv()
 def __rtruediv__(s,o):return E(o)*s.inv()
 def __pow__(s,n):
  if n<0:return s.inv()**(-n)
  z=E(1)
  while n:
   if n&1:z=z*s
   s=s*s;n//=2
  return z
 def __eq__(s,o):
  o=E(o);return not (s.a-o.a) and not (s.b-o.b)
 def __repr__(s):return f'({s.a})+({s.b})v'
def ksqr(x):
 x=K(x)
 if not x:return K(0)
 facs=[];const=1
 for P,sign in [(x.numer,1),(x.denom,-1)]:
  pol=S.Poly(P.as_expr(),S.Symbol('t'),modulus=p)
  c,ff=S.factor_list(pol)
  const=const*pow(int(c)%p,sign,p)%p
  for f,e in ff:
   if e%2:return None
   facs.append((K(f.as_expr()),sign*e//2))
 z=S.sqrt_mod(const,p)
 if z is None:return None
 z=K(int(z))
 for f,e in facs:z*=f**e
 assert not (z*z-x)
 return z
def sqroot(h):
 if not h.b:
  q=ksqr(h.a)
  if q is not None:return E(q)
  q=ksqr(h.a/F)
  return None if q is None else E(0,q)
 d=ksqr(h.norm())
 if d is None:return None
 for z in [d,-d]:
  a=ksqr((h.a+z)/2)
  if a is None or not a:continue
  g=E(a,h.b/(2*a))
  assert g*g==h
  return g
 return None
def ec_add(P,Q):
 if P is None:return Q
 if Q is None:return P
 x,y=P;z,w=Q
 if x==z and (y+w)%p==0:return None
 if x==z:m=(3*x*x-2*(1+kap)*x+kap)*pow(2*y,-1,p)%p
 else:m=(w-y)*pow((z-x)%p,-1,p)%p
 X=(m*m+(1+kap)-x-z)%p;Y=(m*(x-X)-y)%p
 return X,Y
def chord(P,Q):
 x,y=P;z,w=Q
 assert x!=z or (y+w)%p!=0
 if x==z:m=(3*x*x-2*(1+kap)*x+kap)*pow(2*y,-1,p)%p
 else:m=(w-y)*pow((z-x)%p,-1,p)%p
 return m,(y-m*x)%p
# derivative numerator in t, discriminant sqrt
d=N.diff(t)-l*D.diff(t)
assert d*d==den**2*(l-rplus)*(l-rminus)
xR=E(k*(l-rminus)/(l-rplus))
zR=E(int(S.sqrt_mod(k,p))*d/(den*(l-rplus)))
yR=E(0,int(S.sqrt_mod(k*(k-1)*(k-kap),p))*d/(den*D*(l-rplus)**2))
print("z check",zR*zR==xR,"y check",yR*yR==xR*(xR-1)*(xR-kap),flush=True); print("y ratio",(yR*yR)/(xR*(xR-1)*(xR-kap)),flush=True);assert zR*zR==xR and yR*yR==xR*(xR-1)*(xR-kap)
def test(Ps,Q,sign=1):
 # R and chosen minus-R line; y_R sign can exchange across v -> -v.
 Y=sign*yR
 m=[(P[1]+Y)/(P[0]-xR)for P in Ps]
 rvals=[E(A0*t),E(B0*t),E(C0),E(D0)]
 cr=lambda a: (a[1]-a[2])*(a[3]-a[0])/((a[1]-a[0])*(a[3]-a[2]))
 if cr(m)!=E(l):return False,None,None
 assert cr(rvals)==E(l)
 am=(m[1]-m[2])/(m[1]-m[0]);ar=(rvals[1]-rvals[2])/(rvals[1]-rvals[0])
 alpha=am*m[0]-ar*m[2];gamma=am-ar
 Cprod=E(1)
 for mi in m:Cprod*=alpha-gamma*mi
 assert Cprod!=E(0)
 # f_D/f_QQ = x * ell12*ell34 / ((x-xS)*ell_QQ).
 p12=ec_add(Ps[0],Ps[1]);assert p12 is not None
 line=lambda P,Q: Y-chord(P,Q)[0]*xR-chord(P,Q)[1]
 g=xR*line(Ps[0],Ps[1])*line(Ps[2],Ps[3])/((xR-p12[0])*line(Q,Q))
 Ubase=-g/zR
 Vbase=E(-43*c2[0]*c2[1]*(t-c0[0])*(t-c0[1]))
 ratio=Vbase/(Ubase*Cprod)
 root=sqroot(ratio)
 return True,ratio,root
ok,ratio,root=test(Ps,Q)
print('given point choices cross ratio exact?',ok,'squareclass root?',root is not None,flush=True)
if ok:
 print('ratio a degree',ratio.a.numer.degree(),ratio.a.denom.degree(),'b degree',ratio.b.numer.degree() if ratio.b else 0,ratio.b.denom.degree(),flush=True)
# Four possible Q choices. The other branch-point signs / halving choices
# amount to choosing other p_i; keep actual tested four points first.
choices=[]
for xx in [int(S.sqrt_mod(kap,p)),(-int(S.sqrt_mod(kap,p)))%p]:
 for yy in S.sqrt_mod(xx*(xx-1)*(xx-kap),p,all_roots=True):
  if yy:choices.append((xx,int(yy)))
for qq in choices:
 ok,ratio,root=test(Ps,qq)
 print('Q',qq,'cross ratio exact',ok,'square root',root is not None,flush=True)
 if root is not None:
  assert root*root==ratio
  print('exact square witness:',root,flush=True)
# Geometric square check allows quadratic extension of constants.
nn=next(x for x in range(2,p)if pow(x,(p-1)//2,p)==p-1)
def geometric_root(q):
 z=sqroot(q)
 if z is not None:return 1,z
 z=sqroot(nn*q)
 if z is not None:return nn,z
 return None,None
# enumerate branch-point choices consistent with prescribed pair sums
xLs=[k,k*(1-rminus)*pow((1-rplus)%p,-1,p)%p,k*rminus*pow(rplus,-1,p)%p]
yLs=[int(S.sqrt_mod(x*(x-1)*(x-kap),p))for x in xLs]
sums=[]
for ss in itertools.product([-1,1],repeat=3):
 Spts=[(x,y*e%p)for x,y,e in zip(xLs,yLs,ss)]
 s=ec_add(ec_add(Spts[0],Spts[1]),Spts[2])
 sums.append((s,Spts))
seen=set();n=0
for xx in range(p):
 for yy in S.sqrt_mod(xx*(xx-1)*(xx-kap),p,all_roots=True):
  P=(xx,int(yy));d0=ec_add(P,P)
  for total,Spts in sums:
   if d0!=total:continue
   Pset=[P]+[ec_add(si,(P[0],(-P[1])%p))for si in Spts]
   if None in Pset or len(set(Pset))!=4 or (0,0) in Pset:continue
   if tuple(Pset) in seen:continue
   seen.add(tuple(Pset))
   for qq in choices:
    if qq in Pset:continue
    n+=1
    try:ok,ratio,root=test(Pset,qq)
    except (ZeroDivisionError,AssertionError):continue
    if not ok:continue
    if root is not None:factor=1
    else:factor,root=geometric_root(ratio)
    if root is not None:
     assert root*root==factor*ratio
     print('geometric square witness FOUND',Pset,qq,'factor',factor,root,flush=True)
     (here/'prym_square_witness.json').write_text(json.dumps({'Ps':Pset,'Q':qq,'constant':factor,'ratio_a':str(ratio.a.as_expr()),'ratio_b':str(ratio.b.as_expr()),'root_a':str(root.a.as_expr()),'root_b':str(root.b.as_expr())},indent=2)+'\n')
     print('tested',n,'choices',flush=True);raise SystemExit
print('no geometric square witness in',n,'choices',flush=True)
