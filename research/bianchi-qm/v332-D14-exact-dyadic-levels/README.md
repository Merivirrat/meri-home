# Exact dyadic conductors from a residual projective field and an explicit 3-torsion divisor

This completes the previously missing local calculation of v330 for the D14 exceptional quadratic marked point. For the explicitly specified gamma=161−29s quadratic twist (s²=−29), the level ideal of its rational Bianchi system is **P2^10 P7²**, norm 2,458,624. For the chosen order-eight Hecke untwist of v330 the descending classical weight-two newform has level **2^6·7²·29²=2,637,376**, with even central character of conductor 116 and order 4. No claim is made of identification of the label, a minimal level among all alternative twists, or literature priority.

## Projective inertia from the five-letter field

The descended quintic obtained by exact isomorphism of the graph-exception fields in v326 is T^5+25T^3−30T²−16. The displayed linear and two monic quadratic approximate factors in local-quintic.gp multiply to it modulo 2^30. The sum of valuations of their pairwise resultants is only 2, so multifactor Hensel lifting over Q2 gives actual factors agreeing to precision at least 28; their quadratic discriminants have valuation 4 and unit classes 7 and 3 modulo 8. Thus the local splitting field is Q2(sqrt(-1),sqrt(3)). Its inertia has order two since their product class -3 gives the unramified quadratic; K2=Q2(sqrt(-29))=Q2(sqrt(3)) is one ramified quadratic subfield. Hence the projective residual 5 representation of the marked surface over K2 is unramified.

A full-K QM surface has potentially good reduction, so its Morita 5-adic inertia has finite image in GL2(Z5) after choosing a stable lattice. The residual inertia matrices are scalar, and determinant cyclotomic is trivial on inertia at 2. Consequently all residual inertia matrices are ±I. The first principal congruence subgroup of GL2(Z5) has no nontrivial finite-order element (5-adic logarithm), so finite inertia is actually scalar ±I. This remains true after the gamma twist. Its scalar quadratic inertia character extends to a quadratic character of the local Galois group: it is Frobenius-invariant, and the quotient by inertia is procyclic, so one may choose the value on Frobenius independently. Twisting by it removes inertia, yielding good reduction of the Jacobian by Néron–Ogg–Shafarevich. Hence the same scalar sign acts on every odd Tate module, in particular on the 3-torsion.

## Recover the sign without a dyadic genus-two resolution

For the compact sextic f of v328a, we found the exact decomposition

    f(x) = b H(x)^2 + c U(x)^3
    b = 34682245 - 12761320 s
    c = -33769113 + 9809359 s

with monic cubic H and monic quadratic U printed in three-torsion-cert.gp. Its direct polynomial equality, nonzero b,c, squarefree U and gcd(U,H)=1 are checked with exact number-field arithmetic. We found this by solving the seven coefficient equations modulo small split primes, Hensel lifting the nonsingular solutions, and rational reconstruction via a three-dimensional integer lattice (three-torsion.py). The proof only needs the frozen short identity, not the search.

On the gamma-twisted curve v²=gamma f(x), let D consist of the two points over U=0 with v=sqrt(gamma b) H(x). The function v−sqrt(gamma b) H(x) has divisor 3D−3(∞_+ + ∞_−), since both poles have order 3 (the leading coefficient of f is b+c, with c nonzero). The degree-two divisor D has distinct x-coordinates, and is not a hyperelliptic fiber. By the unique g^1_2 on a genus-two curve, its class relative to ∞_++∞_− is nonzero and thus of exact order 3. Galois acts on this particular point by the quadratic character with radicand gamma b (the sign flip is its inverse). Because we already proved **all inertia acts as a common scalar sign** on the full 3-torsion, this one point recovers the inertia character exactly, even if the local curve has complicated wild reduction.

The cert computes the relative discriminant exponent of K2(sqrt(gamma b))/K2 as 5. Thus the Morita conductor exponent at P2 is 2·5=10. Together with the odd local calculation of v330 the Bianchi level norm is precisely 2^10·49².

## Exact classical dyadic conductor

Let xi be the order-eight ray-class character in v330 with cyclic coordinates (21,3,0) for the ray of modulus P2^5 P29. At P2 its square is unramified (computed from the conductor of 2xi), so on units xi takes values ±1. combined-character.gp computes its values exactly on the finite quotients U_m/U_5, using CRT with residue 1 at P29 and the ray Artin map. The local scalar inertia character recovered by the 3-torsion identity is evaluated on the same units by the Hilbert symbol with radicand gamma b. The product takes both signs on U_3, whereas it is trivial on U_4. Thus the combined local scalar sign after the order-eight untwist has conductor exponent **4**.

For the descending 2-dimensional Q2 representation (v330 cyclic base-change descent), the scalar inertia character on K2 has last upper ramification break 3. The ramified quadratic K2/Q2 has discriminant exponent 2 and upper break 1. Its Herbrand function in upper-to-lower subgroup normalization is psi(u)=u for 0≤u≤1 and 2u−1 for u≥1. The last upper break over Q2 is therefore 2 (psi(2)=3). At the last nontrivial ramification groups the action on the two-dimensional space is nontrivial scalar, so there are no invariants in the entire range 0<u≤2. The Swan conductor is 4, the tame codimension is 2, hence the Q2 Artin conductor is 6. The classical system has odd exponents 2 at 7 and 29 and zero elsewhere by v330, proving the asserted level.

The central character has restriction xi² to K. In the larger explicit ray group at modulus |disc K| Norm(P2^5 P29), solving the norm-pullback linear character equation gives a unique *even* lift to Q. (The other extension differs by the odd character of the imaginary-quadratic K/Q.) Its conductor is 116 and order is 4. The code records its cyclic coordinates (3248,1) in the rational ray group (6496,4); this result uses the exact coefficient normalization of v330.

Replay with PARI/GP from this directory:

    gp -fq local-quintic.gp
    gp -fq three-torsion-cert.gp
    gp -fq combined-character.gp

Optionally run python three-torsion.py to reproduce the initial search; no probabilistic or numerical step is needed for the proof.
