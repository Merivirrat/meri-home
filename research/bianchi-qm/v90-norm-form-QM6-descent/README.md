# v90 — A norm-form descent model and trace–norm equations for the double pentagon

29 December 2026. Third GPT-6.3 Astra Ultra research batch, checked separately in exact cubic-field arithmetic and by a different finite-field point-count model. We obtain a concrete second rational rank-18 division-QM6 K3 with the required *restricted* residual representation over a specific cubic extension of K=Q(sqrt(-19)). It does not realize v36 globally or potentially: its descent to Q is precisely why it is excluded by v89. The genuinely useful advance is a two-line-orbit norm-form parameterization which guarantees split plane and double-cover descent, reducing a difficult projective cocycle problem to trace and norm equations. No global priority claim.

## 1. The field and the two three-line orbits

Let L and L^c be the residual cyclic cubic fields certified in v36, E=LL^c, eta and eta^c conjugate-oriented order-three characters of G_K. Set

    F=E^{ker(eta/eta^c)}.

Then [F:K]=3 (diagonal fixed field). The product eta eta^c is invariant under conjugation and extends to a cubic character over Q. Its restriction to inertia at the inert prime 2 is trivial: conjugation on F4^* is inversion. At the two primes above 43 the two original characters ramify at distinct places, hence the product ramifies there. Outside 2,43 it is unramified over K; the quadratic descent cannot introduce cubic inertia at 19 or another prime. Thus the product is the restriction of one of the two nontrivial Dirichlet characters of conductor 43.

Write

    R=Q(alpha),   alpha^3+alpha^2-14alpha+8=0.

This polynomial is irreducible modulo3 and has discriminant 86^2. Its cyclic cubic field has no ramification outside 2,43. A cyclic cubic extension of Q_2 cannot be ramified (tame inertia of cyclic degree 3 would divide 2−1); hence its conductor is 43, identifying the unique cyclic cubic subfield of Q(zeta_43). Thus KR=E^{ker(eta eta^c)}, FR=E. The two degree-three subextensions over K are distinct. These deductions use the v36 ray class field calculation; the polynomial's order index at 2 need not be assumed from its polynomial discriminant.

Choose the cyclically ordered conjugates alpha,beta,gamma in R:

    beta=(-10+alpha+alpha²)/2, gamma=(8−3alpha−alpha²)/2.

Their product, symmetric sums and orientation are exact (alpha² beta+beta² gamma+gamma² alpha=62 and reverse sum -24). Write sigma for the cyclic generator of E/F, also generator of R/Q by restriction.

## 2. A genuinely descending family

Over E give P² coordinates X,Y,Z, with sigma cycling X,Y,Z. In terms of F-defined homogeneous coordinates U,V,W put

    X=U+alpha V+alpha² W, Y=sigma X, Z=sigma² X.
    M=A X+Y+C Z   (A,C in E, nonzero).

Consider

    w² = N_{E/F}(X) N_{E/F}(M),                               (1)

where the norms are polynomials in U,V,W. The two line orbits, ordered as in v88, are (X,Y,Z,M,sigma² M,sigma M). Thus sigma acts via (123)(465). The coordinate change has Vandermonde determinant ±86, so its projective descent is explicitly split: the formal permutation descent matrix P satisfies P^3=I and the displayed coordinate matrix trivializes it. Moreover the product of norms is F-rational with scalar descent multiplier 1; no Brauer–Severi obstruction and no unresolved square-class cocycle need be imposed on (1). This does not assert the absence of a quadratic twist when further normalizing affine coordinates; the exact twist is below.

Here is an explicit criterion for lying on the double-pentagon locus. Normalize the first three coordinate lines D,G,H and take coefficients

    L4=D+G+H, L5=dD+eG+fH, L6=a'D+b'G+c'H.
    Q1=eG²+eDG+(f−d)DH+fGH,
    Q2=dD²+eDG+dDH+(e−f)GH.

These two conics pass through the vertices of 12345 and 12453 respectively, by substitution. Put p=b'f, q=c'd, r=a'e, t=b'd+a'f+c'e. Substitute H=−(a'D+b'G)/c' into each conic. The binary quadratic discriminants, after multiplying by c'², are (t−p)²−4qr and (t−r)²−4pq, respectively. For example the first DG coefficient after clearing c' is ce−bf+bd−af=t−p−2af (where a,b,c in this sentence denote the primed coefficients); its D²,G² coefficients are −a(f−d),ec−fb. Expanding the discriminant gives the stated identity. The other follows the same substitution. Thus the simultaneous tangency equations are

    (t−p)²=4qr,       (t−r)²=4pq.                          (2)

