"""Certified upper images of P/Q given rational cube-root trace; recurse on P1(Q_p) cylinders."""
from itertools import product
from sympy import primerange, factorint
from collections import Counter
def v(n,p):
 if not n:return 10000
 i=0
 while n%p==0:i+=1;n//=p
 return i
def evaluate(b,d):
 return b*b+2*b*d+28*d*d,9*b*b-6*b*d+28*d*d,2*(3*b*b+2*b*d-24*d*d)
class Local:
 def __init__(self,p,m):
  self.p=p;self.k=2 if p==3 else 1;self.q=p**self.k;self.M=p**m;self.m=m
  units=[x for x in range(self.q) if x%p]; cubes={pow(x,3,self.q) for x in units}
  self.units={x:min(x*c%self.q for c in cubes) for x in units}
  self.traces={ (x**3-3*x)%self.M for x in range(self.M)}
 def cl(self,a,b=1):
  p=self.p;aa=v(a,p);bb=v(b,p);assert max(aa,bb)<10000
  return ((aa-bb)%3,self.units[(a//p**aa)*pow(b//p**bb,-1,self.q)%self.q])
 def upper(self):
  p,k,m=self.p,self.k,self.m;classes=set();seen=Counter();self.maxdepth=0
  def disc(t,n,inv):
   self.maxdepth=max(n,self.maxdepth);assert n<=35
   P,Q,r=evaluate(1,t) if inv else evaluate(t,1)
   A,B,C=[v(y,p) for y in (P,Q,r)]
   # vanishing to n is all the disk certifies, irrespective of representative!
   aa,bb,cc=[min(y,n) for y in (A,B,C)]
   # S = r^2/(PQ)-2. At a sufficiently strong pole, S cube implies [PQ]=[r²];
   # after selecting whichever of P,Q avoids this root we get the forced class of P/Q.
   if n>=C+k and aa+bb>=2*C+k and aa+bb>2*C:
    if n>=B+k: classes.add(self.cl(r*r,Q*Q));seen['branch']+=1;return
    if n>=A+k: classes.add(self.cl(P*P,r*r));seen['branch']+=1;return
   if n>=A+k and n>=B+k:
    cl=self.cl(P,Q)
    if n>=C+k and 2*C<A+B:
     N=r*r-2*P*Q
     if self.cl(N,P*Q)==self.cl(1):classes.add(cl)
     seen['pole']+=1;return
    if cl in classes:seen['already']+=1;return
    # S integral throughout disk; sufficient precision from numerator/denominator data.
    if 2*cc>=A+B and n>=max(A,B)+m and n+cc>=A+B+m:
     den=P*Q//p**(A+B)
     y=(r*r//p**(A+B)*pow(den,-1,self.M)-2)%self.M
     if y in self.traces:classes.add(cl)
     seen['regular']+=1;return
   for j in range(p):disc(t+j*p**n,n+1,inv)
  for a in range(p):disc(a,1,False)
  disc(0,1,True)
  print(p,'trace precision',m,'maxdepth',self.maxdepth,'upper',sorted(classes),'visits',sorted(seen.items()))
  return classes
