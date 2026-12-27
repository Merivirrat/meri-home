# v25 — Twist minimization, rigorous conductor shortlist, and Bianchi trace fingerprint for the explicit genuine QM14 curve

2026-12-28 (UTC+8). Native GPT-6.2 Astra Ultra derived the global local-reduction simplifications; the discriminant, prime factorization, selected local models, all tabulated traces and exact arithmetic were independently replayed. This is a conductor shortlist, not an exact wild conductor claim or a modularity proof.

## 1. Global twist and discriminant

Write K=Q(w), w²=−107; F is the **untwisted** primitive sextic in v24. Instead of the scalar w−5 used there, choose
d' = 3(10865283455+308915901w)/2.
Equivalently d'=15834551331+926747703 a, a=(1+w)/2.
The Jacobian of C': Y²=d'F(X) remains genuinely non-conjugate-isogenous with maximal B14 multiplication defined over K, since this is a quadratic twist.

Exact norm of discriminant of F:
N_K/Q(Disc(F))=2³⁶·3¹⁷⁴·5⁶⁰·7⁴⁰·11¹²·19¹²·29⁶·89¹⁰·P¹⁰,
P=1723903166278633.
This is not a minimal discriminant or the conductor. The verifier computes the resultant in Z[w] by fraction-free Bareiss determinant. It checks that P is prime by the full factorization P−1=2³·3·61·1627·723742769 and witness 5, with trial-division checks of these factors and all Lucas gcd tests. The exact norm of d' is
288596905163539671897 = 9·89·P·11·19.
The valuation of d' is 1 at both primes over 3 and at exactly the following split primes:
(11,w−5), (19,w−8), (89,w−58), (P,w−1042576305158675).
At each conjugate prime it is 0. The verifier proves the norm and root reductions (hence all asserted ideal valuations). In particular no other primes are introduced by this twist.

At primes over 89 and P where Disc(F) vanishes, all coefficients of F have local content with valuation at least 1, and the discriminant has valuation exactly 10. Dividing the equation of C' locally by the square of a uniformizer therefore leaves integral binary sextic with unit discriminant. Thus those enormous apparent bad primes in the unreduced equation are eliminated; the conjugate primes already have good reduction. At all primes outside the listed discriminant and twist support, good reduction follows from unit discriminant.

## 2. Good reduction at 3,5,11 and 19

All normalizations in this section are exact, with finite residue-field computations in the verifier. At p=3 the polynomial in the first normalized coordinate is 1+2Z⁶ (two triples mod 3); at 11 and19 the original reduction is two distinct triple roots. The two triple-cluster centers and the final changes of variables for the TWISTED sextic d'F are as follows. Each cubic below is the degree-three reduction of the normalized sextic with x=c+p^r Z and y=p^(d/2)U.

|p|w mod p|c|r|d|normalized cubic, ascending coefficients|
|---:|---:|---:|---:|---:|---|
|3|1|11|3|16|2,0,2,1|
|3|1|20|3|16|2,2,2,2|
|3|2|43|4|22|1,0,2,1|
|3|2|70|4|22|1,2,2,2|
|11|5|5|1|4|3,0,3,5|
|11|5|−5|1|4|3,0,3,6|
|19|8|2|1|4|0,18,4,17|
|19|8|−2|1|4|2,9,3,2|

For 3,w=1 the initial untwisted normalization x=2+9Z, divide F by 3^12; for 3,w=2 use x=16+27Z, divide by 3^18. Both give 1+2Z⁶ in F3. This provides the top cluster coordinate before the next scaling by 3. All displayed cubics are separable, giving unramified roots and two odd triple clusters of depth 1 in the normalized coordinate. The scalar valuation of the twist is odd, so each principal cluster valuation ν is even (twisting raises from 3 to 4 in these initial coordinates, by an even shift at 3). The cluster semistability criterion applies; the stable fiber is compact type with two elliptic components. Its Jacobian consequently has good reduction at these primes. The counts for the two elliptic components in each row pair agree and give the constituent traces 2,−1,0,−2 respectively. At the conjugate primes over 11 and 19 the model is smooth and yields traces 3,3. (In characteristic 11 the local scalar unit may differ from the v24 twist but both good reductions are retained.)

