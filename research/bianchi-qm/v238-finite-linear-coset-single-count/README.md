# v238 — Finite single-prime-count certificate for a fixed field and ramification set

## Result

The positive-density squared trace congruence of v235 can be strengthened into an effective, though astronomically impractical in its naive bound, finite certification procedure. Unlike the cubic-trace test of v136, only the point count over the base residue field is required at each selected prime, and no Picard-18 certificate is assumed; unlike a finite experiment at randomly selected primes, this certificate has a proved finite bound.

Fix a number field L containing K and a coefficient prime ℓ at which the target compatible system has the strong independent projective monodromy of v235; work over a finite extension E of Q_ℓ containing the matrices of W0. Fix a finite set S of finite places of L including all primes above ℓ and 2 and the bad/ramified places of the target. Consider candidate smooth projective X/L satisfying Moonen's hypotheses of v235 and of fixed b₂(X)=b, with good reduction outside S. In particular a regular double-plane K3 family with resolution smooth outside S has b=22; if the fourteen basic divisor classes are marked as in v136, one may instead work with their rank-eight orthogonal complement M, since the algebraic part contributes an integral multiple of p to the unnormalized trace at good primes. Put b=rank of whichever weight-zero carrier M is chosen, and C=b+4.

There is a computable finite set T of good places of L of absolute residue degree one, depending on L,S,E,ℓ,b (and not on the particular X) such that the following implication is rigorous:

    h_v² ≡ u_v² mod p     for every v∈T
    ⇒ the target has an elliptic/QM realization over K,

where h_v=p Tr M(Frob_v), u_v=p Tr W0(Frob_v), p=Nv. In the K3 family the congruences are just one evaluation of the sextic Hasse–Witt coefficient from v235 at each v. If M is the basic complement, the omitted divisor trace is itself a multiple of p, so the same congruence can be tested without separately counting the divisor part.

## Construction of the finite witness set

Define the virtual character polynomial

    Θ(g)= ∏_{ε∈{±1}} ∏_{m=−C}^C (Tr M(g)−ε Tr W0(g)−m).

At any good absolute-degree-one place, the Weil bounds |h_v|≤bp, |u_v|≤4p imply that the squared congruence is equivalent to Θ(Frob_v)=0 exactly, because a congruent choice of sign has integral quotient m between −C and C. Conversely if Θ(Frob_v)=0 then the squared congruence holds without using those bounds.

Write d=2(2C+1), the total degree of this polynomial in the two traces. Expanding it expresses Θ as an integer linear combination of the traces of actual tensor representations U_ij=M^{⊗i}⊗W0^{⊗j}, i,j≥0, i+j≤d (U_00 is trivial). Their dimensions are b^i 4^j. There is no assumption of irreducibility of these tensor powers.

Choose Galois-stable O_E lattices in all blocks (compactness gives them), and let R be the O_E-span of the tuples of matrices of the joint representation ⊕ U_ij, viewed inside the direct product of the integral matrix algebras. R is a unital algebra, since the span of group images is closed under multiplication. It is finite free of rank at most

    D = Σ_{i,j≥0, i+j≤d} b^{2i} 4^{2j}.

If λ is a uniformizer of O_E and q_λ its finite residue-field size, R/λR has at most q_λ^D elements. The image of the absolute Galois group in (R/λR)^× therefore cuts out a finite Galois extension D_X/L of degree at most q_λ^D, unramified outside S. The reduction map is continuous: R is a finite lattice in the E-span of the matrix tuples and λR is an open subgroup of R. This construction does not need pro-2 image or an explicit determination of D_X.

Let D_all be the compositum of all Galois extensions of L of degree ≤q_λ^D unramified outside S. This is a computable finite extension by a standard effective form of Hermite–Minkowski. For clarity, bounded relative degree bounds the local discriminant exponents at every member of S (e.g. the different bound e−1+e v(e) for the totally ramified part of an extension of local fields), and outside S the discriminant is trivial. Hence absolute discriminants and degrees are bounded; the usual effective number-field enumeration with bounded degree/discriminant, followed by testing the L-structure, normality and ramification, constructs a finite list. This may be infeasible for the displayed bound but terminates in principle. D_all contains every possible D_X.

Choose one prime of absolute degree one outside S, unramified in D_all, for every conjugacy class of Gal(D_all/L). Chebotarev gives a positive density of primes for each class; absolute-degree-one places of L have density one among its prime ideals, so the procedure of enumerating rational primes and their degree-one factors terminates. Call the union T.

