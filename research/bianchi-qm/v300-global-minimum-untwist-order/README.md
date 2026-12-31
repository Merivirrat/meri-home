# v300 — A global minimum-order algorithm for finite untwisting characters

The explicit conductor bound v299 gives a finite-order solution ξ₀ to ξ₀^σ/ξ₀=η for every σ-invariant quadratic Hecke character η of an imaginary quadratic field. Take its 2-primary part, of order 2^k. We now determine the least order among **all** finite-order solutions, without bounding the conductor of a putative better solution in advance. This is a constructive use of the classical description of invariant characters and the local character groups of Q; no historical novelty is claimed.

If η=1 the minimum is one. Otherwise it is a power of two, because the odd component of a solution is invariant and can be removed. For each j=1,...,k let n=2^j and χ_j be the unique even finite-order Dirichlet extension to Q of the invariant character ξ₀^n of K. Existence and uniqueness: the Galois exact sequence for imaginary quadratic K splits at complex conjugation, so we extend trivially on that order-two element; the two choices differ by the odd character χ_K. Then:

    There exists a solution of order dividing n
    iff χ_j is an n-th power in the Dirichlet character group of Q.

Indeed every solution differs from ξ₀ by an invariant finite character, which extends to a Dirichlet character λ. If the candidate has n-th power 1, then λ^nχ_j restricted to K is trivial; the left side is even since n is even and χ_j is even, so it equals 1 over Q. Conversely any λ with λ^n=χ_j^(-1) gives the solution ξ₀·λ|_K of order dividing n. The root λ itself need not be even.

## Computing χ_j in one finite computation

Let M be a known conductor bound for ξ₀. The exact one-dimensional induction-conductor formula gives

    f(χ_j) f(χ_jχ_K)=|disc(K)| Norm_{K/Q}(cond(ξ₀^n)).

Consequently f(χ_j) divides B=|disc(K)| Norm(M). Let R be Cl_M(K), R'=Cl_lcm(M,B O_K)(K), C=Cl_B(Q) (ordinary finite ray, no infinity place, so its characters are even). Norm of an idèle congruent to 1 modulo B O_K is congruent to 1 modulo B; thus the ideal norm gives R'→C. Restriction of characters is dual to this map. Compute both R'→R and R'→C on ideal generators; the equations χ_j∘Norm=ξ₀^n in these finite ray class groups have exactly one solution in C^∨. This algorithm avoids enumerating all Dirichlet characters of every possible conductor.

## Exact local n-th-power test

On the p-adic unit group for odd p we have the product of the finite Teichmüller cyclic group μ_{p−1} and 1+pZ_p. The latter's finite characters form a p-primary torsion group, on which n=2^j acts bijectively. On the cyclic factor a character is an n-th power iff it kills the subgroup of order gcd(n,p−1). At p=2, use Z_2^*={±1}×(1+4Z_2); the character group of the latter is Q_2/Z_2 and multiplication by n is surjective. The only condition is that the character kill the **local** sign element −1. Global evenness alone does not ensure this local condition.

These local conditions are necessary and sufficient by the product description of finite Dirichlet characters. To construct λ when they hold, solve each cyclic congruence and the principal-unit power equation. At every odd prime one may keep the same conductor exponent; at 2 a nontrivial permissible principal-unit conductor exponent c≥3 may increase by at most j. If the local character at 2 is trivial, take the trivial root. No new primes are needed. Taking the 2-primary part of λ still solves the equation for the 2-primary χ_j, if desired. The final character ξ₀·λ|_K has conductor dividing lcm(M, f(λ)O_K), because norm pullback is trivial on units congruent to one modulo f(λ)O_K. This gives an explicit conductor bound for **some globally minimum-order solution**, not just a bound for an arbitrary solution.

Iterating j in increasing order always terminates by j=k, when χ_j is trivial. This proves an algorithm for the absolute minimum order and construction of an attaining character; it does not assert an optimal conductor among attaining characters.

## Reproduction on four instances

The four abstract character inputs and certified ray groups are those in v299. Minimal.gp keeps that ray construction, and adds the common larger ray groups and ordinary rational ray group C. It solves for each even Dirichlet extension via exact ideal norms and bnrchar and tests the indicated roots of unity by CRT, with exact character evaluations. It finds precisely the global minima 2,4,32,8 and exhibits local obstructions for every smaller 2-power. In particular for K=Q(√−102) the putative orders 2,4,8,16 are all excluded at 17; order 2 is also excluded at the dyadic place. No assumption that a minimum occurs in the initial bounded ray group is used.

Replay: PARI/GP 2.17.2, gp -s 512M -fq minimal.gp. This completes the optimization step complementary to the explicit one-ray construction v299. Applying the algorithm to a particular Bianchi form still requires rigorous determination of its conjugacy twist η and of the matching classical form. It leaves genuine non-twisted-base-change occurrence open.
