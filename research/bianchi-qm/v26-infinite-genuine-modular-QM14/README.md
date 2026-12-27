# v26 — Proven modularity of an infinite family of genuine division-QM14 surfaces

2026-12-28 (UTC+8). This is a new synthesis of the v23–v25 constructions with Caraiani–Newton's automorphy lifting theorem, checked independently by a native GPT-6.2 Astra Ultra research agent and the root task. No appeal to an unverified OpenAI Millennium-problem preprint is needed. The lifting theorem, Shimura moduli theory and earlier examples are prior work. We have not established priority for the exact family below; do not describe it as a world-first theorem or as a solution of the general reverse Eichler–Shimura conjecture.

## Theorem

Put
f(t)=−t⁴+13t²−128, K_t=Q(sqrt(f(t))),
tau(x,y)=((14x−2y)/(x²+4), 14[(4−x²)y+x(3x²−44)]/(x²+4)²).
For every integer t≡5 mod 368368 (368368=1232·13·23), let Q_t=tau(t,sqrt(f(t))) on X_14. The construction in v23 gives a geometrically simple abelian surface A_t/K_t with maximal-order multiplication by the rational indefinite quaternion division algebra B14. Its rank-two compatible system is **automorphic**, arising from a cuspidal weight-two Bianchi eigenform F_t with trivial character and rational Hecke eigenvalues. Its L-function satisfies L(A_t,s)=L(F_t,s)², with matching local factors. F_t is non-CM and is not a finite-order twist of base change from Q. No elliptic curve over K_t has L-function L(F_t,s).

There are infinitely many distinct imaginary quadratic K_t, with pairwise geometrically non-isogenous A_t. Thus this is an explicit infinite construction of geometric realizations and genuine rational Bianchi forms across varying fields. It is not a construction from an arbitrary given Bianchi eigenform, nor a proof of the general Eichler–Shimura conjecture.

The concrete t=5 curve is the sextic in v24 with optimized scalar twist d' in v25; its modularity follows even without the general specialization argument. The exact level at 2 remains one of two possibilities described in §5; existence and uniqueness of its matching automorphic representation do not require enumerating a Hecke matrix at this level.

## 1. A modularity criterion for full K-QM

Let K be imaginary quadratic. Let A/K be a geometrically simple abelian surface whose full geometric endomorphism ring is a maximal order O of an indefinite rational division quaternion algebra B, with all endomorphisms defined over K. Assume 3 does not divide the discriminant of B. Write T_3(A)≃Z_3²⊗U for the standard left O⊗Z_3≃M₂(Z_3)-module decomposition, where U=eT_3(A) for a rank-one matrix idempotent and G_K acts on U. Then U is a G_K-stable free Z_3-lattice of rank 2.

**Criterion.** If the restriction of the residual Ubar to G_{K(ζ₃)} is absolutely irreducible, then A is modular over K in the rank-two sense.

We explain this consequence of known results in detail; it is not a new automorphy lifting theorem.

