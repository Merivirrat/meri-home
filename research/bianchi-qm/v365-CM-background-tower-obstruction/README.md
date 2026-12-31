# The full two-dimensional conjugation-stable CM background tower cannot supply a genuinely Bianchi target

This result supplements v359 and v363. It rules out a broad source of spurious geometric intersection and makes the cost of finite Artin encoding quantitative. It does not rule out higher-dimensional, non-conjugation-stable geometric representations.

## Statement

Let K be imaginary quadratic, c a complex conjugation in G_Q, and rho:G_K->GL2(Z_p) have cyclotomic determinant. Fix p>=5 and assume the explicit residual independence condition

    (P bar rho, P bar rho^c)(G_K) contains PSL2(F_p) x PSL2(F_p).

Let F be the compositum inside Qbar of all CM fields, D=G_F. For each two-dimensional continuous representation r_i over a finite extension of Q_q (q may depend on i) defined over a totally real or CM number field, suppose its projective kernel on D is c-stable. This holds for an actual projective conjugation isomorphism, in particular for a conjugate-self-dual representation of dimension two, since the contragredient in dimension two differs from the original by a character. It holds by descent for totally real domains. Include in Omega the complete projective or linear torsion towers of any such sources over F, all their conjugates, and a normal prosolvable extension if desired. These may be arbitrary in coefficient field, layer, number and conductor. Then

    P bar rho(G_Omega) = PSL2(F_p),
    P rho(G_Omega) = PSL2(Z_p).

The second equality denotes the image of SL2(Z_p) in PGL2(Z_p). In particular the entire target projective tower remains nontrivial over Omega. If Omega is taken normal over K, and L_n=K(P rho mod p^n), then for any actual abelian variety A/K

    L_n subset Omega K(A[p^infty])  =>  L_n subset K(A[p^infty]).

Thus the entire background tower does not supplement a missing nonabelian target field.

## Residual independence survives the CM compositum

F/Q is normal and c is central in Gal(F/Q). For example each CM field's Galois closure is CM: complex conjugation on every conjugate agrees with its unique CM involution, so commutes with every permutation of the conjugate fields. The compositum inherits the property. Every root of unity belongs to F, and G_F is contained in the Galois group of every real or CM field: a totally real field embeds in its own CM extension by adjoining i.

For g in G_K, cgc^{-1}g^{-1} belongs to D. On the two projective coordinates, if g maps to (a,b), its commutator maps to (ba^{-1},ab^{-1}). The hypothesis therefore gives all pairs (x,x^{-1}) with x in PSL2(F_p). These generate the full product: comparing (x,x^{-1})(y,y^{-1}) with (xy,(xy)^{-1}) gives a commutator in the second factor, and the simple group is perfect. Then the first factor follows too. The determinant is trivial on D, so the image is exactly

    (P bar rho, P bar rho^c)(D) = PSL2(F_p)^2.

The two coordinate kernels on D are distinct and c interchanges them.

## Each source has at most one kernel for a nonabelian simple quotient

Take a stable lattice for r_i over its finite local coefficient field. Its projective compact image H has a normal pro-q subgroup (the image of the principal congruence kernel), with finite quotient contained in PGL2 of the finite residue field. A finite quotient isomorphic to a nonabelian simple group kills the pro-q subgroup, as well as the scalar subgroup of a linear image, if using the linear tower. Dickson's subgroup theorem over a finite field of prime-power order gives the following only nonsolvable possibilities for a nonabelian simple quotient: A5 or PSL2 of a subfield. The exceptional A4 and S4 are solvable, as are the Borel-type or dihedral groups; PGL2 of odd characteristic has no nonabelian simple quotient because its only proper nontrivial normal subgroup is its index-two socle. In even characteristic PSL2=PGL2. Thus whenever a projective compact image has a nonabelian simple quotient, the kernel of such a quotient is unique for that target group.

This uniqueness, not invariance of an arbitrarily chosen integral lattice under c, matters. The hypothesis says c induces a continuous automorphism of H; the unique simple-quotient kernel is characteristic, so its pullback to D is c-stable. In particular no r_i tower can cut out the first coordinate kernel of P bar rho|D. For conjugates of r_i the same holds: since c is central modulo D and the kernel is normal in D, the conjugated kernel is again c-stable. This argument works equally for residue fields F_{q^a}, not just prime fields.

