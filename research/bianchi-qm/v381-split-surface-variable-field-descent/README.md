# Deep target overlap in a geometrically split surface: remove varying auxiliary fields and bad places

This completes the geometrically split branch of the variable toric<=2 criterion v376. The surface may be K-simple but split after extension. We first exclude geometrically nonisogenous elliptic factors by a graph isogeny, then descend the canonical projective multiplicity factor when it is geometrically an elliptic square. The proof also gives a finite trace comparison usable for the remaining RM branch.

Let p>=7 and rho be the rational weight-two Bianchi target as in v364 with a primitive nontrivial unipotent at v, projective algebraic monodromy PGL2 and cyclotomic determinant. Fix a set S containing its bad places and primes above p. Let B/K be K-simple of dimension two, semistable of positive toric rank at v, geometrically nonsimple, such that L_k is contained in K(B[p^infty]). Allow B to vary with k under log b(B/K)=o(k), equivalently the height conditions obtained in v376 for the extracted dimension-two factors. The following implications hold for all sufficiently deep k under that growth bound.

## 1. Geometrically nonisogenous elliptic factors are impossible

If B over Kbar is isogenous to E_1×E_2 for two geometrically nonisogenous elliptic curves, K-simplicity makes G_K act transitively on their two geometric isotypic factors. The field F/K fixing the two has degree two; using the rational idempotents, the two elliptic subvarieties are actually defined over F. They are exchanged by the nontrivial automorphism. The target's residual projective image over G_F still contains PSL2(F_p) since the index is two, and a power of the primitive inertia tau of exponent prime to p lies in G_F and stays primitive.

The infinite torsion field of their product is the compositum of their fields. The commuting coordinate-kernel argument of v376 shows that one contains the full target projective layer L_j F, j>=ceil(k/2). Since this normal target field is invariant under Gal(F/K), conjugating shows the other contains the same layer. At the place over v both elliptic curves have nontrivial inertia (otherwise this target layer would be trivial there), hence they are semistable multiplicative and non-CM. Apply the rank-one extraction theorem v374 to each actual rank-two Tate module over F, retaining m>=ceil(j/2). The free rank-two subquotient is the entire torsion module. Thus each is projectively equal to rho|G_F mod p^m; the linear discrepancy is quadratic because both determinants are cyclotomic. Twisting one curve by the relative quadratic character makes their full p^m-torsion isomorphic over F.

Now the graph of this isomorphism is a stable subgroup H of the product E_1×E_2^eta, with |H|=p^{2m}. Every F-endomorphism of the product is diagonal integral multiplication on each non-CM factor because the curves are geometrically nonisogenous. Composing the quotient by H with a bounded return isogeny gives a diagonal [a]×[b] killing H; each scalar is divisible by p^m. The composite degree is at least p^{4m}, hence the degree of the return map at least p^{2m}. This contradicts the explicit isogeny bound of the product for large m: stable heights of E_i are bounded by h_F(B)+(1/2)log b(B/F) by Gaudron–Rémond's height corollary, stable height is unchanged by twist, and [F:K]=2. The logarithm of the product's isogeny bound is o(k). Therefore this geometric decomposition cannot supply deep overlaps in the stated regime.

## 2. Elliptic-square factors and a canonical adjoint over K

It remains that B is geometrically isogenous to E². E is non-CM because B has nonzero toric part after semistable base change (CM elliptic curves are potentially good everywhere). Thus D_geom=End^0_{Kbar}(B) is M2(Q).

Let F/K be the finite Galois extension defining all geometric endomorphisms. Its Galois group embeds in Aut_Q(M2(Q))=PGL2(Q). It has order prime to p>=7: an element of prime order p in PGL2(Q) would have eigenvalue ratio a primitive p-th root, with projective squared trace divided by determinant equal to 2+zeta_p+zeta_p^{-1}, not rational for p>=7. Cauchy's theorem excludes p from the order. Its order is uniformly bounded because it acts faithfully on the integral rank-four endomorphism lattice, and reduction mod 3 is injective on finite subgroups of GL4(Z) (the principal level-three kernel is torsion-free). In particular [F:K]<=|GL4(F3)| suffices; no discriminant bound on F is used.

Over F choose an actual elliptic factor E as the connected image of a rational idempotent. B_F is isogenous to E² and their full p-adic torsion fields are identical. Since [F:K] is prime to p, the restricted target projective residual image contains PSL2, and an appropriate power of the given tau inside G_F remains primitive. E is semistable multiplicative at the corresponding place. Apply v364 or v374 to its full Tate module. At depth m>=ceil(k/2) it is linearly the target up to a quadratic twist, so choose E_0/F in that twist class with

    E_0[p^m] = rho|G_F mod p^m.

The stable height of E_0 is at most h_F(B)+(1/2)log b(B/F), as E was an actual subvariety before twist. For large m this forces E_0 to be good outside the primes over S: the proof is exactly the Tate parameter and stable minimal discriminant argument of v364, without its final Frobenius comparison. Indeed at a hidden potential multiplicative place, unramified target torsion implies p^m divides −ord(j(E_0)), contradicting the stable denominator height bound [F:Q](12h_F(E_0)+24). At a hidden potentially good place, finite inertia trivial mod p^m is trivial. Because [F:K] is uniformly bounded and log b=o(k), these bounds apply. Thus B has potential good reduction at every place outside S.

