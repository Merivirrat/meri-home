# Effective finite matrix reconstruction from computable good Hecke traces

1 January 2027. This removes the separate global finite matrix-oracle hypothesis from several of the project's inverse criteria, including the Tate valuation reconstruction, in their stated rational strongly absolutely irreducible setting. It is a very inefficient exact algorithm. It is not a new global Langlands theorem, not an algorithm from just one finite list of Hecke values, and not a solution of generalized Eichler–Shimura.

## 1. What is given, and a rational/split model

Fix number field K, rational prime l, and finite S containing all places above l and all ramified places of the known existing compatible system. Input is an algorithm computing the exact rational trace a_v and determinant Nv at any good Frobenius v outside S. Assume the associated continuous two-dimensional l-adic representation rho exists over a finite extension of Q_l, has cyclotomic determinant, rational good traces, is strongly absolutely irreducible and has dense projective algebraic monodromy. These are the same target hypotheses as v359. We do not assume it arises from an abelian variety.

All traces on G_K belong to Q_l, by Frobenius density, continuity, and closedness of Q_l in a finite coefficient field. Its rational Schur algebra A is central simple of degree two over Q_l: choose four linearly independent group matrices spanning M_2 over the coefficient algebraic closure (Burnside); the invertible trace pairing on this basis is rational, and the coordinates of all group matrices and their products are rational by trace duality. The resulting four-dimensional Q_l-algebra becomes M_2 upon scalar extension, hence is split or a quaternion division algebra. Every such algebra splits over the fixed unramified quadratic field M/Q_l (local invariant denominator two). Thus there is a model of rho over M with a stable R=O_M lattice. In the split case M=Q_l also works. Throughout the algorithm take this unramified quadratic M if the Schur type is not known, or Q_l if it is already known to be split. We measure precision by powers of l (the uniformizer of either choice).

In the local Tate-type hypotheses of the separate Tate valuation recovery, the rational Schur algebra is automatically split at every coefficient prime. For q not the residue characteristic of the Steinberg place, local monodromy contains a nontrivial unipotent, so A contains a nonzero nilpotent and cannot be division. For q equal to that residue characteristic, the local Tate-type characters up to their common quadratic twist are cyclotomic and trivial. Choose an inertia element for which the cyclotomic value differs from 1. Its two distinct eigenvalues are rational, so the spectral projector is a nontrivial idempotent in A, again impossible in a division algebra. Thus choose M=Q_q for that application.

## 2. Recover a full finite trace function without knowing the kernel field

For each n, enumerate the finite list of all Galois extensions of K unramified outside S and of degree at most |GL_2(R/l^n R)|. This is an effective finite list: bounded local degrees give bounded relative different exponents and hence bounded absolute discriminants, followed by effective Hermite-Minkowski field enumeration and exact checks of normality, K-embedding and ramification. Take the compositum L_n of these fields (with previous ones included, if necessary). Then L_n form a nested sequence. The actual kernel field of rho modulo l^n on some stable R-lattice is among the enumerated fields. Thus the traces modulo l^n of rho on all of G_K factor through Gal(L_n/K). They are independent of the choice of stable lattice.

For each conjugacy class C of Gal(L_n/K), find a good prime v outside S whose Frobenius class is C, by exhaustive prime search and Chebotarev. Set t_n(C)=a_v mod l^n and det_n(C)=Nv mod l^n. These are the true finite trace and determinant functions. In particular one can evaluate t_n on arbitrary products of group elements in Gal(L_n/K), not only on an originally provided list of Frobenius traces. All these operations are explicit finite algebra; the compositum may be extraordinarily large. Compatibility of the functions as n grows is guaranteed by the existing rho. We never ask for an unspecified mod-l^n representation oracle.

## 3. A split regular element and a second normalizing matrix

Find a good prime v_0 such that T^2-a_{v_0} T+Nv_0 has two distinct roots lambda,mu in M. This search terminates. Indeed the projective compact image in PGL_1(A)(Q_l) is open: its Lie algebra is nonzero by infinite image, invariant under its Zariski-dense adjoint group and thus equal to the simple full three-dimensional Lie algebra. Arbitrarily near identity in the split algebra there are split regular diagonal projective elements. In the division case a copy of the unramified quadratic field M is a maximal subfield of A, and arbitrarily small noncentral elements there are split regular over M. The split-distinct condition over M is an open condition on projective elements; the open image and Chebotarev therefore give the required good v_0. The square-discriminant test and the two l-adic roots are effectively computed from its exact Hecke polynomial. This uses no unproved rational-value oracle for arbitrary group elements.

