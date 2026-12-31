# v274 — D228: reconstructing both level-nine orientations, with different local occurrence

This continues the Hecke-only inverse method of v266/v268 for a genuinely different projective residual image. The four Bianchi forms 2.0.228.1-81.1-{a,b,e,f} are prior strict QM10 realizations in v34; they are twisted base changes, not four newly discovered abelian surfaces. This note treats the finite elliptic inverse, and importantly distinguishes the two symplectic multiplier classes. It does not assert a new Hasse failure for the reverse orientation (its global points are still unresolved).

Work over K=Q(a), a²=−57. The source data are exactly the four pinned rows from JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, blob 990de9a7420b07d7a8394d26acaba5369c7ad57c. Each has 101 stored Hecke coefficients, 100 unramified. The supplied restore.py validates the git blob digest; raw upstream rows are not included. The source is used only to generate exact trace constraints, not a target elliptic equation.

## 1. Recover the projective D8 residual image

This case is not S4. Recall PGL2(F3)=S4, whose quotient by the normal Klein four group V4 is S3 acting on pair partitions, with the same quadratic sign as the projective determinant. The sign field is M=K(sqrt(−3)). Its absolute defining polynomial is z⁴+120z²+2916, verified class group C2. A nontrivial cyclic cubic resolvent over M would be unramified outside 3, with conductor supported in the modulus having exponent 1+floor(3e/2) at primes over 3. Its ray-character space over F3 has dimension 4, hence 40 projective nonzero candidate lines.

The signed residual Frobenius tests, supplemented by the discriminant of the mod-nine characteristic polynomial (a scalar mod-three reduction has discriminant divisible by nine), give 129 constraints, excluding all 40 lines. A four-cycle occurs at a degree-one prime of norm 11 with trace −1, and a transposition at norm 2 with trace zero; hence the projective image is the full preimage D8 of C2 rather than any smaller subgroup. The projective rep is absolutely irreducible: this projective image has order prime to 3 and is nonabelian, so cannot be a subgroup of an affine point stabilizer in characteristic 3.

The resolvent cubic algebra is K×M. Kummer theory identifies the V4 lift classes as the norm-one squareclasses therein (the K-coordinate is the norm from M). The S-class group of M for primes over 3 is trivial, and there are 16 candidate squareclasses. The signed trace classification reduces them to precisely two conjugate representatives, giving the same quartic field

    x⁴+8x²+a x−2.

In particular its absolute polynomial is y⁸+16y⁶+60y⁴+25y²+4. The norm squareclass is −1. The quartic matches the projective 3-division polynomial for a CM reference of j=−96³ (discriminant −19). Exhaustive signed twisting over the allowed ramification support gives two twists differing by the residual CM selftwist, with actual signed residual matching. Thus we can choose the short reference independently of any target QM equation:

    E_d : y² = x³+24x−6a.

Its conductor is (3). All 100 good mod-three traces agree.

## 2. Both orientation-specific mod-nine reconstructions

For the direct orientation of E_d use the method of [v266](../v266-mod9-kummer-and-jacobian-splitting/README.md): the line algebra is the recovered degree-four field T/K and its cubic Kummer norm-one space (units, S={3}) has dimension 3. Exactly 99 signed trace-defect rows give rank 3 and augmented rank 3. The unique class has coordinates (2,2,2) in the computed unit basis and representative D_d of norm 1.

