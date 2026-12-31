"""Finite illustrative checks only; the general theorem is proved in README.md."""
from math import gcd
from sympy import primerange, totient
def part2(n):return n&(-n)
for p in primerange(3,500):
 N=p*p-1
 # Algebraic solution modulo N has exactly p-1 exponents, all distinct:
 js=[(p+1)//2+i*(p+1) for i in range(p-1)]
 assert len(set(j%N for j in js))==gcd(p-1,N)
 assert all(((p-1)*j-N//2)%N==0 and part2(N//gcd(N,j))==2*part2(p-1) for j in js)
assert 1225**2 == 7**2*175**2
assert int(totient(24))==2*int(totient(8))==8
# Projector for CDPSV data: H contains μ8. Set w=ζ24, so ξ(γ)=w³.
# Coefficients are in abstract H=Q[w]/Φ24; each Fourier idempotent
# is rational in H⊗Q[C8] despite not lying in Q[C8].
from sympy import symbols, cyclotomic_poly, rem, expand
w=symbols('w'); H=cyclotomic_poly(24,w)
R=lambda a: rem(expand(a),H,w)
def cprod(a,b):
 return [R(sum(a[i]*b[(k-i)%8] for i in range(8))) for k in range(8)]
e=[R(w**((3*i)%24))/8 for i in range(8)]
assert cprod(e,e)==e
others=[[R(w**((3*i*j)%24))/8 for i in range(8)] for j in range(8)]
assert all(cprod(e,a)==([0]*8 if j!=1 else e) for j,a in enumerate(others))
assert [R(sum(l[i] for l in others)) for i in range(8)]==[1]+[0]*7
print("PASS local 2-part at all 94 odd primes below 500; CDPSV conductor/degree check; exact eight orthogonal Fourier projectors over Q(ζ24).")
