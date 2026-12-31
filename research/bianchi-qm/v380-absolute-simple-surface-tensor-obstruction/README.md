# Absolute-simple surface tensor branch is incompatible with controlled height and deep capture

This is an arithmetic rigidity supplement to the variable-carrier compression v376. In the ordinary toric<=2 case, the surface alternative with a full rank-four tensor congruence can be excluded if the surface remains geometrically simple. In particular the surviving geometrically simple two-dimensional case must have real multiplication defined already over K and split at the chosen coefficient p. We do not yet claim the remaining RM case occurs or is excluded here.

## 1. Effective approximate endomorphism lifting in the scalar-field case

Let B/F be an abelian variety with End_F^0 B=E, where E=Q or a number field (here only real quadratic is needed), and choose a Tate lattice T stable under O_E⊗Z_p. Given an equivariant endomorphism u of T/p^nT, take any integral matrix lift U. Let H⊂B²[p^n] be its graph and let Lambda be the corresponding overlattice of T². In coordinates it has basis image of

    Q diag(p^{-n}I,I),   Q=[[I,0],[U,I]].

Choose a return isogeny from B²/H to B² of degree at most b(B²/F). Put a=ceil(log_p b(B²/F)). The composite endomorphism of B² is a block matrix F0=[[A,B_1],[C,D]] with entries in E_p=E⊗Q_p, preserving T². The graph lattice condition gives the block congruences

    A+B_1 U = 0 mod p^n,    C+D U=0 mod p^n.

The image of the return map on Lambda is an integral lattice containing p^a T². In its displayed basis, the integral matrix G=F0 Q diag(p^{-n}I,I) has inverse with denominator at most p^a. Its last block column is (B_1,D)^t, and the last block row of p^a G^{-1} gives an integral Z_p-linear left inverse of this column multiplied by p^a.

In every local scalar-field component E_p, B_1,D are integral (because they preserve the O_E-stable free lattice there), and they cannot both lie in p^{a+1}O_{E,p}: a primitive vector of that component would then be carried to p^{a+1}T², contradicting the integral scaled left inverse. Thus in each local DVR at least one of their valuations is less than the valuation of p^{a+1}. There are f,g∈O_E⊗Z_p with

    f B_1+g D = p^{a+1},

obtained separately in each local field by dividing by the coefficient of smaller valuation. Multiplying the two graph relations by f and g now gives the actual algebra statement

    p^{a+1} U = -(f A+g C) mod p^n End(T).

The right side is an element of E_p acting integrally on T. We only require this rational endomorphism-algebra fact, not any assertion of lifting the entire endomorphism without a denominator.

If E is totally real and the chosen polarization's Rosati fixes it, the right side is self-adjoint. Assume U is exactly skew-adjoint for the rational alternating pairing and its matrix valuation is u0. Let e_lambda bound the valuation of the denominators of the inverse polarization matrix on T (the valuation of the polarization degree is a safe bound). Apply the adjoint to the congruence; it loses at most e_lambda integral digits. Subtracting shows

    2 p^{a+1} U = 0 mod p^{n−e_lambda}.

For odd p this contradicts n−e_lambda > a+1+u0. This is a direct graph argument using only the explicit return-isogeny theorem.

## 2. The rank-four tensor structure gives a skew approximate commutant

