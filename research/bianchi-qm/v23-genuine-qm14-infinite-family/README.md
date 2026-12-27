# v23 — An explicit infinite family of genuinely non-conjugate-isogenous QM surfaces of discriminant 14

2026-12-28 (UTC+8). This is geometric construction, not a proof of Bianchi modularity. It was developed using GPT-6.2 Astra Ultra and independently replayed in the root research task. The underlying ingredients (Shimura models, CM specialization, and modular examples of genuine QM) are classical/previous work; the exact D=14 progression and its certificate have not yet been located in the literature. Priority remains to be checked.

## Theorem

For every integer t≡5 (mod 1232), let
f(t)=-t⁴+13t²-128,
K_t=Q(sqrt(f(t))).
There is a geometrically simple abelian surface A_t/K_t with maximal-order quaternion multiplication defined over K_t, of reduced discriminant 14, such that A_t over Qbar is **not isogenous to its nontrivial K_t/Q conjugate**. As t varies, infinitely many distinct K_t occur, and choosing one for each distinct K_t gives pairwise geometrically non-isogenous surfaces. Thus these are not twists of base changes from Q, even up to geometric isogeny.

If these surfaces are modular with the predicted rank-two rational compatible systems, the associated cuspidal Bianchi eigenforms are genuine (not finite-order twists of classical base change). Their modularity is not established here.

## 1. The construction

González–Rotger give the canonical full Shimura curve
X_14: y²=f(x)=-x⁴+13x²-128.
Atkin–Lehner involutions w14:(x,y)↦(x,-y), w2:(x,y)↦(-x,y). The point P_t=(t,sqrt(f(t))) belongs to X_14(K_t). Define
tau(x,y)=((14x-2y)/(x²+4), 14[(4-x²)y+x(3x²-44)]/(x²+4)²)
and Q_t=tau(P_t).
The binary quartic identity shows tau preserves X_14; symbolic clearing of denominators in verify.js also proves tau³=1 and tau≠1. It is a rational order-three translation: over Q(i), the chart U=2x²-13-2iy, V=2xU maps to V²=U³+26U²-343U, and the formula is addition by (-49,196i). Under conjugation the chart changes by T_2 minus the chart, T_2=(0,0), and the order-three point changes to its negative, so the translation descends. No reliance on the order-three interpretation is needed for the point-producing equation or the reduction proof.

Since f=-(x²-13/2)²-343/4<0, the fields are imaginary quadratic. The progression 1232=16*7*11 ensures f(t)/4≡5 mod 8, f(t)≡6 mod 7, f(t)≡1 mod 11. Thus 2 and 7 are inert in K_t and 11 splits. The indefinite quaternion algebra B14 ramifies precisely at 2,7, so B14⊗K_t is split (all local invariants become zero). The denominators of tau are units at the two primes above 11. At these primes t reduces to 5, and sqrt(f(t)) reduces to ±1. Substitution gives the two distinct reductions of Q_t:
tau(5,1)=(5,10) and tau(5,-1)=(4,0) in F_11.

## 2. Certify the entire supersingular locus at 11

The quartic has smooth proper reduction at 11: the leading and constant terms are units and the discriminant of the quadratic in x² is -343, a unit. Its two affine charts glue to a smooth proper genus-one integral model, necessarily the canonical integral model at 11 by uniqueness of the relatively minimal regular model of a positive-genus curve.

For p=11, the geometric supersingular points of the full X_14 are the geometric superspecial points and are in bijection with ideal classes of the definite quaternion algebra of discriminant 154. This is Molina §6 (good reduction) and the explicit count is also Theorem 6.1(1) of the recent paper *Superspecial Points on Shimura Curves* (arXiv:2608.16036). The Eichler formula gives exactly
h(154) = (1*6*10)/12 + (1/4)(1-0)(1+1)(1+1) + 0 = 6.
The final correction vanishes because the Kronecker symbol (-3/7)=1.

We know all six geometric points individually:
- The four y=0 points are fixed by w14, hence CM by Z[sqrt(-14)] (González–Rotger Prop. 5.7). At 11, -14 is nonsquare, hence the reductions are supersingular by the CM specialization theorem (Molina §6).
- The two points at infinity have residue field Q(i), and are fixed by w2. González–Rotger Prop. 5.7 gives CM by Z[i] or Z[sqrt(-2)]; the field-of-definition statement Thm 5.8 excludes the latter (its ring class field is Q(sqrt(-2)) of degree 2, which could not contain the compositum with Q(i)). Thus infinity is CM by Z[i], also inert at 11.
- All six remain distinct over Fbar_11 (the four branch roots are simple and finite, and the two points at infinity are distinct).

