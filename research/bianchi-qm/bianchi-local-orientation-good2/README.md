# Additional mod-seven orientation pruning at ordinary good dyadic places

This is a further local nonexistence certificate for the antisymplectic
mod-seven inverse problem. It is not a global Eichler–Shimura result and
not a priority claim for symplectic criteria. Compare Freitas–Kraus,
*On the symplectic type of isomorphisms of the p-torsion of elliptic curves*,
arXiv:1607.01218v5, the good reduction discussion in §4.2 and the
normalizer/centralizer criterion, and the more recent arXiv:2509.19938.
Here the unknown second elliptic curve is eliminated using the tiny
residue field rather than having to know its invariants.

## Theorem

Let F be a finite extension of Q₂ with residue field of cardinality q, and
let E/F have good reduction. If either

    q=2 and a(Ebar)=±1,
    q=4 and a(Ebar)=±3,

then there is no antisymplectic F-isomorphism E[7]≈E'[7] for any elliptic
curve E'/F. In particular the opposite oriented level-seven modular
curve has no F-points, whether or not it has global points elsewhere.

**Proof.** For the indicated traces the discriminant of characteristic-zero
Frobenius polynomial is a²−4q=−7, of exact 7-adic valuation1. Its reduction
modulo7 has a repeated nonzero root, but the reduced matrix cannot be
scalar: if an integral two-dimensional matrix is scalar modulo7,
its characteristic discriminant is divisible by49 (write M=rI+7N).
Thus Frobenius on E[7] is a nontrivial Jordan matrix.

Any E'/F with the same mod-seven module has unramified 7-torsion.
If it is potentially good, the mod-seven congruence subgroup of GL₂(Z₇)
is torsion-free, so its finite inertia is trivial and it has good reduction
by Néron–Ogg–Shafarevich. If it is potentially multiplicative, it is a
quadratic twist of a Tate curve. The mod-seven representation is an
extension of its two cyclotomic diagonal characters, up to a common
quadratic sign; on any Frobenius lift the two eigenvalues are ±1 and ±q
(with a common sign), which are distinct for q=2,4 modulo7. This contradicts
the nontrivial Jordan module. These two cases exhaust elliptic curves.
So E' necessarily has good reduction and matching mod-seven Frobenius.

When q=2 the Hasse interval permits traces only −2,−1,0,1,2, so the
trace is uniquely fixed by the residue ±1 modulo7. When q=4 the only
alternate trace with the same residue as +3 (resp. −3) is −4 (resp. +4).
An elliptic curve with trace ±4 over F4 has Frobenius scalar ±2 on its
Tate module: the characteristic polynomial has a double root ±2,
and Frobenius is semisimple; alternatively its endomorphism algebra
contains no nonzero nilpotents, so (π∓2)²=0 implies π=±2. Its mod-seven
matrix is scalar, impossible. Hence here also the ordinary trace
is uniquely fixed as an integer. Odd trace over an even finite field
means ordinary reduction.

Any ordinary elliptic curve over a finite field k of characteristic2
has a Weierstrass equation with a₁≠0 (the Hasse invariant), so scale to
a₁=1. A translation of x by a₃ kills a₃, then a constant translation
of y kills a₄. The resulting form is

    y²+xy=x³+a₂x²+a₆,  a₆≠0.

For two such normalized forms an origin-preserving Weierstrass isomorphism
must have scaling u=1 to preserve a₁, translation r=0 to preserve a₃,
and translation t=0 to preserve a₄; its only remaining change y↦y+s x
changes a₂ by s²+s and fixes a₆. Conversely these transformations are
isomorphisms. Thus isomorphism classes are exactly the two representatives
of the additive quotient k/{s²+s} for each a₆∈k*.

`ordinary.py` enumerates all the actual affine coordinates over F₂ and F₄,
adds the one point at infinity, and obtains traces:

    F₂: −1, +1;
    F₄: −3, −1, −1, +1, +1, +3.

In particular each of the required traces is realized by exactly one
k-isomorphism class (for F₄ the ±3 curves have a₆=1). So Ebar and E'bar
are isomorphic over the actual residue field, by an origin-preserving
isomorphism preserving the Weil pairing. Prime-to-2 reduction transports
this to a symplectic unramified 7-torsion module isomorphism. All other
F-equivariant isomorphisms differ from it by an element of the centralizer
of the nontrivial Jordan matrix in GL₂(F₇). That centralizer consists of
uI+vN with u≠0, N²=0, with determinant u² a square. All isomorphisms
therefore have square pairing multiplier.

No antisymplectic noncuspidal modular point exists. The projective modular
curve is smooth in characteristic zero. An F-rational cusp would have a
smooth one-dimensional local analytic disk over the infinite local field
F, containing noncuspidal F-points because there are only finitely many
cusps. Thus no F-point exists at all.

## Exact batch application, independent of higher descent

Read the 232 D31 and 100 D59 globally certified Bianchi elliptic model
labels, as in v435. For each model first construct an integral Weierstrass
model. At every dyadic place use an exact local minimal change of variables,
check the discriminant is a unit at good reduction and that every coefficient
is integral, and enumerate **all** affine x,y pairs over the actual residue
field, plus infinity. Independently compare the trace with PARI ellap.
The script `good2.gp` performs these checks and records the exact label,
base-prime residue tag, cardinality and trace for every positive case.

* D31: 96 good dyadic places checked, 52 positive labels at 52 places;
  46 are additional to the wild-inertia union of v435 (6 overlap at the
  label level, necessarily different places). The union is 172/232.
* D59: 58 good dyadic places checked, 12 positive labels at 12 places;
  all 12 are additional. The union is 26/100.
* Combined: 198 distinct labels out of 332 are known to have
  their opposite mod-seven orientation locally impossible by these two
  criteria, compared with 140 by wild inertia alone. We make no claim
  that the remaining 134 cannot be pruned by other criteria.

All finite field arithmetic and conductor/good-model tests are exact.
The previous source labels have already been certified globally; this
calculation does not infer modularity from finite traces.

Replay from workspace root:

    python bianchi-local-orientation-good2/ordinary.py
    rm -f bianchi-local-orientation-good2/good2-data.gp
    gp -fq bianchi-local-orientation-good2/good2.gp

The preceding v435 data define the wild-positive comparison set.
