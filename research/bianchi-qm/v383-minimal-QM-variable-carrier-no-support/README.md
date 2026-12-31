# Minimum quaternionic degeneration: remove the fixed bad-support hypothesis

This extends v382 to the minimum nonzero division-QM toric rank, which is four rather than two. The coefficient prime is required to split in the given quaternion algebra. The proof uses the integral rank-two extraction, the same graph-return method in a matrix endomorphism algebra, and intrinsic projective descent. It is a sufficient occurrence criterion and not an automorphic construction of the required geometry.

Fix the rational weight-two Bianchi target as in v364, with p>=7, residual absolute irreducibility and primitive nontrivial projective Steinberg inertia at v not over p. Take a sequence A_i/K of abelian varieties with a K-defined indefinite quaternion division algebra D_i embedded in End_K^0(A_i), p split in D_i, and with semistable toric rank four at the fixed v. Suppose their full captured target projective depths k_i tend to infinity (possibly obtained from partial overlaps by v368) and

    g_i^5 log(2g_i) + g_i^3 log max{2,h_F(A_i)} = o(k_i).

**Theorem.** The target is realized by an elliptic curve over K. No uniform bad-reduction support for A_i or uniform discriminant of auxiliary fields is required. The hypotheses include the ordinary Frobenius input of v359 used in the final occurrence extraction, and we do not assert that arbitrary Bianchi forms satisfy this geometric premise.

By v376, for large i an actual K-simple relevant factor B retains target depth proportional to k_i. If its dimension <=2 the ordinary toric<=2 criterion v382 applies. The remaining case is dim B=4, End_K^0 B=D an indefinite quaternion division algebra, toric rank four, p split, and log b(B/K)=o(k). Work with such a B. The notation k below denotes its retained full depth.

## 1. Exclude the absolutely simple four-dimensional quaternionic tensor branch

If B is geometrically simple, its geometric endomorphism algebra is a division algebra acting faithfully on the rational toric character space after extending the local field to define its endomorphisms. The dimension of that character space is four. Since its end algebra contains D of Q-dimension four, it is exactly D. In particular the full geometric end algebra is already K-defined.

Choose a K-isogenous maximal-local-order stable lattice

    T_p B = Z_p² tensor W, rank W=4,

with D_p=M2(Q_p) acting on the first coordinate. The change of model preserves the torsion field and the rational monodromy, with bounded isogeny and height as in v376. The K-polarization may be chosen of degree <=b(B/K)^2. The positive Rosati involution on indefinite D is orthogonal: the canonical symplectic involution on D⊗R=M2(R) fails positivity (the reduced trace of x x* equals 2 det x). On D_p the orthogonal involution is adjoint for a rational symmetric form S_0 on the two-dimensional matrix coordinate. Thus the rational alternating polarization on the full Tate space is S_0 tensor omega_W, with omega_W nondegenerate alternating. Scale S_0 to be primitive integral and scale omega_W inversely. Since the full pairing is integral, a unit entry of S_0 forces omega_W integral. Its determinant valuation is bounded by that of the full polarization matrix because det(S_0⊗omega_W)=det(S_0)^4 det(omega_W)^2 with both factors integral.

The Morita representation W has the same full p-adic kernel as T_pB, cyclotomic multiplier, and square-zero inertia rank two. By v375 it has a free rank h=2 or 4 subquotient at depth m=floor(k/12). The relative elementary-divider comparison v376 forces 4|h once the depth exceeds the logarithmic isogeny bound, hence h=4. The extraction is therefore the entire W modulo p^m, and it gives rho tensor M with M of rank two. The standard root plane of that proof is now the whole W, and its rational alternating form is J_2 tensor S for a symmetric form S. In integral coordinates diagonalize S and normalize it to diag(1,d), e=ord_p(d). The same determinant estimate as above yields e=O(log b). As in v380, after an index-at-most-two sign extension the integral primitive map

    U_W = I_2 tensor [[0,−d],[1,0]]

commutes with W modulo p^{m−e}. It has a W-coordinate off-diagonal entry which is a unit. On the full T_p B this gives U=I_2 tensor U_W, commuting modulo p^{m−e}.

