# v87 — Rank-18 K3 occurrence, explicit QM Asai projectors and the Clifford filter

29 December 2026. Working research note. The new steps relative to [v17](../v17-k3/) and [v86](../v86-regular-polarized-asai/) are an explicit rational projector for each of the four QM multiplicity lines, the reverse implication for *potential* rank-18 K3 occurrence in the full-QM branch, and the rank-four rational Clifford obstruction. These are derived from classical inputs, not a first-discovery claim, and do not construct a previously unknown elliptic curve or prove general Eichler–Shimura. The arithmetic check is a control from v36. The proof was internally checked; no separate external peer review has been obtained.

## 1. Setting and precise equivalence

Let K be imaginary quadratic, c its nontrivial automorphism, and rho the rational, trivial-central-character weight-two Bianchi compatible system, in the covariant Tate convention (det rho = chi). Assume the two projective factors rho and rho^c have joint connected monodromy PGL2 × PGL2 at the comparison prime, and the regular de Rham and potential irreducibility hypotheses of v17/v28. The normalized weight-zero tensor R = (rho tensor rho^c) chi^{-1} is absolutely irreducible upon any finite restriction at that prime. Equivalent Tate/geometric Frobenius conventions are used consistently for H^1 and H^2.

The following conditions are equivalent under these hypotheses:

(A) There is a non-CM E/K realizing rho, or a geometrically simple abelian surface A/K with all geometric endomorphisms defined over K, an indefinite rational division quaternion algebra B, and V_l(A) = rho_l^{⊕2} after extending coefficients (one prime suffices by v28).

(B) For some finite number field extension F/K, there is a projective K3 surface X/F with geometric Picard rank 18 for which its entire Tate-normalized transcendental H^2 equals R|G_F after extending coefficients, at one comparison prime.

The implication B => A is the spin-lifting and descent argument of v17/v28; it is not a new theorem here. Because the two Asai signs restrict equally to G_K, B does **not** say that either sign has a K3 model over Q. That stronger assertion remains a separate problem. In the elliptic branch the norm Kummer construction in v17 does give a model over Q for the minus sign.

## 2. Actual rational Asai motives on the Weil restriction

Assume A in the division-QM branch of (A), and let Z=Res_{K/Q} A, an abelian fourfold over Q. Write B=(a,b)_Q with i^2=a, j^2=b, ij=-ji. The endomorphisms i,j of A are K-defined and extend functorially as rational endomorphisms of Z over Q. Over K let V1=H^1(A), V2=H^1(A^c); then H^2(Z) has a cross summand V1 tensor V2 of dimension 16. The projector onto it is algebraic/motivated over Q: over K use the Kunneth projectors for the two factors of Z_K=A × A^c, project onto the degree (1,1) part, and descend the invariant projector by averaging. The factor swap in the cross term of the exterior square incurs a minus sign.

On the cross summand put

    I=(i tensor i)/a,   J=(j tensor j)/b,
    P_{s,t}=(1+sI)(1+tJ)/4        (s,t in {+1,-1}).

Here each conjugate factor uses the conjugate action of the *same* marked quaternion algebra. Rational endomorphisms and Tate/Kunneth projectors are interpreted as correspondences; the formulas do not require endomorphisms to be integral. I and J commute and square to 1. These four Q-rational pairwise orthogonal idempotents sum to 1. Over a splitting field, V_i = U_i tensor W, where U_i is the rank-two Galois constituent and W is the two-dimensional trivial multiplicity module for B. On W tensor W, I,J have traces zero, as does IJ. Thus each P_{s,t} has multiplicity rank one and total cohomological rank four. This is exact, not a trace-matching heuristic.

In a split basis i/sqrt(a)=diag(1,-1), j=[[0,b],[1,0]], the simultaneous (-1,-1) line is the exterior line in W tensor W. The other three are symmetric lines. Under a lift of c, the swap on the multiplicity factors has sign -1 on the exterior line and +1 on the symmetric lines. To see that no extra scalar arises, identify the two multiplicity spaces by the chosen Galois coset representative: it commutes with the Q-defined B action, and its square acts through the U_i only. Thus the exterior sign cancels the degree-one wedge sign, giving the following four Q-rational André submotives of H^2(Z):

    P_{-,-}: Asai^+(rho)
    P_{-,+}, P_{+,-}, P_{+,+}: Asai^-(rho).

