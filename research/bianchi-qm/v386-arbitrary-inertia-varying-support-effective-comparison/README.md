# Effective varying-support occurrence at arbitrary semistable inertia rank

For a primitive Steinberg target, the rank-controlled Cayley–Hamilton depth theorem v374 permits an occurrence result even when the auxiliary carrier has arbitrary positive toric rank, and its bad places vary. Here we replace the fixed support from v360 by an explicit effective Chebotarev bound depending on the *radical* of that varying support. This is weaker than the unrestricted-other-bad-places results for low toric rank v382–383 in that it imposes a bound on the radical. It covers all toric ranks and does not use an isogeny-height bound.

Fix K and p>=7, and a target as in v359/v364 with primitive common inertia at v not above p, rational integral Frobenius traces and determinant cyclotomic, strong absolute irreducibility, projective monodromy PGL2 and the ordinary-prime input of v359. Let A/K have dimension g, semistable at v of toric rank r>=1. Suppose L_k, the projective target mod-p^k field, is contained in K(A[p^infty]), possibly after recovering a full shorter level from a partial intersection v368. Set a=ceil(k/r).

Let S_A be the union of bad places of A, the fixed target's ramification support and primes above p. Write R_A=sum_{w in S_A} log Nw.

**Theorem.** There is an effectively computable constant C(K,p,g)>0, independent of A and its support, such that if

    a log p > C(K,p,g)(1+R_A),

then rho actually occurs in the sense of v359, and hence the Steinberg target is realized by an elliptic curve over K. In particular, with target, K and p fixed, any sequence with carrier dimensions uniformly bounded, full captured levels k tending to infinity, and R_A=o(k), suffices, irrespective of which bad primes occur, and without any constraint on stable Faltings heights. For variable g the explicit constant construction below gives the corresponding quantitative criterion.

## 1. Congruence of a separating resultant

Write V=V_p A, d=(2g)^2. For each good prime w outside S_A set q=Nw, f_w(T)=charpoly of Ad(V)(Frob_w) on End V, and Q_w(T)=T²−(tr W(Frob_w)−1)T+1 where W=Ad^0 rho. The two roots of Q are alpha/beta and beta/alpha if alpha,beta are the target's two Weil roots. Put

    Delta_w=Res(Q_w,f_w),    D_w=q^(2d) Delta_w.

This is the same characteristic-zero separating function as in v360.

By v374 the actual orbit span in End(A[p^a]) surjects onto W mod p^a. Cayley–Hamilton for the ambient adjoint matrix therefore gives f_w(W(Frob_w))=0 mod p^a, even if the orbit span is not free. Its actual integral lift f_w(W(Frob_w)) has entries divisible by p^a. Every eigenvalue of that operator then has p-adic valuation >=a (divide the whole matrix by p^a and use its monic integral characteristic polynomial). In particular the two eigenvalues obtained by applying f_w to alpha/beta and beta/alpha have valuation >=a, so

    p^(2a) divides D_w

as an ordinary integer. To see integrality and the Archimedean bound, if gamma_i are the Weil roots of A, the expression D_w is the product of all differences

    alpha²−gamma_i gamma_j,   beta²−gamma_i gamma_j.

Indeed multiplying each ratio difference by q replaces q/gamma_j by the complementary reciprocal Weil root of A. These products are algebraic integers invariant under algebraic Galois conjugation, since the two root sets come from integral Frobenius polynomials. Each factor has absolute value <=2q, so |D_w|<=(2q)^(2d).

If rho did not occur in A, the v359 normal-kernel dichotomy would give an open target kernel C in Gamma_W and hence the joint characteristic-zero algebraic monodromy would contain 1×SO3. At carrier identity the adjoint polynomial is (T−1)^d, while the generic target ratio pair is freely variable, so Delta is not identically zero on the joint compact image. This supplies a distinguishing Frobenius. We next bound its norm uniformly in the radical R_A.

## 2. The discriminant of a small image detects a nonzero trace function

The resultant Delta for arbitrary elements is an integral polynomial in the traces of wedge^j End V and W. In fact its two factors' coefficients are the elementary symmetric functions realized as wedge-power traces, and the Sylvester determinant expands into a fixed sum of products. Products of traces are traces on tensor products. Enumerate this finite package (including constants as the trivial representation) and use their direct sum Theta. Its dimension N(g) is explicitly computable from the Sylvester determinant and the indicated representation dimensions; any coarse upper bound is sufficient.