Now define

    C = End_{D_geom tensor Q_p}(V_p B) ≅ M2(Q_p).

G_K normalizes the geometric endomorphism algebra, hence conjugation defines a projective representation sigma:G_K -> Aut(C)=PGL2(Q_p). Its trace-zero three-dimensional representation W_C=C^0 is a G_K-stable subrepresentation of End(V_pB). On G_F it is the projective representation of E, and projective twist does not matter.

Choose the projective lattice using E's stable lattice and align sigma|G_F with the target mod p^m by the known congruence. This lattice class is the unique homothety class fixed by sigma(G_F): indeed the actual E matrices have determinant a p-unit and therefore fix every lattice in any invariant homothety class, not just the class. Scale any such lattice into the given one but not its p multiple. Its image modulo p is nonzero and invariant under the full residual PSL2, hence equals the whole two-dimensional residual space. Nakayama gives equality. Because G_F is normal in G_K, sigma(G_K) preserves this unique class; we may regard sigma as valued in PGL2(Z_p).

The projective congruence over G_F then extends to G_K at the same depth: for g outside G_F the discrepancy centralizes the aligned image of G_F by normality. This image contains the full projective PSL2(Z/p^m) (residual socle and the integral lifting argument of v365), whose centralizer in PGL2(Z/p^m) is trivial by the two-root calculation. Thus

    W_C = Ad^0 rho mod p^m

on the stable trace-zero integral lattice over K. Outside S, the inertia image in W_C is finite, since it is trivial on the corresponding inertia inside G_F (E_0 is good); the congruence with the unramified target makes this finite image trivial in the torsion-free principal congruence group. So W_C is unramified outside the **fixed original S**, even though the endomorphism-definition field F may have variable ramification.

This is the crucial descent: no need to form a global finite comparison set separately over every such F.

## 3. A uniform finite trace test for potentially good low-dimensional carriers

The following elementary comparison applies to W_C, and independently to a coefficient-field adjoint of an RM carrier.

Let B/K have dimension at most g_0, potentially good outside fixed S, and suppose W' is a stable rank-three Q_p-representation which is a constituent of End(V_pB), unramified outside S, and congruent mod p^m to W=Ad^0 rho on stable lattices. W' is semisimple by the reductive monodromy of an abelian variety (Faltings semisimplicity), as is W. A fixed uniform test set T outside S, depending on K,S,p and rank three only, compares these two representations: the joint Z_p order in M3(Z_p)×M3(Z_p) has rank <=18, and the normalized trace-difference functional is detected in a quotient unit group of order at most p^18. Finite Hermite and Chebotarev give the test set as in v363.

Although W' may not be visibly Q-rational, at every v∈T its trace multiplied by q=Nv is an algebraic integer of uniformly bounded degree and conjugate size. To prove this choose K_0=K(B[3],B[4]), of degree at most

    D_0=|GL_{2g_0}(F3)| · |GL_{2g_0}(Z/4)|.

At every v outside S some level 3 or 4 is prime to the residue characteristic, and the corresponding potential-good finite local inertia action is killed in the torsion-free deep principal congruence group. Thus B has good reduction over K_0 at such v. For a chosen arithmetic Frobenius lift g_v, take f the order of its image in Gal(K_0/K), f<=D_0. The eigenvalues of V_p B(g_v)^f are integral Weil q^f numbers, with a characteristic polynomial in Z[X] (they are those of the good reduction Frobenius at a place above v, raised to the appropriate residue degree multiple). Therefore the eigenvalues of V_p B(g_v) are roots of that polynomial evaluated at X^f, of degree <=2g_0 D_0, and all conjugates have magnitude sqrt(q). They are algebraic integers, and their reciprocals multiplied by q are also eigenvalues (the Galois action is symplectic similitude of multiplier q), hence integral. The eigenvalues of W' are among the eigenvalue ratios on End(V_pB). Consequently

    q tr W'(g_v)

is integral in the splitting field of degree at most N_0=(2g_0 D_0)! and every conjugate has magnitude <=3q. The analogous target value is the rational integer a_v²−q with magnitude <=3q. Their difference is an algebraic integer of degree <=N_0 and conjugate magnitude <=6q. By congruence it has p-adic valuation >=m in the selected embedding; if nonzero its absolute norm is a nonzero integer divisible by p^m (use the prime ideal valuation and its residue degree). Thus if

    p^m > max_{v in T}(6Nv)^N_0,

it must vanish for every v∈T. Uniform finite comparison and Brauer–Nesbitt then give W'=W.

Apply this to W'=W_C, g_0=2. All constants in this comparison are fixed independently of B,F or their heights. The target adjoint occurs in End(V_pB); v359 therefore gives potential and actual abelian realization over K. At a Steinberg place the division-QM surface branch is excluded by its finite inertia (full QM surfaces are potentially good everywhere, v370), so this is an elliptic realization of the given rational-weight-two target.

## Scope

The graph-isogeny argument, scalar centralizer over the endomorphism field, unique projective lattice descent, and Frobenius algebraic norm comparison use classical results only. The proof applies to sufficiently deep overlaps with the stated height growth, not every small finite overlap. No varying-field uniform effective trace theorem is assumed, and no bound on the endomorphism-definition field discriminant is needed. Together with v380 it leaves only the absolutely simple K-defined split-RM branch of the ordinary toric<=2 case to analyze. The general positive construction from arbitrary Bianchi automorphic forms remains unresolved.
