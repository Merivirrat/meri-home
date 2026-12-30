# v226 — higher-degree automorphic induction and arithmetic lower bounds on curve genus

This extends the v224 genus obstruction from imaginary quadratic fields to finite Galois extensions and gives explicit higher-rank modular examples on GL8 and GL12. The result is about occurrence of an abelian motive as a Q-Jacobian factor, not a proof of the general inverse Langlands or Eichler–Shimura conjectures. The fiber-product upper-bound construction is classical finite Weil restriction (Flynn–Testa); the arithmetic lower-bound argument is the focus. No global priority claim.

## Theorem

Let K/Q be finite Galois of degree d>=2 and E/K an elliptic curve. Suppose the geometric conjugates E^sigma, sigma in Gal(K/Q), are pairwise nonisogenous. Put B=Res_K/Q E. For every rational prime l suppose furthermore that the semisimplified mod-l representations E^sigma[l]^ss of G_K are pairwise nonisomorphic. Define mu(B) as in v224: smallest genus of a smooth geometrically connected projective curve C/Q whose Jacobian contains B as a Q-isogeny factor.

Then
  2d <= mu(B) <= 1+2^(d-2)(3d-3).

The upper bound needs only the first hypothesis. Both hypotheses are achieved by infinitely many explicitly constructible curves over any such K. If K is additionally a Galois CM field not containing zeta_5, we can impose explicit mod-5 local conditions making all curves modular by Caraiani–Newton. If K/Q is solvable, their automorphic inductions give cuspidal GL_{2d}/Q representations with rational standard L-functions realized by B, subject to the same lower bound on curve genus. The constructions below include d=4 and d=6 (GL8 and GL12); we do not claim the displayed bounds coincide for d>2.

## 1. Residual composition lemma for a polarized complement

For finite groups or continuous Galois modules, all finite torsion modules have Jordan–Hölder composition factors. If two rank-two F_l semisimple representations have the same cyclotomic determinant, a common simple constituent forces their semisimplifications to agree: dimension 2 gives the entire representation, dimension 1 determines the remaining character by the determinant. Thus under our hypothesis the multisets of simple constituents for distinct conjugates of E are disjoint.

Let T be the l-adic Tate representation of a polarized abelian variety A. We need the following parity statement even if the polarization degree is divisible by l: A[l]^ss is self-dual up to cyclotomic twist, and every one-dimensional selfdual-twisted simple character (chi^2=cyclotomic) has even multiplicity.

Here is a lattice proof. The rational Tate space carries a nondegenerate alternating form with unit cyclotomic similitude. Take a G-stable integral lattice L (scale the usual Tate lattice if needed), with alternating elementary exponents a_i>=0 on symplectic pairs. Extend scalars to the ramified quadratic field with uniformizer pi and pi²=l; the residue field is unchanged. The dual lattice L^# in the extension has exponent -2a_i for each pair in the integral pair basis. The intrinsic G-stable lattice

L' = sum_{0<=k<=max_i a_i} pi^{-k}(L intersect pi^{2k} L^#)

has exponent min_k max(-k,k-2a_i)=-a_i on each pair, hence is selfdual. (All intersections are over the extended valuation ring.) Reduction modulo pi is therefore perfectly alternating with cyclotomic similitude. Its semisimplification agrees with that of the original Tate lattice, by standard independence of the semisimplification under change of stable lattice: after common scaling compare nested lattices using the equal reduction classes from their finite quotient. For a finite symplectic module, take a simple invariant submodule W. If its pairing is nondegenerate, split off its orthogonal complement. If it is isotropic, remove W and W^dual(1) using the quotient W^perp/W. Induction on dimension proves selfdual one-dimensional constituents occur with even multiplicity (an alternating pairing on dimension one is necessarily zero). This proof also works at l=2.

It follows that if A[l]^ss shares a constituent with a rank-two representation V_i of cyclotomic determinant, at least two dimensions of A[l]^ss belong to the constituent types of V_i: for a rank-two simple this is immediate; for a rank-one character use its dual twist as the companion, or the even parity if the two characters coincide. For disjoint V_i types these two-dimensional contributions are disjoint.

## 2. Proof of the lower bound

