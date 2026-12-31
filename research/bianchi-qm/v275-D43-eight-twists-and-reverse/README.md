# v275 — eight D43 quadratic twists share the direct Hasse failure; the other orientation is reconstructed

This note clarifies the **two distinct Weil-pairing multiplier components** of the D43 mod-nine inverse, and extends the direct component Hasse failure of [v272](../v272-D43-level9-Hasse-failure/README.md) to a complete known quadratic-twist packet. The opposite component is everywhere locally soluble; its global occurrence decision is still open at this checkpoint. It is essential not to infer full GL₂ mod-nine nonoccurrence merely from one multiplier component.

## 1. Transfer of the direct Hasse/Brauer–Manin obstruction

All eight D43 QM10 Bianchi labels in the pinned v267 scope come from the same base genus-two Jacobian with known strict global comparisons in [v81](../v81-D43-35-equivariant-QM/README.md). Writing a²−a+11=0, the twist multipliers relative to 2.0.43.1-256.1-e are

| label (2.0.43.1 omitted) | multiplier modulo squares |
|---|---|
| 256.1-e | 1 |
| 256.1-f | −1 |
| 1936.1-a | a |
| 1936.3-a | a−1 |
| 4096.1-f | −2 |
| 4096.1-g | 2 |
| 8464.1-a | a+3 |
| 8464.3-a | a−4 |

These come from the exact δ values in v81, dividing by δ_e=2. The residual mod-three projective image for the reconstructed constituent is S4 (v268), so the residual representation is absolutely irreducible and all stable lattices are homothetic. The known global quadratic twist relation on the rational 3-adic constituents therefore extends to their integral modules. It is not just a match on finitely many traces.

For an elliptic curve E with level-nine marking, twisting E and the marking by the same quadratic character is a natural equivalence of the fine moduli problems over K. The twisting is scalar ±1 on torsion, hence preserves the Weil pairing, and the construction works in both multiplier components. Thus the direct components of the eight targets are K-isomorphic. In particular each has local points everywhere, no K-point by v272, and the algebraic 4-primary Brauer–Manin obstruction of v273 transfers by the same isomorphism.