All four have Hodge numbers (1,2,1) and no rational Hodge classes of type (1,1). For the latter assertion, a rational (1,1)-class in the full cross summand yields a rational Hodge homomorphism H^1(A) -> H^1(A^c) via a polarization; such a homomorphism is induced by an isogeny-category homomorphism of abelian varieties over C. The two simple factors are not geometrically isogenous, by the independent projective factors and Faltings. Therefore the entire cross summand has no rational (1,1)-class. Equivalently, the rank-four Galois summands have no Tate class on finite restrictions.

This gives explicit algebraic input *when the abelian surface is known*. Without (A), the formal tensor transfer itself does not supply Z or these correspondences. No recent general Mumford–Tate or synthetic arithmetic cohomology preprint is invoked.

In the elliptic case Z=Res E has dimension two and the cross summand already has rank four, with Asai^- sign.

## 3. A projective K3 over a number field exists in the known QM case

The following standard period-and-motive argument is included to establish A => B without presuming an algebraic Kuga–Satake correspondence in the Chow category.

Let W be one of the rank-four polarized rational Hodge structures above (weight two), e.g. P_{-,-}H^2(Z). Polarizability follows from being a sub-Hodge structure of H^2 of an abelian variety. Choose the sign of its rational polarization in the intersection-form convention (positive on the real (2,0)+(0,2) plane and negative on the (1,1) plane). Its signature is (2,2). Scale an integral lattice in W to be even (or scale its form by a positive integer); this does not change W as a rational Hodge structure. Its discriminant-group length is at most four. Nikulin's primitive embedding criterion embeds it primitively into the K3 lattice Lambda=U^3 ⊕ E8(-1)^2: the complementary signature is (1,17), rank18, well above length+2. The period line W^{2,0} has the required zero square and positive pairing with its conjugate. By surjectivity of the complex K3 period map it is the period of a marked complex K3 surface X0.

The orthogonal complement of W has integral rank18 and signature (1,17); it consists of rational (1,1)-classes and has a positive square integral class. Thus X0 is projective. Since W has no rational (1,1)-class, NS(X0) has rank exactly18 and its rational transcendental Hodge structure is W. This argument only uses period surjectivity and projectivity criterion, not a supposed algebraic inverse of a period function.

To pass from C to Qbar, use André, *Pour une théorie inconditionnelle des motifs*, Théorèmes 0.6.2 and 0.6.3: Hodge classes on abelian varieties are motivated, and the motive of a projective K3 is of abelian type. Hence the rational Hodge isomorphism T(X0) ≅ W, and its inverse, are motivated maps. The transcendental projector uses the H^2 Kunneth projector and the inverse Gram matrix of a basis of the 18 divisor classes. The latter matrix is nonsingular by the Hodge index theorem. This is the reason one can use T rather than the whole H^2.

Spread the K3, a polarization, those 18 divisors, the finite auxiliary smooth projective varieties and algebraic cycles and the ample classes defining the motivated correspondences for both maps and projectors over a finitely generated Qbar-algebra. Shrink to a smooth connected base carrying smooth projective families; the fixed Z and its rational projectors are constant there. Cohomological operations used to define motivated correspondences (cycle classes, push/pull, products, Lefschetz inverses) are maps of the rational local systems. Their equalities, including composition being the identity on the two projectors, hold at the complex point and therefore on the connected base. Specialize to a Qbar point. The spread K3 still has 18 divisor classes with the identical nonsingular Gram matrix, and their orthogonal complement is isomorphic to the constant W by motivated inverse maps. Since W has no rational (1,1)-class, the specialized geometric Picard rank is still exactly18. All of this finite data is defined over some number field F containing K after enlargement.

The l-adic realization gives the required isomorphism upon finite restriction. In particular both Asai signs admit the specified *potential* rank-18 K3 description. This uses motivic correspondences, not an assertion that the original Hodge isomorphism is algebraic in the stronger Chow sense. It does not yield an explicit projective equation or a bound on F; it also does not give a Q-descent of the K3 itself.

## 4. Recovering the quaternion algebra from any matching K3 lattice

Let X be any surface as in (B), and set T=T_B(X) with its rational intersection pairing q. Let B=M2(Q) in the elliptic case (or the full division endomorphism algebra in the QM case). Then the following hold:

    det(T) belongs to Q^{*2}; det(NS(X)) belongs to -Q^{*2}.
    C^+(T,q) is isomorphic to B × B.
    For each finite prime l, B_l is the degree-two Schur image algebra
    span_{Q_l} rho_l(G_K); in particular it splits at primes split in K.

