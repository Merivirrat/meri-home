# The dual genus-four branch: a rank-zero elliptic certificate

## Result and scope

Let P be the polynomial in data-dual.gp, k=LC((-3131)P), f(X)=k⁸(-3131)P(X/k). Let F=Q(η) with η⁶−2η⁵+η⁴+7η³+24η²+31η+20=0. If h is the unique monic cubic factor of f over F, the elliptic curve E:Y²=h(X) satisfies **E(F)={O}**. The independent sextic 2-descent proves dim Sel₂(E/F)≤2; this file supplies the complementary nonzero Cassels–Tate pairing and trivial-torsion proof. In fact Sha(E/F)[2^∞]≅(Z/2)².

In the v234/v240 reduction, any finite Q-point of the monic dual hyperelliptic curve would have x−T a square in the degree-nine root field, T a root of f. This remains a square in F(T), and its norm to F is h(x). Such a point would therefore furnish a *finite* F-point (x,√h(x)) of E. None exists. Thus that fixed dual genus-four curve has precisely the single rational point at infinity; this depends on the earlier global-square input. It is not a solution of general Bianchi Eichler–Shimura.

## Run

Copy data-dual.gp, models.gp, local.gp, verify.gp to one directory; run with PARI/GP 2.17.2:

    gp -fq verify.gp </dev/null

The expected final line starts 'ALL PASS: Fisher product', with sign −1 and 40 finite places. No numerical analytic rank, BSD, conjectural Sha finiteness, exhaustive search heuristic or external mathematical software is used in this replay. The previous computation of the global 2-Selmer upper bound is a separate prerequisite for concluding rank zero. The Fisher computation alone proves two independent Selmer classes whose pairing is nonzero.

## 1. Three explicit everywhere locally soluble covers

Write g_i for QT1, QT2, QT3 (dehomogenized quartics). For a quartic ax⁴+bx³+cx²+dx+e, the verifier computes I=12ae−3bd+c² and J=72ace+9bcd−27ad²−27b²e−2c³. All three pairs (I,J) agree. Writing X³+a₀X²+b₀X+c₀=h(X), shift X to remove the quadratic term; the code computes s∈F× and verifies that the further rescaling by s²,s³ gives precisely E₀:Y²=X³−27IX−27J. Hence E₀/F is F-isomorphic to E/F, not just a quadratic twist.

The explicit constants ALPHAj are coordinates in the basis 1,τ,τ² for τ³−27Iτ−27J=0. Each α_j has square norm, α₃=α₁α₂. The data PARAMj contain [P,d₁,d₂,w] in this same basis. Define Q(u) and W(u) to be respectively the τ² coefficient and minus the τ coefficient of α_j(u₀+u₁τ+u₂τ²)². The code checks PᵗQP=0, det[P,d₁,d₂]≠0, and, for d=td₁+d₂, verifies as *polynomial identities* that
    z(t)=(dᵗQd)P−2(PᵗQd)d,
    zᵗQz=0,   g_j(t)=w zᵗWz,   and w∈F×².
Thus the conic point and its entire rational parametrization, not just the result of the search which found a point, are supplied. These are the binary quartics for the corresponding x−τ squareclasses: the condition on τ² cuts out Q=0; the coefficient of τ is then minus a square. Conversely the verifier also checks Fisher's cubic invariant z(g_j)/α_j has a square root in the cubic algebra. Independent direct local-solubility checks below avoid relying on the group-theoretic identification to infer that the models are locally soluble.

For each g_j all finite places over 2, bad reduction, or coefficient denominators are included. The program exhibits x∈F (or infinity with nonzero square leading coefficient) giving a nonzero square in F_v, and verifies it exactly. This tests 17,22,22 places respectively. Elsewhere the binary quartic defines a smooth, proper genus-one curve over the residue field of odd characteristic; it has a point by the Hasse bound, which lifts by Hensel. F has no real places.

## 2. The published formula and all local terms