Let O be the Z_p-linear span of the image of Theta on its stable lattice, a unital order free of rank <=N(g)^2. Delta is an integral linear functional on O, a fixed linear combination of traces of its blocks. If nonzero, divide it by its maximal common p-power on O. Its reduction is then nonzero on some group matrix because those matrices span O. The finite image of G_K in (O/p O)^* has degree <=p^(N(g)^2), and the normalized functional is conjugacy invariant on it. Let L/K be the field of this quotient and choose a conjugacy class detecting the nonzero normalized functional. It is unramified outside S_A. This construction is independent of heights.

To ensure a small detecting prime is genuinely outside *all* of S_A rather than merely unramified in this possibly smaller quotient, enlarge L by one quadratic extension. For each w in S_A choose a residue class in w but not in w² and combine them by the Chinese remainder theorem in O_K. Let M be the product of the squares of the distinct rational primes below S_A. Since (M) is contained in every w², reduce the coefficients of the combined algebraic integer alpha in a fixed integral Z-basis of O_K to [0,M). This preserves ord_w(alpha)=1 for every w in S_A, including dyadic places. The quadratic L_0=K(sqrt(alpha)) ramifies at all of them by the valuation criterion, and its relative discriminant divides (4 alpha). Also log |N(alpha)| <= C_K+[K:Q] log M <= C_K+2[K:Q] R_A, from the fixed basis archimedean bounds. Thus the support of L_0 outside S_A still has total logarithmic prime norm O_K(1+R_A).

The enlarged Galois field L'=L L_0 has uniformly bounded degree (depending only on K,p,g), ramifies at every place of S_A, and its ramified-prime logarithmic sum is O_K(1+R_A). Pick any conjugacy class of Gal(L'/K) mapping to the chosen detecting class. For a fixed degree bound D on L'/K, the local different exponent estimate d_local<=e−1+v_local(e) bounds the relative discriminant exponent at a ramified prime w by D(1+[K:Q]log_2 D), a generous uniform bound. Thus log |Disc(L')|<=C1(K,p,g)(1+R_A) by the relative discriminant formula. One can compute all constants from a fixed integral basis, the displayed Sylvester package rank and the explicit local degree bounds; no class-group or extra bad-support hypothesis is needed.

Use the unconditional effective least-prime Chebotarev bound, for example [Ahn–Kwon, An explicit upper bound for the least prime ideal in the Chebotarev density theorem](https://www.numdam.org/articles/10.5802/aif.3274/), exponent 12577, to obtain an unramified prime of L'/K with the chosen Frobenius and

    log(2 Nw) <= C2(K,p,g)(1+R_A).

Here K is imaginary quadratic, so the theorem's exclusion L'=Q causes no problem. The prime necessarily lies outside S_A because every prime of S_A ramifies in L'. Its image in the order quotient gives nonzero normalized trace difference, hence Delta_w !=0 and D_w !=0. This step avoids the incorrect use of a least unramified prime in L alone, which might coincide with a bad prime of the original carrier.

## 3. Finish by an integral comparison

For the distinguishing good w, the Archimedean estimate gives

    log |D_w| <= 2d log(2 Nw) <= 2d C2(K,p,g)(1+R_A),

whereas p^(2a) divides the nonzero integer D_w. These inequalities are incompatible with a log p > d C2(K,p,g)(1+R_A). Taking C=d C2 proves the theorem.

With g uniformly bounded, r<=g, so a grows proportionally to k; the hypothesis R_A=o(k) eventually implies the displayed threshold. No positivity or boundedness condition on the Faltings heights, endomorphism rings or toric ranks beyond the common primitive square-zero direction is used. Absolute occurrence follows by v359, and the primitive Steinberg inertia excludes the full division-QM surface alternative.

This is not an effective construction of A. Nor does it remove the R_A condition in arbitrary dimension/toric rank. The novelty claim is intentionally restricted to the combination of the explicit rank-controlled finite-layer extraction and a varying-support comparison. The effective least-prime theorem and local different estimates are classical.

Independent audit checked the finite-layer resultant divisibility through potentially ramified eigenvalue fields and supplied the one-quadratic CRT construction to exclude every bad prime in the effective least-prime argument.
