# v151 — A rational-seed descent for full-S4 QM14 inverse curves

30 December 2026. This is an unconditional rationality reduction for a family of genus-seven inverse curves, obtained from the elliptic residual quotient itself. Unlike the particular D212 proof in v149, it does **not** need the two untwisted Prym ranks to vanish. It applies to the known D1187 control and reduces its genus-seven inverse to a curve over Q with Jacobian rank at most five. The exact rational points for D1187 are not determined in this note.

## 1. Setup and the ordered residual cubic

Fix genuine rational j0 != 0 with t0=-j0² in the nonspecial locus, for which the quartic

    P0(X)=X⁴+2X³+2X²+t0

has splitting group S4 over Q. Let R0=Q(alpha) be the quartic field it defines, K the (imaginary) quadratic discriminant field, L the S3 splitting field of its cubic resolvent, and F=Q(d) a cubic subfield of L. As in v146, choose d a root of

    d³+d²-(4t0+1)d-1=0.

The full level-two inverse over K is the base change of the inverse equations

    r in R0,  e1(r)=-2, e2(r)=2, e3(r)=0, t=e4(r), h²=-t

over Q, after replacing R0 by R0⊗K. Here e_i are the elementary symmetric functions of the four conjugates. Write C_Q for the smooth projective normalization of this genus-seven inverse over Q, and C_K for its base change. We will work on the nonspecial affine locus, excluding the four branch values and infinity. The rational seed is r=alpha,h=j0 (and its negative sign).

For any nonspecial point over K the variable cubic resolvent has squared pair sums Z in L, with

    Z³+Z²-(4t+1)Z-1=0,
    s=2h/(Z+1),  t=-h²,
    s²=(1-Z)/Z.

It follows that the three conjugates of s satisfy

    P_h(S)=S³-2h S²+2S-2h.

This makes the genus-one residual quotient explicit over Q: let D_Q be the smooth normalization of the ordered-root twist with s in F and characteristic polynomial P_h, i.e.

    Tr_F(s)=Norm_F(s)=2h,  e2_F(s)=2.

Over a field containing the cubic splitting field, these are the ordered roots of P_h. The map C_Q → D_Q is the residual A4/V4 quotient of v146 after base change to K and descends by the displayed formulas. In the split ordered-root model D0, choosing the first root s gives

    h=s(s²+2)/(2(s²+1)),
    y²=−4s⁴−11s²−8.

Indeed the sum of the other two roots is s/(1+s²), their product (s²+2)/(s²+1), and their discriminant is the displayed quartic divided by (1+s²)². The cubic discriminant is

    disc(P_h)=-4(16h⁴-13h²+8).

The ordered-root cover D0→P1_h has group S3, four simple transposition branch values, and no other branch (the degree count by Riemann–Hurwitz gives genus one, also evident from the quartic). A3 acts freely, and hence by translations; a transposition has a fixed point and its linear action on the Jacobian is -1. Twisting the ordered roots by the three embeddings of F therefore twists the Jacobian by the sign character of S3, exactly the quadratic character of K/Q.

The Jacobian of D0 is the conductor-14 elliptic curve

    E0: [a1,a2,a3,a4,a6] = [1,0,1,-11,12].

This follows from the binary quartic invariants I=505,J=-22682, giving the minimal model as in v146. Its rational rank is zero and its rational group is cyclic of order six, checked by exact rational rank/torsion computations in base_curve.gp. Thus Jac(D_Q)=E0^Delta, Delta the negative squarefree integer defining K. The seed h=j0,s=2j0/(d+1) in F gives a rational point on D_Q; use it as the origin. This is a crucial rational-seed hypothesis, not an assertion that every abstract S3 residual twist has a rational point.

## 2. A uniform real-sign obstruction to the anti-invariant 2-torsion coset

We now prove

    D_Q(K) = D_Q(Q) + T_3,

where T_3 is the cyclic deck-translation subgroup of order three. In particular the invariant quotient coordinate h of every K-point lies in Q.

To see this, identify D_Q with its Jacobian E=E0^Delta using the rational seed. Write c for the nonidentity K-automorphism. Since E is a quadratic twist, the group of anti-invariant points P^c=-P is isomorphic to E0(Q)=C6. For any P∈E(K), the difference P^c-P is anti-invariant. Its order-three part can be removed by adding an anti-invariant 3-torsion point: multiplication by 2 on C3 is invertible. The unique anti-invariant subgroup of order three is exactly the deck subgroup, because the norm residual twist is by S3 whose conjugation action inverts the C3 deck translations (and E0(Q)[3]=C3). It suffices to rule out P^c-P=T, the rational nonzero 2-torsion.

Complete the square in E0, shift its rational 2-torsion x=7/4 to 0, and scale x by 4 and y by 8. The result is

    E0: y²=x(x²+22x-7),
    E : y²=x(x²+22 Delta x-7 Delta²).

E has no other 2-torsion over the imaginary quadratic K, since the discriminant of its quadratic factor is 512 Delta² and sqrt(2) is not in K. The 2-isogenous companion is

    E1: Y²=X(X²-44 Delta X+512 Delta²).

The discriminant of its quadratic factor is -112 Delta², strictly negative; consequently every finite real E1-point satisfies X>=0.

Suppose P^c=P+T. It cannot be the origin or a point of order two. The translation formula on E gives

    x(P+T)=b/x(P),   y(P+T)=-b y(P)/x(P)²,
    b=-7 Delta².