For (1), use D=AX,G=Y,H=CZ. Then

    (d,e,f)=(1/A,sigma² C,sigma² A/C),
    (a',b',c')=(sigma C/A,sigma A,1/C).

The four invariant products are p=N(A), q=1, r=N(C), t=Tr(C sigma A). In particular the following sufficient trace–norm constraints are exact for any xi in F:

    N(A)=(xi−1)², N(C)=(xi+1)², Tr(C sigma A)=xi²+3.        (3)

Indeed t−p=2(xi+1), t−r=2(1−xi). Setting x=C sigma A reduces the core to

    Tr(x)=xi²+3,       N(x)=(xi²−1)²,                      (4)

plus a norm equation for A, and then C=x/(sigma A). Equivalently N(x)=(Tr(x)−4)² with Tr(x)−3 a square. These are explicit equations on a norm cubic and a double cover, not a statement that all solutions arise from them. Exclude degenerate line configurations, and verify the **signed** common-tangent branch of v88 before applying its orthogonal-lattice conclusion rather than merely assuming both signs give that conclusion.

## 3. Exact solution and the correctly normalized twist

The model proposed by the 6.3 turn is particularly simple in the alpha basis:

    A=(1121−1958 alpha+585 alpha²)/16129,
    C=(−520+2866 alpha−930 alpha²)/127.                     (5)

For reproducibility it was constructed via
Y_*=-22+alpha−13beta, x_*=4+(2380/16129)Y_*,
A=((3−alpha)/(9−2alpha−4beta))², C=x_*/sigma A.
Direct cubic-field arithmetic verifies (5), Tr(Y_*)=−54, N(Y_*)=64516, Tr(x_*)=65028/16129,

    p=N(A)=4/16129, r=N(C)=65536/16129, t=65028/16129.

Hence xi=129/127 gives (3). All these are exact equalities, not numerical solvers.

To verify the v88 sign selection and twist, set

    s=(f−d)/(e−d), b=(s−1)(1−d/f),
    k=s(b'/c'−1), lambda=(s−1)(a'/c'−1)−k.

Transform D=(s−1)y0, G=−s(y0−Z0), H=x0+y0−sZ0. Then L4=x0, L5=f(x0−bZ0), L6=c'(x0+lambda y0+kZ0), and the *actual* normalized branch product is

    delta x0 y0 (y0−Z0)(x0−bZ0)(x0+y0−sZ0)(x0+lambda y0+kZ0),
    delta=−s(s−1) f c'/(A C).

No assumption on whether delta is a square in the coefficient field is needed: it is the exact scalar inherited from (1).

The independently written verify.js computes these quantities in R and checks BOTH signed identities of v88 in characteristic zero:

    z=(k−c0−a0 lambda)/2,
    z²=u lambda,    k−C0−A0 lambda=−2h z,

where a0,c0,A0,C0,u,h are the conic coefficients of v88. Thus we know the orthogonal double-pentagon branch, not merely the squared tangency relations.

## 4. Good reduction and exact Picard number

At the split prime 59 (alpha,beta,gamma)=(8,31,19), reduction of (5) gives A=(19,45,5), C=(13,53,38) across the three conjugates, so the six lines in X,Y,Z coordinates reduce to rows

    (1,0,0), (0,1,0), (0,0,1), (19,1,13), (1,38,5), (53,45,1).

All twenty determinants are nonzero modulo 59 (independently computed in verify.js); all denominators and the Vandermonde determinant are units. Therefore resolving the relative 15 nodes as in v88 gives good reduction at this prime. Normalized parameters reduce to b=26,s=34,lambda=20,k=32,z=38, delta=49. The conics are nondegenerate and the signed tests hold identically before reduction; the rank-18 algebraic subspace follows from the v88 construction of two orthogonal differences of square -6 and the sixteen basic classes. In normalized coordinates the two conic splitting constants reduce to 47 and 2, both nonsquares modulo 59; delta is square. Thus the correction to the rank-four trace at q=59 is plus 2q and at q=59² is minus 2q.

A separate direct field enumeration was executed in the UNNORMALIZED split coordinates X,Y,Z above, not recycling the model's normalized character sum. The field F_59[sqrt(6)] and its norm to F_59 were used for the square character, different from the original sqrt(2) field model. At Z=0 the branch product vanishes, so infinity contributes zero. Results:

| q | character sum S_q | resolved #X(F_q) | rank-four trace |
|---|---:|---:|---:|
| 59 | -146 | 4280 | -28 |
| 59² | -1930 | 12171128 | -8892 |

Here #X=1+q²+16q+S_q, with 15 rational exceptional conics. The second symmetric coefficient e2=(784+8892)/2=4838≠0, so the determinant sign is positive by the reciprocal pairing. The rank-four characteristic polynomial is

    T^4+28 T^3+4838 T²+97468 T+12117361.

This polynomial has no normalized root of unity: put v=T+59²/T. The equation becomes v²+28v−2124=0 with v=−14±4sqrt(145). If T/59 were a root of unity then v/59 would be an algebraic integer; but its degree-two field trace is −28/59, not an integer. Thus no further geometric divisor can appear even over a finite residue extension, by the cycle class map, and the eighteen constructed classes are an exact lower bound. Specialization injectivity now proves geometric Picard rank exactly 18 in characteristic zero as well. This argument requires no Tate conjecture. Consequently the Clifford type really is B6×B6.

## 5. Residual action over the specified allowed field

Over F, all six lines split over E/F and sigma acts by (123)(465); fixing them kills the residual mod-2 action by v89. In the F2^16 space of the base divisor discriminant group, the ambient fixed subspace has dimension 6 (one H and five orbits on the fifteen edges). The five-dimensional star code has fixed dimension 1, as it is the quotient of the six-dimensional vertex permutation module by its constant line. Since the action order is prime to 2 and the ambient pairing perfect, C^perp/C has fixed dimension 6−2=4. An independent enumeration of the quotient and its fixed classes in verify.js gives size 16 of the fixed vector space, confirming dimension 4.

On M/2M (M the basic rank-six complement), the bilinear form divided by 2 is nondegenerate. The two conic-difference classes are sigma-fixed modulo 2 (sigma fixes their pentagon discriminant classes, and the signed permutations of the integral two-axis lattice have order dividing a power of 2). They span a nondegenerate 2-space because their Gram matrix divided by 2 is diag(-3,-3); in particular there is no collapse on mod-2 reduction. The rank-four T_X/2T_X injects as its orthogonal complement, hence has fixed dimension 2. Thus over F4 the whole residual semisimplification of the rank-four representation on G_F is

    1 ⊕ 1 ⊕ omega ⊕ omega^{-1},

where omega is a character of E/F ≅ C3. The restriction of v36's tensor residual representation is precisely this: by choice of F, eta=eta^c on G_F, with eta nontrivial and cutting out E/F. This is equality as residual representations on the specified F, not equality of a pair of local trace values.

## 6. Why this is a control, not an actual inverse solution

All coefficients A,C in (5) belong to R, and both norms in (1) are already the rational norms N_{R/Q}. Thus we have in fact a rational rank-18 K3 with two cyclic three-line orbits defined over the rational cubic R. Its residual G_K action factors through the one quotient KR/K, of order 3. The target residual G_K action has order 9. By v89's potential-iso argument this prevents equality even after finite restriction, in spite of agreement on G_F of the residual representations: the full strongly irreducible characteristic-zero tensor has the quadratic-scalar descent property, so residual agreement after restricting to F is only a necessary condition there, not evidence that a potential characteristic-zero match exists.

This explains the next priority. Solve (4) with xi in F outside Q, recover A with N(A)=(xi−1)^2, ensure A,C do not descend to R even up to projective equivalence, and check the actual Galois orbit, signed conics, Picard bound and signed Asai Frobenius compatibility. The trace–norm parametrization removes the PGL3 and double-cover descent obstruction by construction but does not give the arithmetic half-spin map or solve the global identification. No new Bianchi label has been realized in this batch.

Sources: v36 class field and global comparison, [v88](../v88-double-pentagon-QM6-K3/) and [v89](../v89-QM6-level2-descent/). Background six-line construction from BCGP arXiv:1812.09269 §9.4.4 and LPS arXiv:1209.5997 Theorem 3.4; no world-first assertion or external peer review. Exact arithmetic field coefficients, signed tangencies, line determinants, point counts (independent F_59^2 norm model), and the finite binary code check are supplied in verify.js.