For the reverse orientation use Fisher, [On families of 9-congruent elliptic curves](https://arxiv.org/abs/1504.07891), Theorem 1.1, reverse 3-Hesse family at (r:s)=(1:0). Applying its displayed invariant formulas and scaling by 9 gives the actual opposite-pairing reference

    E_r : y²=x³+12x+48a.

The same projective field is recovered, but its marked cusp coordinate and ramification support for the relative nine-lift differ. The full norm-one cubic Kummer space for S={2,3} has dimension 5. The 99 signed equations give rank and augmented rank 5. The unique class D_r has coordinates (2,1,0,1,1), norm 64.

In either model put s=x(P)/2, with P a nonzero point on the marked order-three line. This is a change of coordinate from θ=x(P)/3 in v266. The cusp polynomials are

    f_d(k)=k⁴+12k²−3a k−12,
    f_r(k)=k⁴+6k²+24a k−3.

Define X_o in P(T) by D_o^(-1)u³∈span_K(1,s_o), o=d,r. The exact relative class representatives, line embeddings, class groups and trace-deviation equations are printed by mod9.gp and reverse9.gp. Since the determinant is cyclotomic, any isomorphism of the mod-nine modules has multiplier either plus or minus a square. These two orientation possibilities must not be collapsed. The calculations in this note refer to the particular component as marked by the chosen reference.

## 3. A complete local nonexistence theorem at 3 for the direct component

The prime above 3 is ramified in K/Q, and T has a unique prime P over it, with absolute e=4 and f=2. Its normalized valuation satisfies v_P(a)=2 and v_P(s_d)=1, so no cusp lies in K_v. For a noncuspidal finite k∈K_v, the point condition is equivalent to

    D_d (k−s_d) / N_(T/K)(k−s_d) ∈ (T_P^*)³.

Indeed taking norms of λD_d(k−s_d) and using [T:K]=4 and N(D_d)=1 forces λ to this scalar class modulo cubes. At infinity use 1−hs_d with h=1/k in the maximal ideal.

For finite integral k, changing k modulo a⁴ changes the numerator ratio by a unit in U^7: v_P(k−s_d)≤1 (v_P(k) even and v_P(s_d)=1), while v_P(a⁴)=8. For the reciprocal chart the ratio is in U^8. Since the local field has absolute e=4 at 3, logarithm gives U^7⊂(T_P^*)³ (U^3 cubed is U^7). Its norm is then also a cube. The unit test is therefore constant on the 81 integral disks modulo a⁴ and 27 reciprocal disks with h∈aO_Kv. The 108 exact local-power calls all return false. No rational cusp or chart is omitted. Independently the exact group of units modulo P^7 computed by idealstar and ideallog gives the same 0/108 outcomes (unit group invariant factors 72,9,9,3,3,3,3,3,3).

This is an unconditional local obstruction to that chosen mod-nine orientation at the unique place over 3.

## 4. Reverse component is everywhere locally soluble

Exactly the same degree and valuation argument applies to f_r, with the norm correction 64 (a cube). This time the identical 108 exhaustive local cube tests give **three** integral disks and no reciprocal disk; the first is k=1+a. The independent local unit-group audit agrees.

For every other place of norm <500, reverse-all.gp finds an exact scalar cube witness in the actual cusp algebra, except the two places over 73. In those two cases rev73.gp enumerates residue points on the whole projective model and gives respectively k=29 with scalar 2, k=13 with scalar 4 (for the two ideal offsets 69,4). Both are cusp residues, but the special fiber is smooth and the local analytic disk lifts to noncuspidal points over K_v. A rational noncuspidal local point is not required to reduce to a noncuspidal point.

The good model outside 2,3 is established directly: s_r is integral, the absolute norm (from T) of the discriminant of f_r is 2^60·3^6, the D_r valuation support is entirely over 2, and N(D_r)=64. Away from 2,3 all four cusp coordinates are distinct and D_i nonzero. The two-diagonal-cubic smoothness and connectedness argument of v272 applies, genus is ten, and there are 36 cusps. For norm q≥500 Hasse–Weil gives q+1−20√q>36, so there is a noncuspidal point lifting. The complex place is automatic. This proves X_r is everywhere locally soluble, independently of finite stored trace completeness at large primes.

It follows that the two orientations can have genuinely different local behavior. The direct local obstruction does not prove full mod-nine elliptic nonoccurrence; the reverse component remains an everywhere-local global inverse problem.

## 5. Transfer to the four sister forms

The strict global models of v34 are quadratic twists of one primitive QM10 model by 78(3−a), 26(3−a), −26(3−a), −78(3−a), respectively. Their ratios are represented by 1,3,−3,−1; the script sisters.gp verifies all signed odd good rows exactly and these quadratic extensions have relative discriminant 1. At coefficient prime 3, the absolute irreducibility of the residual constituent gives uniqueness of stable lattices up to homothety. Thus the representations of all four forms are the corresponding integral quadratic twists, not a mere equality of a finite trace table.

Twisting an elliptic curve and its marking by the same quadratic character preserves the pairing multiplier and is an equivalence of the fine moduli problems. In particular all four labels inherit both orientation results. They represent one pair of modular twist types up to K-isomorphism, not four separate Hasse counterexamples.

No elliptic or abelian variety for an unresolved Bianchi form is claimed. The direct local obstruction, the reverse local solubility, and the two source-only Kummer classes are complete finite results. The next step is the reverse component's genus-one arithmetic quotient and global compatibility sieve, as in v272.

## Replay / literature

Run python restore.py [optional pinned local source file]. Then PARI/GP 2.17.2, gp -s 256M -fq on ray.gp, v4.gp, signed.gp, mod9.gp, reverse9.gp, local3.gp, reverse3.gp, reverse-all.gp, rev73.gp and sisters.gp. For the independent unit audit, read local3.gp then unit7.gp, or reverse3.gp then unit7.gp. certify-good.gp verifies good reduction inputs separately. The provided log witnesses are derived certificates rather than the raw Hecke array. Foundational direct/reverse congruence families are due to Fisher and earlier work cited there; the specific source-only D8 inverse and orientation-sensitive local result are new to this project, not a worldwide priority claim.
