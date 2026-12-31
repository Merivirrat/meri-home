from sympy import primitive_root
from itertools import product
def v(n,p):
 if not n:return 10000
 i=0
 while n%p==0:i+=1;n//=p
 return i
def evaluate(b,d):
 return b*b+2*b*d+28*d*d,9*b*b-6*b*d+28*d*d,2*(3*b*b+2*b*d-24*d*d)
class Split:
 def __init__(self,p):
  self.p=p; s=next(a for a in range(p) if (a*a+3)%p==0);m=p
  for _ in range(16):
   s+=(-((s*s+3)//m)*pow(2*s,-1,p)%p)*m;m*=p
  self.s=s;self.w=(1+s)*pow(2,-1,p**17)%(p**17)
  g=int(primitive_root(p));self.dlog={pow(g,i,p):i%3 for i in range(p-1)}
 def cl(self,a,b=1):
  p=self.p;aa,bb=v(a,p),v(b,p);assert max(aa,bb)<17
  return ((aa-bb)%3)*3+(self.dlog[a//p**aa%p]-self.dlog[b//p**bb%p])%3
 def sub(self,x,y):return ((x//3-y//3)%3)*3+(x-y)%3
 def add(self,x,y):return ((x//3+y//3)%3)*3+(x+y)%3
 def times(self,x,i):return i*(x//3)%3*3+(i*x)%3
def factors(p):
 T=Split(p)
 for a,b in product(range(-10,11),repeat=2):
  if a*a+a*b+b*b==p and (a+b*T.w)%p==0:return a,b
 raise Exception('no prime found')
gen={p:factors(p) for p in (7,31)}
def evalvars(p,G):
 a,b=gen[p];root=G.w
 return G.cl(a+b*root,a+b*(1-root))
