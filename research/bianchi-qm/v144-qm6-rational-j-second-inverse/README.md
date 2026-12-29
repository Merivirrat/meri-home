# v144 — Rational-j QM6 arithmetic descent, and a second complete inverse (D91)

30 December 2026. We extend the v141 arithmetic Jacobian decomposition to rational-j controls and **solve the entire inverse genus-three curve over Q(sqrt(-91))**, for the complete level-two field of the previously constructed two v60 QM6 labels. These labels have upstream negative base-change code; they are not asserted genuine non-base-change systems. This is a second complete target-specific uniqueness result, independent of any recent unproved height theorem.

## 1. Descent before passing to the discriminant field

For a rational nonspecial Baba–Granath parameter j (or a general trace-zero quartic étale algebra over Q), R0=Q[alpha]/(alpha⁴+2j alpha−j), let Delta be its discriminant squareclass. The cubic resolvent field/algebra F parameterizes pair partitions; for a chosen pair sum s let z=s². We have the geometric V4 quotient and E0 from v141. Over F, the stabilizer of the partition in S4 is D4. On the genus-one quotient in Hadamard coordinates Y=y/z_h, V=v/(2z_h²), a within-pair transposition (12) sends Y→1/Y, V→V/Y² and thus dY/V→−dY/V. A pair swap (13)(24) sends Y→−Y, V unchanged, also giving sign −. The selected double transposition acts trivially on its own quotient. These elements generate D4. Hence the character on its elliptic Jacobian is exactly

    permutation sign × pair-swap character.

The first is cut out by sqrt(Delta), the second by sqrt(z). The elliptic twist is therefore E0^(Delta z) over F. Restriction to any subgroup of S4 gives the same formula (with a corresponding étale cubic resolvent, potentially a product). The sum of the three quotient pullbacks descends as in v141. Thus

    Jac(C_R0) ~_Q Res_{F/Q}(E0^(Delta z)).

Over the discriminant field K=Q(sqrt Delta), the sign twist disappears and the v141 formula becomes Res_{FK/K}(E0^z). If F is a cubic field, linearly disjoint from K, the usual plus/minus decomposition for the quadratic extension FK/F gives the exact rank identity

    rank Jac(C_R0)(K) = rank E0^z(F) + rank E0^(Delta z)(F).

This is useful because the arithmetic calculation over two cubic fields/curves replaces a single degree-six field search. No unknown j reconstruction is assumed in the more general formulation: choose any primitive trace-zero generator of the target quartic algebra over Q, and compute its cubic resolvent and sign character.

Classical geometric precedent: Paulhus 2008 §3.2.4 (the geometric E0³ decomposition), credited in v141. The extra discriminant twist here is an arithmetic descent, and no global priority is claimed.

## 2. Exact rank and second full rational-point result: D91

For j=1/4, R0 has irreducible quartic 4T⁴+2T−1, nonsquare discriminant class −91 and irreducible cubic resolvent, so Galois group S4 over Q and A4 over K. F=Q(h), h³+4h−2=0 and z=h/2 (same squareclass as 2h). GP certifies field discriminant −364 and class number one.

Two separate full rational-two-torsion Selmer computations (cubic_selmer.gp and rank_descent.gp) include all finite bad and real places, using complete local Kummer images as in v142. The exact Selmer dimensions are 2 for z and 3 for Delta z. Hence upper ranks 0 and 1. The explicit non-torsion point on the normalized second twist (d integral-basis coordinates [-3,-2,0]), x=[-3,6,0], y=[36,0,-12], adds an independent Kummer class beyond the two torsion classes; thus ranks are exactly 0 and 1. verify_rank_points.gp checks the point and its independence, without requiring a search. The Weil restriction Jacobian has rank exactly 1 over K.

