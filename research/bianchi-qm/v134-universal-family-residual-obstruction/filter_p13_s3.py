import sympy as S
from math import gcd
p=13;t=11;T2=t*t;T3=t**3-3*p*p*t
orders=[1,2,3,4,5,6,8,10,12]
def c(n,k):return int(sum(e*S.mobius(n//e)for e in S.divisors(gcd(n,k))))
profiles=set()
def gen(i,m,s):
 if m==0:profiles.add(s);return
 for j in range(i,len(orders)):
  n=orders[j];u=int(S.totient(n))
  if u<=m:gen(j,m-u,tuple(s[k-1]+c(n,k)for k in (1,2,3)))
gen(0,4,(0,0,0))
allowed={(q*t+p*a,T2+p*p*b,q*T3+p**3*c)for q in (-1,1)for a,b,c in profiles}
a=[];n=0
for line in open('local_p13_s3_counts.txt'):
 r=list(map(int,line.split())); n+=1
 if tuple(r[-3:]) in allowed:a.append(r)
print('signed target traces',t,T2,T3)
print('S3 tested',n,'survivors',len(a))
for r in a:print(*r)
with open('local_p13_s3_survivors.txt','w')as f:
 for r in a:print(*r,file=f)
