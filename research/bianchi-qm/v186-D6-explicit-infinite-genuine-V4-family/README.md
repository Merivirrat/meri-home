# v186 — Explicit infinite genuine-geometric QM6 V4 family over Q(i)

**Positive geometric result.** This is an explicit new project-level infinite family of full quaternionic-multiplication abelian surfaces over K=Q(i) with exact residual projective V4 at 2, not geometrically isogenous to their conjugates. In fact infinitely many geometric isogeny classes. The family is given by concrete genus-two sextics over K, not merely abstract moduli-point existence. It shows the V4 residual obstructions in D10/D14/D22 **cannot** be extended to all D6. This does not claim these surfaces are automorphic, new Bianchi eigensystems, or a world-first theorem; our targeted literature search found known genuine modular examples (Schembri) and known Shimura families but no identical explicit V4 family. A definitive priority review remains separate.

## 1. Explicit full marked conic and constant residual splitting

Let K=Q(i), m in K, and
 u=−4 i m/(m²+3), V=2i+m u,
 so V²=−3u²−4. Put
 A=2u(1+u²), j=A², B=2(3u²+1)V.
Then B²=−16−27j. This is exactly the two square markings for the B6 family in v140/v173, or the full conic X6: X²+3Y²+Z²=0 of Baba–Granath via (1,3A/4,B/4). Exclude finitely many degenerate/special parameters and m²+3=0. The three quantities
 z1=4u²(1+u²),
 z2=A(−u−V), z3=A(−u+V)
 are precisely the roots of z³+4jz−4j²=0. The identities follow by expansion modulo V²+3u²+4. The arithmetic level-two quartic X⁴+2jX−j of v140/v173 has splitting field K(sqrt(z1),sqrt(z2),sqrt(z3)): four roots are half the signed sums of the three square roots (even-minus sign pattern, choose their product −2j). This holds as marked level-two formula independent of generic A4 vs proper V4 subgroup, away from degenerate roots.

The conic parameter m=1+i yields
 u=(4−20i)/13, V=(24+10i)/13,
 A=(−8120+7320i)/2197, B=(−37584−42700i)/2197,
 j=(12352000−118876800i)/4826809.
The z_i have common denominator28561 and numerators
 227840+383360i, 154160−286160i, −382000−97200i.
At the two split primes over29, i=12 and17, the triples reduce respectively to [27,23,8] and [23,8,27], unit Legendre symbol vectors [−,+,−] and [+ ,−,−]. These two independent characters of the squareclass span force its dimension exactly2 (product z1 z2 z3=4j² a square). Hence the residual splitting Galois group over K is exactly V4, not a group of order2 or trivial and not A4.

## 2. Explicit K-defined sextic descent

Let theta²=−6, L=K(theta), c its nontrivial involution. Set delta=2i+theta, so N(delta)=2, h=A theta, t=9h²−32=2B². Baba–Granath's discriminant6 sextic (Thm3.14, DOI [10.4153/CJM-2008-033-7](https://doi.org/10.4153/CJM-2008-033-7)):
 f_h(x)=(3h−4)x⁶+6t x⁵+3t(28+9h)x⁴−4t²x³
        +3t²(28−9h)x²+6t³x−t³(4+3h).
Direct coefficient reversal proves
 f_{−h}(x)=x⁶/t³ f_h(t/x).
Twist by delta: C_h:y²=delta f_h(x). Its descent isomorphism to C_h^c is
 (x,y) -> (t/x,q y/x³), q=4B³/delta,
 because q²=t³ delta^c/delta and q q^c=t³. Hence the descent cocycle is exact, not an assumption about the field of moduli. Let lambda=B delta, N(lambda)=t. Under the semilinear descent, w=x/lambda goes to1/w. Therefore the following functions are invariant:
 Z=theta(w−1)/(w+1), Y=delta y/(x+lambda)³
 (indeed q/(lambda^c)^3=delta/delta^c).
Set Z=6X, Y=2W. Substitution gives a particularly simple sextic over K. Its ascending coefficients are
  c0=−B+4i,
  c1=−9i(3A−B+4i),
  c2=−27(9A−B+4i),
  c3=216i(4A+i),
  c4=162(9A+B+4i),
  c5=−324i(3A+B+4i),
  c6=−216(B+4i).
Thus **C_m : W²=sum c_k X^k over Q(i)**, with A,B the above rational functions of m. The root independent symbolic reduction modulo theta²+6 verifies coefficient-for-coefficient cancellation of theta and this exact sextic. At seed m=1+i multiplying the coefficient vector by2197 gives
 [37584+51488i, 661032−119016i, 958392−3168936i, −6799032−7015680i,
  −17927568+5178816i, −3872448+20069856i, 8118144+7324992i];
 the displayed model has coefficients divided by2197, not the multiplied twist.