We need the graph-return lemma in a matrix rather than scalar order. For the stable graph of U mod p^n, n=m−e, inside (B²)[p^n], take a return isogeny after quotient as in v380, with bound b(B²/K') where [K':K]<=2. Set a=ceil(log_p b(B²/K')). Write the resulting endomorphism in 2x2 blocks A_1,B_1,C_1,D_1 in M2(Z_p) acting on the matrix coordinate of T, tensored with I_W. On the graph one has

    A_1+B_1 U = 0 mod p^n,     C_1+D_1 U = 0 mod p^n.

The same displayed graph-lattice basis as in v380 shows the column (B_1,D_1)^t tensor I_W has a Z_p-linear left inverse multiplied by p^a. Consequently the two Smith exponents of the actual 4-by-2 matrix column (B_1,D_1)^t are at most a (its elementary exponents simply repeat four times on tensoring with I_W). Smith reduction gives matrix blocks f,g∈M2(Z_p) with f B_1+g D_1=p^a I_2. Hence

    p^a U = -(f A_1+g C_1) tensor I_W  mod p^n

where the right side acts only on the matrix coordinate.

This is impossible for n>a: the left side, on each identity matrix coordinate, has a W-off-diagonal entry of valuation exactly a; all such entries on the right vanish. This comparison is in the integral tensor basis; no adjoint denominators are needed in this step. Because log b=o(k), n>a holds eventually. The geometric absolute-simple branch is excluded.

## 2. The remaining B is a single geometric isotypic component

Over a field defining all geometric endomorphisms, decomposition into geometric isotypic factors preserves D: on each factor projection gives an injective unital D-action. At the chosen place, each nonzero contributing toric module is consequently a D-module of dimension at least four. The total toric rank is four, and each factor's dimension is at least its own toric rank. Thus the single contributing geometric isotypic component already has dimension four, exhausting B.

It follows that B is geometrically isotypic C^s, with C geometrically simple of dimension 4/s. The excluded case s=1 is absolute simplicity. The other cases are:

* s=4, C an elliptic curve, non-CM because its toric rank is one.
* s=2, C an absolutely simple surface of toric rank two. Its geometric end algebra is Q or real quadratic by the same character-space and complex-surface classification as v380. The first possibility would give End_geom^0 B=M2(Q) into which D cannot embed (equal dimension but one division and one split). Therefore End_geom^0 C=E is real quadratic, and End_geom^0 B=M2(E).

Let F/K be the finite Galois extension defining all geometric endomorphisms, so an actual C as a subvariety is defined over F by an idempotent. Its degree is uniformly bounded by the order of GL16(F3), since the Galois action on the geometric endomorphism lattice has rank at most 16 and level-three reduction is injective on finite integral matrix groups. Its degree is moreover prime to p>=7. In the first case the rational automorphism group of M4(Q) is PGL4(Q). An element of projective prime order p would have a representative M with M^p=cI for rational c. An eigenvalue alpha of M has degree d<=4 and alpha^p=c; its norm shows N(alpha)^p=c^d, and gcd(d,p)=1 forces c to be a rational p-th power. Rescale M to actual order p; a nonidentity projective element must have a primitive p-th root eigenvalue of degree p−1>4, impossible. In the second case Aut_Q(M2(E))=PGL2(E) extended by the order-two field automorphism. An element of prime order p would be E-linear and have projective trace ratio 2+zeta_p+zeta_p^{-1} in E, impossible since its degree over Q is (p−1)/2>2. Cauchy's theorem proves the prime-to-p degree claim in each case. No discriminant bound on F is imposed.

Thus rho|G_F still has the full residual projective socle, and a suitable prime-to-p power of the original inertia element in G_F is still primitive. B_F is isogenous to C^s, with identical full p-power torsion field to C, so the projective target L_k F is contained there. The stable height of C is at most h_F(B)+(1/2)log b(B/F) (Gaudron–Rémond Cor.1.5), hence remains in the same logarithmically subcritical growth regime.

## 3. The elliptic-fourth-power case

For s=4, the argument v381 applies without changing any of its principles. Extract the full rank-two projective target from C/F by the rank-one theorem, twist quadratically to match rho|G_F at depth proportional to k, and use the stable j-denominator bound to see that the twist is good outside S_F. Hence B is potentially good outside the original target support S. The algebra C_0=End_{D_geom⊗Q_p}(V_p B) is M2(Q_p), preserved by G_K, and its trace-zero part gives the intrinsic projective adjoint over K. Over F it matches the elliptic adjoint at deep precision. Its residual image on F contains PSL2, so the unique invariant projective lattice and centralizer argument of v381 extends this congruence to K. Outside S its inertia is finite and projectively trivial mod p^m, hence actually trivial in the torsion-free congruence group.

The uniform potentially-good Frobenius comparison of v381, now for ambient dimension at most four, identifies this adjoint with the target at sufficiently high depth. Thus v359 gives actual elliptic occurrence over K (division-QM surface occurrence cannot realize the specified Steinberg inertia).

## 4. The real-multiplication square case

For s=2, C/F is absolutely simple RM with toric rank two, and E is fully defined there. The exclusion in v380, now applied over the bounded-degree F, shows that p must split in E: otherwise the whole rank-four tensor structure of C and the same isogeny obstruction would contradict deep capture. Choose the order-stable lattice for C and apply the split-coefficient rank-one theorem in v374. We obtain projective equality in one coefficient factor T_lambda of C with rho|G_F mod p^m for m proportional to k. Both coefficient representations of C have cyclotomic determinant because the real multiplication is self-adjoint for its polarization, which restricts nondegenerately to the split summands.

Consider the geometric centralizer

    C_0=End_{M2(E) tensor Q_p}(V_p B) = M2(Q_p) × M2(Q_p),

one factor for each lambda. Its projective action over F agrees in the designated factor with that of C's coefficient module. G_K permutes these two factors according to its action on the center E of the geometric endomorphism algebra.

### The center cannot be exchanged at deep capture

If an element of G_K exchanges the two center embeddings, conjugation in the intrinsic centralizer sends the target-matching projective factor to the other. Since rho is defined over K, the other factor's projective representation on G_F matches rho|G_F at the same depth, after the corresponding projective conjugation. The uniqueness of the invariant lattice class under the full residual PSL2 (v381) lets this be read on both actual stable coefficient lattices of C, with no uncontrolled loss. Their determinants are both cyclotomic, so the relative scalar is a quadratic character. After restricting to its kernel, of degree at most two over F, the two coefficient torsion modules are linearly isomorphic at depth m.

Extend such an equivariant isomorphism to an off-diagonal endomorphism U of C[p^m], zero on the second coordinate, mapping the first onto the second. It has a unit off-diagonal entry in an integral basis. The full geometric endomorphism algebra of C is E, acting diagonally in these two coefficient factors. The graph-return lemma of v380 on the maximal-order stable lattice forces p^{a+1}U congruent modulo p^m to an element of E_p acting diagonally, with a=ceil(log_p b(C²/F')). This is impossible for m>a+1 by the off-diagonal unit. Since [F':K] is uniformly bounded and the height growth logarithmically subcritical, this holds eventually. Thus the center action of G_K is trivial.

### Descent of the one coefficient projective factor

The chosen M2(Q_p) centralizer factor is therefore invariant under G_K, even though all individual endomorphisms of B need not yet be K-defined. Conjugation gives a projective representation sigma_lambda:G_K->PGL2(Q_p), with trace-zero adjoint W_lambda embedded in End(V_pB). On G_F it is the deep projective congruence of C's lambda coefficient. By the same invariant lattice and projective centralizer proof as v381, this congruence extends to K and yields the corresponding adjoint congruence there.

The local stable-discriminant argument of v382 may be applied to C over F through its split coefficient lattice, independently of the finite Frobenius comparison used in that note. Its inequalities involve [F:Q] and height/isogeny quantities; since [F:K] is uniformly bounded and log b=o(k), they imply C has potentially good reduction outside the primes above S. Thus B does too. Over F the projective coefficient has finite inertia outside S; over K it still has finite inertia (F/K finite). Its deep congruence to the unramified target makes that inertia trivial in the torsion-free adjoint congruence group. Therefore W_lambda is unramified outside the original fixed S over K.

Apply the uniform potentially-good algebraic trace/norm comparison of v381 directly over K to the rank-three W_lambda, a constituent of End(V_pB) of ambient dimension four. This avoids a varying-degree/discriminant Frobenius test over F, which would not have been justified. At sufficiently deep m it gives W_lambda=Ad^0 rho, and v359 gives actual elliptic occurrence.

## Scope

The two geometric branches exhaust B after the absolute-simple exclusion. The full sequence criterion follows by applying this argument to the low-dimensional factors of v376 and v382. The proof uses the matrix isogeny-column Smith calculation, the classical transitivity and division-module constraints on geometric toric rank, bounded prime-to-p endomorphism fields, graph lifting for exchanged coefficients, and the stable-discriminant support argument in dimension two. It deliberately does not attempt to treat p ramified in the quaternion algebra, toric rank >4, or targets without primitive nontrivial Steinberg inertia. There is no claim that the requested geometric carrier series exists for every Bianchi form, and hence no general Eichler–Shimura solution or priority claim.
