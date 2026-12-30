from math import gcd
for p,i in [(13,5),(29,12),(29,17),(17,13)]:
 assert (i*i+1)%p==0
 t=(-13-6*i)%p;j=t**3%p;k=j*pow((1728-j)%p,-1,p)%p
 roots=p+1
 a=-sum(0 if (v:=(x**3+3*k*x+2*k)%p)==0 else 1 if pow(v,(p-1)//2,p)==1 else -1 for x in range(p))
 delta=a*a-4*p
 assert (4*(3*k)**3+27*(2*k)**2)%p!=0
 print(p,i,k,a,delta)