**Theorem for D91. C_R(K) has exactly two points and the unique nonspecial full-marked QM6 parameter with this quartic level-two field is j=1/4.** The proof is exactly the v143 Chabauty mechanism, with coherent global z=h/2 and m=w*m0, where m0²=(-3z²−16j)/Delta in F. Here sqrt j=1/2. The known point is at affine u/t=2/3 in the common conic parameterization, with its two signs.

Use prime p=59, w≡26. The three z residues [45,48,25], quotient orders [56,56,56], and normalized rank-one logarithm vector [10,20,42] are computed exactly. The reduced octic coefficients in ascending order [18,33,56,41,16,29,10,38,28] have nonzero derivative resultant 22. There are exactly 48 smooth F59 residue discs. On each, the two independent coherent formal-log implementations determine the affine mod-59 constraint and transverse derivatives; all but two discs are excluded. The only survivors are u≡40, v≡20 or 39, with offset (u−40)/59≡19. Both have transverse derivative, so at most one point per disc by the integral log expansion and Strassmann as proved in v143. The explicit known two points occupy those discs. Opposite global m0 sign, reversed root ordering, and lifts 5/6 in the independent replay yield exactly the same result. The script verify-D91.py checks the companion determinant octic, enumerates all 48 points, and independently verifies every row of both affine-line computations.

The pinned JohnCremona D91 raw blob 129388449d472d06098081d04ecf96175c00d78b, newforms.91.1-1000 at commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, supplies independent mod4 full splitting checks for labels 2.0.91.1-784.1-b,c: 194 pass (16 completely split), excluding residue characteristics 2,7,13. The previously established geometric v60 global comparisons identify the actual full mod2 field as this quartic splitting field. This is parameter uniqueness, not a claim that the two forms have identical full Tate systems; their quadratic twists are distinguished by the v60 signed trace data. No new Bianchi realization is claimed.

## 3. A more difficult control: D516 and D1731

The rational-j polynomials for these cases are **not S4 over Q**:
- j=256/729 factors as (9T−4)(81T³+36T²+16T+64)/729. The cubic resolvent is F=Q(h), h³+9h−8=0, z=32h/81, Delta=−129.
- j=625/46656 factors as (18T−5)(2592T³+720T²+200T+125)/46656. Its cubic resolvent F=Q(h), h³+144h−100=0, z=25h/1296, Delta=−1731.

The descent formula applies by restriction to their smaller Galois groups. Exact cubic Selmer dimensions for D516 are 3 (z) and 4 (Delta z), giving upper ranks 1 and 2. The normalized first twist has d=1 and the second has d=[−25,0,8] in the integral basis. Three explicit Kummer-independent points in verify_rank_points.gp attain both upper bounds, so rank Jac(C_R)(K)=3. In particular ordinary rank<genus Chabauty is not enough; restriction-of-scalars Chabauty and a Mordell–Weil sieve are natural. No complete D516 point enumeration is claimed in this release.

For D1731, the cubic field has discriminant −6924 and class number 2, but the S-class groups used in both descents are odd, so the squareclass bases are complete. The exact Selmer dimensions 4 and 6 bound the two ranks by 2 and 4; we have not found all ranks. This is an example of the limits of the method, not a statement that these upper bounds are exact ranks.

All rank computations use only standard 2-descent and certified class groups, and the D91 rational-point proof is unconditional. The general Eichler–Shimura occurrence problem remains open.

## Reproduction

Run from the directory with PARI/GP 2.17.2:

    gp -fq -s 150000000 cubic_selmer.gp
    gp -fq -s 150000000 verify_rank_points.gp
    gp -fq -s 150000000 rank_descent.gp
    gp -fq -s 150000000 chabautyD91.gp > D91-chabauty-59.log
    gp -fq -s 150000000 chabautyD91-independent.gp > chabautyD91-independent.log
    python verify-D91.py

The mod4 controls can be replayed using check_D91_level2.py with the pinned public source data file. No undocumented random ranks or numerical near-zero L-values are used.