At inert p=5, x=1+5Z, y=5³U gives a smooth integral model: the untwisted reduction of F(1+5Z)/5⁶ is the degree-six polynomial with ascending coefficient pairs over F25=F5[w], w²=3:
(3,4),(3,4),(1,1),(2,1),(3,0),(2,1),(2,0).
Multiplying by d' gives unit factor 4w. Its gcd with the derivative is constant, and the exact number of points over F25 is 20, giving rank-two trace 3.

## 3. Exact tame exponents at 7 and 29

**Inert 7.** Untwisted coefficient valuations in K_7 are [4,4,3,2,2,1,0]. Take π³=7, x=π²Z, y=7²U. The reduction of the normalized sextic, apart from the nonzero unit factor d', is 1+6Z³+6Z⁶ in characteristic 7. It is squarefree. Thus C' has good reduction after a tame cubic extension, and the inertia generator of this extension sends Z to a primitive cube-root multiple of Z and fixes U. The quotient of the smooth reduction by this order-three automorphism has equation U²=c(1+6V+6V²) with V=Z³, c a nonzero scalar, and genus zero. Hence the invariant subspace of H¹ (ℓ≠7) is zero, by the invariant-cohomology formula for a tame quotient. The Swan conductor is zero and the conductor exponent of the four-dimensional Jacobian representation is 4. Its two-dimensional constituent has exponent 2.

**Split (29,w−26).** Both roots triples are centered at 3 and 11. The coefficients of F (or d'F, since d' is a unit) in powers of X−c have valuations [2,1,1,0,0,0,0] for each center c. Take π⁴=29, X=c+π²Z, Y=π³U. The normalized cubics of d'F are [0,22,0,28] and [0,7,0,1] in ascending powers, both smooth in F29. Thus after the tame quartic extension the two odd triple clusters are separable and the stable fiber is compact type. The inertia generator on each elliptic normalization sends Z→−Z and U→±iU; its square is the hyperelliptic involution, hence acts as −1 on H¹. The invariant subspace is zero, and Swan is zero. Again the conductor exponent is 4 for the full Jacobian and 2 for its rank-two constituent. The conjugate prime (29,w−3) has good reduction (trace −4).

The exponent 2 at each of these two places also cannot be removed by any quadratic twist: the eigenvalues on the rank-two constituent are primitive third roots (at 7) or primitive fourth roots (at 29); changing their common sign never makes either eigenvalue 1. This gives an intrinsic odd-place lower bound for levels of all quadratic twists.

## 4. A sharper bound at 2 from quaternionic inertia

We do **not** determine the exact wild conductor at 2. Brumer–Kramer's general bound is 20 for the dimension-two Jacobian over an unramified local field of residue characteristic 2, giving ≤10 on the constituent. Full quaternionic endomorphisms improve this.

At the inert prime 2, K_2/Q_2 is unramified. A QM abelian surface has potential good reduction; because B14 ramifies at 2, its geometric good reduction is supersingular (the Shimura-curve special fiber at a ramified prime is entirely supersingular). Consequently its geometric rational endomorphism algebra is M₂(H₂), with H₂ the definite rational quaternion algebra ramified at 2 and infinity. The specialized B14 action embeds there. The double-centralizer theorem shows the commutant of this B14 is a definite rational quaternion algebra B' of reduced discriminant 7: the Brauer class is the sum of those of H₂ and B14, so its ramification set is {7,infinity}.

The finite inertia image on a prime-to-2 Tate module is realized faithfully by automorphisms of the good geometric reduction preserving all the quaternionic endomorphisms (the potentially good reduction descent action). It therefore embeds in B'^×. A finite-order element in a quaternion division algebra over Q has order 1,2,3,4 or 6, because its minimal cyclotomic polynomial has degree ≤2. Orders 3 and 6 would embed Q(sqrt(−3)), impossible since 7 splits in that field and B' ramifies at 7. By Cauchy's theorem the finite group is a 2-group of exponent ≤4. Its only involution is −1. If there were two different cyclic order-four subgroups with generators x and y, then (xy)²=−1 (otherwise y would be in the subgroup generated by x), giving xy=−yx. They would generate the Hamilton algebra (−1,−1), ramified at 2 and infinity, incompatible with B'. Thus the inertia image is cyclic of order 1, 2 or 4.