Suppose J(C)/Q has B as an isogeny factor, with g=genus(C)<2d. Necessarily g>=d; by Poincaré reducibility write J ~_Q B x A with dim A=m=g-d<d. Since A/Q is Galois invariant, if A geometrically contained any elliptic factor isogenous to an E^sigma, it would contain all d distinct conjugates, impossible by dimension. Over K, the d unique embedded elliptic subvarieties E_i corresponding to these factors have each the same degree n of restricted principal polarization, by transitive conjugation. Take the embedded complementary abelian subvariety A' over Q up to isogeny, of dimension m, and the addition isogeny f: product E_i x A'_K -> J_K.

All cross Hom with distinct factors vanish. Thus f^*lambda is diagonal, with canonical elliptic polarizations multiplied by the same n, and some polarization lambda_A on A'. The kernel H is maximal isotropic (H^perp=H in the polarization kernel). Its intersection with each individual embedded factor is zero. Orthogonality implies projection onto every E_i[n] is surjective, and projection omitting that factor is injective.

If a prime l divides n, take l-primary components; E_i[l^a] is a quotient of H_l, which embeds in the product of all other E_j[l^a] and the l-primary kernel of lambda_A. The latter is a subgroup of some A'[l^b]. Consequently at least one simple constituent of E_i[l] occurs in another E_j[l] or in A'[l]. All E_i[l]^ss are pairwise distinct by isogeny-invariance of semisimplification, and share no simple constituent as explained above. So each must share with A'[l]. The residual composition lemma forces rank(A'[l])=2m>=2d, contradiction.

Thus n=1, so H is contained in the polarization kernel of A' alone. Its intersection there is zero, hence H=0 and the addition isogeny is an isomorphism with product principal polarization. This is geometrically decomposable and cannot be the canonical principal polarization of a smooth geometrically connected curve of positive genus. Therefore g>=2d.

## 3. Explicit upper bound

Choose a primitive element h in K and translate the cubic Weierstrass polynomial of E by n h, with integer n avoiding the finitely many common-root equations between distinct conjugate cubics. Each finite root of each conjugate cubic is then simple and unique to that cubic; all share infinity. Over the algebraic closure the normalized d-fold fiber product of their quadratic maps to the common projective line is a connected (Z/2)^d cover, because the cubic squareclasses are independent by their distinct finite branch valuations. It has 3d+1 branch points (all individual finite roots and common infinity), inertia order 2 at each. Riemann–Hurwitz gives

2g-2 = -2*2^d + (3d+1)*2^(d-1) = 2^(d-1)(3d-3).

Thus g=1+2^(d-2)(3d-3). Finite Weil restriction of E -> P1_K gives the curve over Q: in a rational basis of K, take x rational and unknown Y in Res A1_K/Q, and equate the d coordinates of Y²=f(x). The smooth projective normalization descends by the permutation of conjugate factors. The maps to the d elliptic quotients have independent differential pullbacks (distinct characters of the deck group); together they descend to a surjection J(C)->B via Weil restriction. Therefore B is a Q-isogeny factor. This is the standard finite Weil-restriction construction, not a new claim about the upper bound.

## 4. Infinite pairwise residual separation by CRT

Given G=Gal(K/Q), choose d distinct binary words of length k=ceil(log2 d)+1 with even parity: take the index's binary digits and append its parity bit. Distinct words differ in at least two positions. Choose k distinct sufficiently large rational primes splitting completely in K, by Chebotarev. At each split p fix a base place and index all places by the elements of G, prescribe trace 0 or 1 according to the corresponding bit in its word. Such finite elliptic curves exist by Waterhouse. Choose nonsingular short models and apply CRT to their two coefficients A,B in O_K. Keep A nonzero fixed (shift by the common integer modulus if needed) and vary B by multiples of that modulus.

For each pair of conjugate E^sigma and E^tau, two distinct split primes give trace difference exactly ±1. One is different from any potential l. Therefore their residual semisimplifications cannot be isomorphic for any l. The same ordinary versus supersingular reductions prove they are not geometrically isogenous and exclude CM. All family members satisfy these conditions, j varies nontrivially, and Faltings implies infinitely many K-isogeny classes; only finitely many conjugate K-classes (at most d) can map to a given Q-isogeny class.

## 5. Explicit modularity and higher automorphic induction

