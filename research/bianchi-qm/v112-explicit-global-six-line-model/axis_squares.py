"""Square-class test of actual descended model's two conic split constants.
Exact arithmetic in E0(sqrt(m1),sqrt(m2)).
"""
import sympy as S,json,pathlib
here=pathlib.Path(__file__).resolve().parent
b,a,q,x=S.symbols('b a q x')
F=b**3+172*b-516;R=a**3+a*a-14*a+8
P=S.Poly(S.resultant(F,R.subs(a,q-b),b),q,domain=S.QQ)
lin=next(t for t in S.subresultants(F,R.subs(a,q-b),b)[::-1]if S.degree(t,b)==1)
bq=S.rem(-lin.subs(b,0)*S.invert(S.Poly(lin,b).nth(1),P.as_expr(),q),P.as_expr(),q)
q0=S.CRootOf(P.as_expr(),0);E=S.QQ.algebraic_field(q0);qq=E.from_sympy(q0)
def ev(poly):
 v=E.zero
 for c in S.Poly(poly,q).all_coeffs():v=v*qq+E(c)
 return v
bb=ev(bq);aa=qq-bb;h=(E(181)+3*bb+bb*bb)/E(9)
base=[bb**i*aa**j for i in range(3)for j in range(3)]
def fromcs(cs):
 v=E.zero
 for c,t in zip(cs,base):v+=E(S.Rational(c))*t
 return v
rr=json.loads((here/'resolvent_E0.json').read_text())['roots']
ms=[fromcs(c)+4*h+2 for c in rr]
class Base:
 zero=E.zero;one=E.one
 def conv(self,x):return E(x)
 def add(self,a,b):return a+b
 def sub(self,a,b):return a-b
 def mul(self,a,b):return a*b
 def neg(self,a):return -a
 def div(self,a,b):return a/b
 def inv(self,a):return E.one/a
 def sqrt(self,v):
  if not v:return v
  Q=S.Poly.from_list([E.one,E.zero,-v],x,domain=E)
  fs=Q.factor_list()[1]
  if len(fs)==2 and all(g.degree()==1 for g,m in fs):
   z=-fs[0][0].monic().rep.to_list()[1];assert z*z==v;return z
  return None
class Quad:
 def __init__(self,B,m):
  self.B=B;self.m=m;self.zero=(B.zero,B.zero);self.one=(B.one,B.zero);self.s=(B.zero,B.one)
 def conv(self,x):return (self.B.conv(x),self.B.zero)
 def lift(self,x):return (x,self.B.zero)
 def add(self,a,b):return tuple(self.B.add(x,y)for x,y in zip(a,b))
 def sub(self,a,b):return tuple(self.B.sub(x,y)for x,y in zip(a,b))
 def neg(self,a):return tuple(self.B.neg(x)for x in a)
 def mul(self,a,b):
  B=self.B
  return B.add(B.mul(a[0],b[0]),B.mul(self.m,B.mul(a[1],b[1]))),B.add(B.mul(a[0],b[1]),B.mul(a[1],b[0]))
 def norm(self,a):
  B=self.B;return B.sub(B.mul(a[0],a[0]),B.mul(self.m,B.mul(a[1],a[1])))
 def inv(self,a):
  n=self.norm(a);B=self.B
  return B.div(a[0],n),B.div(B.neg(a[1]),n)
 def div(self,a,b):return self.mul(a,self.inv(b))
 def sqrt(self,a):
  B=self.B
  if a==self.zero:return self.zero
  if a[1]==B.zero:
   z=B.sqrt(a[0])
   if z is not None:return (z,B.zero)
   z=B.sqrt(B.div(a[0],self.m))
   if z is not None:return (B.zero,z)
   return None
  n=B.sqrt(self.norm(a))
  if n is None:return None
  for e in [n,B.neg(n)]:
   u=B.sqrt(B.div(B.add(a[0],e),B.conv(2)))
   if u is None or u==B.zero:continue
   v=B.div(a[1],B.mul(B.conv(2),u))
   y=(u,v);assert self.mul(y,y)==a;return y
  return None
B=Base();F1=Quad(B,ms[0]);M=Quad(F1,F1.lift(ms[1]))
t1=M.lift(F1.s);t2=M.s
def lift(v):return M.lift(F1.lift(v))
A=M.add;S0=M.sub;P0=M.mul;N=M.neg;D=M.div;sq=lambda a:P0(a,a);I=M.one;conv=M.conv
t3=D(lift(-40*h/3),P0(t1,t2))
assert sq(t3)==lift(ms[2])
za=D(A(A(t1,t2),t3),conv(2));zb=D(S0(S0(t1,t2),t3),conv(2));zc=D(S0(S0(t2,t1),t3),conv(2));zd=D(S0(S0(t3,t1),t2),conv(2))
for z in [za,zb,zc,zd]:
 h0=lift(h);assert A(S0(A(sq(sq(z)),P0(lift(40*h/3),z)),P0(lift(4*h+2),sq(z))),lift(1-4*h))==M.zero
u=S0(I,P0(za,zb));l=D(u,sq(A(za,I)));s=P0(l,S0(I,P0(za,zd)));v=P0(l,S0(I,P0(za,zc)))
sv=P0(s,v);lu=P0(l,u)
C1=D(P0(P0(l,sq(v)),sq(S0(u,v))),P0(P0(P0(P0(sq(u),u),S0(s,I)),sq(S0(u,I))),S0(sv,lu)))
C2=D(P0(P0(l,S0(u,v)),S0(v,I)),P0(P0(P0(P0(u,v),S0(s,I)),sq(S0(u,I))),S0(sv,lu)))
for c in [C1,C2]:
 z=M.sqrt(c);print('square?',z is not None,flush=True)
 if z is not None:assert sq(z)==c
