# All-prime mod-4 characteristic tests: an elementary radical criterion

Notation and assumptions from README: a genus-2 candidate marked by the semisimple S₃ double U² on its 2-torsion; an integral target trace a of determinant p lifting U at good odd, degree-one places. Finite exceptional primes of singular/non-integral models may be omitted. No mod-4 basis identification or characteristic-zero occurrence is inferred from a Frobenius coefficient congruence.

## Orientation on the odd-trace primes

In Kbar fix cyclic labels of the two 3-orbits such that a generator r acts as (123)(456) on the finite roots α₁,…,α₆. Let P=Π_(1≤i<j≤3)(αᵢ−αⱼ)·Π_(4≤i<j≤6)(αᵢ−αⱼ), and d be the discriminant of a cubic defining the residual S₃ extension. Then P∈K: in the two-triple case any element acts with the same sign on each; in the regular case r preserves both, and a transposition exchanges triples while reversing both cyclic orders. Replacing r by r⁻¹ also reverses both signs. Changing the projective coordinate preserves its squareclass: the total exponent of det M is 6 and the variable denominators for each root have exponent 2. Scalar twists of the sextic do not affect the statements.

At a good odd prime with Frobenius a 3-cycle, a is odd and none of the six branches is rational. Put χ for the residue quadratic character and n for the number of nonsquare fibers on the rational projective line. Thus b₁=2n−(p+1). Since the sextic leading scalar appears p+1 times including infinity, it drops from the product of local signs. Finite-field factorization then gives

    (−1)^(1+b₁/2) = χ(−1) Π_(x in P¹) χ(c f(x))
                   = χ(−1) χ(Π_i(α_i^p−α_i)) = χ(−P).

For an ascending 3-cycle the product of the three differences is the ordered Vandermonde; an inverse cycle contributes its negative; both cycles invert simultaneously. This proves the formula without using any Kummer conventions. It also holds over any good odd finite residue field with q in place of p.

An orthogonal Artin defect W with the rational trace assumptions of README therefore must have det W = χ_(−P) or χ_(−Pd): its orientation is forced at every 3-cycle prime by the modulo-4 Euler coefficients. Indeed a quotient quadratic character trivial on all lifts of r must kill the residual kernel (compare g and gη), hence is a character of S₃, whose only quadratic character is sign. Chebotarev supplies these comparisons when only Frobenius values are given. Without a prescribed W, the signs on the 3-cycle primes already extend to a global character for every marked curve; they are not a separate incoherence obstruction.

A separate binary-matrix calculation in orientation.py checks the same sign on the marked field: on the kernel of the branch permutation, write N=(g−1)/2 mod 2, t=χ_(−1) as an additive bit. The ten eᵢ−eⱼ for i<j≤5 in an odd monic model give the oriented characters kᵢⱼ. Reversing a pair adds t. The Kummer pairing on the diagonal is the sum of the oriented differences. For h=(123)(456), tr(hN)=t+k12+k13+k23+k45; the four differences represent P modulo squares after moving root 6 to infinity. If γ reduces to h, then γ³ lies in the kernel and tr(hN(γ³))=(tr(γ⁴)−tr(γ))/2 modulo 2. Newton gives tr(γ⁴)≡2 mod4 since b₁ even and b₂ odd. This recovers the preceding orientation. The elementary point-count proof is sufficient and independent.

## The two rational branches at a transposition

For the **two-triple marking**, let τ be a transposition, T=S^<τ>, and α,β the branches fixed by τ (one from each triple). Write f(X)=(X−α)(X−β)G(X), monic. Define

    Q=G(α)G(β) ≡ −f′(α)f′(β) in T*/T*².

At a τ-prime over K, the unique degree-one T-prime w reduces α,β to the two distinct rational roots λ,μ and G to two monic irreducible quadratics. With n the number of nonsquare nonbranch fibers, b₁=1−p+2n. The scalar c appears an even p−1 times (infinity included). Over Fp with λ,μ deleted, the product of (x−λ)(x−μ) is −1/(λ−μ)². Each irreducible quadratic contributes residue sign −χ(−1) over the *whole* field, since its two roots differ by a trace-zero element of Fp² whose square is a nonsquare in Fp. Their signs multiply to 1. Deleting λ,μ gives χ(Q). It follows exactly that

    (−1)^(b₁/2) = χ_w(Q).

Therefore the following all-prime statements hold up to finite bad places:

* For the regular branch, the unconstrained prime-by-prime mod4 O₂ test always passes.
* For the two-triple branch, the same test passes at every good prime **iff Q is a square in T**. If Q is in dT*², its failure density among all base primes of K is 1/2; if it is neither square class 1 nor d, it is 1/4. Indeed τ base places biject with the degree-one T-places inert in S/T up to density zero (any unramified transposition base prime has exactly one such degree-one lift). On those T-places the failing sign is χ_Q=−1. Chebotarev over T gives the densities, including the independent quadratic extensions case.
* For **literal doubled Frobenius polynomials modulo 4**, rather than six O₂ possibilities, one further requires −P∈K*² or dK*² in either marking. This condition is necessary and sufficient on the odd-trace places by the first argument. On even-trace places the exact double requires (0,2), precisely the same preceding condition; at odd-trace places it requires (2,3). This is a test of degree-four characteristic polynomials only, NOT a mod-4 isomorphism of Galois modules over a chosen lattice.

## Direct constructions and pilot

* For paired triples βᵢ=M(αᵢ), P≡d det(M) in K*/K*² by the ordinary fractional-linear difference formula. Translation M:x↦x+t has P=d, so exact doubled mod4 is impossible over the D31 field (−1 and −d both nonsquares). If r generates T and f is the D31 cubic, the transposition square class simplifies to t⁴−((3r−1)²−2f′(r))t²+f′(r)². On the 144 t checked in residual.gp all 144 are independent of d, so all 144 have exact failure density 1/4. See cubic-square.gp.
* For regular roots αᵢ±√d(v₀+v₁αᵢ+v₂αᵢ²), writing r for a root and Tr r for the cubic trace, P=d Norm_(T/K)(1−d(v₁+v₂(Tr r−r))²). To see this, factor the difference of two roots in each triple by αᵢ−αⱼ, taking products in conjugate pairs. The expression does not depend on v₀. For pure shifts by ±t√d, P=d too, independently of t, and the same all-parameter obstruction to literal doubling applies.
* **Positive family:** pick βᵢ=t−αᵢ with disjoint triples. Then P=−d, and Q=[Π_(j≠i)(αᵢ−αⱼ)(αᵢ+αⱼ−t)]², with the square root invariant under τ and therefore in T. Thus every good prime characteristic polynomial of c f(x)f(t−x) is congruent modulo 4 to the *literal doubled target*, for every such parameter and every lift ρ of the residual U with cyclotomic determinant. It also has the geometric involution x↦t−x. This is a modulus-four Frobenius matching construction, **not an elliptic/QM realization or a mod-4 module-isomorphism theorem**. The 144 D31 controls passed all 4,488 verified good local comparisons but none survived the unrestricted six-pattern mod8 test; some require p=59 for the first exclusion (anti-shift.gp).

Priority: the ingredients are elementary finite-field products, genus-two 2-torsion, and Chebotarev. The above is an independently derived project criterion; no claim that this point-count congruence or bielliptic family was previously unknown.
