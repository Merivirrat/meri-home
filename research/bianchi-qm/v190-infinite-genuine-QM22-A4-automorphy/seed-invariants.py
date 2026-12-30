import json
from math import factorial as F,comb
from sympy import QQ_I
Q=lambda x:QQ_I(x,0)
f=[QQ_I(a,b) for a,b in json.load(open("seed.json"))]
def fall(n,k):return F(n)//F(n-k) if n>=k else 0
def ub(a,b,r):
 m,n=len(a)-1,len(b)-1;o=[Q(0)]*(m+n-2*r+1)
 for i in range(m+1):
  for j in range(n+1):
   s=i+j-r
   if 0<=s<len(o):
    c=sum((-1)**k*comb(r,k)*fall(i,r-k)*fall(m-i,k)*fall(j,k)*fall(n-j,r-k) for k in range(r+1))
    o[s]+=c*a[i]*b[j]
 z=Q(F(m-r)*F(n-r))/Q(F(m)*F(n))
 return [k*z for k in o]
i=ub(f,f,4);d=ub(i,i,2);u=ub(f,i,4);v=ub(i,u,2);z=ub(i,v,2)
a,b,c,e=ub(f,f,6)[0],ub(i,i,4)[0],ub(i,d,4)[0],ub(z,u,2)[0]
I2=-120*a;I4=-720*a*a+6750*b;I6=8640*a**3-108000*a*b+202500*c;I10=-62208*a**5+972000*a**3*b+1620000*a*a*c-3037500*a*b*b-6075000*b*c-4556250*e
assert I2 and I10
j=QQ_I(-44,117)/128;s2=(j-1)**2*(9*j+64);s3=(j-1)**2*(351*j*j-782*j+539);s5=3**5*(j-1)**4*j*(j+1)**2;s6=3**5*(j-1)**4*(3*j**5+5*j**4+23*j**3+10*j*j+4*j+3)
expected=[2**13*3**5*s6**5/s5**6,2**9*3**5*s2*s6**3/s5**4,2**7*3**4*(4*s2*s6+s3*s5)*s6*s6/s5**4]
assert [I2**5/I10,I2**3*I4/I10,I2**2*I6/I10]==expected
print("global seed exact binary-transvectant invariants checked all three")
