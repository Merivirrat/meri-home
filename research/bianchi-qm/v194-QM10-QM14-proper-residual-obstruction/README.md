# v194 — QM10 and QM14 proper residual image excludes geometrically genuine marked points

In the nonspecial standard maximal-order marked QM10 and QM14 families under the full mod-2 arithmetic cover hypotheses from v145/v146, every non-CM surface over an imaginary quadratic field whose full residual image is a proper subgroup of A4 is geometrically isogenous to its quadratic conjugate. The C3/trivial fixed-root cases were already handled by v177/v178; here we supply the V4-and-subgroup cases. This is a statement on the specified marked component, not yet an arbitrary polarization or a direct automorphic obstruction. In contrast v186/v188 give actual geometrically genuine QM6 V4 examples. 

## D=10

A residual subgroup contained in V4 gives a K-point of the three-partition (residual C3) curve of v145, the known Hill–Lawson genus-two curve
```
W²=−2(u²+1)(u²+2u+5)(u²−2u+5),
t=(u²+3)^3/(u²−1)^2.
```
Its two elliptic factors via u² and 1/u² have models [0,−14,0,124,−200] and [0,−62,0,700,−5000]. These follow by transforming the cubic equations from the even sextic; the two pullbacks span different differentials, and the classical degree-four (2,2)-isogeny gives the Jacobian decomposition. PARI descent certifies both ranks zero and torsion C6,C2 respectively. Good-reduction orders at 3,7,11 are 36,36,144; the 2-primary subgroup has order at most 4, and the three distinct quadratic branch pairs provide C2². The degree-four isogeny gives odd torsion exactly C3. Therefore |J(Q)|=12.

The attached exact GP certificates enumerate eleven noncanonical effective rational degree-two divisors:
- U equal to each quadratic branch factor, V=0 (three);
- U=u²+3,V=±8; U=u²+11,V=±40 (four);
- U=u²−4u/3+5/3,V=±(80−40u)/9; U=u²+4u/3+5/3,V=±(80+40u)/9 (four).

All have V²−F divisible by U, are distinct, and none is a hyperelliptic fiber. Uniqueness of the effective divisor in a noncanonical degree-two class on a genus-two curve and |Pic²(Q)|=12 prove completeness, not merely an enumeration in a coefficient box. Their t-values are 2,0,−32/9; the canonical pencil gives rational u and hence rational t. At infinity the base parameter is rational as well. Thus t is rational for every such quadratic point. The level-two quartic for the exceptional nonspecial t=−32/9 has rational polynomial X⁴−17X³+14X²−8X+1 (group D8, splitting discriminant squareclass −11) as an additional control. At rational u, the cubic partition resolvent splits already over Q by v145, so the quartic has group contained in V4 over Q.

## D=14

The constant C3 quotient of the full-level A4-cover is the genus-one curve from v146,
```
Y²=−4s⁴−11s²−8,
Z=1/(1+s²), t=(Z+1)²(Z−1)/(4Z), j14=s(s²+2)/(2(s²+1))
```
(up to the selected sign of j14). The arithmetic deck C3 acts freely since the marked-cover inertia of order two vanishes in this quotient, so on the genus-one curve it consists of translations by rational 3-torsion of its Jacobian. The Jacobian is [1,0,1,−11,12], conductor 14, with rank 0 and torsion C6, confirmed by exact descent.

A trace degree-two divisor of a K-point has a rational class H+T, T in C6, where H is the hyperelliptic fiber class. Translating by a deck element shifts T by twice a rational 3-torsion element. Because the translations preserve the marked parameter, we may choose a translate whose trace class is either H or H+T2. The nonzero rational 2-torsion translation is (s,Y)→(−s,−Y), fixed-point-free on the smooth projective model (also at infinity); combined with the hyperelliptic reflection it gives the reflection (s,Y)→(−s,Y) whose fibers are in H+T2. In class H, the coordinate s is rational. In class H+T2, conjugation gives s^c=−s and Y^c=Y. For finite s, this requires s² real rational and Y rational, but −4(s²)²−11s²−8 is negative for every real s² (quadratic discriminant −7), impossible. Infinity maps to a rational parameter. So j14, and hence t, is rational on the original marked point as the C3 translations preserve the map. The identity for t=−j14² and the discriminant of the other two partition roots is checked in identities.py. 

The geometric consequence in both cases uses the marked full Atkin–Lehner quotient: rational star parameter identifies the conjugate points up to a normalizer involution and the associated geometric isogeny. Thus geometrically genuine non-CM QM10/QM14 points in these standard families must have **full A4 residual image** (every proper subgroup of A4 is contained in a conjugate of C3 or V4). This is a geometric restriction, not a claim of direct Galois-to-geometry occurrence.

## D82 primary corrected-model check

Padurariu–Schembri [Rational points on Atkin–Lehner quotients of geometrically hyperelliptic Shimura curves, footnote 3, p.14](https://arxiv.org/pdf/2212.04553) notes a typo in the Guo–Yang model. The corrected model in their [database](https://api.github.com/repos/ciaran-schembri/Shimura/git/blobs/d8cca24994dba43cb394ccfb347f035ef50ae8b6) has quartic 16u⁴−32u³+1032u²+1576u+1549 and quadratic −3u²−6 (pinned blob d8cca24994dba43cb394ccfb347f035ef50ae8b6). The v193 equation is precisely equivalent by s=(−2u−5)/(2u−7), x_old=8 x_DB/(2u−7), y_old=2 y_DB/(2u−7)². Both exact polynomial identities are independently replayed. Thus the corrected primary equations do not leave any gap in the 24/24 result. No worldwide priority claim for either result.
