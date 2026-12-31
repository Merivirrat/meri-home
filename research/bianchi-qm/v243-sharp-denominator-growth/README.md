# v243 — Sharp order of the denominator-growth obstruction

## Theorem

In the same setting as v236, assume the genuine rational Bianchi target has no elliptic/QM realization. Fix one regular double-plane sextic H over a number field F and use the degree-one-place denominator function D_H(N) of v236 (exclude the fixed finite bad set). Then the quantified obstruction is

    (1/2 + o(1)) N log N  ≤ D_H(N) ≤ (1 + o(1)) N log N.

In particular the nonoccurrence case has order N log N, not merely D_H(N)/N tending to infinity. The upper bound holds for every H (no nonoccurrence assumption); the lower bound uses the density-one mismatch result of v235–236. It follows that a condition strictly weaker than the v236 bounded exponential denominator requirement already suffices: for a fixed admissible H,

    liminf D_H(N)/(N log N) < 1/2

implies Bianchi occurrence. Under the previously audited conditional-scope v87/v130 transfer, actual occurrence supplies an H with D_H=0, so the same existential equivalence can use this weaker numerical bound. No existence of such H for an arbitrary input is claimed.

## 1. Exact initial-segment local denominator

Let p be odd, w a good degree-one place of F, and identify F_w=Q_p; assume H is integral at w. Write

    f(t)=Σ b_n t^n/n, g(t)=Σ A_n(H)t^n/n,
    a=b_p, b=A_p(H), U=f^(-1)∘g.

Assume a and b−a are p-adic units. For 1≤k≤p put n_k=1+k(p−1) (<p²). Then

    min_{1≤j≤n_k} v_p([t^j] U) = −1        if k=1,
                                  1−k     if 2≤k≤p.        (1)

Coefficients equal to zero are assigned infinite valuation. This refines v236's prime-power identity for the entire range below p².

**Truncated functional equations.** Up to degree <p², f−(a/p)f(t^p) is integral by Euler multiplicativity, since if n=pm<p² then b_{pm}=b_p b_m. The same assertion for g−(b/p)g(t^p) follows already from a direct coefficient congruence, without requiring any extra crystalline comparison: A_{pm}(H)≡A_p(H)A_m(H) mod p. For odd m, write (pm−1)/2=(p−1)/2+p(m−1)/2 and use Frobenius over the residue field F_p. In H^((p−1)/2), the exponents of x,y,z contributing to the coefficient of (xyz)^(pm−1) must each be p−1 modulo p; since the total degree is 3(p−1), each must exactly equal p−1. The remaining coefficient is A_m(H). Even m gives zero on both sides. This proves the claimed congruence.

Put F_a(t)=t+(a/p)t^p, G_b(t)=t+(b/p)t^p. There are strict integral series v_a,v_b through degree <p² such that f=F_a∘v_a and g=G_b∘v_b through that degree. For an elementary proof, solve v+(a/p)v^p=f recursively. The coefficient v_n occurs only linearly in degree n. For n<p, v_n=f_n is integral; by induction the coefficient of v^p at degree n is congruent mod p to zero if p does not divide n, and to v_{n/p}=f_{n/p} if p divides n<p². The truncated functional equation makes v_n integral in either case. The same argument applies to b and g. Inverses of these strict integral truncations are themselves integral.

**Two-term model.** Put V=F_a^(-1)∘G_b=t W(z) with z=t^(p−1)/p. Then

    W+a z W^p=1+b z.

The unique formal W has integral coefficients over Z_p by coefficient recursion and w_0=1. Write c=b−a. Modulo p and z^p, W is 1+c z. Modulo p² and through degree p−1, W^p=(1+c z)^p, since changing W by a multiple of p changes its pth power by a multiple of p². Therefore

    w_1=c,
    w_k ≡ −a binomial(p,k−1)c^(k−1) mod p²,    2≤k≤p.

The binomial coefficient has valuation exactly 1 for this range; hence v_p(w_1)=0 and v_p(w_k)=1 for k≥2. The coefficient of t^{n_k} in V equals w_k/p^k.

