# v294 — D408 direct level-nine elliptic inverse: an exact local obstruction at 3

This is the elliptic, not the quaternionic, inverse of the already strictly realized Bianchi target 2.0.408.1-81.1-a over K=Q(a), a²=−102. It continues v291 and the direct/reverse 9-congruence method of v266, v268 and v274. The prior Tate realization gives an integral two-dimensional representation with cyclotomic determinant and unramified outside 3. No new Bianchi label or generalized Eichler–Shimura theorem is claimed. In particular, only one of the two pairing orientations is excluded here.

## 1. Source-only elliptic reference

Use the relative quartic identified uniquely in v291 from 25 pinned Hecke coefficients, with full S4 projective image:
`x^4+30x^2−1088x+3489`.
Its reduced rational quartic is x⁴−2x³+9x²+128x+152. For the three trace-zero basis vectors β^i−Tr(β^i)/4, diagonalizing Tr(X²) gives diag(−15,1785,357). The principal trace-zero conic is X²−119Y²=119Z²/5 over K; the exact solution ((987a+3094)/230,(−91a−282)/230,1) is converted by the rational parameter 11 to a principal generator, giving, via the principal-quartic invariant formulas of the v268 construction, the j invariant

    (19164096305408a+393550275602880)/183540946987.

Its projective 3-division field is the source quartic (cusp.gp verifies the relative root and degree-eight field). There are precisely 128 supported quadratic squareclasses: the class group of K is C2², the virtual-unit space dimension is 3, and the parity kernel on the six bad places plus 3 has dimension 4. Of these, only masks 17 and 111 survive the 23 good signed trace congruences mod3. Mask17 has additive potentially good reduction at the place over 113, with v(j)=0 and conductor exponent 2. Its nontrivial finite inertia cannot vanish mod3 because the principal congruence subgroup of GL2(Z3) has no nontrivial finite-order element. The target is unramified there. Thus only mask111 is possible, and after the scale change its short reference is

    E0: y²=x³+(63730582062a−1035776830575)x
                  +15855984354029202a−319098888097107752.

Its conductor is supported at 3 (exponent3) and one place over 5683 (exponent1). At the latter v(j)=−3: hidden multiplicative reduction is allowed for the mod-three reference. It says nothing about the target's conductor. The exact class, trace and support audit is independent of the principal conic's bounded height search; the reference is certified, not assumed to be an actual characteristic-zero realization.

## 2. Recovering the actual relative nine-lift, not a trace heuristic

Put θ=x(P)/3 on a marked order-three line of E0, and

    f(k)=k⁴+(2A/9)k²+(4B/27)k−A²/243,

where A,B are the two coefficients above. The cusp field T=K(θ) has absolute degree8 and certified class group C4×C2×C2, no 3-torsion. Let S consist of the two primes above 3 and the two above the specified 5683 place. The relative lift difference takes values in Ad⁰(E0[3]); the trace-free adjoint is the augmentation submodule of the cyclotomic-twisted permutation module on the four lines (evaluation X↦e∧Xe). Shapiro and Kummer theory identify its unramified-outside-S classes with the norm-one cubic classes in T. The four line permutation module splits over F3 as augmentation plus the cyclotomic line since 4 is invertible mod3. As in v268, the difference in traces divided by 3 is a linear form obtained by summing the Kummer Frobenius values over the line orbits, with the determinant pairing weight.

The seven S-unit generators (no extra 3-power roots of unity) give the exact norm-valuation matrix over F3

    [0 0 0 2 2 0 0]
    [0 0 0 0 0 2 1].

The K-class number is prime to 3 and its units have no 3-torsion; the computed five-dimensional kernel consists of actual cube norms, checked directly. All 23 good signed trace-defect equations have rank and augmented rank5. In that basis the unique class has coordinates (2,1,2,0,2). A separate finite-field replay uses a different ordered basis of E0[3] and reproduces the same equations and D. The code also checks the actual Frobenius determinants, traces and Weil pairings. The integral-basis representative of D is printed in the logs, so no ambiguity from large rational cusp coordinates is hidden.

This uniqueness determines the actual relative class for the given known representation; finite traces alone would not prove equality of arbitrary characteristic-zero systems. The direct orientation of the modular twist X(9) satisfies

    D^(-1) u³ ∈ span_K(1,θ),   [u]∈P(T).

See Fisher, [On families of 9-congruent elliptic curves](https://arxiv.org/abs/1504.07891) and the v266 twist construction. No rational noncuspidal point has been assumed.

## 3. Complete local obstruction at the ramified place over 3

Let P be the prime of T with absolute ramification index6 and residue degree1 over 3. The other prime has e=2,f=1. Since K has e=2, v_P(a)=3. We have v_P(θ)=−6 and v_P(D)=0. Write Θ=3θ, an integral unit at P. A hypothetical projective point over K_v requires, in the P completion, either

    D(k−Θ) ∈ K_v^* (T_P^*)³   for k integral,
    D(1−hΘ) ∈ K_v^* (T_P^*)³   for h in the maximal ideal,

using the two charts after scaling the cusp coordinate by 3. The K-scalar is arbitrary; dropping the norm scalar gives a necessary condition (so an obstruction here rules out both charts of this direct orientation).

The exact local cube-class quotient is computed from valuation and residue units modulo P^10. Indeed log identifies U^4 with its additive ideal at this e=6 place, hence (U^4)^3=U^10. The K_v scalar subgroup is generated by the uniformizer a and the units of O_K/(a^4); all units in U_K^4 are cubes by the same argument for e=2. Its image in T_P^*/T_P^{*3} has rank3. Explicit generators are a, −2a−1, 3a+1; the remaining candidate 4 has the same class image as a.

All 243 representatives modulo a^5 of integral k have v_P(k−Θ)≤5 (checked exactly in the number field). Changing k by a^5 changes the ratio by U^10 because v_P(a^5)=15. No local cusp in the P completion is omitted. The reciprocal chart has 81 representatives in aO_K/(a^5); its numerator is a unit and the same cutoff applies. Exhaustive finite group computations find **zero** of the 324 disks satisfying the scalar-quotient condition.

A separate direct `nfislocalpower` replay takes the 27 scalar-class representatives against every one of the 324 disks, i.e. 8748 full local cube tests; again **zero**. It changes the finite-field basis used in the Hecke lift separately. Thus the displayed direct X(9) twist has no K_v-point at 3. This is an exact all-height local nonexistence theorem, not a bounded rational-point search.

At the extra place 5683 the actual cube test at the original unscaled k=645 succeeds in both factors of the cusp algebra (valuations 3 and 0). The obstruction is specifically demonstrated at 3, not inferred from an artificially bad reference. The opposite pairing component is not yet analyzed here; we do not claim full elliptic mod-nine nonoccurrence or a new Hasse failure.

## Replay

Run restore.py with the original `newforms.102.1-100` pinned file (Git blob 78b3dc62c3c7d65cca17cd990581f125bd557913, JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96). It creates the ignored local file private-ap.gp. Use PARI/GP 2.17.2, `gp -s 512M -fq`, on search-height.gp, reference-audit.gp, mod9.gp, local3quot.gp, local3direct.gp and near5683.gp. Only derived data are frozen; the raw upstream source array is excluded. The level-nine congruence construction itself is classical; the new scope here is the explicitly certified source-specific D408 inverse and local result.
