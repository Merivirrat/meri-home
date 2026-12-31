# Varying residue characteristics and varying-support all-prime torsion pools

This note combines v361, v363, v374 and v386, and separates the coefficient prime used to certify a characteristic-zero trace comparison from the varying prime used to extract a residual submodule. No new assumption of Mumford–Tate, general Langlands realization, or a geometric carrier for an arbitrary form is made.

## 1. Fix the comparison prime, not the extraction prime

Fix K and a target rational weight-one compatible two-dimensional system as in v359. Fix ONE auxiliary coefficient prime l at which the characteristic-zero representation satisfies v359, in particular its projective algebraic monodromy is PGL2 and the dense ordinary-prime integrality lemma applies. Let A/K be any abelian variety of dimension g, and put S_A equal to its bad places, the target's fixed compatible bad support, and the places over l. Set R_A=sum_{v in S_A} log Nv. Do NOT add the varying extraction prime p unless it already lies in this intrinsic support.

Write m=2g and d=m². For v outside S_A the comparison integer D_v of v386 is defined from the integral target quadratic and Weil polynomial of A, independent of the coefficient prime. More precisely,

    f_v(X)=charpoly(Ad V_l(A)(Frob_v)),
    Q_v(X)=X²-(tr Ad^0 rho_l(Frob_v)-1)X+1,
    D_v=(Nv)^{2d} Res(Q_v,f_v).

The product formula of v386 shows D_v is an integer of absolute value at most (2Nv)^{2d}.

Suppose A does not potentially contain the target at the fixed l. By v359 the joint characteristic-zero algebraic monodromy contains 1×SO3, and thus the above resultant function is not identically zero. The tensor-order argument of v386, performed at l (not p), produces a finite Galois quotient of degree bounded solely by l and g and a detecting conjugacy class. The auxiliary quadratic CRT construction ramifies at all of S_A, with discriminant logarithm O_{K,l,g}(1+R_A), so effective Chebotarev supplies a detecting good prime v1 with log(2Nv1)≤C_1(K,l,g)(1+R_A). Repeat the same argument adding v1 to S_A, leaving the detecting class in the original quotient unchanged. It supplies a *distinct* detecting good prime v2 with log(2Nv2)≤C_2(K,l,g)(1+R_A). Both constants are effective by the construction in v386, independent of p. At least one of these places is not over p provided their underlying rational primes differ. To ensure precisely this, add **all** places above the residue characteristic of v1 rather than only v1: their total logarithmic norm is at most [K:Q] log Nv1. The displayed bound is unchanged after adjusting C_2.

Consequently, for every prime p one may find a good v not over p with nonzero D_v and log|D_v|≤C(K,l,g)(1+R_A). This is the uniform separation lemma. Its use of two underlying rational primes is essential: adding all places above p initially would add log p to R_A and destroy the large-prime criterion.

## 2. Two corollaries, with different extraction hypotheses

(A) Suppose p≥7, rho_p is the compatible target realization over Z_p satisfying the residual and primitive square-zero inertia hypotheses of v374. Suppose the projective target mod p^k field lies in K(A[p^infty]), and the common semistable source inertia operator has rank r≥1. Put a=ceil(k/r). By v374 the target adjoint mod p^a is a quotient of a submodule of End(A[p^a]). At every common good v not over p the v386 proof gives p^{2a}|D_v. The separation lemma proves that if

    2 ceil(k/r) log p > C(K,l,g)(1+R_A),

then there is actual potential occurrence at l and hence realization over K by v359. In a bounded-dimensional sequence with k log p→infinity, the condition R_A=o(k log p) therefore suffices with varying p, arbitrary positive semistable inertia ranks and no height constraint. The Steinberg target excludes the division-QM alternative in this case.

(B) More generally drop the common inertia assumption altogether. Require the projective target at p to have residual image between PSL2(F_p) and PGL2(F_p), and the nonabelian intersection of K(Pbar rho_p) and K(A[p]). For p larger than the explicit matrix-group bound in v361 (depending only on g), that theorem gives the target adjoint mod p as a subquotient of End(A[p]), and hence p|D_v at every usable v. Thus if

    log p > C(K,l,g)(1+R_A),

