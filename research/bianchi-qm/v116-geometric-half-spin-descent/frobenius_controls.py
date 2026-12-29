"""Exact non-CM and distinctness controls from published v112/v114 full local factors."""
import sympy as s
# p=101 unique via v114; 137 and 199 direct v112 exact local factors.
controls=[(101,121,4040),(137,-256,32606),(199,-40,-56118)]
x=s.symbols('x')
for p,t,e2 in controls:
 r=s.Poly(x*x-(s.Rational(e2,p)+2*p)*x+t*t,x)
 roots=[]
 for z,m in s.roots(r).items():
  assert z.is_Integer and s.sqrt(z).is_Integer
  roots.extend([int(z)]*m)
 roots.sort();assert len(roots)==2 and roots[0]*roots[1]==t*t
 ds=[]
 for z in roots:
  assert z%p!=0 and 0<z<=4*p
  d=z-4*p
  sf=-s.prod(q for q,e in s.factorint(-d).items()if e%2)
  ds.append(int(sf))
 print(p,t,e2,'squared traces',roots,'ordinary Frobenius fields squareclasses',ds)
 if p==101:assert roots==[121,121] and ds==[-283,-283]
 if p==137:assert roots==[256,256] and ds==[-73,-73]
 if p==199:assert roots==[16,100]
print('non-CM ordinary fields incompatible; two factors cannot be potentially isomorphic modulo quadratic twist')
