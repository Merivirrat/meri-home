# Finite genuine-QM twist classes and a conductor-density consequence in fixed quadratic fields

This note combines the new v312 genus-one classification and v308–309 forward modularity families with classical results of Arai/Jordan, Faltings, Caraiani–Newton and the isogeny theorem. The conclusions here do not depend on the recent AI claim of effective Vojta or uniform Mordell.

## 1. An exact infinitude criterion for class number greater than one

Fix an imaginary quadratic field K of class number h_K>1. In this note a genuine QM packet means a rational, non-CM, parallel-weight-two, trivial-central-character cuspidal Bianchi form which is not a finite-order twist of a classical base change and which is realized by a geometrically simple abelian surface A/K with full K-defined division quaternion endomorphism algebra over Q. Work up to quadratic twist. Then there are infinitely many such packets up to twist **if and only if** at least one of the following holds:

* K splits a quaternion algebra B_D with D=6,10,22 (these are the three maximal-order genus-zero Shimura curves);
* K splits B_14 and the full marked genus-one curve X_14 has infinitely many K-points.

Here splitting B_D means that no rational prime dividing D splits in K. The assertion concerns FULL K-defined endomorphisms and actual automorphic realizations, not arbitrary potential QM or all prescribed Bianchi packets.

**Proof of necessity.** By [Arai, Points on Shimura curves rational over imaginary quadratic fields in the non-split case, Theorems 1.1–1.2](https://arxiv.org/abs/1411.1162), for fixed imaginary quadratic K with h_K>1, the set of rational indefinite quaternion discriminants D with maximal-order marked X_D(K) nonempty is finite. In the case B_D splits over K this finiteness already follows from Jordan's earlier theorem. We need the finiteness, not an effective bound. The assumption on h_K must not be dropped: e.g. class-number-one K supplies CM points for infinitely many eligible D.

A full-QM object need not have a maximal integral endomorphism order initially. This does not evade Arai's argument: if O is a maximal order containing the actual endomorphism order and nO lies in End_K(A), enlarge its complex lattice Λ to OΛ. The finite subgroup OΛ/Λ of A[n] is K-defined, being the sum of images (nα)(A[n]) for generators α of O as a Z-module. Quotient by it gives a K-isogenous surface whose full action of O is integral and K-defined. The marked isogeny does not change the characteristic-zero compatible system or its Bianchi packet. Thus one can use the maximal-order curve.

The classical genus formula gives exactly D=6,10,22 in genus zero and D=14,15,21,33,34,46 in genus one. For each of the finitely many higher-genus D, Faltings gives finitely many K-points on X_D. At each such point, all K-defined fully marked forms of the fixed non-CM geometric pair differ by a class of H¹(G_K,{±1}), i.e. a quadratic twist. Indeed the centralizer of the entire quaternion division algebra inside the geometric endomorphism algebra is Q, so the geometric group of marking-preserving automorphisms is {±1}. Any two models have the same Galois cocycle up to that scalar ambiguity. There are therefore finitely many twist classes from all these higher-genus curves.

The complete trace-reflection classification in v312 shows that, for D=15,21,33,34,46, every quadratic marked point satisfies P^σ=w_m P for some Atkin–Lehner involution. Non-CM full-K surfaces in this locus are building Q-blocks, and their Morita packets are finite-character twists of a classical base change. Hence they never contribute a genuine packet. The only remaining positive-genus candidate for infinitely many genuine packets is D=14; finite X_14(K) again yields at most finitely many twist classes. No genus-zero K-model can exist when its D is not split over K. This proves necessity.

Sufficiency was established in v308 (all three genus-zero cases by independent residual conjugate images and modularity lifting) and v309/v311/v313 for D=14 (the two good 3-torsion translates of each trace triple, outside finitely many K-points, give full independent A5²). Infinitely many pairwise distinct twist classes are obtained by avoiding prior projective residual fields in the genus-zero case, or by finiteness of rational points on proper high-genus joint-cover twists over any fixed finite extension of K in the genus-one case. The argument is the same as in those releases. Thus the criterion is an equivalence. It does not classify or enumerate the finite exceptional higher-genus twist classes.

In particular, **for every K with h_K>1 and 2 split**, all genuine QM packets lie in finitely many quadratic-twist classes: every D=6,10,22,14 has ramified prime 2, and the other five genus-one discriminants cannot contribute genuine packets. Examples K=Q(√−15), Q(√−23), Q(√−31), Q(√−47). This assertion is stronger than a separate finite-point result on any one Shimura curve.

## 2. Upper bound for the genuine QM conductor count in the finite-class case

Define Q_K(X) as the number of individual genuine rational division-QM Bianchi forms of level norm ≤X as in §1, not the number of twist classes. If the criterion for infinitely many classes fails, then

    Q_K(X) = O_K(X^(1/2)).

For a representative π of each of the finitely many twist classes, consider a quadratic Hecke character χ with conductor ideal f. At primes away from the fixed conductor of π, a ramified twist of the unramified GL₂ representation has conductor exponent exactly twice a_v(χ). At the finitely many fixed bad places there are only finitely many quadratic local characters, including the dyadic ones. Consequently N(f) ≤ const_π N(n_{π⊗χ})^(1/2). This also follows directly from the Artin conductor of its two-dimensional compatible system. The number of quadratic characters with conductor norm≤Y is O_K(Y): except at 2 a ramified quadratic local character restricts to the unique nontrivial quadratic character of residue-field units; fixing the finite possible dyadic restrictions leaves at most the fixed number of unramified quadratic characters (by global class field theory). Count the integral conductor ideals of norm≤Y by the elementary ideal-counting bound O_K(Y). Summing over the finite twist classes proves the claim. This argument does not assert an effective value for the implied constant.

## 3. Unconditional conductor lower bound for the genuinely elliptic part

For every imaginary quadratic K, the number E_K(X) of genuine rational Bianchi forms of level norm≤X which arise from non-CM elliptic curves over K satisfies

    E_K(X) ≫_K X^(2/3)/(log X)^C

for some fixed finite C. We use an isotropic coefficient box; optimized exponents are not needed here.

Take short equations y²=x³+Ax+B with A,B in O_K and |A|,|B|≤T, under the chosen complex embedding. Restrict to primitive pairs (A,B)=O_K; elementary Möbius inversion on ideals gives ≫T⁴ such pairs. For clarity, the local density factors are 1−N(p)^−2 and their product converges positively. Truncate at finitely many primes; the tail count is o(T⁴) as the truncation grows, by the uniform two-dimensional lattice bound O(T²/N(p)+1) for elements in p inside the complex disk (the ideal class group is finite, and its lattices have uniformly bounded shape after scaling). The zero discriminant locus has lower-order count. Two primitive short-model pairs yielding K-isomorphic curves differ by A↦u⁴A, B↦u⁶B with u∈K*; integrality and primitivity of both force u to be a unit, hence only finitely many possibilities.

A density-one subset has independent conjugate projective mod-5 images A5² over M=K(ζ5). Indeed the usual universal five-line cover of the j-line has geometric group PSL₂(F₅), and the passage to the Weierstrass coefficient plane is purely transcendental relative to j: generically r=B²/A³ is a linear-fractional function of j and w=B/A gives A=w²/r, B=w³/r. A quadratic twist does not change the projective line cover. After adjoining ζ5 the determinant squareclass is trivial; the full geometric group is therefore the arithmetic group on each projection. On the Weil restriction of the coefficient plane to Q, after base change to Qbar the two conjugate coefficient pairs are independent coordinates, so the joint geometric group is the product A5². In a fixed integral basis for O_K there are four independent integer coordinates. Quantitative Hilbert irreducibility for the joint Galois cover, including its constants quotient (e.g. the Zywina estimate used by [Caraiani–Newton, Corollary 6.1.2](https://arxiv.org/abs/2301.10509)), eliminates only O(T^(7/2)log T) points of the encompassing integer four-box. Hence the primitive population with full joint image still has size ≫T⁴.

The residual restriction to G_{K(ζ5)} is absolutely irreducible, so Caraiani–Newton Corollary 6.1.1 proves modularity unconditionally. The joint product excludes projective equivalence of E with its conjugate, hence excludes even a finite-character twist of base change; it also excludes CM. Thus these elliptic curves give genuine non-CM rational Bianchi packets with trivial central character.

The conductor norm of each curve is ≤C_K T⁶: the integral model discriminant −16(4A³+27B²) has norm O(T⁶), and local Ogg's formula gives f_v(E)≤v(Δ_min)≤v(Δ_model), also in the presence of wild conductor. The stable Faltings height is O(log T) by the usual Silverman comparison with h(j), since j=1728·4A³/(4A³+27B²) has absolute logarithmic height O(log T).

We count K-isogeny classes, not merely isomorphism classes. [Gaudron–Rémond isogeny theorem](https://doi.org/10.4171/CMH/322) bounds the least degree of a K-isogeny between K-isogenous elliptic curves by a polynomial in max(1, h_F, log[K:Q]) for fixed K. Therefore every other K-isomorphism class in the isogeny class of one curve in this box is a quotient by a subgroup of order at most M=(log T)^C' for a fixed exponent; using either source-height version or both bounded heights suffices. There are at most σ₁(n) geometric subgroups of order n in E[n], because they correspond to index-n sublattices of Z², and Σ_{n≤M}σ₁(n)=O(M²). The number of box models per isogeny class is therefore polylogarithmically bounded. Faltings and strong multiplicity one identify distinct K-isogeny classes with distinct elliptically realized automorphic packets. Set T proportional to X^(1/6) to obtain the claimed bound. This lower bound also holds for the total count G_K(X) of genuine rational Bianchi forms, regardless of which other packets have geometric realizations.

## 4. An exact density consequence and its remaining hypothesis

The [LMFDB Conjecture 25](https://lmfdb-conjectures.org/conjectures/25/) predicts density one of elliptic realization among all genuine, non-CM, rational Bianchi newforms, ordered by level norm, and identifies the lack of a QM upper bound and a lower bound for rational forms, in addition to the occurrence dichotomy, as missing steps.

For every h_K>1 field satisfying the finite-class side of §1, combining §2 and §3 yields the unconditional estimate

    Q_K(X) / G_K(X) ≪_K X^(−1/6)(log X)^C → 0.

Even without the general Eichler–Shimura occurrence theorem, the genuine QM realizations are thus negligible among **all** genuine rational forms, and the elliptic realizations have density one among the elliptic-or-QM realized forms. If the full Eichler–Shimura dichotomy is true for the remaining genuine rational forms over such K, then this proves the LMFDB density-one conclusion for these K. In particular this covers every h_K>1 imaginary quadratic field in which 2 splits. The occurrence theorem itself is still not proved here: unclassified forms could be numerous, so it would be wrong to claim unconditional elliptic density one among all forms.

For h_K=1 or cases admitting infinite genuine QM twist classes, this argument does not give the QM upper bound; v320's conditional polynomial lower bound for a QM10 family is compatible with density zero. No worldwide priority claim is made for these consequences of classical theorems and the project's marked-point classification. No new catalogue labels are added.
