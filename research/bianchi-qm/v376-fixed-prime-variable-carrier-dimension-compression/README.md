# Variable low-toric-rank carriers compress to actual bounded-dimensional simple factors at fixed p

Combine the integral extraction at one-twelfth depth (v375), the unpolarized rank-one extraction (v374), and effective isogenies to replace the large-prime inequality p>b_0(B/K) of v370 by a deep-layer inequality at **fixed p**. The key is comparing relative elementary divisors of two Galois-stable lattices, not merely the residual degree of one subgroup.

Fix the target and primitive Steinberg direction at a common v not over p as in v364, p>=7. Let A/K be semistable at v. Let k be a full target depth L_k contained in K(A[p^infty]), possibly obtained from a partial overlap as in v368.

We treat either (i) toric rank <=2; or (ii) toric rank four with a K-defined indefinite quaternion division algebra acting on A and p split in that algebra.

## 1. The isogeny-lattice comparison

Let B/K be K-simple, dimension d, with K-endomorphism division algebra D=End_K^0 B. Write b=b(B/K) for the explicit Gaudron–Rémond isogeny bound and a=ceil(log_p b). At any chosen isogenous K-model B' set T'=T_p B'. When needed choose T' stable under a maximal local order in D_p, which exists: take the sum of the finitely many order-generator translates of a stable lattice, scale by a rational p-power, and use the Galois-stable finite quotient lattice to realize a K-isogeny. Both models remain in the same K-isogeny class. The full p-power torsion field, the rational Galois representation, and semistable toric rank are unchanged by isogeny.

Suppose there is a free stable subquotient H_0/H_1=(Z/p^m)^h of T'/p^mT'; lift its two stable submodules to overlattices Lambda_i of T' in p^{-m}T'. Their relative elementary divisors consist of m with multiplicity h and 0 with multiplicity 2d−h (choose the orientation of the quotient Lambda_0/Lambda_1). The same construction works in a Galois-stable direct coefficient summand by leaving the complementary lattice unchanged.

For i=0,1 take the quotient B'/H_i and choose a return K-isogeny B'/H_i -> B followed by a K-isogeny B -> B', each of degree <=b by [Gaudron–Rémond, Theorem 1.4](https://lmbp.uca.fr/~gaudron/art13.pdf). Compose with B'->B'/H_i and identify the rational Tate spaces. The resulting actual K-endomorphism acts by R_i∈D_p^*. The return map on Tate lattices gives

    p^{2a} T' subset R_i Lambda_i subset T',

because the p-part of its degree is at most p^{2a}. Thus p^{2a} R_i^{-1}T' subset Lambda_i subset R_i^{-1}T'. If B'=B direct returns give the better power a, but it is not necessary.

We use the following elementary DVR fact. When two lattices are each replaced by lattices between them and p^e times them, each ordered relative elementary exponent changes by at most 2e. This follows by the monotonicity of the ordered Smith exponents under lattice inclusion, applied to each argument with the other fixed; scaling by p^e shifts every exponent by e. Equivalently use the filtration by intersections with multiples of the reference lattice to characterize the ordered exponent bounds. Hence the relative exponents (0,m) of Lambda_0,Lambda_1 are each within 4a of those of R_0^{-1}T',R_1^{-1}T'. The safe separation condition used below is m>8a+2.

* If D_p=Q_p, R_0/R_1 is scalar, so all comparison exponents coincide. Both 0 and m cannot occur under the separation condition. Therefore h=2d.
* If D_p=E_p is a quadratic field, choose an O_{E_p}-stable lattice. Multiplication by a local field scalar on its free rank-d lattice has elementary divisor exponents in at most two consecutive integers when viewed over Z_p (use a uniformizer and its ramification degree 1 or 2). Again 0 and m cannot both occur under m>8a+2, so h=2d.
* If D_p=Q_p×Q_p, the relative comparison may be made separately on either O_E coefficient factor, on which R_i acts by scalars. If the free subquotient is extracted only in one such factor, the same argument gives h=d, the dimension of that factor; no condition on the complementary factor is needed.
* If D_p=M2(Q_p) is split quaternion, on the O_D-stable model T'=Z_p² tensor W, rank W=d, and R_i acts on the first matrix coordinate. Each of the comparison pair's two scalar elementary exponents is repeated d times; with m>8a+2 no repeated exponent can account for both observed clusters 0 and m. Thus h is a multiple of d. This conclusion holds also when the subquotient is extracted in the Morita component W and is placed in one direct matrix-unit summand of T'.

This proves the promised low-dimensional constraint whenever (h) is at most four. In particular no assumption that p>b(B/K) was used.

## 2. Selecting the relevant isotypic factor at sufficient depth

The full p-adic source Galois representation of A is a direct sum of the actual K-simple isotypic factors up to rational isogeny. Repeated copies have the same p-power torsion field. Remove all factors of good reduction at v: the common kernel of their representations contains tau and its target-projective normal image contains the full PSL2(Z/p^k), since the primitive inertia root and its conjugates generate this entire normal socle. The kernel of the remaining factors has commuting image with the good-factor kernel in the target (their commutator lies in the combined kernel, killed by containment). The socle's centralizer is trivial, so the remaining factors retain all depth.

For a product of two remaining factors, the images of their two coordinate kernels also commute. If either normal image is nontrivial mod p, it contains the full projective socle by the congruence classification of v368; the other image is then trivial. Otherwise the two images are principal congruence groups U_i,U_j (trivial corresponds to depth k). Their commutation forces i+j>=k: otherwise their first nonzero full sl2 layers have nonzero bracket at depth i+j, contradicting commutation. Consequently at least one coordinate kernel is killed in level ceil(k/2), so that factor carries the full projective target at that depth.

