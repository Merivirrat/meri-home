# Variable geometric carriers with one rank-one inertia direction: integral extraction and an effective occurrence theorem

For a fixed rational weight-two Bianchi target satisfying the hypotheses of v359, it is enough to produce a possibly varying sequence of abelian varieties of subcritical dimension and height with one rank-one semistable inertia direction. Their other bad reduction places need not be fixed. We give an effective finite threshold using classical isogeny estimates. This is a sufficient criterion, not a construction of these carriers for arbitrary f.

## The integral extraction theorem

Let K be a number field, p>=5, and rho:G_K->GL2(Z_p) have cyclotomic determinant, with absolutely irreducible residual representation. Assume that at a fixed place v not over p an inertia element tau has primitive unipotent rho(tau) (nonidentity even mod p). For n>=1 let L_n=K(P rho mod p^n). Suppose A/K has dimension g and is semistable at v with toric rank one, and

    L_n subset K(A[p^infty]).

Then A has a unique K-simple isotypic factor B with toric rank one, of multiplicity one. Take B as the actual connected abelian subvariety of A given by the rational idempotent after clearing denominators; T_p B is saturated in T_p A. Let d=dim B. Then End_K B=Z; there is a free rank-two G_K-stable subquotient D_n of B[p^n] with

    D_n = (rho mod p^n) tensor eta_n,    eta_n^2=1.

In particular L_n is already contained in K(B[p^n]). If d>=2, then

    p^((2−2/d)n) <= b_0(B/K) and <= b_0(A/K),

where b_0(X/K) is a uniform upper bound on the minimal degree of a K-isogeny from a variety K-isogenous to X back to X. Consequently p^n>b_0(A/K) implies d=1 and gives an actual elliptic curve over K, which upon a quadratic twist has p^n-torsion isomorphic to rho mod p^n.

### Isotypic factor and primitive rank-one roots

The joint field containment gives a continuous epimorphism psi from the compact Galois image Gamma on T=T_p A to the projective target mod p^n. The target mod p contains PSL2(F_p): a primitive unipotent and a conjugate with different fixed line exist by residual absolute irreducibility, and their full root groups generate SL2(F_p). The pro-p congruence kernel of Gamma must map trivially to the target mod p (there is no nontrivial normal p-subgroup of that projective group). Thus the reduced map is already defined on Gamma mod p.

