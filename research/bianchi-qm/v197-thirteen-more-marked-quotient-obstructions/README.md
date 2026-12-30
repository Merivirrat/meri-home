# v197 — Thirteen more discriminants using rank-zero low-genus quotients

The full-star rationality and associated exclusion for genuinely independent rank-two Bianchi systems now covers **53** distinct level-one quaternion discriminants: 24 in v187/v192/v193, 16 in v196, and 13 new here. This note uses published equations for four small quotients and the primary Padurariu–Saia preprint's genus and Jacobian identifications for another nine; independent rank and torsion computations and the relevant database rows were checked. As in v195, these are exclusions of the full K-defined division-QM geometric branch of a strongly absolutely irreducible, not potentially conjugate-projectively equivalent target, and do not prove an elliptic realization exists.

## A genus-one quotient criterion

Let Y=X_D/W be a genus-one Atkin–Lehner quotient with full remaining Atkin–Lehner quotient genus zero. The residual Atkin–Lehner group must contain a reflection (otherwise it consists only of translations and its quotient has genus one). Each reflection defines an invariant degree-two pencil class H in Pic²(Y)(Q). This is valid as a point of the Picard scheme even when the genus-zero quotient is a conic without a rational point. An actual degree-two rational trace divisor with class H belongs to the reflection pencil after scalar extension, and its two quadratic points have the same star image.

If J_Y(Q)=0, every rational degree-two divisor class is H, hence every quadratic point downstairs has rational star. The conclusion pulls up to X_D, since a point over an imaginary quadratic field projects to a rational or quadratic point of Y. When J_Y(Q)=C2 and the residual full Atkin–Lehner group is C2², this group has exactly two reflections: its nontrivial action on the elliptic Jacobian has kernel of order two, consisting of translations. The two reflections have distinct pencil classes, because on genus one they are x↦a−x with distinct a relative to any geometric origin. These classes exhaust Pic²(Y)(Q), so again all quadratic points have rational star. No rational origin or actual rational divisor is presumed from the existence of a Picard scheme point.

## Nine new cases from identified quotient Jacobians

Use the records in [Padurariu–Saia, Shimura curve Atkin–Lehner quotients of genus at most two](https://arxiv.org/abs/2509.25368) and the pinned files [genus-zero stars](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/07020081f41db3288adb7dec5d1646b954a49e19) and [genus-one AL Jacobian identifications](https://api.github.com/repos/fsaia/GenusAtMost2/git/blobs/b073b1b38339fde756a63eaa3e486f5eda49a884). All nine (D,1) star entries and exact W/label entries were checked in the two source blobs. The exact elliptic coefficients are from the pinned [Cremona curve data](https://api.github.com/repos/JohnCremona/ecdata/git/blobs/baab5801d7f81e1d5c44f5eb5acf4f1e100bc90b), with independent PARI ellrank and elltors checks, as well as the correct conductor.

| D | generators W | Jac Cremona ref | a1,a2,a3,a4,a6 | J(Q) |
|---:|---|---|---|---|
|106|53|106d1|1,1,0,−27,−67|0|
|115|23|115a1|0,0,1,7,−11|0|
|118|59|118d1|1,1,0,56,−192|0|
|202|101|202a1|1,−1,0,4,−176|0|
|1110|15,222|1110i1|1,1,1,−1146,−24057|C2|
|1218|6,7,58|1218b1|1,1,0,−9,−27|0|
|1230|3,10,82|1230b2|1,0,1,−1094,−398824|0|
|1254|2,33,57|1254f1|1,1,1,−3276,−73875|0|
|1722|6,14,41|1722c1|1,1,0,165,1341|0|

For D1110 there are four distinct prime factors and W has rank two, hence residual AL rank two. All nine satisfy the criterion. The source's identified genus/Jacobian data from the preprint are explicit inputs; we do not assert independent proof of its entire computation.

## Three small cases with an extra reflection obstruction

The exact models for Y=X_D/<w_m> in [González–Rotger, Non-elliptic Shimura curves of genus one, Theorem 4.2/Table 2](https://arxiv.org/pdf/math/0612732#page=12) are
```
(77,11): y²=−11x⁴−19x²−16
(85,17): y²=−3x⁴+10x³−x²−10x−3
(178,89): y²=−12x⁴+4x³−19x²−4x−12.
```
The remaining star involution is I:(x,y)→(x,−y) in every case. The attached GP binary-quartic calculations give rank zero and C2 torsion for each Jacobian, so there are precisely two rational Picard-scheme degree-two classes (H and H+T). We need eliminate the possible second reflection.

For D77 the nontrivial rational 2-torsion translation is (x,y)→(−x,−y), which is a fixed-point-free involution. Thus the reflection for H+T is (x,y)→(−x,y). If a point over imaginary quadratic K and its conjugate are exchanged by that reflection, x^c=−x and y^c=y, so x²∈Q, y∈Q. But −11z²−19z−16 is strictly negative for real z (discriminant −343), impossible. At infinity the same reflection fixes y/x², whose square is −11, so it cannot interchange conjugate points there either.

For D85 and D178, the exact polynomial relation x⁴ f(−1/x)=f(x) gives lifts (x,y)→(−1/x,±y/x²). One is fixed-point-free and therefore the nonidentity rational 2-torsion translation; the other is a reflection (at the possible fixed base values x=±i the quartic is nonzero, and exactly one sign fixes y). Here the H+T reflection on the x-line is x↦−1/x. A conjugate pair in its fibers would have x x^c=−1, impossible in an imaginary quadratic field; the pair 0,infinity is not a conjugate pair because each base coordinate is rational. Thus all three quotients have rational star on every quadratic point, and hence so do X77, X85, X178.

## D65: one further genus-two quotient

The published [Molina, Equations of hyperelliptic Shimura curves, §10.4 Table 2](https://arxiv.org/pdf/1004.3675#page=26) gives Y=X65/<w5> as
```
y²=−(x²+7x+9)(7x⁴+81x³+319x²+508x+268).
```
The remaining star quotient has genus zero (also checked in the pinned genus-zero list), so its involution is the genus-two hyperelliptic involution. Exact JL comparison at 3 distinguishes the dimension-two new factor with trace zero from the other factors; its Euler polynomial is X⁴+4X²+9. Its exact central modular symbol is nonzero, hence Jac(Y)(Q) rank zero by Kolyvagin–Logachev. Good orders at 3,7,11 are 14,28,98, bounding rational torsion by 14. The minimal model at 5 has Liu type I{1-1-0}, geometric component group trivial, and the binary sextic 4P+Q² has two distinct rational double roots at −1,−3 and a simple remaining quadratic factor. Its normalization has genus zero; the rank-two torus has two Frobenius-stable loops (each split or nonsplit), so its F5 order is one of 16,24,36. None is divisible by 7, and the component group contributes no factor 7. Prime-to-5 torsion injection excludes rational 7-torsion. Therefore J(Q) is killed by 2. Applying the general genus-two quotient criterion of v196 proves all non-CM quadratic points of X65 have rational star. This is independent of any positive-rank alternative bielliptic quotient. The attached d65.gp and log reproduce rank, good orders and reduction type.

## Summary

The proof method is reusable for genus-one Atkin–Lehner quotients with small rational Jacobian. The new thirteen are 65,77,85,106,115,118,178,202,1110,1218,1230,1254,1722. The geometric isogeny/compatible polarization transport of v195 permits this list to exclude arbitrary original integral orders and polarizations. No worldwide priority claim; earlier classifications of infinitude and rational points on quotient curves do not themselves establish these full trace-divisor statements. No proof of general reverse Eichler–Shimura.
