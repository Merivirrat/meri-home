# v154 — Explicit geometry and twisted base-change modularity for two rational-seed QM14 controls

30 December 2026. v153 completely solved the two residual inverse curves at j14=±2/3 and ±2/5. We now go from the marked parameters to actual smooth genus-two curves over their quadratic fields, verify their quaternionic endomorphisms and complete level-two fields, and deduce **automorphy over those fields** using the classical Ribet–Pyle building-block theorem and cyclic base change. These are two explicit quaternionic surfaces with rational weight-two Bianchi Hecke systems, but not newly identified named Bianchi eigensystem realizations and not genuine (in the non-base-change-twist sense). This distinction is essential: we construct from the rational seed, not from an arbitrary automorphic input. No global priority claim or universal reverse Eichler–Shimura assertion.

## 1. The two actual curves

Use the marked model and parameter of [Lin–Yang, Eq. (17), Example 30](https://arxiv.org/abs/1807.00466), with j14=X/4 on the González–Rotger full Shimura curve. For j=−2/3, the field is K=Q(w), w²=−109; for j=2/5, K=Q(w), w²=−989. Both signs of the j value are allowed by the v153 inverse. These choices give the smaller models from our construction (not claimed minimized).

Write F(x)=sum_{i=0}^6 (a_i+b_i w)x^i. The ascending coefficient pairs for the two sextics are:

| i | D109 (a_i,b_i) | D989 (a_i,b_i) |
|---:|---|---|
|0|(6601996184,−1520088296)|(−6556343472,−1088017952)|
|1|(16451225616,−1870559904)|(20877924312,−853526688)|
|2|(31111425660,383495460)|(15338716470,−28163730)|
|3|(5023587520,1568183120)|(3843222390,107523640)|
|4|(−4235256690,299830110)|(−114287355,32624445)|
|5|(−625160004,−51831624)|(−117785178,3080322)|
|6|(26351339,−4068491)|(−11629737,−290817)|

Our curves are y²=F(x). The exact construction in mestre.gp adapts the rational Mestre conic isometry and cubic formulas of v63. Lin–Yang's absolute invariants give normalized Mestre conic matrix L. Its rational isometry to a scalar multiple of diag(1,14,3D) is verified by exact matrix multiplication (findnorm via qfsolve). We independently found particularly small conic witnesses by searching rational norm equations x²+14y²=3 over the marked K. In D109 write (x,y)=((-49-4w)/25,(-14+w)/25); in D989 take ((189+4w)/(-125),(54-w)/(-125)). These solve the norm equation exactly. The associated homogeneous witness on diag(1,14,3D) may be taken as (x,y,1/w). Parameterize the conic by the pencil through it and substitute in the exact Mestre cubic. Nonzero discriminants are checked directly.

The independent transvectant program verify-invariants.js computes the absolute Igusa invariants from the actual sextics and verifies all three against Lin–Yang Eq. (17), as well as nondegeneracy of I2, I10 and the covariant determinant. It does not merely check the Mestre formulas against themselves.

## 2. Full quaternionic action over the claimed field, not only geometrically

González–Rotger's full X14 has marked coordinates sqrt(-t) and sqrt(-(16t²+13t+8)) in K, with t=-j². For our parameters the second square is respectively -109·(2/9)² and -989·(2/25)², so the full marking is defined over K. Lin–Yang Example 30 supplies the compatible principal polarization on the quotient, with Rosati defined by a quaternion μ with μ²=-14. The geometric pp Jacobians recovered from the invariants are on this component.

The quaternion algebra B14 ramifies at 2 and 7. Both quadratic fields have 2 ramified and 7 inert, verified by the exact Kronecker symbols in support.gp; hence B14 splits over K.

Non-CM is certified by independent good-reduction point counts. Here a is the trace of the quadratic factor of the actual degree-four Frobenius polynomial. At split good primes, counts on F_p and F_(p²) verify that the Frobenius polynomial is (X²-aX+p)². Examples:

* D109: p=11, a=1, ordinary elliptic field Q(sqrt(-43)); p=19, a=5, ordinary field Q(sqrt(-51)).
* D989: p=11, a=-3, ordinary field Q(sqrt(-35)); p=13, a=1, ordinary field Q(sqrt(-51)).

All these reductions are smooth for the displayed sextic. The Frobenius-square assertion follows from exact N1,N2 counts, not only the trace a1. The reductions are ordinary elliptic squares up to isogeny by the finite-field classification. Their geometric endomorphism algebras are M2 of the indicated imaginary quadratic fields. Specialization injects End^0(A_barK) into each. The latter has a faithful B14 subalgebra from the moduli point, so its dimension over Q is a positive multiple of 4; if greater than 4 it would be 8 and identify both 8-dimensional specialized algebras, impossible because their centers are distinct. Thus End^0(A_barK)=B14, and the Jacobian is geometrically simple, non-CM.

Jordan's field-of-definition theorem, in the precise form quoted by [Rotger–de Vera-Piquero, Theorem 2.13](https://doi.org/10.4153/CJM-2013-020-3), now applies to the non-CM full marked point and splitting field K. It gives a maximal-order quaternionic pair over K. To compare to the particular K-sextic, choose any K-polarization λ0 of this pair. The desired geometric principal polarization λ also descends: λ0^-1 λ belongs to the full geometric endomorphism algebra B14, all defined over K, and λ0 is defined over K. In the compatible polarization the automorphism group is ±1, as in v63: a polarizing finite-order unit of norm +1 commutes with μ, so is a root of unity in Q(sqrt(-14)), hence ±1. Norm -1 would give a real 2x2 finite-order matrix with eigenvalues ±1, impossible for a noncentral element of a division quaternion algebra. Thus the recovered pp Jacobian is a quadratic form of the marked K-pair, and ±1 centralizes the quaternion action. All geometric endomorphisms of the actual sextic are defined over K, including the maximal order.

The Tate module at a split coefficient prime is two copies of a rank-two constituent rho_A. Faltings and End^0(A_barK)=B14 show that rho_A is absolutely irreducible after every finite extension (after extending coefficients to Qbar_l the centralizer on the four-dimensional module is M2). The compatible principal Rosati gives an alternating cyclotomic form on the Morita rank-two piece, hence determinant the cyclotomic character. The Frobenius square root has rational integral trace at every good prime.

## 3. Independent exact full-level-two field verification

The full mod2 field of a hyperelliptic genus-two Jacobian is the splitting field of its six Weierstrass points (the S6 action on the fifteen nonzero 2-torsion classes is faithful). For the quartic seed, its three squared depressed pair sums have cubic resolvent of v146; the six signed pair sums, scaled by the denominator b=3 or 5, are roots of

    Z^6+b² Z⁴+(16-b²)b² Z²-b⁶.

The six distinct roots are indexed by the two-element subsets of the four quartic roots, faithfully acted on by A4 over K. For each model, torsion_field.gp constructs the degree-12 absolute field of one such signed pair sum over K with the chosen embedding of w. It then independently finds an explicit root of the actual sextic inside that absolute field, verifies the root identity, and verifies the original sextic is irreducible over K. Both degrees over K are six, so these are exactly the same root fields; their normal closures over K agree. The normal closure of the pair-sum field is the quartic splitting field by faithfulness of the A4 action. Thus

    K(Jac(F)[2]) = Spl_K(X⁴+2X³+2X²+t)

holds for both actual recovered Jacobians. The logs record full exact algebraic embeddings, not a finite Frobenius-pattern match. This is an independent geometric/arithmetic verification of the v146 full mod2 formula beyond the previously known D212 and D1187 controls.

## 4. Unconditional automorphy, by a classical route

The absolute invariants of each pp Jacobian are rational (both j values rational). It follows that over Qbar the Jacobian is geometrically isomorphic to each of its Q-Galois conjugates. For a geometric isomorphism from a conjugate to A, transport the conjugate endomorphism action to End^0(A)=B14. The resulting Q-algebra automorphism is inner by Skolem–Noether. Composing with its inverse inner element, and clearing denominators, gives a quasi-isogeny/isogeny commuting with all geometric endomorphisms in the Galois-equivariant sense.

Consequently the geometrically simple non-CM A is a Q-building block: the center is the totally real field Q, Schur index two, and reduced degree equals dim A=2. The **converse Ribet–Pyle theorem** is stated explicitly in [Guitart, *Abelian varieties with many endomorphisms and their absolutely simple factors*, Theorem 1.1](https://arxiv.org/abs/1102.0863) (original Pyle thesis propositions 1.3,4.5). It gives a Q-abelian variety of GL2-type whose extension to Qbar is isogenous to a power of this building block. By the standard consequence of Serre modularity for GL2-type varieties over Q (same reference, introduction), choose a classical weight-two non-CM newform f realizing its compatible system.

This suffices over the original K, not merely over an unspecified extension. Choose a sufficiently large finite Galois extension L/K on which the geometric isogeny and relevant endomorphisms are defined. Extend coefficients to Qbar_l for a split coefficient prime. The Tate module of the Q modular variety over L is a direct sum of copies of the strongly absolutely irreducible rho_A|G_L. Every two-dimensional constituent rho_{f,lambda}|G_L is therefore isomorphic to rho_A|G_L. (The coefficient field of f need not be rational.) The one-dimensional intertwiner space

    Hom_{G_L}(rho_{f,lambda},rho_A)

is stable under G_K since L/K is Galois. Its action is a finite character, trivial on G_L. Hence, with the character or its inverse according to the identification,

    rho_A ≅ rho_{f,lambda}|G_K ⊗ eta

for a finite-order character eta of G_K. Cyclic automorphic base change K/Q followed by the corresponding finite Hecke-character twist gives the associated weight-two Bianchi cuspidal representation. Cuspidality follows because the restricted Galois system is strongly absolutely irreducible; it cannot come from a reducible dihedral base change. Its central character is trivial by the cyclotomic determinant, and the rank-two Hecke traces are rational from the Frobenius-square property. Compatibility gives the same comparison for the systems at good primes.

This proof uses known Ribet–Pyle/Serre and cyclic base-change results, not the recent OpenAI forward modularity manuscripts. It establishes automorphy of the two **specific** Jacobians over their stated fields, always as base-change twists. It does not compute f or eta, a conductor, or a named Bianchi eigenform. It also does not apply to genuinely non-conjugate-isogenous QM surfaces in the general reverse conjecture.

## 5. Dataset check, bad-model support and prior work

The exact norms of the discriminants of the displayed models factor as

    D109: 2^168 · 3^72 · 5^144
    D989: 2^28 · 3^24 · 5^152 · 7^60.

These supports constrain the bad-reduction primes, but are expressly **not** the minimal discriminants or conductors.

We retrieved JohnCremona/bianchi-data at pinned commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. The exact file newforms.109.1-100, blob 9cc256f881a0ed972648f9616764116600537f20, contains all 17 rows in that file. No row is compatible with the D109 full level-two field: the mod4 complete-splitting criterion from v140 has at least seven discrepancies per row, after excluding primes dividing the row's level norm and polynomial branch primes. This is a necessary residual comparison for any proposed realization; sign changes from quadratic twists do not alter it at odd good primes. The pinned directory does not provide a D3956 file (newforms.989.*). Therefore neither control is an identification of a Bianchi dataset label. We have proved modularity abstractly but not computed the forms or exact conductor. No conclusion about all larger or newer catalogues is warranted.

The geometric ingredients, reconstruction and Q-building block criterion are classical. A targeted literature search did not locate these precise sextics or inverse certificates; Reddy–Tiwari [arXiv:2608.14495v2](https://arxiv.org/abs/2608.14495) treats the D14,D15 normalizer curves and Heun functions, not our explicit residual inverse point computation. This is an incomplete priority check, not a global first-discovery claim.

## Reproduce

Run mestre.gp, torsion_field.gp and support.gp with PARI/GP 2.17.2, verify-invariants.js with Node.js BigInt, point_counts.py and check_mod4.py with Python3/SymPy. The included pinned data file is used only by the latter. All calculations were independently replayed exactly, and the primary modularity theorem was separately checked. The v153 inverse certificates are prerequisite for the uniqueness statements but not for the geometric construction of the seed surfaces.