In the last assertion the de Rham local splitting lemma of v15/v28 applies at the primes where the prescribed labelled Hodge weights hold; for the actual realization over K, splitting by K also follows from the action of B on the two-dimensional Lie algebra of A: a division quaternion over K could not have that module. In the elliptic case B_l is split.

Proof: for QM, over K consider the rational motive Hom_B(H^1(A),H^1(A^c)) (weight zero; Tate normalization). This means B-linear internal Hom, cut out by the commutation equations in the semisimple category of abelian motives. The two rational Betti B-modules are free of rank one; their B-linear Hom is a rational four-space isomorphic to B. At every l its representation becomes (rho tensor rho^c) chi^{-1} over the coefficient closure (possibly dualizing both conventions; the normalized tensor is self-dual). It carries the rational reduced norm form n_B up to choice of B-bases: Galois acts through left and right multiplication by elements of the opposite quaternion algebra, with equal reduced norms, since the two rank-two determinants agree. Thus the norm is invariant in Tate normalization. Betti-etale comparison transports the rational form on the B-module Hom to this norm form at every l. One may similarly use Hom(H^1(E),H^1(E^c)) in the elliptic case, with the usual determinant on the four-space M2.

The comparison-prime equality for X gives equality of good-prime characteristic polynomials after base change to F. K3 transcendental cohomology is semisimple by arithmetic Kuga–Satake and Faltings, and the abelian tensor motive is semisimple. Compatibility plus Chebotarev gives the isomorphism at every l. Here the K3 projector is given by algebraic divisors and H^2, and the other representation is the compatible tensor expression in the actual abelian systems. Absolute irreducibility holds at all l for the normalized tensor: Faltings gives the two strongly irreducible rank-two constituents and excludes potential projective equivalence, since a finite scalar character between the two (equal determinant) would give a geometric isogeny. The connected projective groups are PGL2 (a connected proper algebraic subgroup would preserve a line after finite extension), and Goursat gives independence. The Q_l-isomorphism descends from the coefficient closure by the Hom base-change identity and absolute irreducibility. The respective nondegenerate invariant pairings differ by a Q_l scalar. Thus T⊗Q_l is similar to n_B⊗Q_l for every l.

For a quaternion algebra (a,b), the norm form is diag(1,-a,-b,ab), determinant (ab)^2, signed real signature (2,2) since B is indefinite. Similarity of four-dimensional forms does not change the determinant square class; det(T) is a square in all Q_l, hence in Q. Unimodularity of the K3 lattice gives opposite discriminant forms of the integral orthogonal complements, and the rank18 NS signature is (1,17), so its signed determinant is minus a square. In dimension four, if diag(r,s,t,u) has square determinant, scale by 1/r and rescale the fourth coordinate to obtain diag(1,s/r,t/r,st/r^2), a quaternion norm form. Its two even Clifford components are the same quaternion algebra (-s/r,-t/r): the generators e1e2 and e1e3 have squares -rs and -rt and anticommute; the central volume splits the even Clifford algebra by the two idempotents, giving the same symbols in both. Common scalar multiplication of the form does not alter their Brauer classes. Consequently each component of C^+(T) is locally B_l at all finite primes, and is split at infinity by signature (2,2). Quaternion local-global classification gives C^+(T)=B × B. Finally the full rational Schur algebra of rho_l is the opposite of End_K(A)⊗Q_l in the division case by Faltings/double centralizer; a quaternion algebra is isomorphic to its opposite. The square-discriminant test alone cannot distinguish the branches.

This proof avoids using Artin–Tate or a general MTC preprint. An independent way to see the discriminant condition at a nonjumping odd split good prime of a Q-model is the Artin–Tate formula: after extending the residue field to fix all divisors, put q=p^f and let A,B be the two power traces, both with determinant q. Then P(q)=q^3(A-B)^2 for the rank-four characteristic polynomial. The Brauer-group order is a square, so the absolute NS discriminant is a square up to finite specialization index. This second check needs a nonjumping prime, all divisors fixed, and Artin–Tate; it is not needed for the first proof.

## 5. Exact controls and search implications

