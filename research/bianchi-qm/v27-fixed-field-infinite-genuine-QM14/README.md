# v27 — Infinitely many genuine modular QM14 isogeny classes over one fixed imaginary quadratic field

2026-12-28 (UTC+8). This strengthens v26, conditional on the correctness of the modularity argument there. The mathematical construction was developed with GPT-6.2 Astra Ultra and the exact arithmetic and finiteness argument independently checked. This is not a solution of the general reverse Eichler–Shimura conjecture, nor a claim of global priority.

## Theorem

Over the single field K=Q(w), w²=−107, there are infinitely many pairwise geometrically non-isogenous geometrically simple abelian surfaces with full maximal-order QM by B14 defined over K, each modular and not geometrically isogenous to its conjugate. Consequently there are infinitely many distinct finite-order-twist classes of genuine rational weight-two Bianchi newforms of trivial central character over K that admit QM14 realizations but no elliptic realization.

## 1. An explicit infinite-order translation

Use the full canonical curve X14: y²=−x⁴+13x²−128 and its point P=(5,2w). Let c denote the nontrivial conjugation of K. Its Jacobian J is y²=x³−26x²−343x. The class R=[P−cP] is K-rational.

For the exact calculation, on the chart over Q(i), U=2x²−13−2iy, V=2xU, the equation becomes V²=U³+26U²−343U. At P,cP the two chart coordinates are U_+=37−4iw, U_−=37+4iw and V_±=10U_±. Their difference on the latter elliptic curve uses the secant slope −185/(2iw), giving U_R=−8575/428 and V_R=−852355iw/91592. Transport via (x,y)=(−U,V/i) to J. Thus
R=(8575/428,−852355w/91592).
The chart induces the Jacobian map with the usual subtraction of the basepoint; the affine translation cancels in the difference.

At the prime above 107, J has good reduction (its discriminant is supported at 2,7), x(R) has valuation −2, and R reduces to the identity. If R were torsion, injectivity on prime-to-107 torsion would imply it was 107-primary. At a split good prime above 11, the group J(F11) has order 12; reduction is injective on 107-primary torsion. Hence R is not torsion.

The independently replayed point counts are #J(F11)=12, #J(F13)=18, #J(F23)=24. All three primes split in K, and J has good reduction at them; Direct finite-field addition gives exact orders 3, 6, 3 at 11,13,23 respectively, for either conjugate sign, so 6R already reduces to 0 at all six places.

## 2. An infinite fixed-field family

Write Q0=tau(P) for the v23 seed; if necessary use the same fixed Atkin–Lehner sign adjustment as in v26. Use the natural J-action on the genus-one torsor X14:
Q_n = Q0 + [6n]R, n=0,1,2,....

The points are distinct since R is not torsion. The identification X14_K≅J_K determined by Q0 extends to their smooth proper models at 11,13,23 (uniqueness of the relatively minimal regular model). Thus Q_n and Q0 have exactly the same reductions at every place above 11,13,23, on the full marked Shimura curve rather than merely the forgetful polarization quotient. This transfers the two Newton polygon witnesses at 11 and both projective residual mod-3 witnesses at 13,23 as in v26.

In particular Q_n is non-CM and has geometrically nonisogenous conjugate. Since B14 splits over K, Jordan's field-of-definition theorem supplies a full K-defined maximal QM pair A_n. The compatible geometric principal polarization used in Lin–Yang descends over K, because all geometric endomorphisms are K-defined and one may compare it to any K-defined polarization via the rational endomorphism algebra. Apply the v26 Morita determinant, projective residual comparison, Caraiani–Newton criterion and local compatibility argument: every A_n is modular, with the rank-two L-function equal to that of a genuine Bianchi representation.

## 3. Geometric isogeny finiteness within this family

An infinite set of distinct points on X14 does not on its own prove infinitely many geometrically distinct isogeny classes.

Fix one A in the family. For any A_n geometrically isogenous to A, choose a geometric quasi-isogeny. Conjugation by this quasi-isogeny induces an automorphism of B14 after identifying the two endomorphism algebras with the fixed B14. By Skolem–Noether, adjust the quasi-isogeny by an invertible rational quaternion so that it commutes with the fixed B14 actions.

Because both actions are K-defined, the Galois conjugate of this B-compatible quasi-isogeny is also B-compatible. Their ratio belongs to the centralizer of B14 in End^0(A)=B14, namely Q×. This finite-image cocycle is consequently a quadratic character (possibly trivial). Twisting A_n by this character makes the adjusted quasi-isogeny K-rational; clearing denominators produces an actual K-isogeny to A.

The twist retains the K-defined principal polarization (−1 preserves it). All these twists have good reduction outside the finitely many bad places of A by Néron–Ogg–Shafarevich. Faltings's finiteness theorem for abelian varieties of fixed dimension and polarization degree over K with good reduction outside S gives only finitely many K-isomorphism classes of such polarized twists. Thus there are only finitely many geometric principally polarized isomorphism classes within the fixed geometric isogeny class in our family. The map from X14 to the polarized moduli locus given by Lin–Yang is nonconstant and has finite fibers; each such moduli point is attained by only finitely many Q_n. This proves that every geometric isogeny class occurs only finitely often. Infinitely many pairwise geometrically non-isogenous surfaces can therefore be selected.

If two associated representations differ by a finite-order twist, their compatible systems become isomorphic over a finite extension, and Faltings implies their surfaces are geometrically isogenous. Hence the representations include infinitely many twist classes. As in v26 a matching elliptic curve would imply the surface is geometrically isogenous to its square, contrary to its division endomorphism algebra.

## Scope and priority

This fixed-field infinite geometric-isogeny-class result is strictly stronger than obtaining infinitely many fields or merely infinitely many quadratic twists of one example. The proof is an existence construction; it does not yet give an effective pairwise nonisogeny certificate for every pair of integers n,m, and it does not reconstruct a surface from an arbitrary Bianchi form. It uses the accepted modularity lifting input and exact local specialization of v26 rather than a conjectural modularity statement. Human peer review remains necessary.

Previous literature: Schembri, https://arxiv.org/abs/1804.07225, proves explicit genuine modular examples; Cremona–Dembélé–Pacetti–Schembri–Voight, https://arxiv.org/abs/1907.12103, use positive-rank Shimura curves to seek finite examples; LMFDB conjecture 25, https://lmfdb-conjectures.org/conjectures/25/, discusses infinite fixed-field twist families. None of the reviewed statements establishes this exact fixed-field, geometrically nonisogenous infinite family. This is not an exhaustive priority determination. Faltings, *Finiteness Theorems for Abelian Varieties over Number Fields*, introductory theorem (c): https://www-fourier.univ-grenoble-alpes.fr/~lefourns/contenu/Zywina/Faltings.pdf. Other ingredients and references are as in v23–26.
