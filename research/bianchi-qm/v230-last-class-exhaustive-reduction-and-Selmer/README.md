# v230 — exhaustive reduction of the final minimum-genus case; two rational-point branches eliminated

The 192-class genuine spin catalogue has one remaining undecided class, D31 5050.10-c. Previously, v228 reduced a chosen 3-gluing family to four degree-nine hyperelliptic rational-point equations. This note proves that the reduction is **exhaustive over all possible Q-genus-three Jacobians having the target Weil restriction as an isogeny factor**, and eliminates two of the four curves entirely by exact 2-descent and torsion arguments. The other two curves have Jacobian rank at most one; they remain open. We do not claim this final class is decided.

## 1. Complete K-isogeny graph by an independent prime-isogeny sieve

Write K=Q(a), a²-a+8=0. Let E be the strict Bianchi model
A=81648a-2083104, B=-70462224a+1134930960.
Its ideal conductor has HNF [1010,315;0,5], norm 5050=2*5²*101.

We show that the only possible prime degree of rational isogeny anywhere in its K-isogeny class is 3. For a prime l>=17 outside bad and ramified primes, a K-rational l-isogeny implies a residual character lambda. The character mu=lambda^12 has inertia exponents 0 or 12 over l because the curve has good reduction and l is unramified (Banwait–Derickx Prop. 3.1), and the signature/principal ideal formula Prop. 3.4 holds. Thus for an inert good rational probe p!=l, (p) is a prime ideal with norm p² and
mu(Frob_(p))=p^s mod l, s in {0,12,24}.
Equivalently the sum U12 of the twelfth powers of the two residue Frobenius eigenvalues is congruent to 1+p^24 or 2p^12. Define U0=2,U1=t, U_j=t U_(j-1)-p² U_(j-2), and B_p=(U12-1-p^24)(U12-2p^12). Any such l divides B_p. The two inert good primes p=11,13 have exact traces -4 and 14, and gcd(B11,B13)=20970341683200=2^12*3^8*5²*7^4*13.

Hence only small primes 2,3,5,7,11,13 or conductor/ramified primes 31,101 require checking. At the good split 2-prime HNF [2,0;0,1], trace 0 and norm 2 give nonsquare Frobenius discriminants modulo 5,7,13,31,101 (2,6,5,23,93). At good split 7-prime HNF [7,4;0,1], trace -1 gives nonsquare discriminant 6 mod11. These exact checks exclude reducibility and thus all these prime degrees. The 2-division polynomial has no K-root. Because residual semisimplifications and conductor are isogeny-invariant, the exclusions persist on all vertices. A prime-order isogeny graph generates the isogeny class: factor a nontrivial kernel into primary parts, then peel off rational cyclic prime-order subgroups or multiplication-by-prime factors (if entire prime torsion is contained). Thus only 3-primary cyclic isogenies can give other models.

Both degree-three vertices were computed in v223 using the exact rational root and Vélu formula. Each has a single rational order-three subgroup; the only edge back from the other is the dual isogeny. Therefore each has no rational cyclic9 kernel and the whole K-isogeny class has precisely two vertices up to K-isomorphism. Independently GP ellisomat(E,0,1) also returns precisely these two, matrix [1,3;3,1]. isogeny-sieve.gp, complete-isogeny.gp contain all verifications.

## 2. Every genus-three Jacobian factor realization forces exactly 3-gluing

Suppose a smooth Q-genus-three curve has Jacobian J isogenous to Res E x F for an elliptic F/Q. As in v224 the three unique embedded geometric elliptic factors in J_K are E1, E2=E1^c, F1 (the last defined over Q), pairwise geometrically nonisogenous. Addition f:E1 x E2 x F1->J_K pulls principal polarization back to diag(n,n,m). Its kernel H is maximal isotropic in the product polarization kernel, intersects each individual coordinate factor trivially and projects surjectively onto each coordinate (orthogonality argument in v224). Every prime dividing n gives a residual congruence of the two conjugate 2-dimensional semisimplified representations; the trace sieve v224 leaves only 3. If a prime divides m but not n its primary kernel sits entirely inside F1, impossible. Since n=1 forces the decomposable case, n=3^a,m=3^b with a,b>=1.

