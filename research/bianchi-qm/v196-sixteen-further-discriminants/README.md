# v196 — Sixteen further discriminants beyond the 24 hyperelliptic cases

This extends the geometric exclusion of v195 by five genus-one discriminants D=15,21,33,34,46 and eleven beyond the geometric hyperelliptic list D=210,330,390,462,510,546,570,690,714,930,966. All statements are about full marked level-one X_D and arbitrary imaginary quadratic fields, without height cutoffs. The genus-one models are published; the eleven genus-two quotient models are from Padurariu–Saia's primary 2025/26 preprint and its exact data files, whose determination theorem is explicitly an input. We independently checked the chosen records and all ranks, torsion and finite reductions, not the entirety of their model-determination machinery. Neither global priority nor unrestricted occurrence is claimed.

## 1. General rank-zero quotient criterion

Let X=X_D, W a subgroup of the full Atkin–Lehner group, Y=X/W of genus two, and suppose its hyperelliptic involution h is induced by an Atkin–Lehner involution modulo W. If the rational Jacobian J_Y(Q) is killed by 2, every non-CM quadratic point P of X has rational star image.

Indeed Q=image(P) in Y is rational or quadratic. In the first case the conclusion is immediate. In the second let E=Q+Q^c be the effective rational degree-two divisor and H the hyperelliptic fiber class. Since [E−H] is rational and killed by 2, h(E) has the same class (h acts by −1 on J, and h fixes H). If [E]=H, the divisor is a hyperelliptic fiber. Otherwise Riemann–Roch makes it the unique effective divisor of its class, hence h(E)=E. Thus h either exchanges Q,Q^c or fixes both. Exchange implies equal star images; if fixed, a lift P is fixed by an element of the nontrivial coset hW, hence by a nonidentity Atkin–Lehner involution, forcing CM. No finite-height restriction is involved.

This applies in particular to an even sextic Y:y²=a x⁶+b x⁴+c x²+d whose two distinct bielliptic involutions are induced by Atkin–Lehner involutions: their product is h. The standard degree-four (2,2)-isogeny between its Jacobian and the product of elliptic quotient curves
```
E1: y²=x³+b x²+ac x+a²d
E2: y²=x³+c x²+db x+d²a
```
implies rank zero and absence of odd rational torsion when both elliptic curves have rank zero and 2-primary torsion. It is enough to exhibit a *single odd good reduction* with 2-primary subgroup of exponent at most 2, by prime-to-p torsion injection. **The factor degrees below are over F_p, not over Q.** If all roots split the rational finite 2-torsion has order 16; if three F_p-stable disjoint pairs exist (including two singleton factors paired), they provide a subgroup C2². Equal valuation of the full group and this 2-torsion order certifies the exponent condition without enumerating global points.

## 2. Eleven exact records