then actual occurrence and the elliptic/indefinite-QM alternative follow. In particular a sequence of bounded-dimensional A_p with support radical log o(log p) and nonabelian residual intersections for p→infinity suffices, with no semistable common inertia hypothesis. This includes the case of fixed support but not a general uniform assertion for every varying support.

## 3. Unlimited all-prime pools in bounded dimension

Let the pool consist of arbitrary abelian varieties X/K of dimension ≤g (not necessarily elliptic or full QM). Fix p≥11 with residual projective target image as in (B). Write K'=K(mu_p); the target projective field over K' has group G=PSL2(F_p). Let P be the compositum over K of the torsion fields K(X[q^n]) for all pool members, all rational primes q and levels n≥1.

If L=K'(Pbar rho_p) has nontrivial intersection with PK', it is contained in a finite subcompositum because G is simple. As in v363 the normal-kernel commutator argument forces some *individual* field K'(X[q^n]) to contain L. The mod-q congruence kernel of the full q-adic Tate image is pro-q, so any map onto G kills it (the image is normal and solvable). The mod-q image H≤GL_{2g}(F_q) over K' therefore surjects onto G.

By [Larsen–Pink, Finite subgroups of algebraic groups, Theorem 0.2, JAMS 24 (2011), 1105–1158](https://people.math.ethz.ch/~pinkri/ftp/LP5.pdf), H has a normal subgroup of index at most J'(2g), with successive normal layers a q-group, an abelian prime-to-q group, and a direct product of finite simple groups of Lie type in characteristic q. If |G|>J'(2g), the image of that bounded-index subgroup under H→G must be G, and the two solvable lower layers map trivially. A surjection from a direct product of nonabelian simple groups onto G identifies one factor with G (commuting normal images). For p≥11 the classical exceptional-isomorphism list for finite simple Lie-type groups has no cross-defining-characteristic realization of PSL2(F_p). Thus q=p. This uses Larsen–Pink in place of Dickson's rank-two classification; the constant here need not be explicit. Only finitely many small p are excluded.

We obtain L⊂K'(X[p]). This descends to the actual field over K even if X[p] itself does not contain mu_p: put F=K(X[p]) and L0=K(Pbar rho_p). Then L0 F⊂K'F, so Gal(L0/(L0∩F)) is abelian, being isomorphic to Gal(L0 F/F), a quotient of the abelian extension K'F/F. It is also a normal subgroup of PSL2(F_p) or PGL2(F_p); both have no nontrivial abelian normal subgroup for p≥5. Hence L0⊂F. This gives the exact hypothesis of (B) over K itself, not merely over a field growing with p.

Thus a nonabelian intersection with an arbitrarily large pool of *all* torsion primes and levels already comes from a single member at p. If every pool member has R_X uniformly at most R(p) and log p>C(K,l,g)(1+R(p)), the single member realizes the target potentially at l, and v359 gives an elliptic or full indefinite QM surface over K. The dimension bound is essential: permutation Weil restrictions as in v359 can encode every finite target tower without containing a non-CM motive. There is no assertion that the required intersection exists, that an arbitrary pool supplies it, or that any of these standard group-theoretic methods are globally new.

Independent arithmetic red-team review passed the fixed auxiliary prime comparison, the distinct rational residue characteristics, the normal-subgroup commutator argument, Larsen–Pink quotient filtration, the cross-characteristic exclusion (standard exceptional isomorphism list; cf. R. Wilson, *The Finite Simple Groups*, Ch. 1), and the descent from K' back to K. The pool intersection in §3 is an intersection of Galois fields over K'; equivalently a nonabelian intersection of the original target projective field and the pool over K. Indeed the latter remains nontrivial after abelian base change to K', and the former gives the full L0 in the single source F by the abelian descent above.