We also have actual nonsplit module nonisomorphism E1[3] not isomorphic to E2[3], for each possible vertex. They have the same unique rational line character (quadratic d0 over Q), and their extensions have Kummer classes of delta and delta^c as in v227/v228. An isomorphism must preserve the unique line, hence the two classes agree up to nonzero scalar in F3, i.e. delta^c/delta or delta^c*delta a cube. Both tests return no roots at both vertices (noniso3.gp).

Let H12 be H intersect the first two factors, H1F and H2F similarly. Surjectivity of projection to the omitted factor gives |H12|=3^(2a-b), |H1F|=|H2F|=3^b. Each of these subgroups injects into its two factors because H intersects singletons trivially. If H12 projection had rank two, its full order-three torsion would identify E1[3] and E2[3] as G_K modules, impossible. Hence H12 is cyclic of order at most 3 since neither vertex admits cyclic9. Thus b>=2a-1.

If a>=2, then b>=2a-1>a. A subgroup of E1[3^a] of size 3^b is necessarily rank two, so H1F identifies full E1[3] with full F1[3]; similarly E2[3] with F1[3], contradiction. If a=1,b=2 the same conclusion follows (both full groups inject and order3 torsion matches). Since b<=2a by |H12|, we obtain necessarily a=b=1.

Now H12, H1F, H2F are each one-dimensional graphs of stable lines. By isotropy of H, the projections of H1F and H2F into F1[3] are orthogonal lines, hence the same line; conjugation stabilizes that line, so it is rational over Q. Its quadratic character is an extension of the common E1 line character from K to Q. These extensions differ by the character of K/Q. Twisting the whole ppav by that character if necessary makes F1's line character equal to the extension from positive rational d0; the Weil restriction is Q-isomorphic to its twist by this character (over K sign change on the second factor realizes the twisting cocycle). Thus both possible twists are covered by testing squareclass 1 or -31 of the Serre value.

In compatible symplectic bases e_i,f_i, take e2=c e1 and f2=-c f1; e3 real, f3 anti-real after the above possible twist, shifting f3 by e3 to arrange the latter. The intersection of H with the three lines is a plane with equation a1 p1+a2 p2+a3 p3=0, all coefficients nonzero (otherwise it meets a singleton). Since it is c-stable and e3 is fixed, a1=a2; simultaneous sign choices normalize all three to one. Isotropy forces the quotient H modulo this plane to be generated by f1+f2+f3+sum b_i e_i. Conjugation stability implies 2 sum b_i=0 mod3; hence the extra line vector belongs to the plane and H is exactly the canonical Lagrangian of v227/v228. Under G_K its stability is exactly cancellation of the three normalized Kummer cocycles. As in v227, the sum of classes suffices because a coboundary is c-invariant while the sum is anti-invariant.

Untwisting F1's rational 3-line character gives a rational-order-three point and Tate normal coefficients over Q. Its Kummer parameter must be delta0 (inverse norm of the E line class) modulo cubes, by the canonical H condition; Q*/Q*³ injects into K*/K*³ by norm since [K:Q]=2. Scaling the Tate coordinates by the rational cube-root adjustment therefore gives a1=u in Q, a3=(u³-delta0)/27, exactly the families of v228. This also covers both vertex choices by section 1. Thus **there is now an equivalence**: a genus-three realization exists if and only if one of the four rational Serre double-cover curves from v228 has an affine rational point at a nonsingular parameter. At a zero Serre value the ppav would be hyperelliptic and also a Jacobian, but neither irreducible degree-nine polynomial has rational roots, nor is either delta0 a rational cube. The invariant line and twisting cases above exhaust all gluing degrees, not just the chosen degree-three experiment.

## 3. Two of the four rational-point branches eliminated

The four curves, squarefree genus-four degree-nine models, are:
- original vertex C_-: y²=-5 P9(u) and C_+: y²=155 P9(u);
- dual vertex C'_-: y²=-3131 P9'(u) and C'_+: y²=101 P9'(u).
P9, P9' are the exact polynomials from v228; copies in data.gp and data-dual.gp.