This is **one** Hasse counterexample up to K-isomorphism occurring in eight source rows, not eight different arithmetic curves or eight new Hecke realizations. Fisher, [On families of 9-congruent elliptic curves](https://arxiv.org/abs/1504.07891), Remark 5.3, already records this quadratic-twist isomorphism for elliptic references; the argument here is its functorial application to the twisted marking.

## 2. Reverse orientation: exact Hecke-based reconstruction

Use the short direct reference E_d from v268,

    E_d:y²=x³−(81a+378)x−972a−2322.

Fisher Theorem 1.1 at (r:s)=(1:0) in the reverse 3-congruent family gives the opposite-pairing reference

    E_r:y²=x³+27x+486a+1161.

For E_d the quantities in Fisher's normalization are c4=3a+14, c6=18a+43, c4³−c6²=4; the reverse formulas yield the displayed short model. Its conductor is supported over 2,3,337. The absolute cusp field is the same degree-eight field F as in v268, with the same embedding of K, but the inverse mark is different. Its cusp coordinate θ_r=x(P)/3 satisfies

    f_r(t)=t⁴+6t²+(72a+172)t−3.

The signed defects already published in v268 (the 98 derived rows, not underlying raw coefficients) determine the target traces modulo 9 when added to the exact direct reference traces. They are enough to reconstruct the reverse level-nine relative class independently of the original orientation. The S-cubic Kummer class space uses all primes over 2,3,337. F and K class groups are certified trivial, the norm-zero cubic Kummer dimension is seven, and the 96 signed equations (excluding the two primes over 337) have rank and augmented rank seven. The exact solution is [1,1,1,0,0,0,2] relative to the printed basis H. Using exponent −1 in place of the last 2 gives a smaller equivalent representative D_r:

    (3071/4044)r⁷−(1565/674)r⁶+(7469/1348)r⁵+(5491/1348)r⁴
    −(8039/1348)r³+(5703/1348)r²+(10399/2022)r−4845/1348.

Its relative norm is ((−3a+17)/337)³. The reverse curve is defined by D_r^(-1)u³∈span_K(1,θ_r). The orientation is fixed by the anti-symplectic mod-three comparison from Fisher, not by a freely chosen sign of the Frobenius defect. Since an isomorphism mod nine has multiplier either plus or minus a square, the direct and reverse cases together exhaust the possibilities; the direct Hasse failure alone does not settle the reverse.

## 3. Reverse component has local points everywhere

In the displayed model D_r has ideal valuation support only over 337, and the absolute norm from F of disc(f_r) is 2^64·3^24·337^24. Thus the direct complete-intersection smoothness argument in v272 applies outside 2,3,337. At good places of residue size ≥500 the Hasse–Weil bound for this genus-ten curve guarantees noncuspidal residue points as above; those with smaller residue size are enumerated exactly. All 100 K-places of norm <500 and residual characteristic ≥5 have verified witnesses, including exact p-adic cube witnesses at the two primes over 337 (a≡118 gives t=3, a≡220 gives t=1874).

At the wild primes above 2 and 3, choose respectively t=−12−12a and t=−12+9a. The factor D_r(t−θ_r)/f_r(t) is a cube at both F-places above each of those rational primes, by exact nfislocalpower tests. The canonical scalar 1/f_r(t) is valid because Norm D_r is a cube and degree four is 1 modulo 3. Both parameters are noncuspidal. The complex place is immediate. This proof depends only on the explicit inverse model, not a supplied curve equation for the QM target.

## 4. Arithmetic quotient, exact 3-descent upper bound 3

Since Norm D_r is a cube, the omitted-cusp quotient may be represented over F by

    C_r: W³ = g_r(t), g_r=f_r(t)/((t−θ_r)D_r).

It has a necessary base-parameter descent condition analogous to v272. Its Jacobian E has coefficient b=16 disc(g_r), and its partner E' has coefficient −27b. The normalized model, obtained by an exact sextic scaling, has discriminant coefficient support only at 2,3 (the 337 valuations were multiples of six). The exact two 3-isogeny Selmer dimensions are 2 and 2, so rank≤3 (rational 3-torsion on the partner contributes one). Reuse the independently audited exact local Kummer coordinate method of v270; the local ratio values here are 1,1,27,9 and the local dimensions 1,1,3,2. The global ambient dimension 7 drops to 2. The binary cubic covering class is independent of the rational torsion class, with coordinates [1,2] and [0,2]. This shows the covering class lies in the exact Selmer group but has not yet been shown to lie in the actual Mordell–Weil image.

The reciprocal σ:r→1/r is explicit. The normalized square root a3 of −27b has cubic class fixed by σ, and the raw action on both phi-Selmer class generators is identity. If c³=σ(a3)/a3, cσ(c)=1 (no nontrivial cube root of unity in F). Hilbert 90 with factor 1+c^(-1) (or an anti-invariant element if c=−1) gives a3/scale³ in the reciprocal quartic F0. Further cube scaling produces

    F0: z⁴−3z³+3z²+15z−18=0,
    ν=13z³−64z²+164z−122,
    E'_+ : y²=x³+ν²,   E'_- : y²=x³+(−43)³ν².

Restriction/corestriction of degree two splits the 3-isogeny Selmer spaces into the two components, with phi dimensions (2,0); their Cassels ratio exponents are respectively +2 and −2, giving the pairs (2,0),(0,2) and rank upper bounds (1,2). These calculations are exact. The inequality is potentially useful in simultaneous relative elliptic Chabauty; no rank equality or rational point at this stage is claimed.

The covering also descends to an explicit diagonal cubic over F0:

    A U³+B V³=W³,
    A=(457z³−857z²+407z+7313)/2,
    B=−1308z³+6973z²−18391z+16439.

The script diagonal-reverse.gp verifies that the coefficients of the diagonalization differ from these by exact cubes in F. A modular search with 46 degree-one prime masks over F0 for U,V in integral-basis coordinate boxes |coords|≤8 (nonzero U and V, one overall sign) covers 3,487,795,200 pairs and finds none. This is only a bounded failure, not an emptiness theorem. A separate small integral-x search on the plus elliptic component found only torsion. We are pursuing exact saturation and/or the full 2-Selmer space instead of mistaking these searches for global results.

## Reproduce

PARI/GP 2.17.2. Run gp -s 256M -fq reverse-inverse.gp, reverse-local-all.gp, fast.gp, sigma.gp, diagonal-reverse.gp. The defect.gp input consists only of the derived signed defect certificate already in v268 final.log; no raw Hecke data are distributed. The optional diagonal-masks.gp and diagonal-search.cpp generate/replay the bounded search. The direct Hasse and Brauer certificates remain in v272/v273, independently of this new reverse arithmetic. No absolute priority claim is made.