For the classification see [Faber, Finite p-irregular subgroups of PGL2(k)](https://arxiv.org/abs/1112.1999); the finite-field case already suffices.

## Compositum argument

If a finite list of source towers together killed the first target coordinate on D, their combined kernel N_1 intersect ... intersect N_j would be contained in that coordinate kernel. But each normal N_i maps onto the simple group PSL2(F_p), as proved above, and their intersection maps onto it too by the commutator argument of v363. For an infinite family compactness reduces any finite target quotient to a finite subcollection. Hence P bar rho(G_Omega) remains all PSL2. Adding a normal prosolvable extension cannot remove this quotient, since a nonabelian simple group is not a quotient of a prosolvable group.

To lift to p-adic precision, let H be the closed image in SL2(Z_p), taking the actual rho over G_Omega since cyclotomic determinant is now trivial. Its residual projective image is full, hence its residual SL2 image is full: any subgroup mapping onto PSL2 either is SL2 or has index two, impossible since SL2 is perfect for p>=5. For a lift g of the standard nontrivial upper unipotent U=I+N, write g=U+pX mod p². The mod-p sum of U^i X U^{p-1-i} over i from 0 to p−1 vanishes, being polynomial in i of degree at most two. Thus g^p=I+pN mod p². Conjugating by the full residual image spans the full trace-zero Lie space at the first congruence layer; p-th powers propagate this to each next layer. Closedness yields SL2(Z_p). This gives the claimed projective equality.

For the supplementary assertion let N=G_Omega, M=ker(T_pA). They are normal in G_K and [N,M] lies in N intersect M, killed by P rho mod p^n under the containment hypothesis. Thus the image of M centralizes PSL2(Z/p^n). That centralizer in PGL2(Z/p^n) is trivial: an element commuting projectively with upper and lower primitive unipotents commutes linearly by comparing the invertible traces 2, then is scalar by the two matrix equations. Hence P rho(M)=1 mod p^n, proving the strengthened containment.

## Sharp order of magnitude for Artin encoding

If the restriction of V_p(A) to G_Omega has finite image, and L_n is contained in Omega K(A[p^infty]), then this finite image has quotient PSL2(Z/p^n) and thus an element whose order is divisible by p^n. Its finite-order rational p-adic matrix is diagonalizable in characteristic zero; some eigenvalue has order divisible by p^n, so the degree of its minimal polynomial is at least [Q_p(zeta_{p^n}):Q_p]=(p−1)p^{n−1}. Therefore

    2 dim(A) >= (p−1)p^{n−1}.

This applies to finite Artin twists and finite Weil restrictions of background carriers whenever the resulting representation is trivial over a finite extension of Omega; it does not assert finite image for arbitrary higher-dimensional constructions. For a Steinberg target with primitive order-p^n inertia at v, the same bound follows solely from finite local inertia on any potentially good carrier at v, without the CM background hypothesis.

The order of magnitude is achievable using artificial finite encoding. Let F_n be a projective-line point stabilizer field of the projective target mod p^n. Since PSL2(Z/p^n) acts transitively on P¹(Z/p^n), and the projective action on it is faithful, [F_n:K]=p^{n−1}(p+1), with normal closure L_n. For any fixed elliptic curve E/K, the Weil restriction Res_{F_n/K}(E_{F_n}) has this dimension and contains L_n in its p^n-torsion field: Galois permutes the nonzero rank-two summands, and being trivial on the full torsion module forces the permutation trivial. Choosing E with CM over Q gives a finite encoder rather than a substantive non-CM geometric occurrence. Thus exponential growth is inherent in finite coding, not merely a defect of using the full splitting field in an earlier example.

All conclusions are conditional on the displayed residual independence, not on any unproved Galois-realization conjecture. A genuinely high-dimensional unitary representation can exchange two rank-two constituents under c; these are precisely not covered by the uniqueness argument. The theorem provides a rigorous obstruction to assembling the target out of the specified two-dimensional sources, but not a resolution of the general generalized Eichler–Shimura problem.
