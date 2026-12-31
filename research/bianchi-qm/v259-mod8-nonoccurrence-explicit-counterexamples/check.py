from fractions import Fraction
import math
# Explicit cubic and Frobenius calculation.
A=-39;B=-94;D=-4*A**3-27*B**2
assert D==-1296
assert all(x**3+A*x+B for x in [1,-1,2,-2,47,-47,94,-94])
p=41
roots=[x for x in range(p) if (x**3+A*x+B)%p==0]
assert roots==[2,5,34] and D%p
assert pow(2,(p-1)//2,p)==pow(-5%p,(p-1)//2,p)==1
# finite compatible characters of cyclotomic image after adjoining sqrt2
for m in range(4,13):
 n=2**m; nn=2*n;order=2**(m-2)
 seen=set()
 for j in range(order):
  for e in (0,1):
   g=((-1)**e*pow(9,j,nn))%nn; v=pow(3,j,n);sg=(-1)**e
   assert v*v*sg%n==g%n
   seen.add(g)
 assert len(seen)==order*2 and all(x%8 in (1,7) for x in seen)
 j=next(k for k in range(order) if pow(9,k,nn)==p%nn)
 assert pow(3,j,n)%8==3
print("PASS cubic irreducibility/discriminant, F41 splitting, cyclotomic sign and compatible character checks at levels 16 through 4096.")
# Any good elliptic curve with scalar Frobenius 3 on E[8] has trace=6 mod8;
# multiplication factorization forces degree multiple 64.
a=[k for k in range(-2*math.isqrt(p)-1,2*math.isqrt(p)+2) if k*k<=4*p and k%8==6]
degrees=[p-3*k+9 for k in a]
assert a==[-10,-2,6] and degrees==[80,56,32] and all(d%64 for d in degrees)
print("PASS local elliptic degree obstruction:",list(zip(a,degrees)))