The rational norm lattices 2 diag(1,-a,-b,ab) for quaternion discriminants 6,10,14,15,26,38 are respectively:

| D | (a,b) | even Gram diagonal |
|---|---|---|
| 6 | (-1,3) | (2,2,-6,-6) |
|10 | (2,5) | (2,-4,-10,20) |
|14 | (-1,7) | (2,2,-14,-14) |
|15 | (-3,5) | (2,6,-10,-30) |
|26 | (2,13) | (2,-4,-26,52) |
|38 | (-1,19) | (2,2,-38,-38) |

All have primitive embeddings in Lambda by the rank-four criterion. They specify rational lattice types (not unique integral lattices, or explicit K3 equations). For example T=U(2)⊕U(6) and diag(2,2,-6,-6) both have determinant 144 and signature (2,2); first Clifford B is split, second has ramification {2,3}. Both are admissible K3 lattice types. Thus even the exact numerical discriminant, if known without the form, cannot determine elliptic vs QM realization.

Concrete genuine control: v36, K=Q(sqrt(-19)), 2.0.19.1-1849.1-a and conjugate 1849.3-a, full QM6. Here the projector construction makes actual rank-four Asai motives over Q, and §3 proves existence of a potential rank-18 K3 with Clifford components B6. There is no claim that an explicit K3 equation over Q has been found. At split 5 the two good rank-two traces are 1,2, giving the unnormalized Asai polynomial X^4-2X^3-25X^2-50X+625 and P(5)=125. At inert 3, the trace is -3, giving (X^2+3X+9)(X^2-9) for Asai^+, (X^2-3X+9)(X^2-9) for Asai^-. These are predictions for the **known rational abelian submotives**, not independently counted K3 fibers. See v36 for the certified genus-two input.

The accompanying verify.js replays projector identities and simultaneous eigenspaces, the exact rational-prime Hilbert symbols and this split trace polynomial. The previous v15/v28 Frobenius square-discriminant test can now be used directly to reject a prospective K3 Gram matrix: if its Clifford ramifies at l, then any good target v away from l with nonzero square a_v^2-4Nv in Q_l is a contradiction. This is an exclusion, not a positive division proof (v32 provides a different positive test).

Next constructive problem: find explicit projective families with rational T similar to one of the division norm forms and a Q or tightly bounded field of definition; compute intersection lattice and arithmetic Frobenius independently; use an exact comparison criterion. A period-existence argument starting from a known QM A cannot be reversed by simply matching finitely many Frobenius coefficients. The generalized conjecture remains open.

## References and priority

- André (1996), [Pour une théorie inconditionnelle des motifs](https://doi.org/10.1007/BF02698643), 0.6.2–0.6.3 and the definition of motivated cycles. These established results suffice for the complex Hodge isomorphism and spread.
- Nikulin, *Integral symmetric bilinear forms and some of their applications*, [Theorem 1.12.2 and Corollary 1.12.3](https://www.mathnet.ru/links/6be70277d5fefcb9ec6e38d27167ae0d/im1677_eng.pdf); Huybrechts, *Lectures on K3 Surfaces*, period surjectivity, projectivity criterion, lattice chapter.
- Madapusi Pera, [The Tate conjecture for K3 surfaces in odd characteristic](https://arxiv.org/abs/1301.6326), §4, arithmetic Kuga–Satake used in v17.
- Morrison, [On K3 surfaces with large Picard number](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf); Logan–Weinstein, [Higher modularity of elliptic curves over function fields](https://doi.org/10.2140/ant.2026.20.801), rational Picard lattice criteria for product Kummer related surfaces. The split quaternion case is closely connected with these classical constructions.
- Flora Poon, [Kuga–Satake Construction on Families of K3 Surfaces of Picard Rank 14](https://doi.org/10.1002/mana.70173), rank-four specializations and known moduli-domain relations. The known low-dimensional Clifford and spin geometry must not be presented as new.
- [v17 rank-18 sufficient condition](../v17-k3/), [v28 potential realization](../v28-potential-realization-descent/), [v86 Asai sign multiplicities](../v86-regular-polarized-asai/), [v36 control](../v36-genuine-D19-QM6-inverse/).

Priority status: the exact projector formulas and the potential rank-18 converse for the division-QM case are new additions to this project's notes. The elementary Clifford calculation and period/motivic ingredients are established; no comprehensive worldwide priority search or independent peer review has been accomplished.
