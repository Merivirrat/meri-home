# v145 — QM10 full level-two inverse, explicit genus-five twist, and reduction from K-points to Q-points

30 December 2026. This extends the discriminant-6 construction to QM discriminant 10. It provides an explicit full 2-division cover, not merely the semisimple residual cubic. A known v62 target over Q(sqrt(-170)) yields a concrete genus-five curve and a rigorous reduction of its K-points to rational points. We do **not** assert that all those rational points have been enumerated, or that another Bianchi form has been realized.

## 1. Degree-four quotient of the level-two cover

For the maximal order of the quaternion algebra ramified at 2,5, use Elkies's presentation of the positive normalizer Γ* in *Shimura curve computations*, [arXiv:math/0005160](https://arxiv.org/abs/math/0005160), §4.1, equations (50)–(53). Take b²=−2,e²=5,be=−eb. The four generators are represented by b, (2e+5b−be)/2, (5b−be)/2, (2b−e−1)/2, of respective projective orders 2,2,2,3 and norms 2,5,10,1. The normalized Elkies coordinate t has their images at infinity,2,27,0 respectively (§4.2). [Baba–Granath](https://doi.org/10.4153/CJM-2008-033-7) equation (4.1) and Proposition 4.6 give the same values divided by eight in their parameter j: t=8j. [Hill–Lawson, *Automorphic forms and cohomology theories*, §5.3](https://people.math.rochester.edu/faculty/doug/otherpapers/shimc.pdf) gives the marked field explicitly:

    Q(X_10)=Q(t,sqrt(t−27),sqrt(4−2t)).

Let Γ be the norm-one projective group and Γ(2) its principal congruence kernel. The local maximal-order quotient (O/2O)^× is A4 (same proof as v140) and strong approximation gives Γ/Γ(2)=A4. The positive normalizer preserves the kernel, and conjugates A4, giving an onto map Γ*→Aut(A4)=S4. Indeed Γ supplies all inner A4 automorphisms; a unit of odd division valuation at 2 (e.g. the norm-2 generator) acts by the nontrivial automorphism of the F4 residue, hence by an outer/odd automorphism of A4. The actual orders of the normalizer generator images in S4 are:
- norm 2 and norm 10 involutions: odd involutions, hence transpositions;
- norm 5 involution: even inner automorphism, nonidentity. Its representative has trace zero and norm 5, so Nrd(1−g)=6 has valuation one at 2, hence its class modulo 2O is not 1. Its square is central, so it maps to a double transposition.
- norm-one generator of order 3: a three-cycle. Congruence kernel is projectively torsion free as in v140.

We explain the arithmetic descent, so the rational coefficient selection below is justified. The full O-linear level-2 cover of the marked fake-elliptic Shimura curve has constant deck A4 over Q; the marked curve is the coarse space of the O-action moduli. For any rational positive normalizer element b, conjugation c_b is an integral automorphism of O, and

    (A,iota,alpha) ↦ (A,iota ∘ c_b, alpha ∘ c_b)

defines a Q-rational lift of the Atkin–Lehner change of marking (alpha is the O-linear identification of O/2O with A[2]). Analytically, using the O lattice with left multiplication and right complex structure, x↦b⁻¹xb intertwines the new left action with the standard one and transforms the right complex structure by conjugation. Thus these lifts realize exactly the positive normalizer action on the level curve. Together with constant level deck transformations, the cover of X* has constant deck group Γ*/Γ(2) of order 48. Its conjugation homomorphism onto S4 has kernel of order two. Quotient by this kernel supplies a constant arithmetic S4 Galois cover of X*. The subcover fixed by a point stabilizer S3 is a degree-four rational curve: Riemann–Hurwitz from branch types 3, (2,2), 2, 2 gives genus zero; the unique triple zero, unique simple zero of t and unique double pole are Q-rational points.

Normalize these three points to x=0,infinity,1. The rational function is t=k x³/[(x−1)²(x²+a x+b)] with rational coefficients. The double-double fiber at t=2 requires

    (x−1)²(x²+a x+b) − (k/2)x³ = (x²+A x+B)².