**Outer and inner changes.** The original U is v_a^(-1)∘V∘v_b through degree <p². It is not in general valid to assume denominator minima are invariant under *outer* integral substitution, so we check it explicitly. V has only terms of degrees 1 mod p−1. When extracting the t^{n_k} coefficient in v_a^(-1)(V), only powers V^j with j=1+l(p−1), 0≤l≤k, can contribute. The leading j=1 term has the valuation just computed. For l≥2, the extra terms have valuation ≥−(k−l)≥2−k, since the coefficients of W^j are integral. For l=1, j=p and the contributing coefficient of W^p has index k−1. For 2≤k≤p this index is between 1 and p−1 and its coefficient is divisible by p, again giving valuation at least 2−k. For k=1 the only extra contribution j=p is integral. Thus these terms do not cancel the indicated leading term. Inner composition with v_b *does* preserve the minimum valuation of any initial segment, because both substitution and its inverse are linear integral transformations on coefficients through that degree. This proves the ≤ inequalities in (1).

For the reverse bounds, use v236's scaling by π^(p−1)=p. Both scaled logs and the scaled U are integral. Consequently each coefficient has valuation ≥−(n−1)/(p−1), so (1) is already exact for k=1 and all n<n_k in k≥2. For n=n_k, the reduction of the scaled U satisfies ū+ā ū^p=t+b̄ t^p; below p² it has support only in degrees 1 and p. Therefore at n_k with 2≤k≤p the scaled coefficient vanishes modulo π; as its original valuation is an integer it is ≥1−k. This establishes equality.

## 2. Quantitative global consequence

For every good absolute degree-one w, including ordinary or nonordinary, the scaled-log argument gives

    max_{j≤N}(0,−v_w(u_j)) ≤ floor((N−1)/(p−1)).

For p>N the right-hand side vanishes. Let θ_F(X) be the sum of log p over all absolute degree-one prime ideals of F of norm p≤X, with finite excluded set removed. The prime ideal theorem gives θ_F(X)~X, since higher-degree primes contribute o(X). By partial summation,

    Σ_{w degree 1, p≤X} log p/(p−1) = (1+o(1))log X.

This proves the universal upper bound (1+o(1))N log N.

In the nonoccurrence case v235/v236 show that, outside a set of upper natural density zero, b_p is ordinary (nonzero mod p) and A_p(H) does not equal it modulo p. Let M be this density-one set of degree-one primes; its logarithmic prime counting function also satisfies θ_M(X)~X by partial summation. For √N<p≤N/2, p∈M, we have N<p² and k=floor((N−1)/(p−1)) with 2≤k≤p. Equation (1) for the prefix n_k≤N yields

    max_{j≤N}(0,−v_w(u_j)) ≥ k−1 ≥ (N−1)/(p−1)−2.

Summing over this range,

    D_H(N) ≥ (N−1) Σ_{√N<p≤N/2, w∈M} log p/(p−1)
                −2 θ_M(N/2)
           = (1/2+o(1)) N log N.

Thus no quantitative Chebotarev error term or GRH is needed. In fact the contribution of primes in this range alone is asymptotic to (1/2)N log N. The total contribution of smaller primes is not evaluated here beyond the universal upper bound; the exact leading constant of total D_H remains open.

## 3. Exact coefficient check

The companion PARI/GP script extends v236's independent calculation for the exact D31 elliptic example and deliberately unrelated Fermat sextic H=x^6+y^6+z^6. It computes the two logarithms and strict comparison over Q to degree 343. At p=3,7,11,17,19 the ordinary mismatch condition holds. For every k=1,...,p (57 prefixes in total), it evaluates the minimum valuation among all coefficients through n_k. All 57 are equal to (1). The original ten prime-power checks also pass. This is a numerical cross-check of the proved local formula, not a proof of a prime-density assertion.

## Status

The inputs of the growth theorem are precisely the earlier v235–236 geometric-carrier assumptions, the v235 positive-density trace criterion, elementary formal power series, and the prime ideal theorem. It introduces no new auxiliary unproved existence hypothesis. This is a stronger obstruction and a weaker sufficient growth condition for the occurrence problem, not a construction of H or a proof of general Eichler–Shimura. No global priority claim.