If K is Galois CM and zeta5 is not in K, choose two additional large distinct rational primes p,q splitting completely in K(zeta5). At one place over p prescribe trace a=2 if p is not 1 mod25, and a=7 otherwise. Then a=2 mod5 and #E(F_p)=p+1-a has 5-adic valuation exactly one. The mod-5 Frobenius is a nontrivial unipotent (characteristic polynomial (X-1)^2; identity would force 25 rational 5-torsion points). At one place over q prescribe trace 1: its polynomial X²-X+1 has nonsquare discriminant 2 mod5. Both Frobenius elements lie in G_{K(zeta5)}. The second moves the first element's unique invariant line. The first element and its conjugate by the second generate the two opposite root subgroups after choosing their fixed lines as a basis; their powers generate every root-unit parameter since F5 is prime. Together they generate SL2(F5). Thus the restriction is absolutely irreducible and the residual image contains SL2(F5), which is decomposed generic for Galois K/Q by the argument in the proof of Caraiani–Newton Corollary 6.1.2 (citing Allen–Newton Lemma 2.3). Theorem 6.1(2) of Caraiani–Newton now proves modularity of every member of this CRT family, not only a density-one intersection.

If K/Q is solvable, choose a tower of cyclic prime-degree subextensions along a subgroup series. Arthur–Clozel cyclic automorphic induction (and Henniart's local compatibility refinements) applies successively to pi_E on GL2/K. At each step, base change back to K of the induced representation is an isobaric sum of the distinct conjugate pi_E over the corresponding subgroup. Invariance under the next cyclic action would identify sums over distinct cosets, contrary to the pairwise distinct source representations (strong multiplicity one; established via exact Frobenius differences). Thus the induced representation is cuspidal at every step. The final representation Pi=AI_{K/Q}(pi_E) is cuspidal on GL_{2d}/Q and its standard L-function is that of E over K, hence of B over Q. Its compatible system is Ind_{G_K}^{G_Q} V_l(E) by the good Euler factors, irreducible by the distinct-conjugate hypothesis. This is ordinary higher-rank GL induction, not a claim of a GSp4-paramodular spin lift in arbitrary dimension.

## 6. Explicit examples

higher-CRT.py constructs finite-field models and exact coefficient CRT families over Q(zeta8) (d=4, GL8) and Q(zeta7) (d=6, GL12). All finite trace conditions are independently point-count checked and the full local Euler polynomials recomputed by PARI in euler-check.gp. For example at p=17 for the first family the degree-eight Euler polynomial is (1+17T²)^2(1-T+17T²)^2; at p=29 for the second family the degree-twelve polynomial is (1+29T²)^3(1-T+29T²)^3.

For m=8, A and B coefficients in the powers 1,a,a²,a³, a=zeta8, are
A=(1153153189,414452520,1418822671,-246368998),
B=(1044699336,-1015408674,-608066859,259032825)+3445712201 n.
Then 8<=mu(B)<=37.

For m=7, a=zeta7, the ascending coefficient vectors are
A=(-192582563480,255109369806,-93857771582,287804324518,-150400870896,-246290604339),
B=(-38207310291,175460034173,-260357038343,68646704763,-249224026564,114209763078)+593187541171 n.
Then 12<=mu(B)<=241.

Here the letter B in the coefficient formulas denotes the Weierstrass constant, not the abelian Weil restriction. The full affine curve equations over Q are produced in curves.log by polynomial reduction in the cyclotomic basis; at n=0 branch-check.gp exactly verifies all conjugate branch cubics are already pairwise coprime, giving the indicated genera with no translation. For the general family the shift argument gives the universal upper bound.

## References

- Flynn–Testa, *Finite Weil restriction of curves*, https://doi.org/10.1007/s00605-014-0711-6, for the classical fiber-product and descent.
- Waterhouse, *Abelian varieties over finite fields*, Thm 4.1, https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf.
- Caraiani–Newton, *On the modularity of elliptic curves over imaginary quadratic fields*, Theorem 6.1 and Corollary 6.1.2, https://arxiv.org/abs/2301.10509.
- Arthur–Clozel, *Simple Algebras, Base Change, and the Advanced Theory of the Trace Formula*, Chapter 3, §6 Theorem 6.2 (prime-cyclic induction and induction by stages), https://press.princeton.edu/books/ebook/9781400882403/simple-algebras-base-change-and-the-advanced-theory-of-the-trace-0. For local compatibility refinements, Henniart, *Induction automorphe globale pour les corps de nombres*, BSMF 140 (2012), https://doi.org/10.24033/bsmf.2622.
