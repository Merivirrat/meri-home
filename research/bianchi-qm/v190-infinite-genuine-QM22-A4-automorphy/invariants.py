from math import factorial as F,comb
cases=[(29,7,[1,5,24,27,1,5,12]),(29,5,[4,18,22,8,26,13,7]),(37,30,[10,35,21,17,7,2,18]),(41,5,[36,15,12,33,21,26,8]),(73,50,[47,6,49,40,18,7,13])]
def check(p,j,co):
 def fall(n,k):return F(n)//F(n-k) if n>=k else 0
 def ub(a,b,r):
  m,n=len(a)-1,len(b)-1;o=[0]*(m+n-2*r+1)
  for i in range(m+1):
   for j in range(n+1):
    s=i+j-r
    if 0<=s<len(o):
     c=sum((-1)**k*comb(r,k)*fall(i,r-k)*fall(m-i,k)*fall(j,k)*fall(n-j,r-k) for k in range(r+1))
     o[s]=(o[s]+c*a[i]*b[j])%p
  z=F(m-r)*F(n-r)*pow(F(m)*F(n),-1,p)%p
  return [k*z%p for k in o]
 f=co[::-1];i=ub(f,f,4);d=ub(i,i,2);u=ub(f,i,4);v=ub(i,u,2);z=ub(i,v,2)
 a,b,c,e=ub(f,f,6)[0],ub(i,i,4)[0],ub(i,d,4)[0],ub(z,u,2)[0]
 I2=-120*a%p;I4=(-720*a*a+6750*b)%p;I6=(8640*a**3-108000*a*b+202500*c)%p;I10=(-62208*a**5+972000*a**3*b+1620000*a*a*c-3037500*a*b*b-6075000*b*c-4556250*e)%p
 assert I2 and I10
 r4=I4*pow(I2,-2,p)%p;r6=I6*pow(I2,-3,p)%p;r10=I10*pow(I2,-5,p)%p
 s2=(j-1)**2*(9*j+64)%p;s3=(j-1)**2*(351*j*j-782*j+539)%p;s5=3**5*(j-1)**4*j*(j+1)**2%p;s6=3**5*(j-1)**4*(3*j**5+5*j**4+23*j**3+10*j*j+4*j+3)%p
 # i2/i1, i3/i1, 1/i1
 e4=2**9*3**5*s2*s6**3*pow(s5,-4,p)%p;e6=2**7*3**4*(4*s2*s6+s3*s5)*s6*s6*pow(s5,-4,p)%p;e1=2**13*3**5*pow(s6,5,p)*pow(s5,-6,p)%p
 expected=[e4*pow(e1,-1,p)%p,e6*pow(e1,-1,p)%p,pow(e1,-1,p)]
 print(p,j,[r4,r6,r10],expected);assert [r4,r6,r10]==expected
for c in cases:check(*c)
