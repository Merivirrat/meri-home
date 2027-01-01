# Bounded quadratic and cubic divisor search, with exact divisor relations

For the direct Gaussian Klein control over K=Q(i), search 15,000
affine conics y=m x²+n x+c, m nonzero, all real and imaginary
parts of m,n,c in [-2,2]. Factor each exact intersection polynomial
over K. Among 18 irreducible quadratic or cubic factors (with
multiplicity one), there are only two geometrically distinct
quadratic divisors, both found earlier on the line y=x+1+i,
and two cubic divisors: the known R and an additional R'.
No additional Mordell–Weil rank direction is produced.

Let D,D' be the quadratic divisors of the line y=x+1+i with
x-polynomials d=x²−x−1−i and e=x²+2x+i, respectively.
Let R be the cubic on y=x² with polynomial
 r=5x³+(2+i)x+4(1+i),
and R' the cubic on y=1−x−x² with polynomial
 r'=x³−3x²−(5i+4)x−2i−3.
Both conics have intersection multiplicity two at P0=[0:1:0]
(coordinate y=1, z=−3x²/2+O(x³)), and exact affine factorization
(with P1=[−1:1:1] coming from x+1) gives

  2P0 + P1 + D + R ~ 2H,
  2P0 + P1 + D' + R' ~ 2H,
  D + D' ~ H.

Here H is a plane hyperplane divisor. The flex relationship already
proved in the Gaussian rank package is 2G0=3(H−4P0),
where G0=R−3P0 and G1=P1−P0. Consequently

  D−2P0 = G0/3−G1   in J(K)⊗Q,
  D'−2P0 = G0/3+G1,
  R'−3P0 = G0−2G1.

These exact relations explain the observed mod13 log coordinates
(9,12) for D−2P0, and (1,11) for R'−3P0, at each split
13-adic place. The tangent residual quadratic of the line
y=(1−x)/2 has H−2P1−2P0=(2/3)G0−2G1, likewise explaining
coordinates (5,11). The first relation also gives explicit rational
3-division of G0: D−2P0+G1 is a class whose triple equals G0
because J(K) is torsion-free. These are useful generator changes or
checks, not independent extra classes. The bounded conic enumeration
says nothing about higher-height conics, nonparabolic conics, or
other divisor degrees. Relations.gp verifies all factorizations
and the orders at P0 exactly; degree3.py verifies the finite formal
log comparison.
