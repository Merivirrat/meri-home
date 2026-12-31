from fractions import Fraction as F
from math import factorial as fac, comb
from sympy import symbols,discriminant,factorint
def ub(a,b,r):
 m=len(a)-1;n=len(b)-1
 c=[F(0) for _ in range(m+n-2*r+1)]
 def fall(i,k):return fac(i)//fac(i-k) if i>=k else 0
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   s=i+j-r
   if 0<=s<len(c):
    c[s]+=x*y*sum((-1)**k*comb(r,k)*fall(i,r-k)*fall(m-i,k)*fall(j,k)*fall(n-j,r-k) for k in range(r+1))
 return [x*F(fac(m-r)*fac(n-r),fac(m)*fac(n)) for x in c]
f=[-27,0,0,286,0,0,-243];i=ub(f,f,4);j=ub(i,i,2);u=ub(f,i,4);v=ub(i,u,2);w=ub(i,v,2)
a,b,c,d=ub(f,f,6)[0],ub(i,i,4)[0],ub(i,j,4)[0],ub(w,u,2)[0]
I2,I4,I6,I10=-120*a,-720*a*a+6750*b,8640*a**3-108000*a*b+202500*c, -62208*a**5+972000*a**3*b+1620000*a*a*c-3037500*a*b*b-6075000*b*c-4556250*d
x=symbols('x');disc=int(discriminant(sum(v*x**i for i,v in enumerate(f)),x)); assert I10==disc
absinv=[I2**5/I10,I2**3*I4/I10,I2**2*I6/I10]
print("I2 I4 I6 I10",*[int(v) for v in [I2,I4,I6,I10]])
print("Clebsch absolute (non-Igusa-J normalized)",*[str(v) for v in absinv])
print("denominator first invariant",factorint(absinv[0].denominator),"217^3=",217**3)
assert absinv[0].denominator%(217**3)==0 and int(I2)%7 and int(I2)%31