Choose a compatible Frobenius element g_0 in the inverse system of the L_n: fix a prime over v_0 at each level, extending the previous choice, and compute its Frobenius element. It corresponds to an actual Frobenius lift in G_K. Set delta=lambda-mu, a=v_l(delta)>=0 (both roots are integral units). In a rho(g_0)-eigenbasis write matrices of rho(g) as [a_g,b_g;c_g,d_g]. We know the diagonal entries from traces:
       a_g=(t(g_0 g)-mu*t(g))/delta,
       d_g=t(g)-a_g.
These expressions are computable to arbitrary accuracy by t_n on the finite group.

Find h such that
       C=a_h d_h - det rho(h)=b_h c_h !=0.
Existence follows from projective Zariski density: in this eigenbasis the locus with both off-diagonal entries nonzero is a nonempty open subset of PGL_2. Search finite quotients using the formula for C, increasing precision until its nonzero residue is certified for some h_n. From this point fix any compatible lifts of h_n at subsequent levels (surjectivity in the nested Galois groups; compactness gives a lift in G_K); nonvanishing is preserved by sufficiently deep congruence. The exact C and its finite valuation c=v_l(C) are then computable. Rescale the eigenbasis so that b_h=1 and c_h=C, keeping the chosen order of lambda,mu. This does not change the diagonal formulas. The scalar rescaling is only a choice of coordinates on rho, not an arithmetic twist.

## 4. Compute all four actual matrix entries

For any g set
       T1(g)=t(gh)-a_g a_h-d_g d_h,
       T2(g)=t(g_0 gh)-lambda*a_g a_h-mu*d_g d_h.
Direct matrix multiplication gives T1=b_g C+c_g and T2=lambda*b_g C+mu*c_g. Hence
       b_g=(T2(g)-mu*T1(g))/(delta*C),
       c_g=(lambda*T1(g)-T2(g))/delta.
All four entries are now explicit rational formulas over M in the finite trace functions and the two known nonzero denominators. They reconstruct **the actual characteristic-zero representation in a fixed basis**, not an arbitrary choice of trace-equivalent possibly nonsemisimple finite representations. No use of residual absolute irreducibility is needed.

For precision and lattice control, every t(g) and det rho(g) is integral (because a stable lattice exists); lambda,mu are integral units. Thus a_g,d_g have valuation >=-a, T1,T2 valuation >=-2a, and c_g valuation >=-3a, b_g valuation >=-3a-c. We may use
       D=3a+|c|
as a uniform denominator bound for every matrix entry. Likewise the finite-trace formulas have a uniform computable precision loss: from traces mod l^n the diagonals are known mod l^(n-a); each product of diagonals is known mod l^(n-2a); C has that same accuracy. Once n-2a>c the inverse of C is computed with controlled relative precision. The divisions and the D denominator bound show that the matrix entries are known mod l^(n-B) for the conservative choice
       B=5a+2|c|+2.
For example the extra error in b_g from using an approximate C is bounded below by n-2a-c-D, and the numerator error by n-3a-c, giving the displayed bound. Exact arithmetic in the local field, not floating point, is intended. All constants a,c,D,B become known at finite stages of the search.

## 5. Recover a stable lattice and full finite Galois quotients

Use the fixed coordinate model just reconstructed. Let
       Lambda = R-span{ rho(g) R^2 : g in G_K }.
This is stable because rho is a group homomorphism, contains R^2 (the identity), and is contained in l^(-D) R^2. The quotient in l^(-D)R^2/R^2 is finite, so Lambda is determined by the matrices modulo R. Choose n sufficiently large that the precision from §4 is at least l^0 and that the constants are located; traverse all group elements of Gal(L_n/K), compute their columns modulo R, and take the span with R^2. Each finite group element corresponds to some g in G_K, and all g are represented. Thus the result is exactly Lambda. A basis is obtained by elementary DVR lattice/Smith-form operations using integer lifts of the finite residue classes in l^(-D)R/R.

If P is the basis matrix of Lambda, its entries have valuation >=-D and P^-1 has integral entries because Lambda contains R^2. For a required depth m, take n large enough that n-B-D>=m. Then
       P^-1 rho(g) P mod l^m