Use Tom Fisher, *On binary quartics and the Cassels–Tate pairing*, Research in Number Theory 8 (2022), Theorem 3.1 and Remark 3.3: https://link.springer.com/article/10.1007/s40993-022-00376-z . Put φ=−τ/3, so φ³−3Iφ+J=0. The verifier constructs Fisher's quartic covariant G and quadratic covariant H, and checks H²=G(1,0)G coefficient by coefficient. Write z_j=G_j(1,0). It finds an exact m in F(φ) with m²=z₁z₂z₃. The φ²-coefficient of (z₂z₃/m)H₁ is compared as an exact polynomial with the supplied GAMMA: they differ only by a single nonzero scalar in F. The code also proves that supplied AA differs from g₂(1,0) by a global square. Scaling GAMMA by a nonzero element of F has no effect on the *product* of local Hilbert symbols, by reciprocity. The g₂ leading coefficient is nonzero.

Thus the multiplicative Cassels–Tate value is the product (AA, GAMMA(x_v,z_v))_v over all v, with (x_v,z_v) an allowed projective parameter on g₁ and GAMMA(x_v,z_v)≠0. The verifier derives all necessary rational primes, rather than trusting the supplied list: characteristic at most 11; primes where g₁ has a denominator or a discriminant valuation; primes dividing AA or its denominator; and primes dividing the content of the integral GAMMA. Their union with the indicated fixed small primes is
    2, 3, 5, 7, 11, 31, 101, 311, 503, 142391, 2425039, 1846921387.
At any other finite place Fisher's Remark 3.3 applies: the smooth reduction has a point avoiding the two roots of the quadratic covariant and lifts; AA and the covariant evaluation are units, hence the Hilbert symbol is +1 at that odd place. All archimedean places are complex. Among the 40 finite places over the listed primes the negative contributions, using PARI's prime ordering, are (2,1),(2,3),(5,5),(101,1),(142391,5),(2425039,1),(1846921387,1), exactly seven. At (101,1), the finite x-coordinate 74 is a witness. The script independently chooses and checks all the local points; it skips a point search only if AA itself is locally a square. The total is −1.

## 3. Group-theoretic conclusion

The Cassels–Tate pairing on Sel₂ is alternating and factors through Sha[2] under the Kummer exact sequence. A nontrivial pairing of two classes gives rank at least two for this binary bilinear form. The independently certified bound dim Sel₂≤2 forces it to be nondegenerate, hence E(F)/2E(F)=0 and Mordell–Weil rank zero. We do **not** assume the whole of Sha finite. Reduction at unramified good places over 11,13,47 gives orders 142,172,43, of gcd one. As e=1<p−1, the local formal reduction kernel is torsion-free, so each reduction is injective on all rational torsion. This proves E(F)={O}. Finally Sha[2]=Sel₂ and has nondegenerate pairing. A point of order four would double to a nonzero element of Sha[2] orthogonal to all of Sha[2] by bilinearity. This rules out all higher 2-primary orders.

The procedure applies to this example; no claim of priority over the literature is made.

## Extra independent checks

* independent-hilbert.gp computes the product without calling nfhilbert. At odd places it uses valuation parities and the quadratic residue of the unit parts. At a dyadic place of ramification e, replace a,b by square-equivalent elements of valuations 0 or 1. The equation X²−aY²−bZ²=0 has a nontrivial solution iff it has a primitive solution modulo π^(2e+3). Projective scaling permits one coordinate to be 1. Conversely some partial derivative has valuation at most e+1 at such a primitive residue vector, so ordinary one-variable Hensel after fixing the other coordinates lifts it. The script enumerates every residue-ring square and all three possible unit charts, independently reproducing the signs at all three dyadic places and the product −1 at all 40 places.
* link-descent.gp independently reconstructs the degree-nine and degree-eighteen field isomorphisms and converts the two exact survivor vectors from the preceding descent (descent-classes.gp) into ALPHA1/ALPHA2 of this certificate, with ALPHA3 their product. Compare descent-classes.gp with the CANDIDATES2 line in the preceding descent's complete-2.log. This direct identity is an additional check; the rank implication actually only needs the earlier upper bound, since the checked nonzero pairing already forces independence.