At tau the source is 1+N, N^2=0, rank N=1, by semistable monodromy, and N cannot be zero since the target is nontrivial. Toric rank is additive in the isogeny category, so the unique isotypic factor B of toric rank one has multiplicity one and all others have good reduction at v. Every K-endomorphism of B acts on its one-dimensional toric character space; the resulting unital map from the division algebra End_K^0(B) into Q is injective, hence End_K^0(B)=Q and End_K(B)=Z. Since the quotient A/B has good reduction, the line im N is in V_p B. The necessary semistable inertia description is classical SGA 7 IX, see also [Arias-de-Reyna–Gajda–Petersen, Proposition 1.1](https://arxiv.org/abs/1201.2335).

Choose a primitive e generating the saturation of im N and rescale the rational alternating polarization form omega so that tau acts as

    t_e(x)=x+omega(e,x)e.

The form need not be integral on all of T. For every a in Gamma, u=ae is primitive, the conjugation relation is

    a t_e a^(-1)(x)=x+chi_p(a)^(-1) omega(u,x)u,

and omega(u,T) is integral because the conjugate preserves T. All conjugates lie in T_pB. Choose f=ae whose target primitive root center is independent of e's center mod p. These target transvections do not commute, so their source reductions do not commute; hence omega(e,f) is a unit. This gives an integral decomposition T=U+Uperp, U=Z_p e+Z_p f, with orthogonal projection P to U given by the unimodular alternating pairing. Z_p powers of the two conjugate root elements generate SL2(U), acting trivially on Uperp.

### Correct integral parameter, not just the residual parameter

Over R=Z/p^n, align the two target root lines by projective conjugation, then use a diagonal change to align the first primitive parameter. A primitive unipotent's projective centralizer over R is its root group: if HMH^{-1}=lambda M, comparing the invertible trace 2 gives lambda=1, and direct computation gives equal diagonal entries and zero lower entry. Two transverse root groups have trivial joint projective centralizer.

For transverse roots in the source, with a,b units,

    tr(t_u(a)t_w(b))|_span(u,w) = 2−ab omega(u,w)^2,
    t_u(a)=1+a u omega(u,-).

Choose b=2/(a omega(u,w)^2), making the trace zero. By Cayley–Hamilton their product squares to −1 on the plane and 1 on its orthogonal complement. Its square therefore centralizes the two roots. The square of the target product is scalar by the joint centralizer, so the target trace is also zero: Cayley–Hamilton over R shows this because the product is non-scalar mod p, with an off-diagonal entry or diagonal difference a unit. The trace-zero equality uniquely determines the second parameter to all n digits. This proves that psi restricted to SL2(U) is the standard projective reduction, not merely congruent mod p.

For any further u=ae, choose w in U primitive with transverse target center mod p. Its root is already in SL2(U) and omega(u,w) is a unit by the noncommutation argument. Thus Pu is primitive. Since omega(u,Pu)=0, the source root at u commutes with the root at Pu; the target root must be in the root group at Pu by the centralizer. Comparing the trace-zero product with w as above determines its parameter exactly:

    psi(t_u(chi_p(a)^(-1))) = P(t_{Pu}(chi_p(a)^(-1)) mod p^n).

Here the P outside the parentheses denotes projectivization and Pu inside denotes orthogonal projection; this notational distinction is important.

### Orthogonal radical and stable quotient

For two orbit vectors u,u', let s vary over SL2(U). One may arrange z=omega(Pu,sPu') equal to either 1 or −1 since Pu and Pu' are primitive. The target roots are transverse, so the same trace-zero calculation yields

    omega(u,su')^2 = z^2 mod p^n.

But s acts trivially on Uperp, so the left side is (z+b)^2, where b=omega((1−P)u,(1−P)u'). Taking both signs and subtracting gives 4b=0 in R, hence b=0. This proves isotropy of the complementary orbit span mod p^n.

Let L be the orbit span in B[p^n] over R and R_0=(1−P)L. Then L=U_R + R_0 directly, and R_0 is precisely the radical of the alternating form on L. This form descends independently of the lifts: the integral orbit span pairs integrally with all of T, so changing a lift in that span by p^n times any element of T changes its pairing with the span by a multiple of p^n. The form has cyclotomic multiplier, so its radical is G_K-stable. D_n=L/R_0 is free rank two with perfect alternating pairing and determinant chi_p.

The projective action of Gamma on D_n is exactly psi: the explicit parameter equality identifies the induced and target actions on every conjugate root, and two independent original roots have trivial joint centralizer, so each Galois element's actions agree projectively. The linear actions then differ by a scalar character R^*, whose square is one by the determinants; for odd p it is a genuine quadratic character. This also shows that the original mod-p^n B torsion field already contains L_n.

### Isogeny obstruction over the full integral depth

The orthogonal summand U is saturated in T_pB, so R_0 has Smith elementary exponents s_i, 0<=s_i<=n, i=1,...,2d−2 in its complementary free lattice. Write s=min s_i, Sigma=sum s_i. Then L is the direct sum of R² and the submodules p^{s_i}R, while R_0 is the latter submodule alone.

For any K-stable H subset B[p^n], let p^a be its **exponent**, the least positive integer killing every point of H, not its subgroup index. Compose A -> A/H with a return K-isogeny of degree at most b_0(A/K). Since B is the unique simple factor in its isotypic class, the composition preserves the actual subvariety B and restricts to an integer endomorphism [m] with p^a dividing m. The induced map on A/B is also an isogeny. Thus

    p^(2da)/|H| <= b_0(A/K).

The same proof uses B in place of A and bounds by b_0(B/K). For H=L one has a=n, |L|=p^(2dn−Sigma), giving p^Sigma<=b_0. For H=R_0 one has a=n−s, |R_0|=p^((2d−2)n−Sigma), giving p^(2n−2ds+Sigma)<=b_0. Therefore

    log_p b_0 >= max{(2d−2)s,2n−2s} >= (2−2/d)n.

For d=1 the quotient is the whole elliptic curve torsion. This completes extraction.

## Effective occurrence with unrestricted other bad reduction primes

Assume now that rho is pure of weight one, with rational integral Frobenius traces and determinant cyclotomic, unramified outside a known finite S. All these are understood for the Bianchi compatible system in arithmetic convention. Set S'=S union primes above p. Fix once and for all a finite comparison set Tcal outside S': for any two degree-two integral p-adic representations unramified there, their joint Z_p group algebra order has rank at most eight. If the trace-difference functional on this order is nonzero, divide it by the maximal common p-power; its mod-p reduction detects some element of the group image in the units of the quotient order. This group has order at most p^8. Effective Hermite finiteness and Chebotarev give a uniform finite test set covering every conjugacy class of every degree <=p^8 Galois extension unramified outside S'. The test set does not depend on the carrier or its height.

Use the explicit [Gaudron–Rémond, Polarizations et isogénies, Theorem 1.4](https://lmbp.uca.fr/~gaudron/art13.pdf) bound

    b(A/K)=((14g)^(64g²) [K:Q] max{h_F(A), log[K:Q], 1}²)^(2^10 g³).

Their Corollary 1.5 directly gives the sharper stable Faltings height estimate for any abelian subvariety E of A

    H_A = h_F(A) + (1/2) log b(A/K),    h_F(E) <= H_A.

No Bost complement correction is needed. Use original Faltings normalization for both estimates.

**Theorem.** If all extraction hypotheses hold and

    p^n > max{ b(A/K), [K:Q](12H_A+24)/log 2, 4 max_{w in Tcal} sqrt(Nw) },

then an elliptic curve E_0/K realizes rho. In particular this conclusion does not require any bound on the other bad primes of A.

Indeed extraction first produces E/K contained in A whose quadratic twist E_0 has the required mod-p^n representation. Stable height is invariant under twist. If E_0 has potential multiplicative reduction at any w outside S', its p-adic Tate parameter after the local quadratic twist has valuation −ord_w(j); the projective inertia mod p^n triviality forces p^n | −ord_w(j). The denominator contribution of that w to the logarithmic j-height is therefore at least p^n log 2. On the other hand, after passing to an everywhere semistable finite extension the valuation of the minimal discriminant at a multiplicative place equals −ord(j), and at good places is zero. The stable Faltings height formula, in the original normalization, bounds the sum of all these nonnegative denominator contributions by [K:Q](12h_F(E_0)+24). For the archimedean constant see [Löbrich, Definition 2.3 and Remark 2.1](https://arxiv.org/abs/1505.00602): in the usual fundamental domain y>=sqrt(3)/2, the logarithm of |Delta(tau)|y^6 is less than 24, using 12log(2pi)+6log y−2pi y+24 sum_{m>=1}log(1+exp(−2pi m y)). The bound contradicts the threshold. Hence E_0 has potentially good reduction outside S'; its finite inertia image is trivial mod p^n and the congruence kernel 1+pM2(Z_p) is torsion-free, hence it actually has good reduction there.

All common test Frobenius traces now differ by an integer multiple of p^n, with absolute difference <=4sqrt(Nw)<p^n. The traces agree exactly, and finite trace comparison and semisimplicity identify the Galois representations. The compatible systems coincide by common Frobenius polynomials. Exact local conductor and bad Euler-factor statements use the appropriate local-global compatibility, not merely the comparison here.

As a consequence, suppose there is for every n an A_n having the fixed rank-one local degeneration and L_n contained in its full p-torsion tower, but otherwise allowed to vary, with

    g_n^5 log(2g_n) + g_n^3 log max{2,h_F(A_n)} = o(n).

Then for sufficiently large n the displayed threshold holds. This allows bounded dimension and subexponential height, or slowly increasing dimension. One may also control only the unique relevant B_n inside A_n: extraction proves the target field descends to B_n, and the entire threshold may be re-applied to that factor. The other dimensions and bad places in A_n are immaterial.

## Scope and audit

The algebraic parameter identity, passage to the integral radical, exponent-vs-index distinction, and isogeny degree calculation were independently red-teamed. The original Gaudron–Rémond theorem and height corollary were checked directly; Löbrich's normalization difference was taken into account. No unaccepted weight-one realization theorem or effective Shafarevich theorem is required. The crucial still-unproved construction is to obtain these A_n from arbitrary genuine Steinberg Bianchi forms via algebraic correspondences with controlled height and dimension, rather than via artificial Artin coding. This theorem by itself says nothing about the everywhere potentially good division-QM branch, or when no primitive residual inertia exists. We make no claim to have proved general Eichler–Shimura or to worldwide priority.