## Correctness proof

Let Λ:R→O_E be the O_E-linear functional equal to the given integral combination of the traces of the blocks. Its value on the tuple ρ_joint(g) is exactly Θ(g). If Λ≠0, its image is a nonzero ideal λ^a O_E. Dividing by λ^a and reducing modulo λ gives a nonzero linear functional on R/λR. Since the images of Galois span R/λR, some group element has a tuple with nonzero reduced value. Its image in (R/λR)^× factors through D_X and hence D_all. The selected Frobenius in the corresponding conjugacy class of Gal(D_all/L) has the same reduced trace-functional value: each trace is invariant under simultaneous conjugation by group images, also after scaling and reducing. If all selected squared congruences hold, all their exact Λ values vanish, contradiction. Thus Λ=0, and Θ(g)=0 identically.

In particular the squared trace congruence holds at all good degree-one places of L. The positive-density theorem of v235 applies, giving actual potential abelian occurrence and then the elliptic/QM classification over K. At no point does comparison of a finite but uncertified initial prime range suffice; only the constructed witness set is guaranteed.

## Converse/completeness in the fixed candidate family

Suppose an actual X contains W0 after finite restriction (as the v235 trace criterion would imply). The rank-four rigidity proof of v235 shows that the entire nontrivial transcendental piece after sufficiently large finite restriction is this one W0, with algebraic complement. There cannot be two copies of W0 because each ordinary W contributes a slope-zero dimension whereas H² has only one (equivalently by the preceding Newton-polygon argument). The W0-isotypic subspace on a finite normal restriction is therefore unique, G_L-stable, and its action is W0⊗η for a finite scalar character η by Schur's lemma, since W0 itself extends to G_L. Orthogonality implies η²=1: the restriction of the nondegenerate polarization to W0 is nondegenerate because it is self-dual and occurs with multiplicity one. Thus the remaining normalized representation has finite image, and at each good degree-one place its trace is an algebraic integer; it is rational as the difference of the rational normalized trace of M and ±Tr W0, and is therefore an integer. Hence h_v≡±u_v mod p at every such place. This proves completeness of the finite T test for potential Asai occurrence in a candidate X of the specified type, not existence of such an X for every target.

In particular one can enumerate fields L, finite sets S and fixed regular branch sextics with good reduction outside S, and verify the finite test. This is a semidecision for finding the geometric occurrence, not a terminating uniform decision procedure on every Bianchi input. Constructing the witness set in a practical manner is an independent major problem. When a larger field is explicitly available where the divisor complement is pointwise fixed and the sign twist killed, ordinary linear trace comparison h_v=u_v+(b−4)p is a much smaller test by the same method. The squared-congruence polynomial avoids having to know that extension in advance.

## Related work and limits

The finite algebra-of-matrices trace comparison is standard Faltings–Serre reasoning; v136 §4 used a more efficient pro-2 Frattini tower for its cubic trace polynomial. Here the bounded-degree enumeration of all possible residual quotient fields removes that particular residual-image hypothesis, and the new single-base-field-count polynomial comes from v235. The highly inefficient bound is deliberate; one should not confuse this mathematical finite certificate with a feasible exhaustive search. The product approach was independently audited by GPT-6.3, which also produced the following much stronger linear-coset method. Prior-art audit and external peer review remain necessary.

The choice of S is essential: demanding local congruences at a finite list of primes via CRT while allowing uncontrolled bad reduction outside S does not satisfy the hypothesis; such an approach enlarges the witness set and cannot certify occurrence by this argument.

## Stronger finite linear-coset certificate (no high tensor powers)

The high-model independent audit found a useful compression while preserving **the same squared congruence at each selected prime**. It reduces the rank of the comparison algebra to b²+17. The bound is 501 for full K3 H², or just 81 for the rank-eight basic complement, instead of a rank bound coming from tensor degrees 106 or 50.

Choose one good absolute-degree-one place v₀ of L, away from the coefficient prime, at which the two rank-two target factors are both ordinary. Such places exist by the rational trace ordinary-density argument. Write g₀ for an actual Frobenius representative and y₀=Tr W0(g₀)=a_v a_cv/p₀. Because p₀>2 and does not divide a_v a_cv, 2y₀ is not an integer. Fix an integer n≥1 so that:

