# v296 — D408: exact reverse level-nine class and everywhere-local solubility

Continue the D408 fixed Bianchi target 2.0.408.1-81.1-a over K=Q(a), a²=−102. v294 rigorously excludes the direct pairing orientation of the elliptic mod-nine inverse at 3. v295 fully solves the positive QM10 mod-three inverse; here we treat the *opposite elliptic pairing orientation*. All the geometry in this packet concerns the already strictly realized QM target, not a newly discovered label.

## Opposite reference and full relative class

Fisher, [On families of 9-congruent elliptic curves](https://arxiv.org/abs/1504.07891), Theorem 1.1, reverse 3-Hesse family at (r:s)=(1:0), applied to the v294 reference and then scaled over K, gives

    E_r: y²=x³+(648a+41796)x−198288a−1829952.

The exact scale is verified by reverse-formula-audit.gp. In the c₄,c₆ normalization c₄=−A/27, c₆=−B/54, the unscaled coefficients are 108/(c₄³−c₆²) and 432c₆/(c₄³−c₆²)². This is the opposite Weil-pairing reference of the v294 E₀, not simply a quadratic twist. It has bad support 3 (conductor exponent8), 44017 (exponent1, at one place); the latter is the auxiliary hidden bad place.

Write θ=x(P)/3, f(k)=k⁴+2Ak²/9+4Bk/27−A²/243. The same degree-eight field T from the source quartic has certified class group C4×C2²; the new cusp generator is computed by its exact relative root. The support above 3 consists of two primes with (e,f)=(6,1),(2,1). The reference's bad place over 44017 splits into four degree-one places of T; thus the cubic unit space now has nine generators. The norm-valuation map has rank2, and its seven-dimensional kernel has actual cube norms by exact testing. The 23 signed relative mod-nine trace-defect equations have rank7 and augmented rank7, yielding the unique class with coordinates (0,0,1,2,2,1,0). A changed torsion-point basis independently reproduces it.

The inverse curve is

    X_r: D^(-1)u³ ∈ span_K(1,θ),  [u]∈P(T).

As in v294, this is the known target's actual relative mod-nine class, using the exact source projective field and signed mod-three representation; it is not characteristic-zero equality by finite trace matching. Its branch model has genus ten: over an algebraic closure the degree-27 cover of P¹ has four simple branch values with ramification index3. Riemann–Hurwitz gives 2g−2=−54+4·18=18; the four branch fibers contain precisely 36 cusps.

## Every completion has a noncuspidal point

For a noncuspidal finite parameter k, the following local criterion suffices (indeed the scalar class is forced by the norm condition, because N(D) is a cube and deg(T/K)=4):

    D(k−θ)/f(k) ∈ (T⊗K K_v)^*³.

The three special places have exact witnesses:

| rational prime | k | valuations in the relevant factors |
|---|---|---|
| 2 | −32(a+1) | −6,−6,−6 |
| 3 | −24(a+1) | 0,0 |
| 44017 (bad place of reference) | 1671647 | 12,0,0,−3 |

At 2 and 44017 the exponents are divisible by 3, and normalized residues are cubes; principal units are cubes since residue characteristic ≠3. At 3 each full local cube test succeeds. At 44017 three cusp coordinates coincide mod p at 43018, a fourth is 2997; the three second digits are 7498,12184,27797. Enumerating the regular triple disks gives 1587 choices, first k=43018+37·44017. All four actual local factor tests then pass. The three witnesses are independently replayed with a different finite-field basis.

For the other small places the exact finite-field criterion produces a noncuspidal residue point at **all 96 good places with residue norm <500**, including the ramified place above 17. The alternate replay reverses the parameter order and also succeeds at all 96.

The cusp polynomial discriminant has absolute norm supported only at 2,3,44017 (exponents 48,14,6), the cusp root is integral, and D's valuation support is confined to the indicated places above 3 and 44017. The other place of K above 44017 has distinct cusp values and D units. In good characteristic the two diagonal cubic equations obtained by the four cusp coordinates are smooth: at least three nonzero coordinates at every point (distinct branch values), and the two coefficient rows are independent on any pair of columns, so the gradient matrix has full rank. The cover is geometrically connected (the three independent ratios of the four distinct linear branch factors define independent classes over the rational function field modulo cubes). For q≥500, Hasse–Weil gives q+1−20√q>36, hence at least one noncuspidal smooth residue point, lifting by smoothness to a local point. The complex completion is automatic. Thus X_r is everywhere locally soluble.

## Scope and next step

The direct and reverse pairings have different arithmetic: direct has no local point at 3, reverse has points at all completions. We have **not** established whether X_r(K) is empty. Therefore no global Hasse counterexample or complete elliptic mod-nine nonoccurrence can be asserted here. The genus-one quotient over the cusp field (projection along an order-three deck character) gives the next candidate for a genuine global obstruction. Do not conflate the positive QM mod-three model from v295 with an elliptic curve realizing the full relative nine-lift.

## Replay

The raw 25-element source array is not included; restore.py checks the pinned blob as in v294. Run PARI/GP 2.17.2 with gp -s 512M -fq on reverse-formula-audit.gp, reverse-mod9.gp, reverse-good.gp, reverse-44017.gp, reverse-special-audit.gp, reverse-allgood.gp and audit-reverse-allgood.gp. The classical congruence geometry is due to Fisher and earlier cited work; these are explicit source-specific computations, not historical priority claims.
