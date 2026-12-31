# An explicit rational-point model for X: one degree-four map over Q(√217)

This gives an exact parameterization of X(Q), not a parameterization of all its points over Q by a rational variable. Let the sextic root cubes be α=(143+8√217)/243 and β=ᾱ, and F=Q(√217). Over the splitting field write a six-tuple of square roots projectively, with (1−r_i)U_i²=A−B r_i, so z=A/B. The intersection of the four resulting independent quadrics has geometric deck sign group of six coordinates modulo simultaneous sign, of order 32. Its invariant even-sign quotient is the given hyperelliptic curve (product of the square roots, normalized at P₀); the map to C is the normalized based [2]-cover, as is also seen from the 15 pair radicals. The rational free involution from the previous note is the sign flip on the three coordinates with r_i³=α: it is rational modulo the common sign because α and β are conjugate, and has odd parity so lifts the hyperelliptic involution. Thus on the quotient the three coordinates in each triple are projective separately. The two triple projections must give the same z.

Within a triple r³=α, write U=v0+v1r+v2r². This is ordinary Galois descent for the three evaluation coordinates, using the basis 1,r,r². The condition that (1−r)U² lie in the span of 1 and r is the smooth conic

    2v0(v2−v1)=αv2²−v1².

Its point (1:0:0) allows the complete parameterization, for (t:w)∈P¹(F),

    (v0:v1:v2)=(αw²−t² : 2t(w−t) : 2w(w−t)).

At t=w this gives the distinguished point since α≠1; at w=0 it gives (1:2:0). Write d0=v0²+2αv1v2, d1=2v0v1+αv2², d2=v1²+2v0v2=d1. The degree-four map to the base is

    Rα(t:w)=(d0−αd2 : d0−d1).

There are no common zeros, since the multiplication-by-(1−r) map on the split three-root algebra is invertible and a tuple of squared coordinates cannot all vanish. Over an algebraic closure the deck group is the 3-sign quotient by simultaneous sign, of order four, and exactly the three α-roots form the tame branch locus. The second conic is its conjugate, with the disjoint β-root branch locus. The double fibre product is smooth and geometrically connected: any common subextension of the two Galois covers would be unramified on P¹. Descent therefore gives a smooth bidegree-(4,4) model in the Weil restriction of the conic; its rational points are precisely t∈P¹(F) for which Rα(t)∈P¹(Q). This is equivalent to the genus-nine quotient construction over all projective charts.

For the subline t∈P¹(Q), cross-multiplication Rα=Rβ yields up to nonzero scalars
(t−1)²(243t⁶−729t⁵+729t⁴−286t³+81t²−81t+27).
The sextic is irreducible over Q; the leading coefficient is nonzero, so infinity is not a root. Exactly t=1 occurs on this subline. The full F-parameter set is not proved to consist only of 1.

For a finite reproducible search write t=(u+v s)/w, s=(1+√217)/2. x9form.py computes the primitive degree-eight plane equation of the affine equality, ignoring its boundary singularities. xscan.cpp checks all primitive (u,v,w) with |u|,|v|≤1400 and 1≤w≤1400 via projective reduction at eighteen primes and a 2431-modulus CRT. The sole survivor (1,0,1) is an exact equality. At w=0 on parameter P¹(F) one checks t=∞ directly. This finite search is NOT an unrestricted conclusion on X(Q). The search for additional degree-2 or degree-3 rational divisors on affine linear sections and on selected double-linear sections through 1 also did not produce another point, and is not exhaustive.

Inputs: quartic-map.gp for the rational subline; x9form.py produces plane.gp. x9-terms.txt contains the coefficient/exponent tuples of its homogeneous octic, obtainable by emitting the terms() of the f variable in that script. Compile xscan.cpp as standard C++17 and feed x9-terms.txt on stdin with height argument 1400.

Independent checking: symbolic coefficient regeneration returned 45 terms of total degree eight matching the recorded coefficient file exactly; recompilation and full same-box search gave exactly the recorded survivor. The projective residue chart (1:0:0), omitted from the loops, is never a zero modulo any of the 18 chosen primes because its leading homogeneous coefficient is −2916, coprime to each. The exact rational-subline GP factorization also replayed with empty stderr.