- all integers −C,…,C are distinct modulo λ^n,
- 2y₀ is not congruent modulo λ^n to any integer j with |j|≤2C.

This is a finite calculation; explicitly choose n strictly larger than the valuations of all nonzero integer differences (each |j|≤2C) and of the finitely many nonzero 2y₀−j. The place v₀ and n depend on the target and coefficient field but not on the candidate X.

Let H be the kernel of G_L→GL_b(O_E/λ^n)×GL_4(O_E/λ^n) for M,W0. It is normal of index at most q_λ^(n(b²+16)). On the coset g₀H, both trace values are fixed modulo λ^n. Among the elements of this coset satisfying the squared-congruence-derived exact equality x−εy=m with ε=±1 and |m|≤C, there can be at most one choice (ε,m): if two signs are equal, reduction modulo λ^n separates the two integers; if they differ, their two equations imply the forbidden 2y₀≡±(m₁−m₂). The same reasoning applies to their conjugates, by trace invariance.

Use the small comparison algebra

    R_H = span_{O_E}{ (M(h),W0(h),1): h∈H }
         ⊂ Mat_b(O_E) × Mat_4(O_E) × O_E.

Its rank is at most b²+17. Let H₁ be the kernel of H→(R_H/λR_H)^×. Conjugation by G_L preserves H, R_H and λR_H, so H₁ is normal in G_L. The index bound is

    [G_L:H₁] ≤ q_λ^(n(b²+16)+b²+17).

The finite extension for H₁ is unramified outside S. Consequently construct D_all and the test set T exactly as above, using this new much smaller bound (no virtual tensor powers). For every h in H, T contains a prime whose Frobenius class in Gal(D_all/L) projects to the conjugacy class of g₀h in G_L/H₁. Conjugate its actual Frobenius by a G_L element to have the form g₀h' with h'≡h mod H₁. The squared congruence at this prime gives an equality x−εy=m. All these selected equalities on g₀H have the *same* sign and offset by the uniqueness argument, and there is at least one.

Consider the integral linear functional

    Λ_{g₀}(X,Y,z) = Tr(M(g₀)X) − ε Tr(W0(g₀)Y) − m z

on R_H. For every h∈H, its class in R_H/λR_H has a group-tuple lift h' as just described at which Λ_{g₀} is exactly zero. If the functional were nonzero divide by the minimum λ-valuation of its image ideal; the resulting nonzero mod-λ functional would vanish on every group tuple modulo λ, impossibly because they span. Thus Λ_{g₀}=0 on R_H and

    Tr M(g₀h) − ε Tr W0(g₀h) = m    for all h∈H.

Since H has finite index, its Zariski closure contains the identity component of the full joint monodromy. The equality therefore holds on the component g₀G^0, exactly what the matrix-coefficient proof of v235 requires. No assumption that a finite quotient is a 2-group or that its residual algebra agrees with the reduction of the ambient matrix algebra is made. The completeness argument for potential occurrence is unchanged.

### Complexity and a numeric illustration

For full H², b=22 gives rank≤501; for the marked basic complement b=8 gives rank≤81. If an admissible coefficient prime can be chosen with n=1 (e.g. a sufficiently large good coefficient prime avoiding the finitely many numerators 2a_v a_cv−jp₀ and all nonzero differences of possible offsets), the residual extension degrees are bounded by q^1001 and q^161 respectively. These are still enormous, but the comparison algebra now has rank linear in the original dimension squared, not in its fiftieth or hundredth tensor power.

In the exact D31 5050.10-c example the split p₀=7 has product of traces 1 (see v236 series.log), y₀=1/7. At coefficient 2 over Q₂ and b=8 (C=12), n=8 suffices and is the smallest n satisfying these two basic separation requirements for this choice of p₀: j=−18 gives 2−7j=128, so n must exceed 7, while none of |j|≤24 gives a numerator divisible by 256. This yields exponent 8·80+81=721 in the finite-field-size bound. Use this numeric illustration only when the chosen coefficient realization has the requisite compatible Q₂ form and strong irreducibility/monodromy for the theorem; otherwise use an admitted good coefficient prime and recompute n.

This fixed-coset compression is the stronger theoretical conclusion of the second independent reasoning round. It does not make the Hermite computation practical, and it creates no candidate sextic from a previously unrealized input. The next task is to exploit residual image structure and the Hasse–Witt polynomial to replace this general-purpose bound with a tractable exact search.
