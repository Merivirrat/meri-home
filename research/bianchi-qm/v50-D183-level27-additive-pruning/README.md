# v50 — D183 level 27: four genuine realizations, additive odd-prime constraints

28 December 2026 (UTC+8). Independent arithmetic and discovery replays succeeded, including all four conductors, 100 signed traces, both cubic embeddings, predicted local discriminant branch and full rank tests. The pinned source entries were independently checked in v46.

## Exact result

Let K=Q(a), a²−a+46=0. The curve

  E: y²+(1−a)xy+(a−3)y
     =x³+(4a+3)x²−(21a+113)x+98a+542

has conductor P₃³, where P₃ is the ramified prime over 3
(HNF [9,3;0,3]), local Kodaira type IV* and minimal discriminant
valuation 9 there, and good reduction elsewhere. It realizes
2.0.183.1-27.1-a. Twist by 15−a realizes d; conjugate E^sigma
realizes c; its twist by 14+a realizes b. All four curves have
exact indicated conductor and all 100 published signed traces,
with global identification by complete S3 Faltings–Serre
comparison rather than a finite-trace-only inference.

At the two split good primes over 11, E has traces −5 and −4,
both ordinary, with geometric endomorphism fields Q(sqrt(−19))
and Q(sqrt(−7)). Thus E and E^sigma are not geometrically
isogenous. Also at the trace −4 place, characteristic polynomial
discriminant −28 is a nonzero square in Q2, so the rational
automorphic trace algebra splits at 2. In the reducible case the
two-trace identity instead gives rational characters, as in the
previous D183d proof. This supplies the actual representation
over Q2 needed for Faltings–Serre comparison. Independently,
Caraiani–Newton, arXiv:2301.10509v4 Theorem 7.1, applies for
forward modularity by good dyadic trace ±1 and Δ=−7 nonsquare
mod5. We do not use July2026 AHTW p-adic-place compatibility
in this proof.

The four labels are from John Cremona's public missing_curves
status −1 catalogue; their primary source rows are
`newforms/newforms.183.1-100`, Git blob
8dc1233924182a35514c085d99fd8fa619f8307f, lines19–22.
This is a concrete constructive resolution of those four
catalogue entries, not a universal Eichler–Shimura proof.

## Residual cubic and exact local index corrections

The certified residual-ray calculations give sign δ=−a−1
(up to conjugacy), quadratic sign field absolute polynomial
y⁴+3y²+48, and one anti-invariant cubic ray character over it.
The S3 field's cubic subfield C/K has defining polynomial

  f(x)=x³+(a−2)x+a−3,

absolute polynomial P=x^6−3x^4−5x³+48x²+99x+52 and
embedding a=(-α^5+α^4+2α³+α²−49α−46)/2.
Its class number is 8 and absolute discriminant −661876596,
relative discriminant norm 108. Indeed
  disc(f)=(−a−1)(5a/2−2)^2.
The Galois closure is unramified outside 2,3. The 97 stored
good odd prime splitting parities are checked separately for
both K embeddings. The residual ray enumeration for each
target is exhaustive without geometric dyadic local assumptions:
at 3 the complete allowed cubic-character conductor bound from
local unit logarithms is used, at other places the usual tame
ramification bound. Thus the actual automorphic residual
representation, not merely an elliptic hypothesis, has the
same S3 field. Odd trace and absence of cyclic alternatives
force S3.

Let β=uα+vα². For any conjugate roots α_i,α_j,α_k,
  β_i−β_j=(α_i−α_j)(u−vα_k)
since Tr α=0. Put γ=u−vα. As in the earlier index-form
construction, after a common base scalar γ can be made an
S-unit. We take S to include all primes over 2,3,191, not
only conductor support: the discriminant of f has valuation
2 at the good prime over 191 with a≡39, a nonmaximal index
effect that requires a precise correction. K's S-class group
is trivial, so uniform valuations outside S can be removed by
a global base scalar. The S-class group of C is also trivial.

The C primes in the replay order and local residue data are:

| i | p | absolute e,f | a residue | α residue |
|--:|--:|--|--|--|
|1|2|2,1|1|1|
|2|2|1,1|0|1|
|3|2|1,1|1|0|
|4|2|1,2|0|t|
|5|3|6,1|2|1|
|6|191|1,1|153|65|
|7|191|1,1|39|101|
|8|191|1,2|153|t|
|9|191|1,2|39|45|

At a≡1 dyadic prime f has a quadratic ramified pair and
singleton; the α pair-difference valuation is 1 and cross
differences have valuation zero. Good ordinary β has pair
difference valuation 2 and cross difference −2, yielding
v₁(γ)−2v₃(γ)=−6.
At a≡0 dyadic prime f is maximal with unramified quadratic
pair and singleton; all α differences are units. The same
ordinary β conditions yield v₄(γ)−v₂(γ)=−4.
Here v_i is the normalized valuation at the indexed C prime.

At good odd 191 the α pair over a≡39 has mutual difference
valuation 1 and cross differences zero; β differences in a
good minimal chart are units. Thus v₉(γ)−v₇(γ)=1. At the
other place a≡153, f is maximal and v₈(γ)−v₆(γ)=0.
These are exact relative index-form constraints, not heuristic
bounds.

## New finite additive local constraint (conductor exponent 3)

Here is the relevant extra constraint for odd residue
characteristic, a transitive local 2-division cubic, and
conductor exponent 3.

A curve with potentially multiplicative reduction over an odd
residue characteristic local field is a quadratic twist of
a multiplicative Tate curve. The possible quadratic ramification
is tame, so there is no Swan term; its conductor exponent
is 1 (multiplicative) or 2 (additive potentially multiplicative).
Hence exponent 3 forces potentially good additive reduction.
For a minimal regular model, Ogg's formula is
  f = D + 1 − m
where D is minimal discriminant valuation and m is number of
geometric irreducible special-fibre components. The potentially
good additive Kodaira types II,III,IV,I0*,IV*,III*,II* have
component counts 1,2,3,5,7,8,9. Thus f=3 requires
  D ∈ {3,4,5,7,9,10,11}.
This is an application of Ogg's conductor-discriminant formula
and the Kodaira–Néron table, not a new proof of those results.

At our P₃ the local cubic C/K is totally ramified degree3.
A transitive action on its three roots is transitive on the
three unordered pairs (identify a pair with its omitted root).
Thus all pairwise differences have the same base valuation.
The α discriminant has valuation 3, hence each difference
valuation 3/6=1/2. For minimal β all three difference valuations
are D/6 because residue 3 is odd and Δ differs from cubic
discriminant by the unit16. Their ratio corresponding to γ
has valuation (D−3)/6 on the base-value scale, so normalized
valuation in the local degree-three cubic is (D−3)/2.
Since that valuation is integral, D must be odd. Multiplication
by a base local scalar changes the γ valuation by a multiple
of 3. Denote its normalized value modulo3 by t. Then the
candidate D's are:
  t=0: D=3 or9;
  t=1: D=5 or11;
  t=2: D=7.

This provides a finite and reusable local condition from the
conductor and the residual cubic at an additive odd prime;
it does not claim to determine D from the conductor alone,
nor treat every additive level. The argument applies as
stated when the local cubic is totally ramified degree3 and
exponent3. The resulting model indeed has Kodaira IV*, D=9,
in the predicted t=0 branch.

## Constructive normalized S-unit search

The K singleton valuation lattice on primes ordered
(a≡1 dyadic, a≡0 dyadic, P₃, 191 a≡39, 191 a≡153)
is
  [8,1,4,3,5; 0,1,0,0,0; 0,0,1,0,0; 0,0,0,1,0; 0,0,0,0,1].
Normalize v₃=r mod8, v₂=v₆=v₇=0, and v₅=t mod3;
the other v_i follow from the local equations above.
The C S-unit valuation matrix is identity except its first
row (8,1,7,2,4,5,3,2,6). The target valuations are
  (2r−6,0,r,−4,t,0,0,0,1).
The first S-unit exponent equals (-5r−4t−4)/8. Integrality
forces exactly the three residue cosets:

| t | r | S-unit exponents |
|--:|--:|--|
|0|4|(-3,0,4,-4,0,0,0,0,1)|
|1|0|(-1,0,0,-4,1,0,0,0,1)|
|2|4|(-4,0,4,-4,2,0,0,0,1)|