There are no additional supersingular points. Therefore (4,0) is supersingular and (5,10) is not. Since locally B14⊗Q_11=M2(Q_11), Morita equivalence on the p-divisible group shows the Newton slopes are twice those of a height-two, dimension-one p-divisible group; the only possibilities are ordinary or supersingular. The latter point is ordinary.

## 3. Genuine geometric isogeny obstruction

Work first over Qbar with QM pairs representing Q_t and its conjugate. At the two embeddings of K_t into a local algebraic closure at 11, these reduce (after a finite extension, if necessary) to the two just identified points. QM abelian surfaces have potential good reduction, and the reduction map on the canonical model is the reduction of the pair (Molina, §4, first paragraph).

An isogeny over Qbar between A_t and its conjugate would specialize after finite extension to an isogeny of their good reductions over Fbar_11, impossible because their Newton polygons differ. This argument concerns geometric isogenies, not merely the absence of an Atkin–Lehner relation or a descent obstruction: arbitrary Hecke isogenies are also excluded.

The point Q_t is non-CM, because a CM QM surface is geometrically isogenous to the square of a CM elliptic curve; its conjugate has the same imaginary quadratic CM field and is therefore geometrically isogenous to it. Since B14 splits over K_t, Jordan's theorem (as stated in Rotger–de Vera-Piquero Thm 2.13) then gives a genuine maximal-order QM pair defined over K_t. Non-CM division QM implies geometric simplicity. Its geometric endomorphism algebra is B14, with every endomorphism defined over K_t. The preceding Newton argument applies to this pair.

If a matching Bianchi representation were a finite-order twist of base change from Q, its two-dimensional compatible system and the conjugate would be isomorphic after restriction to a finite extension. The full Tate modules (each two copies) would be isomorphic there, and Faltings's theorem would contradict the geometric non-isogeny. This conditional implication is one direction toward classifying genuine automorphic forms, not a modularity theorem.

## 4. Infinitely many fields and geometric classes

Let g(n)=f(5+1232n). By Schur's theorem infinitely many rational primes divide some nonzero g(n). Exclude the fixed finite set dividing 1232 or the discriminant of f. For any remaining such prime q, the corresponding root of g mod q is simple. Choose a lift n modulo q² making v_q(g(n))=1 (exactly one lift gives 0 mod q², so take any other). Then K_t ramifies at q. Starting from any finite list of previously obtained fields, choose a prime outside their finite ramification sets; this produces a new field. No squarefree-values conjecture is used.

If A_i and A_j from distinct quadratic fields were geometrically isogenous, choose sigma fixing K_i but inducing nontrivial conjugation on K_j, possible because distinct quadratic extensions are linearly disjoint. Then A_j~A_i=sigma(A_i)~sigma(A_j), contradicting §3. This proves the infinite geometric-isogeny-class assertion.

## 5. Small example and explicit genus-two moduli

For t=5, w²=-107, P=(5,2w), and
Q=((70-4w)/29,(2170-588w)/841).
The exact arithmetic and reductions are reproduced in verify.js.

By Lin–Yang Ex. 30, 31 and Table 6, the compatible principal-polarization quotient X_14/w14 has Hauptmodul j=±x/4: compare its CM zero/pole and branch divisor with those of the quartic, as in v21. Choose the sign j=x/4, corresponding to one of the two w2-related parameters. For the sample j=(35-2w)/58. Write q=j(j-1),
g=3j⁶-6j⁵+4j⁴+4j³+j²-6j+3,
h=36j⁸+48j⁷-29j⁶-34j⁵+233j⁴+120j³-138j²-80j+100.
Lin–Yang Eq. (17) gives
(i1,i2,i3)=(8192g⁵/q¹²,512g³(3j+5)²/q⁸,128g²h/q⁸).
All expanded rational quadratic-field entries are embedded in the independently replayed verifier. The Mestre obstruction given by Lin–Yang is
(-14,-3(16j⁴-13j²+8)).
Since 16j⁴-13j²+8=-y²/16, this obstruction equals (-14,3) over K_t, the quaternion algebra B14. It splits, so the corresponding genus-two curve has a model over K_t. The sample even has the explicit conic witness (w:5:9) satisfying w²+14·5²=3·9². The curve equation (sextic) itself is not yet computed. We claim a genus-two model whose geometric Jacobian lies in the isomorphism class of the polarized moduli point, not an independently verified K-endomorphism action on the recovered sextic.