Suppose B/K is a geometrically simple surface with nonzero semistable toric rank at some place. After the bounded-degree field extension defining all geometric endomorphisms, its endomorphism division algebra acts on the nonzero toric rational character group, of dimension <=2. Its Q-dimension therefore divides two. The classical classification excludes an imaginary quadratic endomorphism algebra for a simple *complex* abelian surface (see [Zarhin, elementary proof](https://arxiv.org/abs/math/9808020)), so its geometric algebra is Q or a real quadratic field E. In either case the Rosati fixes the whole algebra. The extension defining E, if needed, has degree at most two because the Galois action on its rational end algebra is by field automorphisms.

Choose a polarization of B with degree at most b(B/K)^2 from Gaudron–Rémond Theorem 1.1 (using the square of its line-bundle degree bound to avoid normalization ambiguity). Suppose the rank-two extraction v375 has yielded rank-four free subquotient of B[p^m]. As B has dimension two, this subquotient is its entire torsion module. In the proof's standard-group decomposition the source space U is now all of T, and the rational alternating pairing becomes J_2 tensor S with S symmetric, integral after the initial choice. Diagonalize S over Z_p and divide a common scalar to obtain S=diag(1,d) with e=ord_p(d)>=0. The congruence of the full representation to rho tensor M implies

    M^t S M = S mod p^m

in this rescaled pairing, because its entries are integral after rescaling and the original source preserves the same rational form exactly. The small original polarization controls e: in the integral tensor basis the determinant of J_2⊗S_before has valuation twice the determinant valuation of S_before; dividing the common content decreases this. Hence e <= ord_p(deg polarization).

Taking determinants yields det(M)^2=1 mod p^{m−e}, and restricting to the kernel of the resulting quadratic sign character makes det(M)=1 at precision m−e. Write J_0=[[0,−1],[1,0]] and J_S=J_0 S. This matrix is exactly S-skew, integral and has a unit entry. For an invertible 2x2 M,

    M J_0 M^t = det(M) J_0.

Combined with the approximate isometry of S this shows

    M J_S M^{-1} = det(M) J_S mod p^m.

Thus U=I⊗J_S is an integral exactly skew endomorphism for the rational polarization and commutes with the Galois representation mod p^{m−e} after a field extension of degree at most two.

## 3. Transfer to a local maximal-order lattice if necessary

Pass also to the endomorphism-definition field (total degree <=4 over K). The current Tate lattice need not be O_{E,p}-stable in the real quadratic case. Choose a stable order lattice model B'/F in its isogeny class as in v376, and use a return F-isogeny B'->B of degree <= b(B/F). Identify its Tate lattice T' with its image inside T. Then

    p^c T subset T' subset T, c=ceil(log_p b(B/F)).

The pullback polarization has degree at most (deg original polarization)*b(B/F)^2, since pullback multiplies degree by the isogeny degree squared. Set U'=p^c U on T', an integral exactly skew map for the pullback polarization. Since U commutes mod p^{m−e} on T, U' does so on T' as well: the p^c factor absorbs the change of lattice. Its valuation on T' is at most 2c: otherwise applying U' to p^c T⊂T' would force the original primitive U to be divisible by p on T.

Apply the graph argument above over F to B' at n=m−e. Its height differs from h_F(B) by at most (1/2)log b(B/F) under the bounded isogeny. Consequently log b(B'^2/F), e_lambda, c and e are all bounded by a function of h_F(B) and the fixed maximum field degree, with logarithmic growth in max{2,h_F(B)}. If m is large enough that

    m−e > e_lambda+a+1+2c,

the skew approximate commutant is impossible. Here a=ceil(log_p b(B'^2/F)); all quantities are effective in the displayed data. In particular for the subcritical varying-carrier growth condition of v376 and m proportional to k, the contradiction holds eventually.

## 4. Consequence for ordinary toric-rank<=2 compression

Under v376, a geometrically simple K-simple surface B retaining a deep target must have positive toric rank. Its K-defined end algebra is Q or a quadratic subfield of the geometric end algebra. In the K-end Q case, the relative lattice comparison forces the rank-four subquotient when dimension is two. Likewise if a real quadratic K-end field E is nonsplit at p, its field-scalar comparison forces rank four. These are exactly the full tensor cases just excluded (apply the small-polarization extraction on the chosen K-isogenous source model). Therefore the only possible geometrically simple dimension-two carrier at sufficiently deep capture and controlled height has K-defined real quadratic multiplication E split at p. In that case the separate coefficient-factor rank-one extraction v374 gives a projective target congruence in one two-dimensional coefficient factor at depth proportional to k.

This exclusion uses classical endomorphism classification, small polarization, and an elementary graph return isogeny; it does not require p>b(B/K), conjectural Tate or Mumford–Tate statements, or control of the unrelated bad places. The remaining split-RM case needs its own support/occurrence argument. A geometric existence statement for arbitrary Bianchi forms remains open. Independent checks cover the graph lattice basis, left inverse valuation, skew-adjoint congruence, and bounded order-lattice transfer.