- For a K-defined polarization, the Rosati involution restricted to an indefinite quaternion algebra has orthogonal type (in particular the compatible polarizations used here have involution b↦μ⁻¹ bar(b) μ, μ²=−D). On the rational standard M₂-module it is the adjoint for a nondegenerate symmetric form S. The Weil pairing on V₃(A) factors as S⊗ω, where ω on U⊗Q₃ is alternating and nondegenerate. Preservation up to cyclotomic multiplier gives det(U)=ε₃ exactly. Thus the dual ρ=U∨⊗Q₃ has inverse-cyclotomic determinant, as required by Caraiani–Newton (CN). The mod-3 determinant of Ubar is the cyclotomic character.
- A full-QM surface has potentially good reduction everywhere: after a semistable extension, any nonzero toric part of rank at most 2 admits a unital action of B defined over the base field, which would embed a quaternion division algebra in M_r(Q), r≤2, impossible. This also follows from the standard potential-good-reduction theorem for QM surfaces. At places above 3 the splitting idempotents of O⊗Z₃ extend to the good abelian scheme after finite extension, splitting its p-divisible group into two isomorphic height-two, dimension-one factors. Hence ρ is potentially crystalline with both labelled Hodge–Tate weights (0,1), in the cohomological convention of CN. Locally the factor is either ordinary (slopes 0,1 and connected–étale filtration) or supersingular (slopes 1/2,1/2). In the latter case no ordinary crystalline filtration with weights 0,1 is possible even after extension; the Newton slopes would be integers. Thus potential ordinarity of ρ is exactly explained by the geometric ordinary reduction type.
- CN Lemma 6.2.2 applies to Ubar over the quadratic field K and shows it is decomposed generic. Since K is imaginary quadratic, ζ₅∉K. Apply CN Proposition 6.1.6 to Ubar with the partition of places above 3 into potentially ordinary and potentially supersingular ones (multiplicative subset empty). Take F_avoid to contain the finite residual field and K(ζ₃,ζ₅). The proposition produces a soluble CM extension L/K disjoint from F_avoid and a modular non-CM elliptic curve E/L, matching Ubar|G_L, with good ordinary or supersingular reduction as prescribed and with decomposed generic residual representation over L. Disjointness retains absolute irreducibility on G_{L(ζ₃)}.
- For π_E of PGL₂ over L, CN Lemmas 6.1.3 and 6.1.7 give the regular algebraic weight-zero automorphic representation matching the dual Tate representation of E, and unramified local factors at places above 3 (therefore monodromy zero). Its attached p-adic representations have exactly the prescribed potential ordinarity. These are the local matching conditions in CN Theorem 5.2(6b). Both residual conditions in Theorem 5.2(3),(6d) hold. Conditions (4),(5) are vacuous because p=3 and the residual determinant has order dividing 2. Conditions (1),(2) follow from the geometric rank-two representation with inverse cyclotomic determinant and potential good reduction. Thus CN Theorem 5.2 applies to ρ|G_L and proves cuspidal automorphy over L.
- Soluble descent for GL₂ (ACC+23, Proposition 6.5.13(2), as used in CN's own proof of Theorem 6.1) descends ρ to K. This requires irreducibility on the soluble CM extension, already ensured by residual irreducibility. If a Galois closure is needed, retain irreducibility there by the geometric endomorphism condition and apply soluble base change/descent: after every finite extension the full geometric endomorphism algebra is B, so Faltings implies irreducibility of the multiplicity-two-dimensional representation over Qbar₃. The descended representation is cuspidal, weight zero, and has trivial central character by its determinant. In classical Bianchi language it is parallel weight two.
- The rank-two compatible system of a maximal-order QM surface has rational integral good-place polynomials. One way to see the trace rationality is that the full monic integral Frobenius polynomial is the square of a monic quadratic: half its linear coefficient is rational and integral as a sum of eigenvalues. Its determinant is the cyclotomic one. Chebotarev and compatibility therefore identify the automorphic system and rank-two constituents at every auxiliary ℓ. For each finite place use ℓ different from its residue characteristic and not dividing D. Varma's semisimplified Weil local-global correspondence identifies the underlying Weil representations. Since A has potential good reduction, its local representation has zero monodromy, and Frobenius eigenvalues have equal absolute value (take a power over a good-reduction extension). A rank-two Weil–Deligne parameter with nonzero monodromy has Frobenius eigenvalues with absolute values differing by the residue norm. Thus the automorphic parameter also has zero monodromy, giving full local agreement. It follows that L(A,s)=L(F,s)² with rational Hecke field and the expected conductor equality. This is the same purity reasoning used in the Oct. 4 OpenAI preprint, but that preprint is not an input to this proof.

References: CN arXiv:2301.10509v4, especially p.76 Theorem 5.2, p.92 Proposition 6.1.6, Lemma 6.1.7 and the proof of Theorem 6.1, and p.93 Lemma 6.2.2. ACC+23 arXiv:1812.09999 Prop. 6.5.13(2). We checked the actual printed residual bars in CN Theorem 5.2 (not just OCR); its hypotheses really are residual as used above. CN has an accepted Cambridge Journal of Mathematics manuscript dated 2026.

## 2. Explicit residual witnesses for the t=5 curve

Use the exact Frobenius polynomials from the v25 optimized twist at the two good split primes (13,w−6) and (23,w−10):

|q|rank-two trace a|char. polynomial|
|---:|---:|---|
|13|1|X²−X+13|
|23|−1|X²+X+23|

The new arithmetic verifier independently counts the genus-two curve over F13 and F23 (12 and 26 points respectively; the four-dimensional trace is twice the indicated integer).

At 13 the discriminant 1−4·13=−51 has 3-adic valuation exactly 1. A matrix that is scalar modulo 3 has discriminant divisible by 9, since (a−d)²+4bc is then divisible by 9. Thus the residual matrix at this prime has one repeated eigenvalue, but is not scalar. Its projective order is exactly 3.

At 23 the polynomial modulo 3 is X²+X+2, irreducible over F3. A root in F9 has norm −1, so λ⁴=−1 and its order is 8. The ratio of the two conjugate eigenvalues has order 4 (λ/λ³=λ⁻²). The projective order is 4, and the fourth power of the matrix is −I.

The projective image is a subgroup of PGL₂(F3)≃S4 containing elements of orders 3 and 4, hence has order divisible by 12. There is no index-two subgroup of S4 other than A4, which lacks elements of order 4. Therefore the projective image is full S4. Since −I is already in the image, the linear image is GL₂(F3). On G_{K(ζ₃)} the image is then SL₂(F3), absolutely irreducible (the upper and lower unipotents have different fixed lines). The criterion of §1 proves modularity of Jac(C').

Because End_Qbar^0(A)=B14 and A is geometrically simple, the constituent stays absolutely irreducible after every finite extension (Faltings and the split-factor decomposition). Thus the form is not CM. If it were the twist of a classical base change, its conjugate rank-two compatible system would differ by a finite character; after finite base extension the Tate modules would agree. Faltings would imply geometric isogeny A~A^c, disproved by the mixed Newton slopes at 11. If any elliptic curve realized its L-function, Chebotarev and Faltings similarly give A~E², contradicting geometric simplicity. Thus this is a genuine rational Bianchi newform in the precise QM-only sense, even though its huge Hecke eigenspace has not been computed.

## 3. Infinite family: transfer the residual witnesses by specialization

Refine v23's progression to t≡5 mod 368368. In particular f(t)≡1 mod13 and ≡9 mod23, both nonzero squares. These primes split in K_t, and at the chosen prime choose a square root branch congruent to the seed value 2w₅ where w₅²=−107 (choose w₅=6 mod13 and 10 mod23). The denominator t²+4 is a unit. The full moduli points Q_t reduce to the same points as Q_5 at these respective primes; explicitly affine coordinates (11,8) mod13 and (5,3) mod23 (verified in verify.js).

There is a possible sign convention j=±x/4 between the Lin–Yang principal-polarization coordinate and the quartic model. Fix a single Atkin–Lehner adjustment w2^e (e=0 or 1) for all t so that the Lin–Yang j-coordinate of the adjusted Q_5 agrees with the value x(Q_5)/4 used in v24. The two possible points above the polarization quotient differ only by w14, which gives the same polarized moduli image; choose one consistently. Because these involutions are defined over Q, all local equalities of reduced moduli points persist. They preserve the geometric isogeny class, so all genuine non-isogeny conclusions of v23 persist. With this convention the v24 geometric polarized Jacobian, equipped with the transported marking, represents that adjusted point; all its endomorphisms are K_5-defined by v24. Thus the moduli comparison can be made with the geometric reduction of the actual explicit A_5.

At good quaternion primes 13 and 23, the canonical moduli curve and its explicit smooth proper quartic model agree (uniqueness of the relatively minimal regular model). Equality of geometric moduli points gives an isomorphism of the geometric reduced QM pairs. For A_5, both reductions are ordinary with rank-two polynomials X²−X+13 and X²+X+23. The geometric reductions are isogenous to squares of ordinary elliptic curves, so their geometric rational endomorphism algebras are M₂(F_p) where F_13=Q(sqrt(−51)), F_23=Q(sqrt(−91)); here the notation F_p is a number field, not the prime residue field. The centralizer of B14 in M₂(F_p) is precisely F_p: B14⊗F_p maps isomorphically to M₂(F_p). The group of geometric automorphisms preserving the marking is thus the unit group of an order in F_p. Neither field is Q(i) or Q(sqrt(−3)), so these groups consist exactly of ±1.

A_t has potential good reduction. Over a finite Galois local good-reduction extension, transport its geometric special fiber with QM marking to the special fiber of A_5. The local Galois descent action on these fibers is semilinear over the residue-field closure. Comparing the two actions after transport gives a geometric automorphism of the marked pair, hence only ±1. Reduction of prime-to-p Tate modules is functorial; applying the O⊗Z₃ rank-one idempotent, the two local rank-two representations agree projectively, and differ at most by a sign character (at these chosen places K_{t,v}=Q_p=K_{5,v}). In particular Frobenius lifts (whether or not the K_t-model itself has good reduction at the place) give the same determinant p and traces up to signs. The discriminant at 13 stays −51 and the residual projective order 3 remains. At 23 the irreducible mod-3 polynomial becomes X²±X+2, whose eigenvalues still have order 8 and ratio order 4. Hence every member of the progression has residual image GL₂(F3), and the criterion in §1 applies.

This establishes modularity for the infinite family, not merely for the template. The v23 Schur/simple-root argument still applies to the nonconstant polynomial f(5+368368n), supplying infinitely many different K_t; the mixed Newton polygons at 11 and pairwise geometric non-isogeny arguments from v23 are unchanged.

## 4. Scope and prior art

The proof combines our explicit family with published/accepted general modularity-lifting results, rather than calculating level-8-billion Bianchi spaces. Earlier authors including Boxer–Calegari–Gee–Pilloni and Schembri constructed genuinely modular fake elliptic curves; Schembri gave exact matching modular forms for D=6,10. Infinite quadratic twists of a single example over a fixed field are also known, but those are geometrically isomorphic. Our progression gives pairwise distinct geometric isogeny classes over varying fields. An exhaustive priority analysis is still needed. We only claim the verified implication for the explicit family, not that this is the first such result in the literature.

This is a meaningful forward construction of automorphic forms that have only the QM alternative, with an exact proof of automorphy and exclusion of elliptic realization. It does not prove the reverse statement for arbitrary rational Bianchi forms. A next problem is to reconstruct surfaces starting from specified residual/Hecke data, and to extend the criterion when 3 and 5 ramify in the quaternion algebra.

## 5. Refine the level shortlist of the t=5 curve from four to two

This is an independent wild local refinement of v25's bound. Let J2,J4,J6,J8,J10 be Liu's weighted invariants, obtained from the exact Igusa–Clebsch values of the v24 sextic:
J2=I2/8, J4=(4J2²−I4)/96, J6=(8J2³−160J2J4−I6)/576, J8=(J2J6−J4²)/4, J10=I10/4096.
Write L4=J2²−24J4, L12=−8J4³+9J2J4J6−27J6²−J2²J8. These auxiliary invariants are denoted I4,I12 in Liu (not the same I4 as the Igusa–Clebsch convention). Since the integral basis is 1,(1+w)/2, at inert 2 the valuation of (a+bw)/d is min(v₂(a−b),v₂(2b))−v₂(d). The exact v24 values yield
(vJ2,vJ4,vJ6,vJ8,vJ10,vL4,vL12)=(2,1,2,0,6,6,12).
All following expressions are homogeneous of total weight zero and so unchanged under quadratic twist or scaling the weighted invariants.

In residue characteristic 2, Liu's 1993 Theorem 1(V) uses ε=4 and I_{2ε}=J8. The required three strict inequalities from (4) have valuations
4vL4−2vJ8=24,
4vJ10−5vJ8=24,
4vL12−6vJ8=48.
The two further nonnegative inequalities have valuations 12vL4−4vJ10−vJ8=48 and 4vL12−4vJ10−vJ8=24. Thus the geometric stable fiber has two smooth elliptic components (both j=0 by their product and sum). Liu p.216 (v) gives the unique node's thickness
(4vJ10−5vJ8)/(12·4)=1/2
in the normalized valuation v₂(2)=1. A stable model over an unramified extension cannot have fractional node thickness; a separating node thickness is an integer in an unramified discrete valuation ring. A finite extension over which a stable model exists must have even ramification degree.

From v25 the finite prime-to-2 inertia image is cyclic of order dividing 4 in the centralizing definite quaternion algebra of discriminant 7. Order 1 would give good reduction by Néron–Ogg–Shafarevich, which implies semistable/stable reduction of the curve by Deligne–Mumford, impossible over the unramified base. Order 2 must be scalar ±1 (the only nontrivial involution in the division algebra). After unramified extension this scalar inertia character extends to a quadratic local Galois character (or directly extend on a Weil group choosing a Frobenius lift). Twisting the curve by that character would kill prime-to-2 inertia, hence give good Jacobian reduction; geometric stable-node thickness is invariant under twist, a contradiction. Thus the inertia image is exactly C4. Its character on rank-two factor has order 4. It cannot have conductor exponent ≤2, since U1/U2 has exponent 2 and residue-field units have odd order in the unramified 2-adic base. It has exponent ≤4 by the U4=(U2)^4 argument. The two inverse characters contribute the same conductor, so m∈{6,8}. Neither alternative is decreased by quadratic twist: a quadratic character is trivial on squares (if the order-four character is nontrivial on U2 due to a square from U1 it cannot be killed there); any quadratic character is trivial on U3.

For this exact curve the proved modular representation has level
N=(2)^m(7)^2(29,w−26)^2, m=6 or 8,
with level norm 8,270,811,136 or 132,332,978,176. We do not assert which of the two occurs. This improves v25 without ever equating 2-torsion inertia to prime-to-2 inertia.

## Sources and reproducibility

- A. Caraiani, J. Newton, *On the modularity of elliptic curves over imaginary quadratic fields*, accepted CJM manuscript: https://arxiv.org/abs/2301.10509v4 ; https://spiral.imperial.ac.uk/entities/publication/37d35cb0-d7cd-4bb1-aee9-f5a7c5e1aa09
- Allen et al., *Potential automorphy over CM fields*, Ann. Math. 197 (2023), Proposition 6.5.13: https://arxiv.org/abs/1812.09999
- Varma, *Local-global compatibility ... when ell≠p*, Forum Math. Sigma 2024: https://doi.org/10.1017/fms.2024.7
- Schembri, *Examples of genuine QM abelian surfaces which are modular*: https://arxiv.org/abs/1804.07225
- Molina, *Ribet bimodules and the specialization of Heegner points*: https://arxiv.org/abs/0912.5217
- González–Rotger: https://arxiv.org/abs/math/0612732; Lin–Yang: https://arxiv.org/abs/1807.00466.
- Q. Liu, *Courbes stables de genre 2 et leur schéma de modules*, Math. Ann. 295 (1993), 201–222, p.204 Thm.1 and p.216(v): https://www.math.u-bordeaux.fr/~qliu/articles/genre2.pdf
- Previous v23–v25 commits: 46ed1c05bc4c2386ef70baaebf4e3a598bc712b8, 821afbbdc45c7a6e67d5f2bf763df4ebeff8a39d, 9e43fce149a3e6d30e904b075531858065a797d4. Verify.js here independently recomputes the two residual traces, mod-3 witnesses, congruence specializations and Liu valuations; exact reconstruction and other local calculations are in the earlier verifiers.

Priority and terminology must remain precise. This proof package is a substantial candidate original contribution, pending human peer review and systematic prior-art verification. No external submission or contact has been made.