Only the two fundamental unit exponents remain unbounded.
The modular relative-linear test (γ lies in K+Kα), searching
both within [-100,100] in each coset, checks 121203
combinations. Exactly one modular survivor is an exact hit,
t=0, unit exponents (-1,1):
  γ=(-7+9a+(-9+7a)α)/16.
Thus u=-7+9a, v=9-7a after multiplying by16. The exact
cubic of β has coefficients
  (32a+608, 14455a+55303, 1200302a−9221170).
The expanded S-unit quadratic twist search yields d=37a+85
for label a; after twisting, a local CRT principal normalization
(as proved in [v49 D183 level61-d/g](../v49-D183-second-level61-orbit/)) gives the displayed small equation
by the exact change
  [u,r,s,t]=[2a−78,−963a+2413,39a+7,−251140a−161988].
It is a coordinate transformation, not a further twist.
The model is not globally minimal at one dyadic prime, which
has apparent discriminant exponent36 and good local reduction.
The actual p3 local minimal exponent9 and conductor exponent3
are verified, not inferred from the congruence alone.

This discovery scan is bounded. The global proof of the
particular found curves does not require excluding all other
unbounded S-unit parameters.

## Strict global identification

For the base and conjugate cubic embeddings separately we
compute K(S,2) and C(S,2) where now S is only primes dividing
2 and3 (the auxiliary index prime191 is removed). The certified
dimensions are 4 and8, respectively (C class number8,
S-class trivial, five primes, two fundamental units, minus
one). The relative norm squareclass matrix has rank4,
so its norm-square kernel has dimension4.

For the base embedding the relative degree-two primes of C
above (p,a mod p)=(17,10),(19,6),(23,0),(5,inert)
give independent quadratic residue rows of rank4 on that
kernel. For the conjugate embedding they give
(17,8),(19,14),(23,1),(5,inert), again rank4. These exact
rank tests are independently replayed, and all four candidate
curves have the signed Hecke entries at these and every
other stored prime.

The S3 Faltings–Serre argument is identical to the [v49 proof for D183 61.1-d/g](../v49-D183-second-level61-orbit/): at maximal congruence precision a trace-zero
discrepancy cocycle decomposes as scalar plus irreducible
two-dimensional W. The scalar character is trivial or the
residual sign, as the odd-trace sign kernel proves; sign is
an inner coboundary in M2 (conjugate an order-three
trace-one matrix). If the W cocycle factors through S3 it is
a coboundary, since H¹(S3,W)=0. Otherwise it produces an
S4 extension, detected by a nontrivial norm-square
quadratic character of the residual cubic field. The full
rank4 degree-two-prime test forces one nonzero bit, which
would force a signed trace discrepancy at the underlying
transposition Frobenius: with residual U=[[1,1],[0,1]] and
trace-zero discrepancy [[a,b],[c,a]],
δ(g²)=cU and tr(δ(g)U)=c. This contradicts the verified
trace equalities. Thus no discrepancy at any precision,
and the global semisimplified characters agree. There is
no dependence on a Bianchi newspace dimension table or
the July2026 p-adic-place local-global preprint.

## Reproduction and source handling

Run
  python3 restore-input.py --manifest d18327-source-manifest.json
  gp -q -f d18327-residual-replay.gp
  gp -q -f d18327-replay.gp
  gp -q -f -s 100M d18327-index-local-sieve.gp

with PARI/GP 2.17.2. The upstream source rows are restored
from the pinned public Git blob and verified by exact Git
SHA and per-row trace digest; d18327-data.gp is local
generated input, not distributed copyrighted bulk data.
The four exact missing-label realizations and local
additive search restriction are the contribution of this
release. No claim of universal generalized Eichler–Shimura
or priority over all literature is made.


The bounded scan independently returned exactly 121203 tests and the one hit. The four missing level-27 labels were distinct from the earlier D183 level9/16 preprint exclusions (see [the priority audit](../priority-audit-v36-v43/)); neither absolute first-in-literature nor novelty of Ogg's formula is claimed. The general method is a targeted application of these established local facts to a residual-field constrained S-unit search.