### Exact two-descent upper bounds

Both degree-nine fields reduce to
R=y^9-y^8-4y^7-9y^6+16y^5+5y^4-193y^3+250y²-40y-50,
class number 1 certified by bnfcertify, signature (3,3). The two polynomials are irreducible, so J(Q)[2]=0. Use the monic odd-degree model F(t)=AA^8 D P9(t/AA), AA=leading coefficient of D P9, and the analogous dual model for P9'. Let theta be the appropriate exact root of the monic F in that field.

The standard odd-degree Jacobian descent injects J(Q)/2J(Q) into the norm-squareclass kernel of the etale algebra via the x-theta map. Restrict to classes of even valuations outside S={2,3,5,7,31,101}; these are exactly the primes of the monic-model discriminants. The certified class-number-one field gives a basis of 23 such squareclasses: -1, fundamental units, generators of primes above S. Norm-square and the real place conditions reduce to dimension 15; because the monic odd-degree model has three real roots, the smallest-root sign coordinate of a Kummer image is positive (real local image of dimension one, sorted sign span (0,1,1)) and the norm sign is positive.

At each p in S, exact local Kummer subspaces are constructed by actual local torsion classes and local curve points, including over quadratic p-adic extensions and taking norms. The dimension of J(Q_p)/2J(Q_p) is r_p-1 for odd p, r_p-1+4 for p=2, where r_p is the number of irreducible local factors. The witness ranks, in S order, are 5,1,5,2,1,1, hence full. Squareclass coordinates consist of valuation parity and unit cosets modulo p for odd residue characteristic, modulo prime ideal^(2e+1) at 2 (squares contain the deeper units). Factor approximations mod p^1000 (original) and p^2500 (dual) are used only to evaluate the torsion class with a certified precision gap: for a factor h and complementary g, the torsion class is (-1)^deg(h) h(theta) outside its components and (-1)^(deg(h)-1) g(theta) inside; evaluate h,g, check one high valuation and the other strictly separated by >10e. The formula follows by the derivative at a Weierstrass point and reciprocal equivalence in squareclasses. For an extension point the norm of t-theta is computed by its exact characteristic polynomial; square root existence is certified in the p-adic extension. Details of all local point witnesses, valuations and matrices in selmer.gp and selmer-dual.gp.

The independently replayed sequence of global dimension bounds starting from 15 is
- -5 P9: 15 ->9->8->3->1->1->1,
- 155 P9: 15 ->9->8->3->1->0->0,
- -3131 P9': 15 ->9->8->3->1->1->1,
- 101 P9': 15 ->9->8->3->1->0->0.

Thus both positive twists have rank zero, the two raw branches rank at most one. No assumption about finiteness of Sha is needed for these **upper bounds**.

### Torsion eliminates both rank-zero branches

For C_+ the exact good reduction group orders at 11,13,17,37 are 15120,21216,106704,2288988. Their prime-to-residue-characteristic bounds give torsion dividing 12, with no rational 2-torsion hence order at most 3. A finite rational point P would make 3[P-infinity]=0, impossible: L(3 infinity) is spanned by 1,x, and there is no function of exact pole order 3 at the rational Weierstrass infinity (pole orders 2,9).

For C'_+ the corresponding orders are 12096,26208,95472,1584684; the odd part of the torsion bound divides 9. If 9[P-infinity]=0 for a finite rational point (x=u), the function of pole order exactly 9 must be of the form y-g(x), deg g<=4, up to scaling since L(9 infinity)=span{1,x,...,x⁴,y}. Thus f(x)-g(x)²=A(x-u)^9 where f=101 P9', A=LC(f). Put H_u=f-A(x-u)^9. Its x^8 coefficient h8=9329766948641601562500(12625u-2883). For h8 not zero, recursively match coefficients of H_u/h8 with the square of a monic quartic; the four residual numerator polynomials in u have degrees 16,14,12,8 and exact gcd 1, so no solution even over an algebraic closure. At h8=0 the remaining polynomial has degree 7, again not a square. The exact elimination is order-nine.py. Thus neither rank-zero branch has any finite rational point: C_+(Q)=C'_+(Q)={infinity}.

