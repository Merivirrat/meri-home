# v268 — Hecke-only mod-nine inversion of a genuine geometric QM10 Bianchi system, D43 256.1-e

We apply the v266 construction to an actual rational weight-two Bianchi system over K=Q(a), a²-a+11=0, label **2.0.43.1-256.1-e**. This is one of the previously strictly identified full QM10 cases of [v81](../v81-D43-35-equivariant-QM/), not a new abelian realization. No target genus-two equation, j-invariant, or target torsion field was used here: the input is only the pinned Hecke row (100 coefficients, Cremona aggregate file newforms.43.1-15000, blob 5bd81959919a64a5429788386a3f993cb8ac7a33 at 73d00de01edf963b8ed144f0ac8a9f9460155a96). The known full QM10 realization guarantees an actual split rank-two compatible system at 3, integral stable lattice, cyclotomic determinant and good reduction outside the level/3. This is therefore an unconditional reconstruction of its finite mod-nine isomorphism class conditional only on the earlier proven global identification, with a concrete genus-ten point problem. The project had already proved no full elliptic occurrence (in particular at p5), but this is not a proof of absence of an elliptic mod-nine realization. We do not assert new worldwide priority for standard class-field or mod-three parameterization methods.

## 1. The residual projective cubic resolvent from ray class data

PGL₂(F₃)=S₄ acting on the four lines, and its quotient by V₄ is S₃. The determinant is the sign: its quadratic field is M=K(√−3). If determinant is −1 the resolvent Frobenius is a transposition; if determinant is +1 and trace is 0 modulo3 it is identity in the S₃ quotient (projective double transposition). With determinant +1 and nonzero trace modulo 3 it is either identity or 3-cycle. If a_v²−4Nv is not divisible by 9, scalar reduction modulo3 is impossible, so in the latter case it must be a 3-cycle. These conditions depend only on available traces and norms. The nonzero 3-cycle witnesses and cyclotomic sign force the quotient image to be S₃. Good primes exclude 2,3.

The cyclic cubic over M is unramified outside 2,3, with ray exponent at most 1 over 2 and 4 over 3. At 2 the cubic ramification is tame. At 3 the absolute ramification degree of M is 2, and the logarithm identifies U² with the corresponding additive ideal, so every element of U⁴ is a local cube. The ray class group from exact certified K and M arithmetic has cyclic factors [6,3,3,3,3], giving a 5-dimensional cubic character space. Comparing 114 prime restrictions (including 32 nonzero restrictions) leaves exactly one character line [1,2,2,2,0] in the computed ray basis. The degree-twelve absolute normal field is

    x¹²+57x¹⁰+1515x⁸+23279x⁶+217500x⁴+1189872x²+2979076.

It contains K, is normal over Q (galoisinit order12), and its three cubic-over-K subfields all reduce to the same degree-six absolute model

    T3: y⁶−3y⁵+36y⁴−63y³+390y²−489y+1399.

The K embedding is checked, all S₃ splitting types are consistent with the data, including conjugate ideals. The field construction is in ray.gp. No heuristic catalogue image classification is needed.

## 2. The V₄ extension and quartic projective field

The semidirect product S₄=V₄⋊S₃ realizes V₄ as the sum-zero submodule of the permutation module on three letters over F₂. Thus relative lifts of the fixed S₃ quotient are H¹(K,V₄), i.e. norm-square classes in T3*/T3*². They are unramified away from S={2,3}. PARI certifies Cl(T3)=C6 and Cl_S(T3)=C6. We include S-unit generators and the principal sixth power of a generator of the class group, giving 6 independent squareclasses; all 63 nonzero combinations are checked nonsquare. Of these, eight norm-one classes remain. This is the complete Kummer space for the data, not an arbitrary bounded search.

For a split resolvent Frobenius the three local quadratic bits are even, all zero iff the projective Frobenius is identity, and otherwise double transposition. The latter occurs exactly when trace=0 mod3. For a transposition in the resolvent, the projective element is either a transposition (trace zero) or a 4-cycle (trace nonzero). Its square has V₄ vector nonzero iff the fixed-sheet bit is nonzero, by the sum-zero parity relation. These are detected by the S-unit quadratic symbols at the appropriate degree-one place. For the 3-cycle quotient there is no new V₄ constraint. Seventy-two selected trace-compatible splitting rows leave a **single nonzero Kummer class (mask 36)**, with all prior degree constraints checked. Thus the projective image is S₄ (nontrivial V₄ stable under full S₃).

From the conjugates d_i of that Kummer class, and n=√Norm(d), the four signed sums of √d_i of product sign +1 give quartic X⁴−2s₁X²−8nX+s₁²−4s₂. Here the s_i are elementary symmetric functions of d_i. Exact relative reduction yields the very small quartic cusp field

    X⁴+(a−2)X³−3X²−(a+1)X+1.

