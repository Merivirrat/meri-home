"""Find exact finite-field realization of the inverse-Prym construction and its function field."""
import sympy as S,itertools,pathlib,json,warnings
from math import prod
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
a,b,t,l=S.symbols('a b t l')
here=pathlib.Path(__file__).resolve().parent
data=json.loads((here/'global_models.json').read_text())
r=S.Poly(S.sympify(data['r']),a,b);beta=S.Poly(S.sympify(data['beta']),a,b)
def mod(q,p):q=S.Rational(q);return int(q.p)%p*pow(int(q.q),-1,p)%p
def ev(f,aa,bb,p):return sum(mod(c,p)*pow(aa,i,p)*pow(bb,j,p) for (i,j),c in f.terms())%p
def roots(P,p):
 z=S.Poly(P,t,modulus=p)
 return [int(-g.monic().nth(0))%p for g,e in S.factor_list(z)[1] if g.degree()==1 for _ in range(e)]
def sqrt(x,p):
 x%=p
 if x==0:return 0
 if pow(x,(p-1)//2,p)!=1:return None
 return int(S.sqrt_mod(x,p))
def params(p):
 ars=roots(t**3+t*t-14*t+8,p)
 if len(set(ars))!=3:return
 bs=roots(t**3+172*t-516,p)
 if not bs:return
 a0=ars[0];s=lambda a:(4-(3*a+a*a)*pow(2,-1,p))%p
 ars=[a0,s(a0),s(s(a0))]
 for b0 in bs:
  rr=[ev(r,a0,b0,p)for a0 in ars]; bb=[ev(beta,a0,b0,p)for a0 in ars];zz=[sqrt(q,p)for q in rr]
  if any(q is None or q==0 or q in [1,p-1] for q in zz):continue
  c=[(h*(1+z)%p,h*(1-z)%p)for h,z in zip(bb,zz)]
  for j in range(3):
   c0,c1,c2=c[j:]+c[:j]
   A,B=c1;C,D=[pow(q,-1,p)for q in c2]
   den=(B-A)*(D-C)%p
   if not den:continue
   N=lambda t:((B*t-C)*(D-A*t))%p
   lam=lambda t:N(t)*pow(den*t%p,-1,p)%p
   us=[lam(t)for t in c0]
   if len(set(us+[0,1]))!=4:continue
   # critical values satisfy (BD+AC−l den)^2=4ABCD
   s0=sqrt(4*A*B*C*D,p)
   if s0 in [None,0]:continue
   cs=[(B*D+A*C+e*s0)*pow(den,-1,p)%p for e in [-1,1]]
   if len(set(cs+us+[0,1]))!=6:continue
   for rplus,rminus in [cs,cs[::-1]]:
    k=(us[0]-rplus)*pow((us[0]-rminus)%p,-1,p)%p
    kap=k*(us[1]-rminus)*pow((us[1]-rplus)%p,-1,p)%p
    xl=[k,k*(1-rminus)*pow((1-rplus)%p,-1,p)%p,k*rminus*pow(rplus,-1,p)%p]
    ys=[sqrt(x*(x-1)*(x-kap),p)for x in xl]
    if any(y in [None,0]for y in ys):continue
    xQ=sqrt(kap,p)
    if xQ is None:continue
    for xQ in [xQ,(-xQ)%p]:
     yQ=sqrt(xQ*(xQ-1)*(xQ-kap),p)
     if yQ in [None,0]:continue
     # E: y²=x³−(1+kap)x²+kap x
     def add(P,Q):
      if P is None:return Q
      if Q is None:return P
      x,y=P;z,w=Q
      if x==z and (y+w)%p==0:return None
      if x==z:m=(3*x*x-2*(1+kap)*x+kap)*pow(2*y,-1,p)%p
      else:m=(w-y)*pow((z-x)%p,-1,p)%p
      X=(m*m+(1+kap)-x-z)%p;Y=(m*(x-X)-y)%p
      return X,Y
     Q=(xQ,yQ);assert add(Q,Q)==(0,0)
     signs=list(itertools.product([-1,1],repeat=3))
     sums={}
     for es in signs:
      Ss=[(x,e*y%p)for x,y,e in zip(xl,ys,es)]
      target=add(add(Ss[0],Ss[1]),Ss[2])
      sums[target]=Ss
     for x in range(p):
      y=sqrt(x*(x-1)*(x-kap),p)
      if y is None:continue
      for y0 in set([y,(-y)%p]):
       P=(x,y0);d0=add(P,P)
       if d0 not in sums:continue
       Ss=sums[d0]
       Ps=[P]+[add(si,(P[0],(-P[1])%p))for si in Ss]
       if None in Ps or len(set(Ps))!=4 or Q in Ps or (0,0) in Ps:continue
       assert add(add(add(Ps[0],Ps[1]),Ps[2]),Ps[3]) is None
       return dict(p=p,b=b0,ars=ars,slopes=[c0,c1,c2],crit=[rplus,rminus],us=us,k=k,kap=kap,Ps=Ps,Q=Q)
for p in S.primerange(11,20000):
 p=int(p)
 if p in [19,43]:continue
 ans=params(p)
 if ans:
  print('finite control found',ans,flush=True);(here/'finite_control.json').write_text(json.dumps(ans,indent=2)+'\n');break
else:raise RuntimeError('not found')