### Additional local information on both raw branches

The original raw rank<=1 branch has exactly one possible nontrivial global Selmer generator (the exact vector and number field element in selmer.log). At the good prime 19, enumerate all finite residue disks of the monic model and their point Kummer images, using the local factor formula at its simple branch if necessary; at nonintegral t, an odd monic polynomial can be square only if t is a local square and then t-theta is a square in every component, so those points have trivial class. The nontrivial global class has local vector [0,0,0,0,0,1,0,1,0,0], not attained by a finite point residue. The only integral residue attaining the trivial class is t=16 mod19 (two y signs); together with infinity these are the only possible rational-point disks at 19. The dual raw rank<=1 branch has no affine residue in either global class at p=19 and p=41; its corresponding nontrivial local generators are [0,1,0,1,0,1,0,1,0,0] at 19 and [0,0,0,1,0,1,0,1,0,1,0,0] at 41, both nonzero. Thus every rational point on the dual raw branch must reduce to the unique infinity disk at both primes, and any point difference on either raw branch has trivial image in J(Q)/2J(Q). These exact local restrictions (curve-local-dual.gp) narrow the rational-point problems but do not solve them without further Chabauty/Mordell–Weil input.

### Effective upper bound on the number of rational points remaining

Even without a known rank-one generator, Coleman/Strassmann yields a useful bound. At the good prime 19, rank at most one implies that the annihilator of the rational Mordell–Weil group in the space of regular differentials has Q_19-dimension at least three. Its saturated intersection with the integral differential lattice reduces to a subspace of dimension at least three. At a non-Weierstrass residue point, the four hyperelliptic differentials can have leading orders 0,1,2,3 in an adapted basis, so in this annihilator subspace one differential has reduction order n<=1. At infinity the possible orders are 0,2,4,6, so one has n<=2. If the disk contains a rational point, integrate from such a point; the Coleman integral of an annihilating differential vanishes at every rational point of the disk. Its integral power series, using parameter z=19T, has coefficient of T^(n+1) of valuation n+1 (since the differential coefficient is a unit and n+1<19); every term of higher degree m+1 has valuation at least m+1-v_19(m+1)>n+1. Thus Strassmann bounds the number by n+1 in that disk. This is the usual small-prime Coleman estimate, here with 19>2g and explicitly controlled vanishing orders.

For the original raw curve only the infinity disk and the two disks above t=16 (F(16)=9 mod19, nonbranch) survive. The differential evaluation hyperplane at infinity and at the nonbranch x-coordinate are distinct; the dimension-three reduction of the annihilator cannot be contained in both. If all its forms vanish at infinity the other two disks each have n=0, hence at most 3+1+1=5 rational points. If all vanish at t=16, infinity has n=0 and the two nonbranch disks n<=1, hence at most 1+2+2=5. Otherwise at most three. Thus the original raw curve has at most five Q-points including infinity, i.e. at most two affine conjugate pairs.

The dual raw curve has only the infinity residue disk, so has at most three Q-points including infinity, at most one affine conjugate pair. In total the exhaustive final question has at most three rational u parameters across the two raw Serre curves. No actual affine point is known; these upper bounds do not imply nonexistence.

The two raw genus-four curves remain. In particular this note **does not claim the 192nd minimum genus is determined**. The exhaustive gluing reduction and exclusion of two branches, rank bounds and finite point-count upper bounds are precise advances toward it.

## Primary references

- Banwait–Derickx, *Explicit isogenies of prime degree over number fields*, Propositions 3.1 and 3.4, https://arxiv.org/abs/2203.06009.
- M. Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, Acta Arith. 98 (2001), pp. 245–277, https://www.impan.pl/shop/en/publication/transaction/download/product/83397.
- Lachaud–Ritzenthaler–Zykin Theorem 4.2.1, https://arxiv.org/abs/0802.4017; exact Serre polynomials and integral evaluation in v228.