Comparing coefficients gives b=B², A=−B−1 or 1−3B. The first gives k=0; the second gives a=2B−4B² and k=−8(B−1)². The last simple critical point is x=−3B. Setting its value to 27 yields

    (B+1)(25B²+6B+1)=0.

The quadratic factor is irreducible over Q, hence B=−1. We obtain the original rational degree-four quotient

    t = −32 x³ / [(x−1)²(x²−6x+1)].

Its S4 Galois closure has discriminant 262144 t²(t−27)(t−2)² and intersects the marked Q(X10) precisely in Q(t,sqrt(t−27)). Consequently its compositum with the marked field is the full level-two cover (degree 48 over Q(t)). This establishes the **full level-2 torsion field formula** for nonspecial full-maximal-order QM10 over K with t=8j:

    K(A[2]) = Spl_K[t(X−1)²(X²−6X+1)+32X³].

The same abstract central-aut warning as v140 applies: torsion-cover data do not identify a quadratic twist of the abelian surface or assert existence for a coarse point. The formula specializes on the marked nonspecial moduli locus; a full O-defined surface with the matching polarization and mark gives the stated equality.

Independent control: at j=2197/288, t=2197/36, the eight already known v62 target labels over Q(sqrt(-170)) have 144 exact good Hecke-prime comparisons between this splitting criterion and 1−a_v+Nv≡0 mod4, all pass (16 completely split). See check_D680.py and pinned source blob 11aa30de574d5e41e5096e67032809283487a335. This is a noncircular numerical control of the formula, not the proof of the cover.

## 2. Genus-five inverse curve from the target's quartic algebra

The v140 trace-mod4 argument identifies the actual projective maximal-order mod2 quotient field from the target when C_2 is division. Its Galois subgroup embeds in A4. Let R/K be the determined four-point étale algebra. If r has characteristic polynomial X⁴−e1 X³+e2 X²−e3 X+e4, every full-marked candidate has

    e2(r)=14,   e3(r)=8,   e4(r)=1,   t=32/(8−e1(r)).

The nonspecial locus must also satisfy the additional marked condition h²=4−2t. The other square t−27 is automatic from discriminant square of R and the quartic formula. These equations, with their smooth compact normalization and exclusions of special fibers, give one explicitly determined geometric inverse curve. Indeed the first three equations on ordered roots are the S4 Galois closure of the degree-four cover, geometrically genus three from the branch orders (3,2,2,2). The additional double cover h²=4−2t is unramified (even zeros/poles at the ramified t=2 and infinity), nontrivial because its quadratic field is independent of the discriminant character; hence the genus becomes five, as agrees with the level index. Twisting by R gives the arithmetic curve; one must still verify the full target Tate system on any resulting geometric point.

## 3. Explicit V4-level equation for the D680 control

For the known v62 t=2197/36, the quartic is irreducible over Q with Galois group V4 and splitting field Q(sqrt(10),sqrt(17)); its cubic resolvent splits. The same V4 persists over K=Q(sqrt(-170)). Thus the target's semisimple cubic character is trivial, and the genus-two residual quotient is the known Hill–Lawson smooth cover (§5.4), **not a new genus-two curve**:

    t=(u²+3)^3/(u²−1)^2,
    W²=−2 f1 f2 f3,
    f1=u²+1, f2=u²+2u+5, f3=u²−2u+5.

On Q(u) the cubic resolvent of the quartic above splits. For its three roots r_i=alpha_1 alpha_2+alpha_3 alpha_4 etc., the squared differences of the two pair sums are e1²−56+4r_i. Symbolic factorization in resolvent_identities.py gives their squareclasses f2 f3, 2 f1 f3, 2 f1 f2. On the genus-two quotient these become −2 f1, −f2, −f3 respectively, since W²=−2 f1 f2 f3. Thus the untwisted full cover is obtained by adjoining those three square roots, whose product is W.

At the target point u=7 their values are −100,−68,−40, squareclasses −1,−17,−10, whose product is the square w²=−170 in K. The twist by the target's V4 characters is therefore, after scaling two coordinates by rational integers, the smooth compact genus-five model

    A²=2(u²+1),
    B²=17(u²+2u+5),
    C²=10(u²−2u+5).