In case (i) there are at most two contributing simple isotypic factors, since toric ranks add with multiplicity and are positive integers. We obtain a K-simple B retaining at least ceil(k/2) of the depth. Its toric rank t is at most two. The K-defined division endomorphism algebra acts faithfully on the rational toric character module, so its Q-dimension divides t. Thus D is Q or a quadratic field E.

For D=Q or nonsplit E_p apply v375 to B' (the maximal-order lattice in the field case) retaining m>=floor(k/24) on a rank h=2 or 4 free subquotient. The return-isogeny comparison gives 2d=h when m>8a+2, so d<=2.

If E_p splits, first factor the target through one coefficient summand using the same two-coordinate argument, retaining at least another half of the depth. In either coefficient summand the nilpotent monodromy has rank one: t_B=2 and the toric rational space is rank one over E. Use v374's general-linear rank-one extraction here, retaining at least another half and giving h=2 in that summand. This step does not require a polarization on the selected coefficient factor (important for imaginary quadratic E where the polarization may exchange factors). Scalar relative lattice comparison there gives d=h=2, with safe retained depth again >=floor(k/24).

## 3. Minimal division-QM toric rank four

For case (ii), the full rational toric module is a rank-one module over the division quaternion algebra D_0, of dimension four. Its K-isotypic contributions are each D_0-modules, because D_0 preserves every isotypic component, and no nonzero such module has dimension smaller than four. There is therefore exactly one contributing isotypic factor B^s. The good-factor removal shows it retains full target depth. As proved in v370, the possibilities are (s,t(B),D)=(4,1,Q),(2,2,E quadratic),(1,4,D_0). The first two are already treated.

For s=1 and p split in D_0, choose an O_{D_0,p}=M2(Z_p)-stable Tate lattice T'=Z_p² tensor W. The Galois action is identity on the matrix coordinate and an actual representation on W with the same kernel on the full p-adic tower. The Morita nilpotent has rank two (the original rank is four).

The Morita representation W admits a nondegenerate *rational alternating* form with cyclotomic multiplier. Here is the needed reason: a polarization gives a positive first-kind Rosati involution on the indefinite quaternion algebra. It is orthogonal, since the unique symplectic involution on a quaternion is its canonical conjugation, which is not positive on M2(R) (the reduced trace of x x* equals twice the determinant and can be negative). After local splitting, an orthogonal involution is adjoint for some nondegenerate symmetric form S on the two-dimensional matrix module. The alternating polarization pairing on T' compatible with this action is then S tensor omega_W with omega_W alternating and nondegenerate by the matrix-unit decomposition. Since Galois acts only on W, its multiplier is the cyclotomic one. No integral unimodularity of S or omega_W is required in v375.

Apply v375 to W, giving h=2 or 4 and m>=floor(k/12) retained depth. Place the free subquotient in one matrix-unit summand of T' and use the quaternion relative lattice comparison. Under the separation inequality d divides h, hence d<=4. In fact d>=t(B)=4, so d=4. No claim is made for a ramified coefficient prime p.

## 4. A sequence of varying high-dimensional carriers

Let A_i be carriers in the first or second case above, with fixed coefficient p and inertia place v, and full captured target depths k_i tending to infinity. Assume

    g_i^5 log(2g_i) + g_i^3 log max{2,h_F(A_i)} = o(k_i),

where g_i=dim A_i and h_F is stable Faltings height in original normalization. For each chosen K-simple factor B_i take it as the actual connected subvariety given by the rational idempotent after clearing denominators. Gaudron–Rémond Corollary 1.5 gives h_F(B_i) <= h_F(A_i)+(1/2)log b(A_i/K). Directly from the explicit formula for b, the displayed assumption implies log b(B_i/K)=o(k_i): d_i<=g_i, and log max{2,h_F(A_i)+log b(A_i/K)} is bounded by a constant times log max{2,h_F(A_i)}+log(2g_i). Thus the retained m_i>=floor(k_i/24) eventually exceeds 8ceil(log_p b(B_i/K))+2.

Consequently there is for all sufficiently large i a K-simple factor of dimension <=2 in case (i), or <=4 in case (ii), whose full p-adic field still captures unbounded target depth. Choosing the order-stable isogenous model does not change this field. This is an actual geometric dimension compression, not just extraction of a small residual constituent. Fixed p (though p>=7) is allowed and the other primes of the source may vary arbitrarily.

If the resulting low-dimensional B_i have uniformly bounded bad support, the fixed-dimension effective comparison v360 gives actual target occurrence for sufficiently deep intersection (take the finite maximum over possible dimensions). Indeed their relative degrees at the captured level are one whereas the nonoccurrence lower bound grows exponentially. This last step explicitly assumes the *extracted* carriers' good-reduction support is uniform; it is not forced by the dimension comparison alone. For rank-one elliptic extraction v364 gives a separate stable-height argument to remove that support condition.

## Scope

The proofs independently checked include the normal congruence-kernel bracket, DVR relative elementary-exponent stability, split coefficient rank-one extraction without a symplectic assumption on each field component, and the alternating Morita form for positive orthogonal Rosati. We use conservative constants, not the stronger preliminary unverified bound. We have not yet proved that arbitrary varying rank-two carriers' other bad places are controlled; this is a distinct arithmetic problem. Nor does this theorem construct the required geometric intersection from an arbitrary Bianchi automorphic system. No universal proof or worldwide priority claim is made.
