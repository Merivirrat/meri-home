# v180 — General D10 inverse Jacobian descent and second Schembri Hecke-only replay

**Scope.** This gives a uniform, computable Jacobian decomposition for the fixed-residual-field genus-five inverse in the generic marked discriminant-10 A4 branch (v145/v176), including fields not containing a cube root of unity. It gives a new project-level proof mechanism, not generalized Eichler–Shimura for all Bianchi forms. The second example below recovers a previously known genuine QM surface, with an exact rank bound but not a complete rational-point enumeration. No worldwide priority claim.

## 1. General base field descent

Let K have characteristic zero, L/K cyclic cubic with generator sigma, d in L* representing a nontrivial trace-zero squareclass orbit, normalized to N(d)=1. The three classes d, sigma(d), sigma²(d) are distinct and generate a plane over F2. Let K'=K(omega), omega a primitive cube root of unity, L'=LK'. If K' differs from K, write c for the involution on L' fixing L. Choose e in L' with sigma(e)=omega e, then kappa=e c(e) in K*. The v176 trace conic Tr(r)=0, Tr(r²)=1/24 can be written
  r=(z+z^-1)/12, z=u e, u in K',
  z=4(r+omega² sigma(r)+omega sigma²(r)).
Over K' all such points have this expression. Over K the extra condition is c(z)=z^-1, i.e. u c(u)=kappa^-1. The trace conic has a K-point by the odd-degree trace-form argument of v176, so its smooth projective model is P1 over K. If omega is already in K, there is no c condition.

Put z_i=omega^i z, d_i=sigma^i d, Q(z)=z²+4z+1, C=z³, D=C²+52C+1. Over K' the smooth inverse curve is the normalization of the three equations y_i²=Q(z_i)/d_i, with the conjugate variables permuted in the usual Weil restriction descent. There are six distinct branch points; Riemann–Hurwitz gives genus 5. The norm double cover has Y²=z⁶+52z³+1, Y=product y_i. The additional c descent is
  c(z_i)=1/z_i, c(y_i)=-y_i/z_i.
To verify the sign, use v_i=(z_i−1)^4 Q(z_i)/D and the marked square B²=4−2tau. Then sqrt(D)=B(C−1)/2; c(sqrt(D))=−sqrt(D)/C and the Kummer square roots sqrt(v_i/d_i) are c-fixed. This yields the displayed sign for every i. Conversely these rules recover the marked square B and the Kummer square roots away from the exceptional fibers. The other marked square tau−27 is automatic via sqrt(−27)(C+1)/(C−1), c-invariant. This is the generic marked inverse, not every unmarked D10 moduli point.

## 2. All five Jacobian dimensions from two fixed elliptic curves

Use the quotient by each nonzero character of the elementary abelian degree-eight cover. Pullbacks of quotient differentials give the direct sum of character spaces: three one-factor curves genus 0, three two-factor curves genus 1, one three-factor curve genus 2. Thus the product of their Jacobians maps isogenously to J(C5).

**Pair factor.** Over L' take W²=dt Q(z) Q(omega z) with dt=sigma²d. The involution is c(z)=1/z, c(W)=W/(omega z²). The quartic invariants are I=189 omega² dt² and J=−4374 dt³ (direct expansion), so the Jacobian may be written Y²=X³−63 omega²dt² X+162dt³. Its canonical differential is a rational multiple of dz/W (in the quartic invariant normalization); the exact quartic-origin transformation yields dX/(2Y)=−dz/(2W). Pass to X=omega x_short, so the fixed model becomes E_pair^dt, E_pair: y²=x(x−3)(x+12) after translation, with differential −dz/(2omega W). Under c, dz/W maps to −omega dz/W, hence this differential changes sign. Since the non-CM elliptic curve has automorphisms ±1, this is exactly the quadratic twist by −3 on the Jacobian. Consequently the descended pair factor over L is E_pair^{−3 dt}, and the three pair factors together descend isogenously as Res_{L/K}(E_pair^{−3 dt}). If omega belongs to K, −3 is already square and this recovers v179. No rational point of the pair torsor is required; for a map to its Jacobian, use P -> [2P−D_2] where D_2 is the pullback of a rational degree-one divisor on the split trace conic. This is a nonconstant morphism over L.

**Norm factor.** The involutions iota:(z,Y)->(1/z,Y/z³) and h iota (h the hyperelliptic involution) have elliptic quotients
  y_±²=(x±2)(x³−3x+52), x=z+z^-1, y_±=(z±1)Y/z².
Their short models are E_+:[−327,3454], E_-:[297,1998]. E_+ is equivalently y²=x(x²−66x+1125). The rational point (3,50) on its short model has order 3, and Vélu gives the quotient [2673,−53946], exactly E_- twisted by −3. Hence over K' J_norm is isogenous to E_+². Its multiplicity space under sigma is the two-dimensional rational augmentation representation, since the sigma quotient has genus zero. On Hom(E_+,J_norm) the coefficient conjugation c for the untwisted Q model acts diag(+1,−1) in the ± quotient basis by the explicit 3-isogeny and quadratic twist. The geometric involution used in descent is h iota (Y -> −Y/z³), acting diag(−1,+1). The combined c action is −I. Thus the norm factor is the augmentation (kernel of trace, up to isogeny) of Res_{L/K}(E_+^{−3}); equivalently its rank is rank E_+^{−3}(L)−rank E_+^{−3}(K).

This proves the rank formula for every such generic fixed-field inverse C5:
  rank J(C5)(K) =
      rank E_+^{−3}(L) − rank E_+^{−3}(K)
      + rank E_pair^{−3 sigma²d}(L).
