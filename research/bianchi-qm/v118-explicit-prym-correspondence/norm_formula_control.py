"""Integer finite-field replay of the universal moving-line norm identity."""
import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
D=json.loads((here/'finite_control.json').read_text());W=json.loads((here/'prym_square_witness.json').read_text())
p,k=D['p'],D['kap'];P=[tuple(x)for x in W['Ps']];Q=tuple(W['Q'])
def line(P,Q):
 x,y=P;z,w=Q
 if x==z:m=(3*x*x-2*(1+k)*x+k)*pow(2*y,-1,p)%p
 else:m=(w-y)*pow((z-x)%p,-1,p)%p
 return m,(y-m*x)%p
def add(P,Q):
 x,y=P;z,w=Q
 if x==z and (y+w)%p==0:return None
 m,_=line(P,Q);r=(m*m+1+k-x-z)%p;return r,(m*(x-r)-y)%p
m12,d12=line(P[0],P[1]);m34,d34=line(P[2],P[3]);mq,dq=line(Q,Q);S0=add(P[0],P[1]);assert S0
count=0
for x in range(1,p):
 roots=S.sqrt_mod(x*(x-1)*(x-k),p,all_roots=True)
 zs=S.sqrt_mod(x,p,all_roots=True)
 if not zs:continue
 z=int(zs[0])
 if x in [u[0]for u in P]+[Q[0],S0[0]]:continue
 for y0 in roots:
  y=int(y0)
  if not y:continue
  L12=(y-m12*x-d12)%p;L34=(y-m34*x-d34)%p;LQ=(y-mq*x-dq)%p
  if not LQ:continue
  g=x*L12*L34*pow((x-S0[0])*LQ%p,-1,p)%p
  ms=[(y+q[1])*pow((q[0]-x)%p,-1,p)%p for q in P]
  mQ=(y+Q[1])*pow((Q[0]-x)%p,-1,p)%p
  for m in range(p):
   d=(-y-m*x)%p
   q1=(x-(1+k+m*m))%p
   q0=d*d*pow(x,-1,p)%p
   def norm(A,B):return (A*A*q0-A*B*q1+B*B)%p
   n12=norm(m-m12,d-d12);n34=norm(m-m34,d-d34)
   ns=norm(1,-S0[0]);nq=norm(m-mq,d-dq)
   if ns*nq%p==0 or m==mQ:continue
   lhs=d*pow(z,-1,p)*n12*n34*pow(ns*nq%p,-1,p)%p
   rhs=-g*pow(z,-1,p)*S.prod((m-mi)%p for mi in ms)*pow((m-mQ)**2%p,-1,p)%p
   assert lhs==rhs,(x,y,m,lhs,rhs)
   count+=1
print('finite-field exact moving-line norm identities passed',count)