The input [Padurariu–Saia, Shimura curve Atkin–Lehner quotients of genus at most two, Theorem 8.3](https://arxiv.org/abs/2509.25368) identifies the models and bielliptic quotients. Pinned source data are [determined genus-two models](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/bd98b1d2ff560e281e536ba937ab814860c1ba66) and [two Atkin–Lehner elliptic quotients](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/776923a15d8e994316669b468eccc53511a6ee97). We checked the individual rows of both files. The table lists W by generating divisors, the quadruple (a,b,c,d) of the confirmed model, the good p, the exact order J(F_p), and a lower bound for J(F_p)[2].

| D | generators W | (a,b,c,d) | p | #J | 2-torsion lower bound |
|---:|---|---|---:|---:|---:|
|210|3,7|(675,−19566,−65061,−864)/7|31|1296|16|
|330|15,66|(−52800,−27207,−1674,33)|23|560|16|
|390|30,39|(−243,−6894,−23715,−108)/13|7|60|4|
|462|3,14|(−99,−9090,−93195,−254016)|5|36|4|
|510|15,51|(−2187,−38538,−168579,−1944)/25|7|60|4|
|546|14,78|(−36,225,−198,−567)|5|35|1|
|570|15,19|(−13718,16023,−5532,475)|7|60|4|
|690|6,23|(16875,−54153,56961,−19683)/4|11|140|4|
|714|6,238|(56448,−16155,1206,−27)|5|25|1|
|930|6,310|(−162,−333,−1008,−225)|7|55|1|
|966|7,46|(−243,558,2853,−7056)|5|15|1|

In each row both elliptic factors have exact rank zero as certified by PARI ellrank's equal lower/upper bounds. Their torsion subgroups are respectively C2² for both D210,D330; C2 for both D390,D462,D510,D570,D690; trivial for both D546,D714,D930,D966. The attached independent GP script checks the equations, finite nonsingularity, exact point-group orders, finite-field factor degrees, and torsion. For each row the lower bound in the last column is exactly the full finite 2-primary order; thus all eleven rational Jacobians are killed by 2, four even trivial. Consequently all eleven discriminants satisfy the non-CM rational-star criterion. This is stronger than merely proving the existence of infinitely many quadratic points or giving a list of examples.

## 3. Four genus-one discriminants

For [González–Rotger, Non-elliptic Shimura curves of genus one, Theorem 3.4/Table 1](https://arxiv.org/pdf/math/0612732#page=8), the equations and AL involutions are known over Q. In all four cases w_D is the hyperelliptic reflection I:(x,y)↦(x,−y); the second AL reflection is (−x,y) except D34, where it is (−1/x,−y/x²).
```
D21: −7x⁴+94x²−343
D33: −3x⁴−10x²−243
D34: −3x⁴+26x³−53x²−26x−3
D46: −x⁴+45x²−512
```
The exact Jacobian rank and torsion computations in genus1.gp use the standard binary quartic invariants and the resulting elliptic minimal models. For D34 and D46 J(Q)=C2. Pic²(Q) has two classes since it has the degree-two fiber class H; the two distinct AL reflections supply these two classes, since their product is the unique nontrivial rational 2-torsion translation. Consequently every quadratic point belongs to an AL fiber.

For D21 and D33 J(Q)=C2². With m=7 and 9 respectively the following are three distinct fixed-point-free involutions, hence nontrivial rational 2-torsion translations:
```
T1:(x,y)↦(−x,−y)
T2:(x,y)↦(m/x,−m y/x²)
T3:(x,y)↦(−m/x,m y/x²).
```
Their definitions and fixed-point-free property follow from the even quartics (the only candidate fixed x-coordinates give nonzero y, and 0/infinity exchange for T2,T3). They exhaust J(Q) with the identity. Pic² classes correspond to the four reflections I,IT1,IT2,IT3. I and IT1 are AL. In the other two classes, conjugation on the x-coordinate would require x^c=m/x or −m/x. The negative norm is impossible for nonzero x in an imaginary quadratic field. If x^c=m/x, U=x+x^c and V=y/x are rational, and the curve equation gives
```
D21: V²+7U²=192
D33: V²+3U²=44.
```
These are norm equations for Q(sqrt(−7)) and Q(sqrt(−3)), respectively. The first has no rational solution because 3 is inert and v3(192)=1; the second because 11 is inert and v11(44)=1. At 0 and infinity the exceptional reflections exchange the two distinct rational base x-values and cannot be conjugation. This eliminates the extra two Pic² classes for quadratic points. Thus all quadratic points on these four genus-one curves are star-rational.

## 4. D15: line-bundle descent eliminates the other Picard classes

For the same González–Rotger table, X15:y²=−3s⁴−82s²−27. Set u=1/s, V=y/s², w=sqrt(−3). Over L=Q(w), the formulas
```
X=2w(V+w)/u², Y=(X²−324)u/(2w)
```
give a birational isomorphism to E:Y²=(X−82)(X²−324), extending to smooth projective curves. The inverse is u=2wY/(X²−324), V=Xu²/(2w)−w. The infinity pair in the u-model is sent to O and T0=(82,0). Changing w to −w changes this isomorphism by translation by T0, as checked symbolically in descents.py. The AL product (s,y)↦(−s,−y) is the same translation; the hyperelliptic degree-two class H becomes O+T0.

Shift x=X−82, so E:y²=x(x²+164x+6400), T0=(0,0), and the translation tau is (6400/x,−6400y/x²). Exact GP descent gives E(Q)=C4×C2, generated by (−80,160), (−64,0) with double of first equal T0. Any actual rational degree-two divisor on the original curve has class H+T with T∈E(Q) (twisted conjugation by a translation acts trivially on Pic^0), and under the chosen isomorphism this is O+S with S=T+T0.

For T=(a,b) distinct from O,T0, a≠0, the rational function
```
g=(y−(b/a)x)/(x−6400/a)
```
has divisor tau^*(O+S)−(O+S). Indeed the numerator line through T0 and T has third intersection −S, and the denominator has zeros S,−S, with correct multiplicities even for tangencies. The exact identity is g*(g composed with tau)=a (from y²−(b/a)²x²=x(x−a)(x−6400/a)). A descended rational line bundle must admit an L-isomorphism with its twisted conjugate satisfying the cocycle condition; any such isomorphism differs from g by a constant c∈L*. Thus N_L/Q(c)*a=1, so a is a norm. The same test applies with inverses if one reverses the choice of descent isomorphism. Enumerating the six torsion points T distinct from O,T0 gives a∈{−64,−100,−80,80}; negative numbers are not norms from the imaginary field, and 80 is not a norm since 5 is inert and its valuation is odd. Hence actual rational degree-two divisor classes can only be H or H+T0. Both associated reflections belong to the AL group (the hyperelliptic reflection and its composition with tau), so every quadratic point has rational star. The proof correctly distinguishes rational Picard scheme points from actual rational line bundles and does not require a rational point of the original curve.

**D14 control, not an added exclusion.** The same descent calculation for y²=−s⁴+13s²−128 over Q(i), with u=1/s,V=y/s², sends the curve to E:Y²=(X²−512)(X+13) via X=2i(V+i)/u²,Y=(X²−512)u/(2i); shift x=X+13 to E:y²=x(x²−26x−343), T0=(0,0), tau=(−343/x,343y/x²). GP gives E(Q)=C6 generated by (−7,28). For order-six T the above norm obstruction excludes x=−7, and for T0 the rational function x has cocycle −343, not a norm from Q(i). For the two order-three points (x=49), H+T occurs by translating H by a rational order-three point, which adds twice its class. Consequently exactly three actual rational degree-two classes H,H±T_3 occur. This classification does not force star-rationality for the two noncanonical classes and is consistent with genuine D14 phenomena. It is not counted among exclusions.

## 5. Consequence and scope

Combining with v195, the geometric exclusion now covers the 24 full hyperelliptic genus-at-least-two cases plus these 16 additional discriminants (**40 total**). For strongly irreducible rational targets not potentially conjugate-projectively equivalent, no full K-defined division QM realization has these discriminants, regardless of its original order or polarization. The new eleven use the indicated explicit models in the Padurariu–Saia preprint; the remaining cases rely on the previously stated sources and the project's exact certificates. No general reverse occurrence assertion, and no worldwide first-discovery claim. Prior Rotger Thm 7,9 and Padurariu–Saia Thm 6.3 concern infinitude of quadratic points, not a full classification of their star images.