is computed exactly for every g in Gal(L_n/K). The resulting finite map is a genuine group homomorphism, since it is the actual rho on an actual stable lattice to the required precision. This proves effective matrix reconstruction at *every* finite depth. Its kernel field and all finite inertia and decomposition groups can be computed explicitly from subfields/prime decomposition in L_n.

The lattice Lambda is just one stable lattice. The Hecke traces cannot select a preferred integral lattice if there are several. However the whole finite subtree of stable homothety classes is computable: use BFS through invariant residue-field lines and change-of-lattice bases, as in the Tate valuation note. Finiteness follows from absolute irreducibility and the Bruhat–Tits tree (an infinite connected fixed subtree would contain a ray and hence a fixed line). Thus the algorithm can supply every admissible lattice if a later criterion uses a particular one.

## 6. Tate-type p-adic Kummer data are also effective from these finite quotients

In the Steinberg/elliptic inversion of the Tate valuation note, local representations at all primes are assumed to have the actual Tate-type shape. Under that assumption the above algorithm supplies the required integral finite restrictions and inertia action. At the residue characteristic p the cyclotomic subline of the local system is effectively located: choose inertia g with chi_p(g)!=1, and its character is not affected by the unramified common twist. The projector (rho(g)-I)/(chi_p(g)-1) in the local two-dimensional Tate representation has image the distinguished cyclotomic line. Its nonzero denominator gives a fixed finite precision loss; normalize a primitive vector in the chosen stable lattice, and extend it to an integral basis. More generally one may divide out the common unramified character computed from the rank-one quotient, so the same construction uses only actual finite local matrix data. The saturated line and quotient grant a well-defined integral Kummer cocycle from the off-diagonal entries, up to choice of unit generators and coboundary.

For each depth r the finite Kummer classes H^1(K_v,Z/p^r(1))=K_v^*/(K_v^*)^(p^r) form a computable finite set by uniformizer, residue roots of unity and principal-unit group structure. Adjoin p^r-th roots of their explicit representatives together with the roots of unity. Compare their finite cocycles with the extracted actual one, in the composite of these local fields and the computed local division field, modulo coboundaries. This identifies its unique Kummer class. Its valuation mod p^r and its logarithm modulo the p^r multiple of the local logarithmic lattice are computable. Since the Tate-type valuation is nonzero, sufficiently deep accuracy identifies its valuation and provides the normalized logarithm/valuation ratio to arbitrary precision. The finite torsion ambiguity remains, as in the Tate inversion algorithm; no exact equality test of arbitrary p-adic numbers is asserted. Membership of a logarithm in the permitted unit logarithm coset is a finite congruence test modulo a sufficiently deep principal-unit ideal.

Consequently that targeted finite inverse algorithm can be stated from **computable exact good Hecke coefficients and a known existing system with the local Tate-type hypotheses**, no separate global finite-matrix or local Kummer oracle. It still does not derive the local Tate-type hypotheses from Hecke traces alone if local-global compatibility is not known in the situation. All local field computations, though expensive, are finite.

## 7. Scope and relationship to other criteria

The algebraic ingredients are old: trace character determination, matrix algebra/Burnside, nondegenerate trace duality and Hermite-Minkowski/Chebotarev finite comparisons. This explicit coordinate reconstruction makes the input oracle for the project's finite-tower/formal-filling criteria available from the infinite computable Hecke coefficients themselves, even at residually reducible primes; it is more targeted than a blind enumeration of every elliptic curve of bounded conductor, but not a claim that the resulting computation is practically small. It can also supply the adjoint/projective tower in v359/v360 from the same matrices. Reconstruction in the unramified quadratic coefficient extension covers local quaternion Schur algebras; for the Tate elliptic branch the local argument in §1 allows computation directly over Q_q.

No general geometric occurrence conclusion follows from reconstructing a tower. One still needs an actual occurrence criterion (relative filling, a verified Tate carrier, actual elliptic local period and global match, etc.). No new worldwide priority claim is made.

Independent root review checked the rational Schur algebra via trace duality, the open projective split-regular search in both local Schur cases, compatible Frobenius and group lifts in the Hermite composita, four-entry formulas, conservative denominator and precision loss, finite stable-orbit lattice and full finite inertia recovery. In the Tate case local Kummer quotient identification is a finite calculation only under the actual Tate-type local hypothesis. No inference of that hypothesis from an arbitrary finite trace list is made.