The reduced models are over K, not just absolute polynomials with uncertain relative embedding.

## 3. Construct a residual-reference elliptic curve, including the sign

For a primitive element β of the quartic, let V_i=β^i−Tr(β^i)/4, i=1,2,3. The isotropic trace form Tr(α²) on their span is the classical principal-polynomial criterion of [Fernández–Lario, Theorem 3.5 and Remark 3.6](https://numdam.org/articles/10.5802/jtnb.578/). We explicitly solve it using a deterministic rational conic-square test (`conic-search.py`); the exact isotropic vector is (924+198a,2442+90a,−198−235a). The minimal polynomial of α is principal, giving the two classical oriented j values. Taking the second and then reducing its quadratic twist yields the remarkably short reference

    E0: y²=x³−(81a+378)x−972a−2322,
    conductor (144),
    j=808704a−739152.

This is a mod-3 reference, NOT a purported full target elliptic curve. Its 3-division quartic reduces exactly to the *same relative quartic field* above. Therefore projective representations coincide, and two GL₂(F3) lifts with the same projective image differ by a quadratic character; the two determinants are cyclotomic. The possible twist classes are exactly the six generators given by the unit plus principal generators of primes above the reference/target conductor and 3 (K has certified class number one). The finite signed trace equations leave one class (mask61), which gives the displayed reference. The minimal model now has bad reduction only at 2,3 and agrees at all **98 good signed mod-three traces**, not merely projective traces. The completeness of the character space and uniqueness prove actual residual isomorphism.

## 4. Relative mod-nine Kummer class, from signed Hecke defects

The cusp algebra T4 of E0[3] has small absolute polynomial

    t⁸−3t⁷+7t⁶+6t⁵−6t⁴+6t³+7t²−3t+1,

with certified class number one and explicit embeddings of K and θ=x(P)/3 reconstructed by relative reduction. In the projective-line coordinate of Fisher's mod-three family, the cusp polynomial is

    θ⁴−(18a+84)θ²−(144a+344)θ−279a−291.

The S-unit cubeclass space is dimension 7, and the relative norm map has rank 2 (K units contribute no cubic classes). All 3^7 possibilities are enumerated; the norm kernel is 243 classes, exactly dimension 5. The generators H consist of three fundamental units and the ratios of the two pairs of S-units of norm ±2 and ±3, so their norms are cubes. No unproved class-number assumption was used.

For all 98 good stored places, independently construct a finite-field basis of E0[3], the Weil pairing, the actual Frobenius matrix, and its projective orbits. Restrict the Kummer basis to the matching line-field places, evaluate cubic residues in the finite fields, and apply the oriented signed trace-defect formula of [v266](../v266-mod9-kummer-and-jacobian-splitting/). The resulting 98×5 linear system has exact rank 5 and augmented rank 5. The unique solution in these computed generators is

    exponent vector (1,2,0,0,0).

Thus there is **no remaining mod-nine ambiguity** in the finite Kummer lifting space. The target has already a genuine split 3-adic representation by earlier geometric identification; its relative class must belong to the calculated finite space. This unique solution is therefore its mod-nine lift, not just a candidate from a partial numerical score. We do not use the target QM curve to obtain the class.

A simple representative D=H1/H2 has norm −1, a cube, and absolute expression

    (5t⁷−22t⁶+61t⁵−37t⁴−27t³+79t²−54t+11)/4.

In the θ-basis, its inverse has coefficients

    [−283a/4+2315/8, −305a/8+361/4, −19a/8+19/8, a/2−1/8].

So the concrete genus-ten inverse curve is two cubic equations in projective coordinates of u∈T4: the coefficients of θ² and θ³ in D^-1 u³ reduced modulo the cusp quartic must vanish. Here the mod-three reference point is infinity, so the linear factors are normalized by their leading coefficients. A noncuspidal K-point on this exact twist would realize the target modulo9. Full occurrence is excluded at higher powers (v267 gives mod27 obstruction at 5); the mod9 point problem itself remains open so far. This is a useful test case for the low-dimensional Jacobian splitting v266.

Replay: Python 3 and PARI/GP. `python restore-source.py [optional raw source file or pinned clone]` verifies the blob hash and restores the 100-coefficient row temporarily. `gp -fq -s 256M ray.gp` regenerates the unique cubic ray field; `gp -fq -s 256M v4.gp` regenerates the other arithmetic and trace certificates, including exact relative embeddings and rank. `python conic-search.py` independently finds the exact principal isotropic vector from the reduced trace matrix (the GP script also checks it directly). The distributed logs retain derived linear defects and exact outputs, not the raw input row. The computations explicitly use no target curve data.