## 6. New research directions from current sources

The 2026 Florit preprint arXiv:2608.03934v2 identifies non-split Cartan residual images as the distinguishing feature of candidate genuine fake elliptic curve realizations; Theorem 1.5 excludes a genuinely non-base-change elliptic curve with two such primes in the indicated small-prime regimes. It does not prove existence of the abelian surface from the Bianchi representation. Immediate next goal: compute the candidate residual characters at both primes 2,7 of B14 and certify congruences by exact cohomological Hecke action or finite Galois-image calculations. Characteristic-polynomial discriminants that are nonzero squares rule out nonsplit Cartan ramification; absence of such values in a finite sample does NOT itself certify a Cartan image.

OpenAI's Oct. 4 2026 modularity preprint introduces a *geometric prime switch*: a genus-3p cyclic cover of a twist of a prescribed elliptic curve, reflection pairing, regular group-ring lattice and character pieces of orders 3,3p,p,1. Congruences at p,3,p propagate automorphy and local genericity is imposed by two degenerations and Hilbert irreducibility. This is forward modularity of elliptic curves, not the reverse Eichler–Shimura conjecture. A direct analogue over a genus-two curve has rank-four character pieces by Riemann–Hurwitz, not rank two. A serious approach for QM would need a family of correspondences transporting quaternionic endomorphisms to these pieces and an integral splitting with controlled reductions; this is a precise new obstacle, not a proof. The strong independent local specialization technique of that preprint is directly analogous to the v23 use of distinct conjugate reductions.

The new Padurariu–Saia classification of genus-one and genus-two Atkin–Lehner quotient models (arXiv:2509.25368) and the superspecial count formulas (arXiv:2608.16036) allow a systematic search for other pairs D,p with a complete CM-defined supersingular locus, plus rational functions whose conjugate reductions fall in different Newton strata. This directly generalizes v23. A second track is to recover an explicit sextic via Mestre, compute its bad primes and conductor, then compare exact matching Bianchi Hecke traces by a certified Faltings–Serre–Livné or modularity-lifting comparison. Finite trace matches remain evidence, not proof.

## References

- González–Rotger, *Non-elliptic Shimura curves of genus one*, Thm 3.4, Prop 5.7, Thm 5.8: https://arxiv.org/abs/math/0612732
- Molina, *Ribet bimodules and the specialization of Heegner points*, §4 and §6: https://arxiv.org/abs/0912.5217
- *Superspecial Points on Shimura Curves*, Theorem 6.1(1): https://arxiv.org/abs/2608.16036
- Rotger–de Vera-Piquero, Jordan field-of-definition theorem 2.13: https://doi.org/10.4153/CJM-2013-020-3
- Lin–Yang, *Quaternionic loci in Siegel’s modular threefold*, Ex 30–31, Eq (17): https://arxiv.org/abs/1807.00466
- Schembri, *Examples of genuine QM abelian surfaces which are modular*, earlier genuine examples and split-prime comparisons: https://arxiv.org/abs/1804.07225.
- Cremona–Dembélé–Pacetti–Schembri–Voight, *On rational Bianchi newforms and abelian surfaces with quaternionic multiplication*: https://arxiv.org/abs/1907.12103.
- Florit, *Non-split Cartan curves and a characterization of fake elliptic curves*: https://arxiv.org/abs/2608.03934v2
- Padurariu–Saia, *Shimura curve Atkin–Lehner quotients of genus at most two*: https://arxiv.org/abs/2509.25368
- OpenAI preprint (not independent consensus), *Modularity of elliptic curves over imaginary quadratic fields*, §1,2,4,8: https://github.com/openai/math/tree/main/preprints/Modularity-of-elliptic-curves-over-imaginary-quadratic-fields-October-4-2026

We searched for prior genuine D14 examples, Q(sqrt(-107)) examples, and infinite genuine QM families. Known modular examples and general geometric methods predate this work. We do not assert the first D14 example or a first infinite family in the literature. The exact construction/proof is the milestone; an explicit modular realization is the next challenge.
