# Automorphic-directed index-form construction: exact local pruning

This note separates the general arithmetic observations from the individual inverse Bianchi examples. An effective algorithm for elliptic curves of prescribed good reduction via S-unit equations was already developed by A. Koutsianas, *Computing All Elliptic Curves Over an Arbitrary Number Field with Prescribed Primes of Bad Reduction*, arXiv:1511.05108, Experimental Mathematics 28 (2019), DOI 10.1080/10586458.2017.1325791. In particular §§4–5 exploit norm-one subgroups and symmetries of the 2-division field; Theorem 4.3 concerns S3, and Propositions 4.1–4.2 impose parity of the discriminant at dyadic good places. General index-form/unit equations are also classical; see K. Wildanger, [*Über das Lösen von Einheiten- und Indexformgleichungen in algebraischen Zahlkörpern*](https://www.sciencedirect.com/science/article/pii/S0022314X99924149), JNT 82 (2000), 188–224, and Cremona–Lingham (2007) for prescribed good reduction. We do not claim the first effective Shafarevich algorithm, or novelty of the elementary local Newton-polygon calculation. The targeted optimization here uses automorphic Hecke information to select a residual cubic and impose exact local affine equations on relative S-unit exponents before a construction search. Its worldwide priority remains to be established.

## Proposition 1 (ordinary good dyadic places)

Let F be a finite extension of Q2, v a normalized valuation and e=v(2)>0. For a minimal Weierstrass equation of an elliptic curve with ordinary good reduction, write its monic 2-division cubic, after completing the square, as

    h(X)=X³+(b2/4)X²+(b4/2)X+b6/4.

Its three distinct roots have one root r0 of valuation -2e, and two other roots r1,r2 of nonnegative valuation. Moreover

    v(r0-r1)=v(r0-r2)=-2e,
    v(r1-r2)=2e.

The local 2-division splitting field therefore has degree at most two. In particular an irreducible local cubic 2-division factor (local C3 or S3 action on the three nonzero 2-points) cannot occur under good ordinary dyadic reduction.

Proof. Ordinary reduction in characteristic 2 implies a1 is a unit, hence b2=a1²+4a2 is a unit. The three nonleading coefficient valuations are respectively -2e, at least -e, and at least -2e. The Newton polygon has a unique final segment of horizontal length one and slope 2e, from (2,-2e) to (3,0); the other slopes are nonpositive. Thus r0 is the unique negative-valuation root, hence F-rational. Its differences to the other roots have valuation -2e. Good reduction gives v(Delta)=0, and the monic cubic discriminant equals Delta/16. Since the discriminant equals the product of squared root differences, -4e=2(-2e-2e+v(r1-r2)), proving the stated value. Since the other two roots are roots of a quadratic polynomial over F, the local splitting degree bound follows. QED.

## Proposition 2 (relative index-form affine valuation constraint)

Let C/K be a separable cubic field with primitive element alpha and conjugates alpha_i, and let t=Tr_C/K(alpha). For beta=u alpha+v alpha² (u,v in K) define gamma=u+v(t-alpha). Then for distinct i,j,k,

    beta_i-beta_j=(alpha_i-alpha_j)*gamma_k,
    disc(minpoly(beta))=disc(minpoly(alpha))*Norm_C/K(gamma)².

Proof is the factorization of the difference, since alpha_i+alpha_j=t-alpha_k. It holds as well after an irrelevant translation of beta. Scaling beta by a base-field scalar multiplies all gamma_k by that same scalar.

Fix a dyadic place of K, and suppose the local factorization of C is a singleton plus an irreducible quadratic pair, whose quadratic extension has ramification index d in {1,2}. Label alpha_0 the singleton, alpha_1,alpha_2 the conjugate pair. Put kappa=v(alpha_0-alpha_1)=v(alpha_0-alpha_2), lambda=v(alpha_1-alpha_2), using the extended base-field valuation. If beta is a 2-division coordinate of a curve that has ordinary good reduction, then after local Weierstrass scaling by a base-field factor Proposition 1 applies. The quadratic pair must remain a pair (otherwise two beta values coincide), so the negative-valuation root is beta_0. We obtain

    v(gamma_0)=2e-lambda,
    v(gamma_1)=v(gamma_2)=-2e-kappa

in that minimal normalization. Write v_P for the normalized valuation at the pair prime of C, v_Q for the singleton prime. Even if the global beta model is nonminimal, the invariant

    v_P(gamma)-d*v_Q(gamma)=d*(lambda-kappa-4e)

is unchanged by any base-field scaling of beta or by a twist (each scales all gamma conjugates equally). Equivalently, this is an exact affine integer equation in S-unit exponents. Root differences can be computed in an explicit splitting field by local prime ideal valuations. For a completely split local cubic, one can designate each possible singleton in turn as the distinguished root of valuation -2e and obtain two analogous independent differences of valuations; take the union of the corresponding affine lattices. Irreducible local cubic factors are excluded before searching by Proposition 1.

D68 illustration. K=Q(w), w²=-17, dyadic e=2. Residual cubic f=x³-(w+1)x²+(1-w)x-2w-20 has coefficient valuations [2,1,1,0] in ascending order. Its Newton polygon gives one root of valuation 1 and a quadratic pair of valuation 1/2. Thus kappa=1/2. The discriminant has base-field dyadic valuation6, so 6=2(1/2+1/2+lambda) yields lambda=2. The two primes in C above 2 have absolute e=4,2 (relative d=2,1). The invariant is therefore 2*(2-1/2-8)=-13. In the computed S-unit basis, the first two generators have dyadic valuations [2,0] and [1,1]; base-field unit 2 has relative basis exponents 1 on s1 and 2 on s2, whose dyadic valuations are [4,2]. Quotient by this scaling: eliminate s1, and the invariant becomes minus the exponent of s2. Hence the search exponent s2 must be 13 exactly, not a heuristic cutoff. The other four relative exponents remain variable. This excluded the unhelpful [-8,8]^5 search and found the curve in a four-dimensional [-16,16]^4 search. In the certificate the successful gamma has valuations [13,13]; clearing rational coefficient factor 53/8 gives [1,7]; twisting by 23+5w gives [3,8]; scaling x by ((46+10w)/3)^2 gives [-9,2], exactly the minimal-normalized values.

## Complete arithmetic search formulation for a fixed residual cubic

The following is a terminating route in principle, but our reported practical searches are bounded; no claim of exhaustive solution of all associated unit equations is made.

Let S include all target bad primes and primes above 2, and assume the residual cubic extension C/K is unramified outside S (otherwise it is excluded from the candidate list). Make alpha integral by a scalar and enlarge T⊇S to contain the finite primes where O_K[alpha] is not the local maximal order. At a place outside T, E has good reduction and an odd-residue-characteristic minimal completed-square 2-division cubic integral and discriminant unit. The local coordinates of a minimal beta in the alpha basis are integral, gamma as above is integral, and Norm(gamma) is a unit. Thus all its local gamma valuations are zero in the minimal normalization. A global beta differs from this by affine base-field scaling, so away from T the valuation vector of gamma is the extension of a fractional K-ideal. Up to base-field scalar only finitely many representatives of the K-ideal class group are needed. At each place v in T minus S, if the local index of the integral alpha order has valuation m, the coefficients of an integral beta lie in p_v^(-m) O_K in the alpha basis. This bounds each valuation of gamma below. Its weighted sum is prescribed by discriminant equality, since the minimal beta discriminant is a unit. Consequently the possible local valuation vectors at T minus S form a finite set. After choice of the base-field ideal class and these vectors, principal ideal existence modulo S is decided by the S-class group of C. For each admissible ideal obtain one generator; all possibilities then lie in its coset by O_{C,S}^×, restricted to the two-dimensional K-subspace K+K alpha. Quotienting by base-field S-units eliminates further variables. Proposition 2 imposes exact affine local constraints where ordinary dyadic information is available.

To make the search terminating, pass to the Galois splitting field L and enlarge the set of primes to include all fixed coefficient/generator factors. Write gamma_i=u+v(t-alpha_i). Their linear dependence

    (alpha2-alpha3)gamma1+(alpha3-alpha1)gamma2+(alpha1-alpha2)gamma3=0

follows immediately from the two-dimensional form. Dividing by the last term yields an S-unit equation X+Y=1 over L. An effective solver lists its finitely many solutions, and therefore all possible ratios gamma1/gamma3. Recover u/v by the resulting linear fractional equation, check it lies in K, and form beta. The case v=0 is one additional linear model. This gives candidate j-invariants; finite quadratic-twist squareclasses supported at S and the finitely many extra bad primes of a chosen base model can be enumerated, followed by exact local conductor tests. The exceptional j=0,1728 use sextic/quartic twists. This is an implementation route consistent with known effective Shafarevich work, not a new finiteness theorem.

For the rational-2 branch the same method is simpler: writing y²=x(x²+Ax+B) and z=A²/B yields j=256(z-3)^3/(z-4). Outside S, good reduction implies z-4 is an S-unit and, in an odd-residue minimal normalization, v(z)=2v(A) is even since B is a unit. Therefore z=delta*t² with delta in the finite K(S,2). In K(sqrt(delta)), the factors t*sqrt(delta)±2 are S′-units and differ by 4. This again reduces to an S-unit equation. At an ordinary dyadic place, v(j)=0 forces v(z-4) to be -4e or +8e. In the D56 normalization e=2 and v(2^m)=2m, these are -8 and +16. Precisely, when v(z-4)<0, v(j)=8e+2v(z-4), forcing v(z-4)=-4e; when v(z-4)>0, v(j)=8e-v(z-4), forcing +8e; when zero, v(j) cannot be zero. Thus the D56 unit exponent m is exactly -4 or 8. This is another instance of local ordinary information selecting an affine slice of an S-unit lattice.

Finally, when the input is a Bianchi eigensystem rather than a generic bad-support specification, the residual 2-adic trace/sign/ray-field information is used first to pick the possible 2-division fields. This selection can shrink the otherwise costly S-unit solving problem dramatically. Exact automorphic identification still requires a certified global comparison (Faltings-Serre/Livné or a complete Hecke-space certificate), not merely a finite trace match. The D260, D471, D56 and D68 constructions provide concrete tests of this combined workflow.