Neither elliptic curve nor the twists here require computing the unknown marked j. Both fixed curves are non-CM (nonintegral rational j); their ordinary reductions at 7 have traces 2 and −4, giving distinct geometric endomorphism fields Q(sqrt(−6)) and Q(sqrt(−3)), so they are not geometrically isogenous. Over L the three nontrivial distinct pair twists are nonisogenous to each other (non-CM). The norm augmentation commutant over K is Q(omega) as a rational algebra even if omega is not in K, from the irreducible rational C3 representation, and its positive Rosati fixed subspace is Q. For the pair restriction, diagonal scalar endomorphisms fixed under the cyclic permutation likewise contribute Q. No cross term. Therefore the rational K-invariant Néron-Severi rank is 2. The quadratic Chabauty inequality is rank J(K)<6. Or if just the pair rank is <3, ordinary factor Chabauty has a nonzero annihilator (at suitable good primes; the three pair differentials are independent), even without computing the full Mordell–Weil group. This does not guarantee easy ranks, explicit rational points, or a complete proof without local/residue work.

## 3. Second genuine D10 Schembri source-only replay

Input label 2.0.3.1-67081.3-a, actual pinned JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, newforms/newforms.3.1-150000 blob 84b0e431cd8ac3ef6eb023ac89e67dc974db8c6d line 18117. This is Schembri's already known genuine target; use no known j or sextic to extract the field or run the sieve. K=Q(a), a²−a+1=0. Independent GP ray modulus P2 P7 P37 with P7:a=5, P37:a=11 gives cyc [36,3]; parity mismatches on 497 allowed traces for four cubic-character lines [1,0],[0,1],[1,1],[1,2] are [224,215,0,223]. The unique cubic field is represented by
  L: t⁶+16t³+1036=0, a=(t³+26)/36, t³=−26+36a, sigma(t)=(a−1)t.
GP certifies class group C3, discriminant −28978992, S-class trivial for primes above 2,7,37 selected by the level. The six S-unit squareclass generators in the integral basis are
  [1,−1,0,0,0,0], [0,8,0,3,2,−1], [5,−11,−3,2,1,3],
  [2,0,0,0,0,0], [−5,−3,−3,−4,2,0], [−3,1,2,3,0,−1].
The kernel of the cubic norm on squareclasses consists of masks [0,3,5,6]. Only one F4-line. Take
  d=(3t⁵−65t⁴−370t³−1227t²−3958t−8261)/27
    =(151−1480a)/3+(-252−260a)t/3+(-145+12a)t²/3.
It has norm 1 and mask 5. Native field-prime test all 497 rows; independent JS checks 496 squarefree relative reductions (3 excluded for index), counts 34 identity,127 order2,335 order3, every parity and mod4 splitting test exact. As in v172 the intrinsic residual A4 interpretation assumes division-at-2 and the given marked branch; finite traces alone are not a global representation isomorphism.

Use e=t, c0=e³=−26+36a. Independently implemented local sieve with 40 allowed degree-one traces p<500, including both BG signs and retaining singular/undefined local fibers. Finite box |numerator coordinates|≤12, |denominator coordinates|≤6 up to sign: 52,416 nonzero raw pairs -> 12 raw pairs, a single distinct ratio
  u=(-1−2a)/7, C=(22+72a)/49, D=(53757+191808a)/2401,
  j=44a/3−1=(19+22 sqrt(−3))/3.
A Kummer square root in L is
  y=(-8t⁵−11t⁴+7t³+152t²−358t−2968)/378.
Native and root independently check (u e+2)²−d y²=3, D square and both marked squares exactly; this j matches the known target only after the search. No new Bianchi curve; no completeness outside this finite box.

## 4. Rank bounds; why the first target's completeness does not automatically extend

With dt=sigma²d, pair E_pair^dt and norm E_+ over L, 2-isogeny Selmer local image dimensions were computed with exact squareclass evaluation, exhaustive filtration modulo 2^(2v(2)+1) and constructive local witness bases; dimension sum equality certifies each image. S consists of all primes over 2,3,5; odd S-class group trivial. The eight generators are logged, two independently seeded GP runs return identical masks: norm [0,3,5,6,128,131,133,134] / [0..7], r<=4; pair [0..7] / [0,3,128,131], r<=3. The explicit point on each curve is independently verified (points-verified.gp), and local denominator at a good prime, with incompatible torsion reduction bound at another good prime, proves non-torsion. Pair r>=1 (p13 denominator, p19 good #24 or16); norm r>=1 (p313 denominator, p13 good #12), augmentation even since rank E_+(K)=0 (same base and proof as v179). Hence norm augmentation rank 2 or 4, and pair rank between 1 and 3. The native full 2-descent (not needed for these bounds) yields pair Selmer dimension 5 with tested quotient Cassels pairings +1; unlike v179 no rank-one upper bound was established this time. Total upper bound 7. Neither the complete-point theorem nor the QC inequality follows just from these upper bounds.

This distinction matters: the algebraic reduction is general, the favorable rank computation for the first inverse is not automatic. Further descent or additional constraints are required for this second example.

## Sources and reproduction

Baba–Granath DOI https://doi.org/10.4153/CJM-2008-033-7 (generic marked D10 model), Schembri https://arxiv.org/abs/1804.07225 (prior genuine modular QM surfaces), project v145, v172, v176, v179. Classical elementary abelian character decomposition; explicit invariant/differential and 3-isogeny descent were independently audited. Run `node field.js`, `node search.js`, then `gp -q exact.gp`, `gp -q ray.gp`, `gp -q kummer.gp`, `gp -q isogeny.gp`, `gp -q points-verified.gp` from this folder. Native 6.2 Ultra and root calculations independent in implementation and seed. 