After an unramified extension, Frobenius centralizes this cyclic inertia image; the two-dimensional constituent splits on inertia as inverse finite characters of order dividing 4. Each extends as a character after this unramified extension (in the scalar case choose an eigenline of Frobenius). Local class field theory identifies their restrictions to units. In an unramified extension of Q2, U4=(U2)^4 by the 2-adic logarithm; hence either character is trivial on U4. Since the residue multiplicative group has odd order, its nontrivial 2-power inertia characters have conductor exponent 2,3 or 4. The inverse characters have identical conductor, so the constituent exponent m at 2 is in **{0,4,6,8}**. This is an upper bound and a shortlist, not a claim all cases occur.

A warning for future work: root valuations of the sextic at 2 cannot directly identify the prime-to-2 Tate inertia. In residue characteristic 2, even a curve with good reduction may have ramified 2-torsion. Do not infer m=6 from Weierstrass roots alone.

## 5. Four possible exact levels and trace fingerprint

For the displayed global twist, the conductor of its two-dimensional compatible system is now rigorously one of four ideals
N=(2)^m (7)^2 (29,w−26)^2, m∈{0,4,6,8}.
The norms are respectively 2,019,241; 516,925,696; 8,270,811,136; 132,332,978,176.
No prime above 89 or P remains in the conductor. The full abelian surface conductor is N². This is a finite shortlist, not a certified twist-minimum at 2. In particular even the odd-place lower bound (for any quadratic twist) exceeds present complete Bianchi newform data for K: the LMFDB completeness table covers dimension-one, parallel weight-two trivial-character forms over this discriminant to level norm 1000. There may be sparse data above the completeness bound; no matching form has been verified, and absence from that table is **not** nonmodularity.

Here are exact rank-two traces at good places. For a split prime, w is the indicated root of w²=−107 in its prime residue field. Inert primes have residue cardinality p². All numbers below are checked by the standalone verifier (finite-field counts, or the compact-type component counts from §2):

|p|w or inert|a_p|
|---:|---|---:|
|3|1,2|2,−1|
|5|inert|3|
|11|5,6|0,3|
|13|6,7|1,1|
|17|inert|−7|
|19|8,11|−2,3|
|23|10,13|−1,6|
|29|3|−4|
|31|inert|49|
|37|2,35|5,2|
|41|4,37|−11,−1|
|43|inert|56|
|47|9,38|−5,−3|
|53|23,30|−8,1|
|59|inert|15|
|61|25,36|4,5|
|67|inert|−55|
|79|29,50|1,−14|
|83|15,68|−8,−6|
|89|31,58|16,17|
|101|14,87|−16,15|
|107|ramified,0|−7|

At both 7 and the bad prime over29 one has inertia invariants zero, so local full L-factor equals 1 away from 2. These explicit traces and conductor restrictions can now guide automorphic searches or modularity-lifting attempts. Classical verification of a specific Bianchi modular form at this huge level might be computationally challenging. The better approach could be a modularity-lifting theorem / geometric prime-switch adaptable to actual QM surfaces, or producing genuinely modular examples with smaller conductor in a field whose Bianchi cohomology is accessible. Florit's residual Cartan characterization is a promising bridge, but does not itself prove modularity.

## References

- v24 exact sextic: commit 821afbbdc45c7a6e67d5f2bf763df4ebeff8a39d, previous directory.
- Dokchitser–Dokchitser–Maistret–Morgan, Arithmetic of hyperelliptic curves over local fields, https://arxiv.org/abs/1808.02936 (Thms 5.24,7.1,9.3).
- *Superspecial Points on Shimura Curves*, https://arxiv.org/abs/2608.16036 (Introduction, Prop 5.1 and Thm 6.1).
- Brumer–Kramer, The conductor of an abelian variety, Theorem 6.2: https://www.numdam.org/item/CM_1994__92_2_227_0.pdf
- LMFDB, Completeness of Bianchi modular form data: https://www.lmfdb.org/ModularForm/GL2/ImaginaryQuadratic/Completeness
- Florit, Non-split Cartan curves and a characterization of fake elliptic curves: https://arxiv.org/abs/2608.03934v2
- Local class field theory and logarithm on the unramified 2-adic principal units.

No world-priority claim is made. The exact geometric family and particular explicit model are independent derivations here; the centralizer/inertia bound and twist search are technical progress, and modularity is still the outstanding goal.
