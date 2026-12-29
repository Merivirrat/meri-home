# v150 — Conditional effective inverse search through the December 11 truncated-height theorem

30 December 2026. This note gives a concrete use of the recent arithmetic-tensor-geometry/Vojta manuscript for the level-two moduli inverse, in all three discriminants 6, 10 and 14. The local divisibility and height comparison below are unconditional. The **computable global height bound is conditional** on Theorem A of OpenAI's December 11 preprint; we have checked the exact statement and its applicability, not independently established the manuscript's proof or computed its enormous constants. No new target realization or unconditional generalized Eichler–Shimura theorem is claimed. The five completed inverse examples in v143–v149 were proved by classical arithmetic and do not rely on this preprint.

## 1. Input and output

Fix a number field K, and a finite set S of its finite primes. Consider nonspecial, principally polarized, full maximal-order marked quaternionic moduli points of discriminant 6, 10 or 14, with their complete level-two field unramified outside S. This is the setting of the explicit quartic specialization formulas v140, v145, v146. For a target whose 2-local Schur algebra is division, v140 gives the field of this level quotient from the mod-4 Frobenius criterion; the same construction works for the other two discriminants. The present conditional result can use that exact field, but needs only its ramification support.

**Conditional conclusion:** from K, S and the discriminant one can compute a finite list containing every possible nonspecial marked parameter. The list can then be tested for the marked square conditions and the prescribed complete quartic splitting field. The test gives precisely the permitted parameter set, not existence of an abelian surface over K or equality of its full Galois representation. Additional geometry and full comparison (including twists) remain necessary.

