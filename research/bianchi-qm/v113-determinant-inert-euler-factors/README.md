# v113 — Determinant of the explicit six-line candidate; 82 additional complete local factors

30 December 2026. Builds on v112's explicit characteristic-zero model
over F0=Q(b), b³+172b−516=0, with twist −43; known v36 QM6 target.
The new determinant computation is exact, with an independent native
GPT-6.2 Astra Ultra derivation and a symbolic replay. It upgrades the
first-trace comparisons at inert-K degree-one primes to complete
Euler-factor comparisons without counting over F_(p²).
No global compatible-system identification is asserted.

## 1. Universal determinant of a double plane branched on six lines

Take the coefficient space U of six ordered homogeneous linear forms
in three variables, with all twenty triple determinants inverted.
Resolve the fifteen pairwise nodes in the double plane. This is a
smooth proper family over U in characteristic zero. Its Tate-normalized
H² has an orthogonal pairing; its determinant is a quadratic étale
character. The Kummer sequence, Pic(U)=0 (a localized polynomial UFD)
and units in that localization show that the character is represented
by a rational square class times a product of selected triple minors.

At a generic point of a triple-concurrency divisor, the local double
cover is w²=xy(x+y−t) times an analytic unit. Absorb the unit by an
analytic square root. Blow up the moving node x=y=w=0; in the chart
y=xv, w=xu the strict transform is u²=v(x(1+v)−t).
At t=0 the remaining singularity at x=u=0,v=−1 is an ordinary double
point, smoothed transversely by t (the other moving nodes occur
separately in the v=0 chart and the companion chart and are resolved
there). Picard–Lefschetz gives a reflection in the single extra
vanishing cycle, hence determinant −1. Thus every triple minor
occurs to an odd power.

The rational constant is calibrated on six tangent lines
P−e_i S+e_i²T with distinct rational e_i. The branch-product equation
is exactly the Kummer double plane of the Jacobian of
y²=∏(x−e_i): on Sym² of the genus-two curve, P=x1*x2,S=x1+x2,
and z=y1*y2, so z²=∏(P−e_i S+e_i²).
Using a rational Weierstrass point as origin, simultaneous
hyperelliptic involution is [-1] on the Jacobian.
All sixteen exceptional classes of the Kummer resolution are
rational. H² of the abelian surface is ∧²H¹, whose Tate-normalized
determinant is +1 (symplectic similitudes). The product of the triple
minors is a Vandermonde product in which each pair difference has
exponent four. It is a square. Therefore the universal constant is
1: the determinant of H²(1) equals the square class of the product
of the twenty minors, over any field where the lines are ordered.
This proof uses ordinary Picard–Lefschetz and Kummer theory.

## 2. Evaluating the square class for v112

In the opposite-node triangle chart the ordered forms can be
written Y−aZ,Y−b1 Z,Z−cX,Z−dX,X−eY,X−fY.
The exact product of twenty triple determinants is
    a b1 c d e f (a−b1)^4(c−d)^4(e−f)^4
    × ∏_{i in {a,b1}, j in {c,d}, k in {e,f}} (i j k−1).
The six slope product is N(beta)^2 N(1−r)=1/4.
The remaining product, using the cubic for r in v112, equals
    −113 b²/128 +183 b/64−243/256
    = −19 ((3b²−452b+1275)/2128)².
Verified by determinant.py in Q[b]/(b³+172b−516).
Rescaling any branch line changes ten minors, and a projective
basis change modifies twenty determinants, so neither affects the
square class. A quadratic scalar twist acts on the anti-invariant
rank-six part by its character; the rank is even, so the determinant
is unchanged. Equivalently, on the ordered cover the same determinant
class applies (scaling one line is harmless).

Over the ordered splitting field M0 the determinant is chi_(−19).
Since M0/F0 is A4, a quadratic discrepancy trivial on G_M0 must
be trivial on G_F0: A4 has no quotient C2.
The basic NS lattice has trivial determinant: the hyperplane class
is fixed and any permutation of six lines acts with even sign on
the fifteen pair nodes (a transposition swaps four pairs).
Both additional axes are fixed over F0, by the explicit conic
square witnesses and A4 descent in v112. The exact geometric
Picard rank is 18 by v112. Hence
    det T_X(1) = chi_(−19) over F0.
In particular the normalized determinant is +1 over F=K F0.

## 3. Inert-prime consequence and complete tests

For each good F0-prime of residue size q inert in K/F0, let t be the
trace on the rank-four transcendental part of H² (weight two).
Self-duality gives the characteristic polynomial
    P(T)=T⁴−t T³+e2 T²+q² t T−q⁴.
Indeed det = −q⁴ and the eigenvalue multiset is stable under
lambda -> q²/lambda. This forces e2=0 and
    P(T)=(T²−q²)(T²−t T+q²).
The target Asai+ likewise has determinant chi_K, and its trace
at these inert primes equals the trace of the original two-dimensional
rank-two system on squared Frobenius, computed as half the H¹
trace of the known QM genus-two model.

For degree-one F0 primes compute the character sum on the projective
plane and subtract 2p: on the resolved double cover the fifteen
node corrections cancel the permutation part of NS, and the two
extra axes contribute exactly 2p (v112). Multiply by the quadratic
character of −43. The target count uses F_(p²) with w²=−19.
At **82** degree-one places inert in K with rational p<1000
and outside the bad set {2,3,5,7,19,43}, the exact traces and
therefore the entire Euler factors agree, with zero mismatches.
See inert_prime_scan.py and the complete log. Independent direct
higher-field calculations at p=13,41,59 also verify higher power
traces; at p=97,107,113,127 the squared traces were checked.
For example at p=13,b=12 (twist square) P(T) is
    (T−13)(T+13)(T²−11T+169).

The computations at split-K primes in v112 and the 82 inert places
here supply stringent exact checks. **They do not, by themselves,
prove the equality of compatible systems globally.** In particular
this is a candidate realization of the previously constructed QM6
target, not a theorem on arbitrary Bianchi forms or a claim of
worldwide priority.

## 4. Next obstruction: oriented adjoint factors

A possible finite comparison is to work over the cubic resolvent
field E0=F0(alpha), restrict to the cyclic-quartic residual
half-spin field at 3, and compare individual rank-three adjoint
systems rather than the rank-four Asai carrier. The discriminant
lattice at 3, the two fixed axes, and the local quaternion order
give substantial restrictions; but unordered adjoint traces
obtained from rank-four point counts alone do not label the
two factors. A consistent global orientation and oriented
crystalline Frobenius computation, plus an actual finite class-field
test, remain necessary. No such finite certificate is claimed here.
