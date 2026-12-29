"""Direct independent norm-character sum in a quadratic tower and pure cubic."""
import numpy as np,sympy as S,json,pathlib,itertools,math
D=json.loads((pathlib.Path(__file__).resolve().parent/'pic14.json').read_text())
p=7
x,y,z,u,v,t=S.symbols('x y z u v t')
C=y*z-x*x
co=D['control']['D'];Q=co[0]*x*x+co[1]*x*y+co[2]*x*z+co[3]*y*y+co[4]*y*z+co[5]*z*z
L=D['control']['lines']
# exact mod7 nonvanishing, conics and intersections
MC=S.hessian(C,(x,y,z))/2;MQ=S.hessian(Q,(x,y,z))/2
def mod(a): num,den=S.fraction(a);return int(num)*pow(int(den)%p,-1,p)%p
assert mod(MC.det())and mod(MQ.det())
quartic=S.Poly(Q.subs({x:u,y:u*u,z:1},simultaneous=True),u,modulus=p)
assert quartic.degree()==4 and S.gcd(quartic,quartic.diff()).degree()==0
dd=[mod((S.Matrix(l).T*M.adjugate()*S.Matrix(l))[0])for M in (MC,MQ)for l in L];assert all(dd)
rs=[int(S.resultant(quartic,S.Poly(l[1]*u*u+l[0]*u+l[2],u,modulus=p)))%p for l in L];assert all(rs)
P=S.Matrix(L[0]).cross(S.Matrix(L[1]));vals=[int(F.subs(dict(zip((x,y,z),P)),simultaneous=True))%p for F in (C,Q)];assert all(vals)
print('mod7 regularity',mod(MC.det()),mod(MQ.det()),quartic.as_expr(),dd,rs,vals)
χ=np.array([int(S.legendre_symbol(a,p))for a in range(p)],dtype=np.int8)
# f2: i²=-1; f3: θ³=2; f4: j²=2+i above f2.
assert χ[6]==-1 and χ[5]==-1 and all(a**3%7!=2 for a in range(7))
class FF:
 def __init__(self,f):self.f=f;self.q=p**f
 def elt(self,a):
  if isinstance(a,tuple):return a
  return tuple((a%p if i==0 else 0) for i in range(self.f))
 def add(self,a,b):
  a,b=self.elt(a),self.elt(b);return tuple((v+w)%p for v,w in zip(a,b))
 def sc(self,a,n):
  return tuple(v*n%p for v in self.elt(a))
 @staticmethod
 def m2(a,b):
  x,y=a;u,v=b
  return ((x*u-y*v)%p,(x*v+y*u)%p)
 @staticmethod
 def a2(a,b):return tuple((x+y)%p for x,y in zip(a,b))
 def mul(self,a,b):
  a,b=self.elt(a),self.elt(b)
  if self.f==1:return(a[0]*b[0]%p,)
  if self.f==2:return self.m2(a,b)
  if self.f==3:
   x,y,z=a;u,v,w=b
   return((x*u+2*(y*w+z*v))%p,(x*v+y*u+2*z*w)%p,(x*w+y*v+z*u)%p)
  A,B=a[:2],a[2:];C,D=b[:2],b[2:]
  return self.a2(self.m2(A,C),self.m2(self.m2(B,D),(2,1)))+self.a2(self.m2(A,D),self.m2(B,C))
 def norm(self,a):
  if self.f==1:return a[0]%p
  if self.f==2:return(a[0]**2+a[1]**2)%p
  if self.f==3:
   x,y,z=a;return(x**3+2*y**3+4*z**3-6*x*y*z)%p
  A,B=a[:2],a[2:];C=self.a2(self.m2(A,A),self.m2(self.m2(B,B),(-2,-1)))
  return(C[0]**2+C[1]**2)%p
 def char(self,a):return χ[self.norm(a)]
 def count(self):
  el=tuple(np.array([(v//p**j)%p for v in range(self.q)],dtype=np.int64)for j in range(self.f))
  def eval(x,y,z):
   x2,y2,z2=self.mul(x,x),self.mul(y,y),self.mul(z,z)
   xy,xz,yz=self.mul(x,y),self.mul(x,z),self.mul(y,z)
   cv=self.add(yz,self.sc(x2,-1))
   dv=self.elt(0)
   for a,b in zip(co,[x2,xy,xz,y2,yz,z2]):dv=self.add(dv,self.sc(b,a))
   out=self.char(cv)*self.char(dv)
   for a,b,c in L:
    lv=self.add(self.add(self.sc(x,a),self.sc(y,b)),self.sc(z,c))
    out=out*self.char(lv)
   return out
  affine=0
  for k in range(0,self.q,32):
   X=tuple(v[k:k+32,None]for v in el);Y=tuple(v[None,:]for v in el)
   affine+=int(np.sum(eval(X,Y,1)))
  infinity=int(np.sum(eval(1,el,0)))+int(eval(0,1,0))
  return affine,infinity
tr=[]
for f in (1,2,3,4):
 F=FF(f);c=F.count();tr.append(sum(c));print('f',f,'affine/infinity',c,'S',tr[-1],flush=True)
assert tr==D['traces']
# first four coefficients Newton, use orthogonal determinant sign e4!=0
e=[1]
for k in range(1,5):
 a=sum((-1)**(i-1)*e[k-i]*tr[i-1]for i in range(1,k+1));assert a%k==0;e.append(a//k)
assert e[4]!=0;det=1
for k in range(5,9):e.append(det*p**(2*k-8)*e[8-k])
X=S.symbols('X');P=S.Poly(sum((-1)**i*e[i]*X**(8-i)for i in range(9)),X,domain=S.QQ)
assert P.as_expr()==S.sympify(D['polynomial'])
N=S.Poly(P.as_expr().subs(X,p*X)/p**8,X,domain=S.QQ)
cyc=[n for n in range(1,100)if S.totient(n)<=8];bad=[n for n in cyc if S.gcd(N,S.Poly(S.cyclotomic_poly(n,X),X,domain=S.QQ)).degree()>0]
print('Euler polynomial',P.as_expr(),'normalized cyclotomic gcd orders',bad);assert not bad