We use the following precise input, not an assumed effective form of Faltings. In the manuscript [Vojta's conjecture and strong Bombieri–Lang, Theorem A](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex) (source blob 4db3eaad8ae5815550a79cc4557238422d28d919), for a smooth proper variety over a number field, a reduced normal-crossing divisor D, chosen heights, a big bundle A, degree bound and positive rational epsilon, the stated algorithm returns an exceptional proper closed subset Z and constant C bounding the log-canonical height by the logarithmic root discriminant, the truncated counting function, epsilon times the A-height, and C. The proof is based on arithmetic tensor geometry. We apply the assertion only in dimension one. The original source does not state a useful running-time bound.

## 2. An orbifold-height lemma

Let E be a number field, B a finite set of distinct points of P1(E) (our branch marks), and positive integers e_b assigned to b in B. Write r=|B| and

    delta = r - 2 - sum_{b in B} 1/e_b.

Suppose delta>0. Enlarge an explicitly known finite set S_E of finite places to contain all denominators of the finite marks. Suppose t in P1(E) minus B satisfies the local contact divisibility:

    outside S_E, if t meets b, its positive intersection multiplicity m_b(t) is divisible by e_b.

For finite b this is the valuation of t-b in an affine integral chart (all finite b integral locally); for infinity it is -v(t), if positive. This is a hypothesis on the permitted t, not a bound on all t.

Use absolute logarithmic Weil heights. The truncated count N_B(t) over E outside S_E, which counts each contact prime just once, is no more than the sum of separate mark counts, each bounded by 1/e_b times its untruncated finite count. For a finite b, the sum of local contact heights over nonarchimedean places is at most

    h(t) + h(b) + log 2.

Indeed the local chordal log distance in homogeneous max norm sums over all places to h(t)+h(b) by the product formula; its archimedean contribution is at least -log 2 after normalization. This also works when contact tests are omitted at bad places, since the nonarchimedean chordal heights are nonnegative. For b=0 and infinity the stronger upper bound h(t) holds with no additive term, directly from the product formula.

Set

    c_B = sum_{b finite, b != 0} (h(b)+log 2)/e_b.

Then the divisibility hypothesis proves

    N_B(t) <= (sum 1/e_b) h(t) + c_B.              (1)

Apply the cited Theorem A with X=P1_E, D=sum B, A=O(1), degree bound 1, epsilon=delta/2, and the model of disjoint marked sections away from explicitly excluded primes. Use the standard height h(t) on O(1) and the isomorphism K_X+D ~= O(r-2) to prescribe height (r-2)h(t) for the log-canonical bundle; the theorem permits specifying this presentation. If d(E) is the absolute logarithmic root-discriminant, the resulting C,Z satisfy

    (r-2) h(t) <= d(E) + N_B(t) + (delta/2) h(t) + C

for t in P1(E) outside Z. Combining with (1) gives

    h(t) <= (2/delta) [d(E)+C+c_B].              (2)

Here C and the exceptional set Z are computable **assuming Theorem A** as stated. A proper closed set of P1 is finite; the exceptional t in K can be computed directly by factoring its defining polynomials over E and testing which roots lie in K. To enumerate bounded-height t in K, use for example the elementary Mahler-measure bound on the coefficients of the primitive minimal polynomial of degree at most [K:Q]; if h(t)<=H then every coefficient has absolute value <= 2^[K:Q] exp([K:Q] H). Enumerate these finitely many polynomials and extract their roots in K. This is a terminating algorithm, not a practical complexity claim. No effectivity of Northcott alone is presumed.

## 3. The three explicit local contact tests

All valuations used for the tests are discrete normalized local valuations. Let M/K be the target's full level-two splitting field. For the first two cases take E=K; for the third take E=K(sqrt(-7)). Enlarge S_E over S by the finitely many small rational primes stated below (base change of an unramified extension is unramified, so this suffices). Outside these primes every root of the appropriate quartic has a valuation integral over E because the splitting extension is unramified. The marked square roots lie in K by the fixed moduli assumption. Thus the divisibility tests apply **before** any bound on t.

### Discriminant 6

By v140 and the Elkies normalization use t=1+27j/16, with

    P_j(X) = X^4+2jX-j,
    sqrt(-t), sqrt(3(t-1)) in K.

At p outside 2,3:

* t close to 0: -t is square, so v(t) is even.
* t close to 1: v(j)=v(t-1)=m>0. The Newton polygon of P_j has one slope -m/4 (length four); the root valuations are m/4. Thus 4 divides m.
* t close to infinity: v(j)=v(t)=-m<0. The polygon has one root of valuation 0 and three of valuation -m/3. Hence 3 divides m, and the square -t forces 2 divides m, giving 6 divides m.

So the marks (0,1,infinity) have e=(2,4,6); delta=1/12; c_B=(log 2)/4. Formula (2) gives

    h(t) <= 24 [d(K)+C6+(log 2)/4].

This is a different conditional route to the earlier effective-abc bound of v141. It cannot be used as an unconditional theorem simply because the constants in (2) are syntactically explicit.

### Discriminant 10

By v145 use t=8j, with the quartic and marked square classes

    P_t(X) = t(X-1)^2(X^2-6X+1)+32X^3,
    sqrt(t-27), sqrt(4-2t) in K.

At p outside 2,3,5:

* t close to 0: divide the quartic by t. Its coefficients, in increasing degree, are 1,-8,14,32/t-8,1. If v(t)=m>0, the point (3,-m) gives slopes -m/3 (length three) and m (length one). Thus 3 divides m.
* t close to 2 or 27: the respective displayed marked square classes make contact valuation even.
* t close to infinity: v(t-27)=v(t)=-m implies m is even.

The marks (0,2,27,infinity) have e=(3,2,2,2), so delta=1/6 and c_B=(log 27 + 3 log 2)/2. Hence

    h(t) <= 12 [d(K)+C10+(log 27 + 3 log 2)/2].

The bound applies to every compatible level-two field unramified outside S, not only the particular D680 genus-five inverse.

### Discriminant 14

By v146 use t=-j14^2, with

    P_t(X)=X^4+2X^3+2X^2+t,
    sqrt(-t), sqrt(-(16t^2+13t+8)) in K.

Over E=K(sqrt(-7)) the finite marks are 0 and

    b_± = (-13 ± 7 sqrt(-7))/32.

Their denominators, pairwise differences, and the leading coefficient 16 are units away from 2,7. At such places:

* contact with 0 has even valuation by the square -t;
* contact with b_± has the same positive valuation as 16t^2+13t+8, since the other factor is a unit, so it is even by the second square;
* at infinity v(t)=-m<0. The Newton polygon of P_t has a single slope m/4, yielding four root valuations -m/4. Thus 4 divides m.

Marks (0,b_+,b_-,infinity) have e=(2,2,2,4), delta=1/4. Both roots b have absolute height log 4: their primitive minimal polynomial has leading coefficient 16, and their complex absolute values are sqrt(8/16)<1. Consequently c_B=log 8, and

    h(t) <= 8 [d(E)+C14+log 8].

This treats the full quartic without assuming the candidate j14 rational over Q. The further rationality descent v149 for D212 is an independent, unconditional special-case improvement.

## 4. What this contributes and what is missing

The gaps 1/12, 1/6, 1/4 are the orbifold hyperbolicity defects. As a check, multiplying by the full marked level-cover degree 48 gives 4,8,12, agreeing with 2g-2 for the genus 3,5,7 inverse curves. The local test is explicitly verified by the quartic Newton polygons and marked square equations, not by a finite statistical sample.

If the December 11 theorem is correct in its stated effective form, it turns the full marked parameter reconstruction into a terminating search from the ramification data, even when the auxiliary Jacobian rank is large and no practical Chabauty solver has been found. It also provides a general template for other explicit ramified covers of the line: check local contact divisibility for the complete marked fiber, then use the positive orbifold gap. This is one tangible potential application of arithmetic tensor geometry to the present project rather than a claim that the new tools construct the required motive.

Alternatively, the same asserted effective Vojta inequality with empty boundary applied to an explicit smooth projective curve of genus >=2 would imply effective enumeration over a fixed number field. The line approach above gives the exact local mechanism and avoids first constructing a smooth projective model of every twist. The actual constants have not been computed. Even conditional enumeration of marked parameters does NOT solve the existence step for arbitrary Bianchi compatible systems, establish a new geometric realization, or independently verify the new Vojta proof. Without the new theorem, the established geometric inverse still gives a finite set of points by Faltings, but not a general algorithm guaranteed to enumerate it.

Sources for quartics and marking: the preceding project versions v140, v145, v146, with primary normalizer/marked models of [Elkies](https://arxiv.org/abs/math/0005160), [Baba–Granath](https://doi.org/10.4153/CJM-2008-033-7), [González–Rotger](https://arxiv.org/abs/math/0612732), [Lin–Yang](https://arxiv.org/abs/1807.00466). The orbifold-height deduction uses standard Newton polygons and product-formula heights and is not a worldwide priority claim.

Independent project audit: the pinned Theorem A statement, local Newton polygons, marked-square divisibility, absolute chordal height comparison, values of c_B and defect coefficients were separately checked. This does not audit the new preprint's proof.
