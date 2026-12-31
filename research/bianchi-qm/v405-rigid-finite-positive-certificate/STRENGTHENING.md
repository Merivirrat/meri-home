# Rigid filling: remove the trace-unit hypothesis and sharpen depth loss

Two improvements to README.md. All other hypotheses and scope remain as stated there. In particular unit Fricke determinant is required; this note does **not** solve existence of a relative filling.

## 1. At most quartic correction for the projective centralizer

Keep only unit Delta in the two residual tests. The two normalized geometric SL_2 generators A,B modulo pi^m still generate M_2(S_m), by the trace Gram identity. Their **projective** centralizer C_m injects into {+1,-1}^2: any representative of a centralizing projective class conjugates A and B to scalar multiples of themselves, and determinant gives scalar squares equal to 1. In this local ring of odd residue characteristic the two square roots of 1 are precisely +1 and -1 (one factor of (s-1)(s+1) is a unit). The two signs are multiplicative, and their common kernel is the ordinary matrix centralizer, hence scalar because A,B generate M_2. It follows that |C_m|<=4, without assumptions on unit traces.

After the geometric congruence of README.md §4 let P,Q denote the two projective representations of pi_1(U_{K'}) modulo pi^m, now agreeing exactly on the geometric normal subgroup G. For g arbitrary put c(g)=Q(g) P(g)^-1. Conjugating P(G)=Q(G) shows c(g) centralizes it, so c(g) belongs to C_m. The conjugation action of P(g) preserves C_m, and
       c(gh)=c(g) P(g)c(h)P(g)^-1.
Thus c is a finite crossed cocycle. Its kernel H is an open subgroup containing G, of index <=|C_m|<=4: equality c(g_1)=c(g_2) is equivalent to c(g_2^-1 g_1)=1. The subgroup therefore corresponds to a number field F/K' of degree <=4. Over pi_1(U_F) the P and Q representations agree modulo pi^m.

At the section u both projective representations are unramified outside the fixed set S' of README.md §5: one is the prescribed target, the other an actual rank-two subquotient or dual of the cyclic-cover Jacobian with fixed good-reduction support. Consequently c on G_{K'} is 1 on every inertia conjugate outside S'. Therefore F is unramified away from S'. This uses only the section's unramified properties: the original P_n need not extend to an integral model on the whole punctured line.

There is an effective finite list of all such F, including nonnormal fields: by bounded local different exponents and relative Hermite-Minkowski applied to degree <=4, enumerate the fields with allowed relative discriminant (or take their normal closures of degree <=24). For each one apply the trace-order comparison in README.md §5 to the restricted target and cyclic fiber, using primes outside the extended bad support. Target Frobenius traces at F-primes come from its compatible system by the usual powers recursion. Take the maximum m_0 of the finitely many comparison thresholds, so it is still computable *before* seeing the filling. Then exact adjoint comparison, ordinary-factor extraction and descent give actual occurrence over K as before. This removes the >=2 unit traces assumption entirely; residual absolute irreducibility of the two loop lifts (unit Delta) suffices. No unbounded base extension is used.

## 2. Improved explicit bound on the depth n required

Recall Q>1 odd, polynomials F(X)=T_Q(X)-X and G(Y)=F(Y^2-2), and v_pi(pi)=1, extended to M_*.

The polynomial F is squarefree: in the identity
       z^Q F(z+z^-1)=(z^{Q-1}-1)(z^{Q+1}-1)
the two factors have simple roots and intersect only at z=+/-1, since gcd(Q-1,Q+1)=2. At those two points the map z->z+z^-1 has ramification index 2, canceling the double order of vanishing. At all other roots this map is unramified and vanishing is simple. Hence roots of G have multiplicity <=2 (only the root Y=0 can be double).

For distinct roots r=s+s^-1 and r'=t+t^-1 of G, the identity
        r-r'=(s-t)(1-(st)^-1)
expresses the difference as two nonzero root-of-unity differences. A nontrivial root of unity xi satisfies v_l(1-xi)<=1/(l-1): it is zero if the order has prime-to-l part >1, and if its order is l^a then the valuation is 1/phi(l^a) by the cyclotomic polynomial. Therefore the largest pairwise valuation of distinct roots of G satisfies
        C <= 2 e(M/Q_l)/(l-1).
Given x_i with v_pi G(x_i)>=n>2Q C, there is a root r with v_pi(x_i-r)>C. For every other distinct root the distance valuation is <=C, by the ultrametric inequality. The multiplicity of r in G is at most 2, so the factorization yields
        v_pi(x_i-r) >= (n-2Q C)/2.
In particular it suffices to take
        n_0 = 2 m_0 + ceil(4 Q e(M/Q_l)/(l-1)) + 1
instead of n_0=2Q m_0 in README.md. Here m_0 may be the maximum over the bounded quartic extensions in §1. This sharper threshold handles collisions of reductions and the possible double root automatically and is independent of the finite-level monodromy class. It is still effective rather than a claim of practical size.

Independent root review rederived the cyclotomic power trace polynomial and multiplicities, the cyclic-cover local exponent pairs (including the infinity scalar from the change z=t v), the scalar sign centralizer and crossed-cocycle index, and the uniform bounded-ramification correction. The finite-ring Gram/inner-automorphism argument and the E_* norm bound in the auxiliary-prime trace comparison were also checked. The stronger threshold requires only unit Fricke determinant; the earlier trace-unit hypothesis in README is superseded by this supplement. No existence of the needed finite filling is asserted.