One known rational point is (u,A,B,C)=(7,10,34,20). Assigning the three pair partitions differently is the usual conjugate labeling of the same A4 torsor; we fix the labeling consistent with the known surface. Changing labels corresponds to the equivalent inverse model under that identification; no j parameters are excluded by the labeling choice. The triple cover's product is the genus-two twist over Q, isomorphic to the Hill–Lawson genus-two quotient over K. The model is a fiber product of three degree-two covers of P1 with six pairwise disjoint branch points, hence genus five (or use the cover degree and ramification).

The Jacobian of this multiquadratic cover is isogenous over Q to the genus-two quotient plus the three genus-one pair-product quotients. This follows from the character idempotents of the C2³ action; singleton quotients are genus zero. The pair quartics are 34 f1 f2, 5 f1 f3 (after removing a square), 170 f2 f3. Their Jacobians computed by classical binary-quartic invariants have j=148176/25. The even sextic triple quotient splits into two elliptic factors, the −170 twists of the two Hill–Lawson elliptic quotients.

The reproducible ranks.gp uses PARI/GP ellrank (2-descent and Cassels bounds, see [the official catalogue](https://pari.math.u-bordeaux1.fr/dochtml/html/Elliptic_curves.html)); every reported lower/upper bound coincides. Pair ranks over Q are (1,1,1) and their −170 twist ranks (0,1,0). The two Hill–Lawson elliptic quotients have ranks (0,0) over Q and their −170 twists ranks (2,2). Thus the genus-five inverse Jacobian has ranks 7 over Q, 8 over K. The full arithmetic solution is not claimed.

## 4. All K-points in this D680 model are already rational

This reduction is unconditional and uses two of the lower-rank pairs. Both pair12 and pair23 are genus-one curves with a rational point (u=7); their Jacobians each have rank one over Q and their −170 twists have rank zero with torsion exactly C2×C2, by ranks.gp. For P a K-point of either curve, subtracting its conjugate after identifying the genus-one curve with its Jacobian via the rational point gives a point on the −170 twist's Q-rational group. Hence P^c−P is 2-torsion. Translation by rational 2-torsion commutes with the involution of the genus-one double cover of the u-line, since that involution is a reflection with respect to a divisor class. It induces a Möbius transformation of u permuting the four branch points in a double transposition (or identity).

The exact double-transposition Möbius groups, computed directly from the branch points, are

    T12={u,(1−2u)/(u+2),(−u−7)/(3u+1),(u+3)/(u−1)},
    T23={u,5/u,−5/u,−u}.

Therefore a K-point on the full genus-five curve satisfies u^c=T12_i(u)=T23_j(u). The groups intersect only in identity. If the two rational functions differ, u satisfies a polynomial of degree at most two. Exhaustive exact factorization of all 15 nontrivial equality numerators in resolvent_identities.py proves that none of their nonrational roots lies in K=Q(sqrt(-170)); hence u is rational. Infinity is also rational and causes no exception. For a rational finite u, every right side of the three defining equations is positive rational, and K imaginary quadratic: any square root in K of a positive rational number is rational. At infinity the corresponding normalized squares have the same positivity property. Thus every K-point is a Q-point in this chosen inverse model.

This reduces the arithmetic inversion from a number-field problem to a rational genus-five curve, despite the genus-five K-Jacobian rank 8. The Q-Jacobian has rank 7 and contains a Q-isogenous product of five elliptic curves, giving rational Néron–Severi rank at least 5. Therefore r=7<5+5−1=9, the sufficient finite quadratic Chabauty locus criterion of [Balakrishnan–Dogra](https://arxiv.org/abs/1601.00388), Theorem 1.1/Lemma 3.2. It is a concrete next method; computing the quadratic Chabauty functions and all rational points requires further work, and we do not claim that it is done by the dimension inequality.

No general reverse Eichler–Shimura or new Bianchi realization is established. The primary known geometric inputs (marked curve, genus-two cover) are credited; the full level-two inversion and arithmetic reduction are project refinements, with no worldwide priority claim.