def tri(u,v,s,l):
 m=P0(s,v);n=P0(l,u)
 pairs=[(s,D(S0(s,u),S0(I,v))),(v,D(S0(v,u),S0(I,s))),(D(I,u),D(S0(I,l),S0(m,n)))]
 means=[D(A(a,b),conv(2))for a,b in pairs]
 rs=[sq(D(S0(a,b),A(a,b)))for a,b in pairs]
 assert P0(P0(*means[:2]),means[2])==conv(S.Rational(5,8))
 assert A(A(rs[0],rs[1]),rs[2])==lift((27-6*bb)/E(25))
 assert A(A(P0(rs[0],rs[1]),P0(rs[0],rs[2])),P0(rs[1],rs[2]))==lift((bb*bb-12*bb+27)/E(25))
 assert P0(P0(rs[0],rs[1]),rs[2])==lift((bb-3)**2/E(25))
 return rs
rs=tri(u,v,s,l);print('exact triangle mean product and ratio cubic verified',flush=True)
rs2=tri(u,s,v,l) # alternate association / reversed order
print('reversed orientation identities verified',flush=True)
# verify both conic constants for opposite s/v ordering
def axis(u,v,s,l):
 sv=P0(s,v);lu=P0(l,u)
 C1=D(P0(P0(l,sq(v)),sq(S0(u,v))),P0(P0(P0(P0(sq(u),u),S0(s,I)),sq(S0(u,I))),S0(sv,lu)))
 C2=D(P0(P0(l,S0(u,v)),S0(v,I)),P0(P0(P0(P0(u,v),S0(s,I)),sq(S0(u,I))),S0(sv,lu)))
 out=[]
 for c in [C1,C2]:
  z=M.sqrt(c);assert z is not None and sq(z)==c
  out.append(z)
 return out
roots=axis(u,v,s,l);roots2=axis(u,s,v,l);print('both orientation conic-square identities verified',flush=True)
# save square roots in E0 basis, with entries relative 1,t1,t2,t1*t2
def asc(v):return [S.Rational(c)for c in ([E.dom.zero]*(9-len(v.to_list()))+list(v.to_list()))[::-1]]
MB=S.Matrix.hstack(*(S.Matrix(asc(v))for v in base));mi=MB.inv()
def serialize(x):
 return [list(map(str,mi*S.Matrix(asc(f))))for f in [x[0][0],x[0][1],x[1][0],x[1][1]]]
(here/'axis_square_witnesses.json').write_text(json.dumps({'basis':'1,T1,T2,T1*T2 times b^i alpha^j, i,j=0..2','original':[serialize(z)for z in roots],'reversed':[serialize(z)for z in roots2]},indent=2)+'\n')
# Exact six-line action from every even permutation of the z roots.
# The A4 subgroup is characterized combinatorially by fixing the two
# star-code pentagon classes, as in v103.
from itertools import combinations,permutations
vertices=tuple(range(6));edges=list(combinations(vertices,2));idx={e:i for i,e in enumerate(edges)}
def bits(ee):return sum(1<<idx[tuple(sorted(e))]for e in ee)
star=[(1<<15)|bits([e for e in edges if i in e])for i in vertices]
code={0}
for m in star:code|={v^m for v in code}
def coset(m):return min(m^v for v in code)
def cyc(c):return bits(zip(c,c[1:]+c[:1]))
p1,p2=coset(cyc((0,1,2,3,4))),coset(cyc((0,1,3,4,2)))
def act(g,v):return (v&(1<<15))|bits([tuple(g[i]for i in e)for e in edges if v>>idx[e]&1])
H0=[g for g in permutations(vertices)if coset(act(g,p1))==p1 and coset(act(g,p2))==p2]
assert len(H0)==12
cols=[za,zb,zc,zd]
def chart(roots):
 a,b,c,d=roots
 u=S0(I,P0(a,b));l=D(u,sq(A(a,I)));v=P0(l,S0(I,P0(a,c)));s=P0(l,S0(I,P0(a,d)))
 return u,v,s,l
def det(a,b,c):
 return A(S0(P0(a[0],S0(P0(b[1],c[2]),P0(b[2],c[1]))),P0(a[1],S0(P0(b[0],c[2]),P0(b[2],c[0])))),P0(a[2],S0(P0(b[0],c[1]),P0(b[1],c[0]))))
zero=M.zero
L=[(I,zero,zero),(zero,I,zero),(zero,zero,I),(I,I,I),(I,u,v),(I,s,l)]
def normalize(g):
 a,b,c=[L[i]for i in g[:3]]
 def co(x):return (det(x,b,c),det(a,x,c),det(a,b,x))
 d,e,f=[co(L[i])for i in g[3:]]
 return (D(P0(e[1],d[0]),P0(e[0],d[1])),D(P0(e[2],d[0]),P0(e[0],d[2])),D(P0(f[1],d[0]),P0(f[0],d[1])),D(P0(f[2],d[0]),P0(f[0],d[2])))
chartL=[(g,normalize(g))for g in H0]
def parity(g):return sum(g[i]>g[j]for i in range(len(g))for j in range(i+1,len(g)))%2
correspond=[]
for gp in permutations(range(4)):
 if parity(gp):continue
 vals=chart([cols[i]for i in gp])
 hit=[g for g,val in chartL if vals==val]
 assert len(hit)==1
 correspond.append({'root_perm':list(gp),'line_perm':list(hit[0])})
print('all 12 even root permutations act through pointwise-pentagon A4, exact',flush=True)
(here/'exact_line_permutations.json').write_text(json.dumps(correspond,indent=2)+'\n')