Thus beta=y(P)/x(P) changes sign under c. Since K is imaginary, beta is nonzero purely imaginary and beta² is a negative rational number. But the 2-isogeny phi:E→E1 has X(phi(P))=(y(P)/x(P))², and phi(P) is rational because its c-conjugate differs only by the kernel point T. This contradicts the real sign constraint X>=0. Hence only the order-three component occurs. Removing it gives a rational point, proving the assertion and therefore h∈Q as h is deck invariant.

No analytic-rank conjecture, BSD, height theorem, or assumption on the Pryms is used. In particular this argument works for any imaginary quadratic discriminant field K of such a rationally seeded S4 residual twist.

## 3. Descent of the actual quartic generator and of the inverse Pryms

For a nonspecial C_K(K) point we just proved h∈Q and t∈Q. In the S4 splitting field of the seed quartic choose the transposition c in the S3 stabilizer of its chosen root. It fixes R0 and restricts to the nontrivial automorphism of K, hence acts on R=R0K. Since r has rational characteristic polynomial, r^c is another root in R of the same polynomial. This polynomial is irreducible over K for the compatible full A4 field (the generator criterion on the nonspecial inverse). The point stabilizer C3 is self-normalizing in A4, so Aut_K(R)=1. It follows r^c=r and r∈R0. Thus every nonspecial K-point is in fact a Q-point of C_Q, not only a point with rational parameter. In the v146 inverse equations every nonspecial r generates R: if two conjugates coincide the discriminant vanishes, which is excluded.

The rational descent also makes the two Prym factors explicit over Q. Over F the chosen pair sum squared is Z, the marked s as above, and the quadratic deck coordinate R_i has

    R_i²=d(1+s²).

One can take R_i as the seed pair sum divided by the variable pair sum: both pair sums change sign under interchanging the two pairs, so their ratio descends to F on the chosen intermediate quotient. In the ordered-root cubic y is a scaled difference of the other two roots; the nontrivial sign element over F interchanges these, hence y/sqrt(Delta) descends. Its square is -(4s⁴+11s²+8)/Delta. The genus-two character quotient therefore has squareclass Delta d,

    W²= -Delta d (1+s²)(4s⁴+11s²+8)

after multiplication by the square Delta². The even sextic maps to the same two elliptic curves as v146 with d replaced by Delta d. Conjugate quotient maps descend by Weil restriction. The decomposition by the three nontrivial V4 characters, together with the residual genus-one quotient, has the same direct-sum tangent-space argument as v146, giving the rational isogeny

    Jac(C_Q) ~_Q E0^Delta × Res_{F/Q}(E_A^(Delta d) × E_B^(Delta d)).

This assertion does not require the corresponding untwisted factors over F to have rank zero. For points, the same sign conclusion is particularly elementary: at the real embedding of F, d>0 for t0<0, 1+s²>0 and 4s⁴+11s²+8>0. The R_i-coordinate square root in L is therefore in F, whereas the y-coordinate is purely anti-invariant over F; their product yields the indicated quadratic twist. We include this check independently of the abstract Prym descent.

## 4. Consequence for D1187

For t0=-9, K=Q(sqrt(-1187)), F defined by d³+d²+35d-1=0, the seed checks and exact S4 group are in base_curve.gp/log and the previous v146 arithmetic certificate. The residue cubic untwisted Pryms need not have rank zero. Nevertheless all nonspecial C_K(K)-points are Q-rational by §§1–3. The omitted marked fibers have no K-points, for the same reasons as the D212 control: t=0 requires sqrt(-8), infinity requires sqrt(-16), and the two quadratic branch values require sqrt(-7), none in this K.

The rank of E0^(-1187) over Q is exactly one (equal rigorous ellrank bounds). v146's two exact isogeny Selmer bounds for E_A^(-1187d) and E_B^(-1187d) are both at most two. Thus

    rank Jac(C_Q)(Q) <= 1+2+2=5 < 7.

So ordinary rank-deficient Chabauty over Q is available in principle, even if rank of Jac(C_K)(K) reaches seven, and the arithmetic problem is reduced to the two quadratic-twist factors over a cubic field. This is a qualitative improvement from the former genus-seven threshold. We do not claim a complete rational-point computation for this control yet.

An independent bounded exact search of j=(a+b sqrt(-1187))/c, 0<=a,b<=300, 1<=c<=30, primitive triples modulo the harmless sign/conjugation symmetry, checked 2,258,847 values and found only j=3 satisfying the second marked square condition. The square test used the norm and real/anti-real squares of the numerator. This is **only a finite search**, not the proof of the rationality reduction or a global enumeration. It can be replayed using search_marked.py.

The rational-seed descent is an advance relative to v149, with a general criterion from the rank-zero residual Jacobian rather than the ranks of each Prym. Worldwide priority is unverified; the proof uses classical elliptic isogeny and Galois descent. The v146 explicit full level geometry remains a prerequisite. The v150 conditional algorithm is completely separate; the present reduction uses no new unverified theorems.

Independent audit: the S3 ordered-cubic twist, translation/2-isogeny real-sign obstruction, the nonspecial generator uniqueness, rational pair-sum quotient maps and rational Prym decomposition were separately reviewed; the base elliptic, quartic/cubic seeds, and algebraic identities were replayed exactly.