The indefinite rational quaternion algebra B6 splits over K (2 ramifies, 3 is inert, killing both local invariants). By the full marked X6 point and Jordan's theorem as in v65/v173 (Rotger–de Vera-Piquero, DOI [10.4153/CJM-2013-020-3](https://doi.org/10.4153/CJM-2013-020-3), §2.3), a full maximal-order QM pair exists over K. The descended curve has geometric Jacobian with precisely its Baba–Granath polarized moduli; outside finitely many additional geometric automorphism points the polarized automorphism group is ±1, so it is a scalar quadratic twist of such a K-defined full-QM pair. Hence the full quaternionic action remains K-defined. Alternatively the explicit twist/cocycle proves descent of the curve itself. The separate argument below establishes that the geometric endomorphism algebra is exactly B6, not a larger CM algebra.

## 3. Rigorous genuinely non-conjugate-isogenous geometric family

Use the arithmetic progression **m=1+i+29·149 n, n∈Z**. At all the primes in the tests below denominators are units and the values modulo the corresponding residue field stay exactly as at the seed. At p29 the two independent squareclass tests above persist for every n. At p149, K splits with i=44 or105 and sqrt(−6)=21 exists. On the original Baba–Granath models the two squarefree sextic reductions have ascending coefficients
 i44: [16,134,65,120,128,75,58], #C=122, rank-two a=14;
 i105: [90,8,55,119,129,11,148], #C=166, a=−8.
More directly, on our descended K-sextics:
 i44: [99,91,4,53,41,89,35], #C=178, a=−14;
 i105: [103,125,81,81,8,143,89], #C=166, a=−8.
All counts via direct enumeration of F149 including infinity; separability by polynomial gcd. This independent direct K model check includes the possible twist sign. The Frobenius polynomials are squares of degree-two polynomials with cyclotomic determinant by full quaternionic multiplication and principal polarization. Both are ordinary, discriminants a²−4p=−400 and−532 yield elliptic ordinary reduction endomorphism fields Q(i) and Q(sqrt(−133)). Distinct fields remain distinct over algebraic closures of the residue fields. An isogeny between the two ordinary elliptic-square reductions over any finite extension would identify their endomorphism algebras M2 of those fields, impossible. A geometric isogeny over K between A_m and its conjugate would specialize at a prime over this split p to such an isogeny (extend over finite field of definition and good reduction), contradiction. Thus every nonspecial member is genuinely non-conjugate-isogenous geometrically.

Likewise full B6 embeds in geometric End^0; specialization at the two ordinary good primes injects it into both dimension8 endomorphism algebras. As a left B6-vector space its dimension is a multiple of4. If larger than4 it must equal dimension8 and hence identify the two distinct centers above, impossible. Thus End^0_geom=B6. This verifies non-CM and geometric simplicity, not merely absence of literal base change.

The rational function j(m)=4u²(1+u²)² is nonconstant on the conic parameter; an infinite arithmetic progression has infinitely many distinct j (each fixed value finite preimages). Omitting any finite exceptional parameter set still leaves infinitely many. In fact infinitely many **geometric isogeny classes**: if two full-K-defined non-CM B6 surfaces are geometrically isogenous, Skolem–Noether adjusts the quasi-isogeny to be B6-linear. The B6-linear geometric Hom^0 is one-dimensional over Q (centralizer of B6 in itself is Q), and its Galois action is a finite character to Q*={±1} for finite subgroup. A quadratic twist then gives a K-isogeny. Faltings isogeny finiteness over a fixed number field leaves finitely many K-isomorphism classes in the K-isogeny class of a fixed representative; scalar twists preserve geometric j. Uniqueness of compatible principal polarization class for maximal B6 (Rotger, *Shimura curves embedded in Igusa's threefold*, cited in v173) means each such K-class contributes finitely many (indeed one geometric marked-star) j values. Infinite j therefore implies infinitely many geometric isogeny classes.

## 4. Scope and comparison

This is a **construction from a parameter and local open conditions**, not a finite search for earlier catalogue labels, and not just nonrational parameter by itself. It produces infinitely many explicit full QM6 genus-two Jacobians with exact V4 residual image, a certified geometric genuine property, and an isogeny-class infinitude proof. Schembri's [2019 genuine modular QM examples](https://arxiv.org/abs/1804.07225) and the earlier Baba–Granath families are essential prior context; prior project v21–23 considered a different D14 A4 infinite family. We found no identical explicit V4 family in a targeted primary literature check; do not assert world-first. The **automorphic** existence of a corresponding Bianchi form for every member is not proved here; proving it needs an additional modularity theorem or validated implication, and we do not claim a new Bianchi realization. If independently validated general occurrence/modularity input applies, it can be tested on these concrete equations, but no circular inference is used for the geometric theorem.

Run `python proof.py` (square markings, cubic roots, p29/p149 exact counts), `python descent.py` (K-model coefficient identity and direct reductions). Independent native 6.2 Ultra and root arithmetic checks; all rational polynomial signs and counts explicit.