"""Exploratory D10 rank18 construction: two opposite Poncelet triangles."""
import sympy as S,itertools,warnings,math,random
from sympy.utilities.exceptions import SymPyDeprecationWarning
warnings.filterwarnings('ignore',category=SymPyDeprecationWarning)
t=S.symbols('t')
def modinv(x,p):return pow(x%p,-1,p)
def dot(a,b,p):return sum(x*y for x,y in zip(a,b))%p
def cross(a,b,p):return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def norm(a,p):
 x=next(x for x in a if x);return tuple(y*modinv(x,p)%p for y in a)
def pts(C,p):
 out=[]
 # affine z=1
 I=[modinv(x,p)for x in C]
 for x in range(p):
  f=(-(C[0]*x*x+C[2])*I[1])%p
  for y in S.sqrt_mod(f,p,all_roots=True):out.append((x,int(y),1))
 for y in S.sqrt_mod(-C[0]*I[1]%p,p,all_roots=True):out.append((1,int(y),0))
 return out
def triangles(C1,C2,p):
 P=pts(C1,p);inv=[modinv(x,p)for x in C2];adj=[set()for _ in P]
 def tangent(L):return sum(x*x*y for x,y in zip(L,inv))%p==0
 for i in range(len(P)):
  for j in range(i):
   L=cross(P[i],P[j],p)
   if tangent(L):adj[i].add(j);adj[j].add(i)
 out=[]
 for i in range(len(P)):
  for j in adj[i]:
   if j<=i:continue
   for k in adj[i]&adj[j]:
    if k<=j:continue
    out.append([norm(cross(P[i],P[j],p),p),norm(cross(P[j],P[k],p),p),norm(cross(P[k],P[i],p),p)])
 return out,P
def divideroot(C,L,p,P):
 # choose point P=(x,y,1) on conic, parameter by direction (1,t,0).
 x,y,_=P
 RR=[1,t,0];A=C[0]+C[1]*t*t;B=2*(C[0]*x+C[1]*y*t);PP=[S.expand(A*xi-B*ri)for xi,ri in zip(P,RR)]
 fs=S.Poly(S.prod(sum(ai*pi for ai,pi in zip(Li,PP))for Li in L),t,modulus=p)
 c,F=S.factor_list(fs)
 assert all(e%2==0 for f,e in F)
 h=S.Poly(S.prod(f.as_expr()**(e//2)for f,e in F),t,modulus=p)
 return h,PP,int(c)%p
def evalroot(H,PP,R,P,p):
 # R affine, pick t slope R−P, no equal x
 assert P[0]!=R[0];tt=(R[1]-P[1])*modinv(R[0]-P[0],p)%p
 vs=[int(z.subs(t,tt))%p for z in PP];s=vs[2];assert s and all(vs[i]==s*R[i]%p for i in range(3))
 return int(H.eval(tt))*modinv(s,p)**3%p
for p in [101,109,149,181,241,269,281,401]:
 s5=S.sqrt_mod(5,p)
 if s5 is None:continue
 lam=(3+int(s5))*modinv(2,p)%p;mu=modinv(lam,p);C1=(1,1,1);C2=(1,lam,mu)
 yy=(-(mu-1)*modinv(lam-1,p))%p;xx=(-1-yy)%p
 X=S.sqrt_mod(xx,p,all_roots=True);Y=S.sqrt_mod(yy,p,all_roots=True)
 if len(X)!=2 or len(Y)!=2:continue
 inter=[(int(x),int(y),1)for x in X for y in Y]
 tr1,P1=triangles(C1,C2,p);tr2,P2=triangles(C2,C1,p)
 print('p',p,'lambda',lam,'mu',mu,'triangles',len(tr1),len(tr2),'inter',inter,flush=True)
 if not tr1 or not tr2:continue
 for a,b in itertools.product(tr1,tr2):
  L=a+b
  if len(set(L))!=6 or any(dot(a0,cross(b0,c0,p),p)==0 for a0,b0,c0 in itertools.combinations(L,3)):continue
  if any(dot(li,R,p)==0 for li in L for R in inter):continue
  P=next(P for P in P1 if P[2]==1 and P[0] not in [r[0]for r in inter]);Q=next(P for P in P2 if P[2]==1 and P[0] not in [r[0]for r in inter])
  H1,PP1,c1=divideroot(C1,L,p,P);H2,PP2,c2=divideroot(C2,L,p,Q)
  rr=[evalroot(H1,PP1,R,P,p)*modinv(evalroot(H2,PP2,R,Q,p),p)%p for R in inter]
  signs=[v*modinv(rr[0],p)%p for v in rr];assert set(signs)<={1,p-1}
  print('example lines',L,'constants',c1,c2,'signs',signs,'intersection difference pairing',2*sum(1 if x==1 else -1 for x in signs),flush=True)
  if signs.count(1)==2:
   print('ORTHOGONAL example',flush=True);raise SystemExit
