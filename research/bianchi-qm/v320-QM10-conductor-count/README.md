# QM10 conductor-aspect lower bound, conditional on uniform Mordell

Fix K=Q(√−3). Let N_QM(X) count distinct quadratic-twist classes of genuine, non-CM, rational parallel-weight-two Bianchi newforms over K with trivial central character, having a full division-QM10 realization and at least one representative of level norm ≤X. (Counting up to K/Q conjugacy as well only changes constants.)

**Conditional theorem.** Assuming uniform boundedness of rational points on curves of fixed genus over number fields of bounded degree, there is a positive c such that N_QM(X)≥c X^(1/6) for all sufficiently large X. The **conductor envelope** N(n_π) ≤ C H(u)^24 for an explicit height-density-one QM10 family is unconditional. Neither statement is an asymptotic in conductor for all QM systems, nor an elliptic realization density for all Bianchi forms. The recent formal results on uniform Mordell are the only additional nonclassical assumption in the lower-bound statement.

## 1. A homogeneous sextic family with a degree-six bad-prime support polynomial

Use the exact descended family of v306, based on [Baba–Granath, Theorem 4.8](https://doi.org/10.4153/CJM-2008-033-7). Put s=√−3, A0=4/3+s, B0=2/3−4s. Parameterize the conic B²+2A²=−50 by the slope u of the line through (A0,B0):

    Q=u²+2,
    A_num=A0 Q−(4A0+2uB0), B_num=B0 Q−u(4A0+2uB0),
    A=A_num/Q, B=B_num/Q.

The marked star is T=A²+27. Over L=K(δ), δ²=−10, the fixed b=(10+5s+(5−s)δ)/7 has norm 5. The reciprocal identity and strict descent verified in v306 apply with s0=Bδ/10, t0=A²/5, r=A/b. The descent factors h=c r³=5/b² and w=−t0³ c²=−b²/5 are constants (here c=5b/A³ as in v306). Hence e=1+1/w and k0=1+h are fixed nonzero constants.

The descended sextic is

    G_u(X)=Q² k0² e (δ−X)^6/(2δ)^6 · f_{s0,t0}((δ+X)/(r(δ−X))).

The extra Q² is a square scaling. Each coefficient of f_{s0,t0} at degree i divided by r^i is polynomial of total degree at most two in A and B (the powers of A cancel against r and the residual factor is either constant or A); family.gp expands exactly. Therefore the displayed binary sextic has coefficients polynomial in u of degree at most four, in K. Homogenize them in primitive homogeneous coordinates u=a/d to degree four. This is again a square scaling by d⁴ when d≠0. Clearing fixed coefficient denominators needs only a fixed square independent of (a,d). Omitting finitely many degenerate parameter values yields the actual genus-two model with full marking on the non-CM, free-automorphism locus as in v306. The model's abelian surface is potentially good everywhere.

More importantly, its homogeneous binary discriminant has support of degree only six, not 40. Write H = A_num² + 27Q². The exact identities from family.gp are

    Disc_X(G_u)=constant · Q^12 H^4,
    deg Q=2, deg H=4, both squarefree and coprime.

The factorization over K consists of u²+2 with multiplicity 12 and four different linear factors of multiplicity four; the log lists all factors. Independent derivation: the original f satisfies t0=s0²−5 and another exact resultant computation (disc-identity.gp) gives

    Disc_X(f_{s0,t0}) = 3435973836800000 · (s0²−5)^15 (5s0²+2)^4.

Under the displayed fractional-linear change, the determinant factor in the binary sextic discriminant is (2rδ)^30, and the scalar r^(−6) contributes r^(−60). Thus nonconstant scaling r^(−30) precisely cancels t0^15 since t0=A²/5. Since 5s0²+2=T=H/Q², the remaining square scaling Q² contributes Q^20 and the expression is Q^12 H^4 as above. Exactly the same identity holds after homogenization, so no extra factor at infinity. Both resultant identities are derived from polynomials, not discriminant data sampled on specializations.

Let R(a,d) be the degree-six homogeneous polynomial (QH)_hom with its fixed denominators cleared. Let S be a finite set including coefficient denominators, the nonzero constant in the discriminant identity and small rational primes ≤7. Outside S, a parameter can have bad reduction only at primes dividing R(a,d): if it does not divide R(a,d), the binary sextic has unit discriminant and residue characteristic not 2, so its smooth compact hyperelliptic double cover and its Jacobian have good reduction. This criterion includes a simple point at infinity.

## 2. Conductor envelope

Write u=a/d with (a,d)=O_K, possible since K has class number one. With the normalized absolute multiplicative height, H(u)=max(|a|,|d|) for primitive integral coordinates (complex absolute value, units have norm 1). Since R has homogeneous degree six,

    |Norm_K/Q R(a,d)| ≤ C1 H(u)^12.

All relevant constants depend on this one family. For any prime of residue characteristic p>7, potential good reduction gives finite inertia on V₂(Jac). A finite wild pro-p image injects into GL₄(F₂) because the reduction kernel is pro-2; the latter group has order 20160, with prime factors 2,3,5,7. Thus the wild inertia image is trivial. The four-dimensional Tate representation has tame conductor exponent ≤4; a split-prime Morita representation has dimension two and occurs twice in the full compatible system, so its conductor exponent is ≤2. This uses the usual conductor independence of the prime of the Tate module and equality of levels/conductors for the automorphic system from v306. No estimate for a minimal genus-two discriminant is required.

At each v in the fixed set S there is a uniform conductor bound for all members of this potentially good family. Choose an odd ℓ different from the residue characteristic. The finite inertia subgroup of GL₄(Z_ℓ) injects into GL₄(F_ℓ), since the kernel 1+ℓM₄(Z_ℓ) has no torsion. The extension obtained locally from ℓ-torsion has bounded degree, and its inertia restriction on the Tate module is trivial. A fixed p-adic field has finitely many extensions of any bounded degree; therefore the union of upper-ramification breaks relevant to these finitely many possibilities is bounded. This bounds the Artin exponent uniformly at v. Hence

    Norm(n_π) ≤ C_S · Norm(rad (R(a,d)))²
                 ≤ C2 H(u)^24.

We do not assert that any of these upper exponents are optimal. In particular a global quadratic twist can sometimes reduce the conductor further.

## 3. Counting independent packets, rather than only parameters

By the two-dimensional Weil-restriction and Hilbert irreducibility argument of v308 and the absolute-height parameter count of v310, there are ≫ B⁴ parameters u∈K of height ≤B with independent conjugate A4² projective mod-3 images. Concretely primitive coordinate pairs a,d in a bounded four-integer-coordinate box have asymptotic positive density (Möbius inversion in O_K and finite unit ambiguity). Over Qbar their two independent conjugate ratios are algebraically independent; the joint regular cover becomes the product of two A4 covers, and adjoining the two denominator coordinates is purely transcendental. Quantitative Hilbert irreducibility excludes O(B^(7/2) log B) pairs, so the primitive, bounded-height population remains ≫B⁴. A finite number of singular or nonfree moduli parameters has no effect.

It is NOT justified to regard every such parameter as a distinct twist class automatically. To control repetitions, take the fixed Galois closure Y of the marked level-3 four-line cover over K. It is regular A4, degree 12, with four inertia groups of order three on the genus-zero base, hence genus 5 by Riemann–Hurwitz. For each image-full parameter u write L_u for its projective splitting field. K already contains ζ3, so [L_u:K]=12 and [L_u:Q]=24. Each parameter with splitting field L lifts to points on the same fixed Y(L): the whole unramified 12-point Galois fiber splits over L. Distinct parameters give distinct fibers. No uniform bound on L's discriminant was assumed.

Apply uniform Mordell in the form U(g,d) bounding the number of rational points on all smooth projective geometrically integral genus-g curves over degree-d number fields. Here g=5,d=24 are fixed, so at most U(5,24)/12 parameters at full projective image can have any one fixed L. Quadratic twists of a cuspidal Bianchi form with absolutely irreducible projective residual image preserve the splitting field; the two determinant-cyclotomic representations differ only by a scalar character and absolute residual irreducibility guarantees the projective semisimplification is independent of lattice. Counting up to K/Q conjugation, use at most two such fixed fields instead. Consequently the density-one height family supplies ≫B⁴ genuinely different twist classes (and conjugacy classes if desired). With B=(X/C2)^(1/24), they all have a representative with conductor norm ≤X. The asserted exponent is 4/24=1/6.

## 4. Recent input and limitations

Uniform Mordell follows conditionally from weak Lang by Caporaso–Harris–Mazur and the bounded-field-degree version of [Pacelli](https://arxiv.org/abs/alg-geom/9601004). A recent independently kernel-checked formal result of Alpöge–Anonymous–Claude, rewritten by Luke Sernau, explicitly states a uniform bound depending only on genus and number-field degree; [Sutherland's verification and statement](https://math.mit.edu/~drew/abc-lean/) list mordell_uniform and mordell_uniform_explicit (Ackermann-type bound). We retain the conditional label because independent kernel checking is not itself a review of the informal theorem and its whole development. OpenAI's claimed strong Bombieri–Lang theorem is an alternative route to the fixed-degree uniformity via those classical conditional implications. We do not claim any new proof of uniform Mordell.

This is a partial quantitative result related to the [LMFDB conjecture on elliptic realization density one](https://lmfdb-conjectures.org/conjectures/25/): it gives a lower bound for genuine QM packets, not a comparison to the total number of rational Bianchi newforms. It is compatible with QM packets having density zero by conductor. The discriminant and conductor envelope are unconditional and exact in scope; the power-law lower bound depends on the new uniformity input. No worldwide priority or additions to the frozen catalogue are asserted.
