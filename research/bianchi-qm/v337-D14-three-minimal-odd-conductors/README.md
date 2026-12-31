# Exact odd-local conductors for three explicit genuinely Bianchi QM14 models

For the three newly explicit sextics of v336, this packet computes the Morita conductor at every odd prime, and determines the minimal possible odd conductor norm in each global quadratic twist class. The dyadic exponent is not yet determined. All arithmetic is exact, and the method uses the cluster description of hyperelliptic curves in odd residue characteristic of [Dokchitser–Dokchitser–Maistret–Morgan](https://arxiv.org/abs/1808.02936), not extrapolation from Hecke traces.

## Local certificates

Every odd place of possible bad reduction of the displayed sextics is listed by exact ideal factorization of the discriminant. (They are unramified over their rational primes, so p is a uniformizer.) At each place odd.gp removes local coefficient content, whose parity records a local scalar quadratic twist. It uses only exact coordinate transformations by translating and scaling x, or interchanging infinity and a finite coordinate. For a final affine chart with a nonunit leading coefficient, use a unit-leading chart by a fractional linear map of unit determinant. Record the new discriminant valuation and the accumulated parity of scalings on the right side of the sextic.

Only the following possibilities occur; all associated input conditions are checked:
* A squarefree sextic modulo p gives good reduction after the recorded scalar twist.
* Two clusters of three roots each, centered at distinct rational residues, of integral depth d=1 or 2. The two scaled cubics have unit leading coefficient and are separable, so all roots are unramified. Both principal nu values are 3d. A further scalar twist with valuation parity d makes both even; the compact-type semistable Jacobian then has good reduction. Before that twist the conductor is zero if d and the previous scalar parity agree, and otherwise equals 4 on four-dimensional H^1 (2 on the Morita factor).
* Two triple clusters of depth 1/2. For each center r the coefficient valuations of f(r+z) in degrees 0,1,2,3 are at least 2, exactly 1, at least 1, exactly 0, respectively. The discriminant valuation is exactly 6. Over pi^4=p, use x=r+pi² z, y=pi³ w. The two components have separable residue cubics of the form z(az²+b), with ab nonzero. Tame inertia acts on each component by (z,w)->(−z,i w) up to the choice of generator, whose square is the elliptic negation. Stable reduction has compact type, hence the four-dimensional representation has no inertia invariants and tame conductor 4. A scalar quadratic twist cannot change this (the square of that inertia element remains negation). Morita conductor exponent 2 is unavoidable.
* A single sextuple cluster of depth 1/3 or 2/3. The Newton polygon checks and equality with discriminant valuation 10 or 20 prove that rescaling x by pi or pi² over the tame cubic extension pi³=p gives squarefree sextic of the form a z⁶+b z³+c. Inertia acts nontrivially on z by a cube root of unity, trivially on the scaled y; quotient has genus zero. The four-dimensional tame conductor is 4, and multiplying by a quadratic sign cannot create inertia invariants. Morita conductor exponent 2 is unavoidable.

In the two integral-depth cases the good-Jacobian conclusion follows from the semistability criterion, absence of nontrivial toric part and Néron–Ogg–Shafarevich. In the half-depth case the same criterion after adjoining pi, and the two limiting elliptic components, give the displayed inertia action. These arguments are valid at all the listed odd primes, including characteristic 3 when the certified cubics are separable. The displayed sextuple case only occurs over 7.

The exact per-place certificates are in odd.log. Thus the original displayed models have odd Morita conductor norms 1634180625, 58703962028691176780625, 1903936440634246718448238148520656025 respectively.

## Global twists removing exactly the scalar odd inertia

For each model take the product of the odd prime ideals marked scalar-bad in the log. We seek a principal element with valuation odd precisely at these odd places, allowing the dyadic place to adjust parity of its class and all other valuations even. A certified class group of K of order six and the class generator provide it: multiply by P2 if the class is odd, then a square of a power of the generator ideal until the class is zero. The resulting principal generator is verified by exact ideal equality and parity at every prime of its support. Twisting by this element removes all scalar odd inertia and does not add ramification elsewhere at odd primes.

The explicit twists and their exact minimal possible odd conductor norms are:

| rational x | multiplying the sextic by gamma, s²=−29 | odd conductor norm |
|---|---|---|
| 1 | −7−2s | 5²·7⁴ = 60025 |
| 152/7 | 10635+3045s | 7⁴·233² = 130347889 |
| 437/118 | 215307−48354s | 5²·7⁴·49333² = 146085536962225 |

All remaining odd ramification is from the non-scalar order-three or order-four inertia above, so no global quadratic twist can lower those exponents. This proves minimal **odd part** only; dyadic sign and projective ramification can still affect both actual level and globally minimal level. The norm exponent of the inert prime above 7 accounts for the fourth power of 7. The three forms remain genuinely non-twisted-base-change by the prior square-trace witnesses, since quadratic twists preserve their projective systems. Their three conjugate twist classes have the same conductor norms.

Replay: gp -fq odd.gp from this directory with the included frozen models.txt. No catalogue label, dyadic conductor, or literature-priority assertion.
