# D903 level21: eight genuine elliptic realizations from mixed local index constraints

## Exact geometric and automorphic results

Let K=Q(a), a²−a+226=0 (discriminant −903). Define

  E: y²−(a+35)y
     = x³−(10a+92)x²+(6313−856a)x+235734−2205a.

Its conductor is the product P₃P₇ of the two ramified primes
over 3 and7, HNF [21,10;0,1]. It is multiplicative at both,
with exact local minimal discriminant exponents D₃=15,D₇=3.
It has good reduction elsewhere, notably one ordinary and one
supersingular reduction at the two split dyadic places (traces
−1 and −2). These Newton polygons cannot be interchanged by
a geometric isogeny, so E and its conjugate are not isogenous
over the algebraic closure. The construction is genuine, not
a base change or Q-curve construction.

Exact conductor and all 26 stored signed Hecke entries match
the following eight labels independently:

| base | twist δ | label |
|---|---|---|
| E | 1 | 21.1-a |
| E | −a−5 | 21.1-l |
| E | −3 | 21.1-k |
| E | 3(a+5) | 21.1-b |
| E^sigma | 1 | 21.1-c |
| E^sigma | a−6 | 21.1-j |
| E^sigma | −3 | 21.1-i |
| E^sigma | 18−3a | 21.1-d |

The pinned newforms source is
`newforms/newforms.903.1-100`, blob
934a9b720c111c34db7395963e85b6caee183510, rows7–10,15–18.
The eight labels are genuine rational non-CM, non-base-change
entries from the missing_curves status −1 catalogue. Source
metadata and trace digests are provided; raw bulk Hecke arrays
are not distributed.

The comparison below is strict Faltings–Serre, not a finite
trace-only inference and not based on a rational-list or
dimension-table completeness assumption. At a good split
prime over 47, the trace −8 gives discriminant −124,
a nonzero square in Q2 since −124=4(−31), −31≡1 mod8.
Thus rational Hecke trace algebra splits over Q2 (or, if
reducible, the two-character trace calculation gives rational
characters). This provides actual Q2-valued target Galois
representations and stable integral lattices, without needing
the recent p-adic-place compatibility preprint. Independently
Caraiani–Newton Theorem 7.1 (arXiv:2301.10509v4) proves forward
modularity of E using ordinary good dyadic trace −1, q=2,
discriminant −7 nonsquare mod5.

## Residual cubic and field arithmetic

For each of the eight target residual trace patterns the
certified complete sign/ray class enumeration gives a unique
S3 residual field and no C3-only alternative. In the base
embedding the sign squareclass is 11−a. The cubic subfield C/K
is given by
  f(x)=x³−x²−(a+3)x−a+11,
absolute polynomial
  P=x^6−2x^5−6x^4+28x³+217x²+378x+336,
embedding
  a=(-α^5+3α⁴+3α³−19α²−210α−204)/12.
Its class number is 16 and absolute discriminant −61850403468
(relative discriminant norm 84). The exact identity
  disc(f)=(11−a)(a/2−7)^2
gives the sign squareclass. C/K's Galois closure is unramified
outside 2,3,7. Both embeddings' 22 good odd Frobenius parities
are verified. Since the two odd conductor primes are
Steinberg up to unramified twist, prime-to-ℓ semisimplified
local-global compatibility (Varma, arXiv:1411.2520) implies
trivial finite WD inertia there and residual inertia of order
at most2. The residual cubic ray bounds therefore apply to the
actual automorphic 2-adic Galois representation. The unique S3
residual field comparison is independent of any hypothetical
elliptic realization.

## Mixed local index constraints and normalization

Write β=uα+vα² and γ=u+v(1−α), since Tr α=1. For distinct
conjugates i,j,k, β_i−β_j=(α_i−α_j)(u+v(1−α_k)).
The γ factor is, up to a common base scalar, an S-unit in C.
Take S all primes above 2,3,7,17: the last good prime is
necessary because the chosen integral α has nonmaximal index
there. K and C both have trivial S-class groups for this
S-support, so any uniform outside-S valuations arising from
global model choices can be absorbed into a base scalar.

Here is the ordered prime list of C used in the replay:

| i | p | absolute e,f | a residue | α residue |
|--:|--:|--|--|--|
|1|2|3,1|0|1|
|2|2|1,1|1|0|
|3|2|1,1|1|0|
|4|2|1,1|1|1|
|5|3|4,1|2|2|
|6|3|2,1|2|0|
|7|7|2,1|4|1|
|8|7|4,1|4|0|
|9|17|1,1|4|1|
|10|17|1,1|14|11|
|11|17|1,2|4|t|
|12|17|1,2|14|12|

At a≡0 dyadic place (S1) the α local cubic is totally
ramified degree3, disc valuation4, all pair differences
valuation 2/3. The good supersingular completed-square β
cubic over the unramified base dyadic field has Newton slope
−2/3 and discriminant valuation −4, so by local transitivity
all β pair differences have valuation −2/3. Thus normalized
γ valuation is −4≡2 mod3, giving the exact residue v₁=2
after common base scaling.

At a≡1 dyadic place C splits completely (S2,S3,S4). Two α
roots reduce to0, one to1. The close pair-difference valuation
is1 from disc valuation2, cross differences0. Good ordinary β
roots have one isolated valuation −2, two integral with pair
difference2 and cross−2. The isolated β root can be any of the
three α positions. Enumerate all three:
* isolated S4 (α singleton): γ valuations on (2,3,4)
  before common scaling are (−2,−2,1); differences relative
  S4 are (−3,−3).
* isolated S2: γ valuations (2,−2,−3); differences (5,1).
* isolated S3: γ valuations (−2,2,−3); differences (1,5).
These are all placements, not a presumed alignment of α and
β singletons.

At the bad odd p3 prime the α close pair is ramified,
pair-difference base valuation3/2 (disc valuation3),
cross valuations0. Its β multiplicative pair has valuation
D₃/2 and cross differences0, so
  v₅(γ)−2v₆(γ)=−(D₃−3)=−2k, k≥−1.
At bad p7 the α pair-difference base valuation1/2,
cross0, hence
  v₈(γ)−2v₇(γ)=−(D₇−1)=−2l, l≥0.
The integrality at the relative singleton forces these D's
odd; the conductor exponent by itself does not specify them.
The lower bound k≥−1 is intentional: D₃=1 would give k=−1.

At good 17 with a≡14, the α discriminant valuation2 gives
pair difference1 and crossing differences0, while all β
differences are units in a good odd minimal model. Thus
v₁₂(γ)−v₁₀(γ)=1. At a≡4 the α discriminant is a unit,
giving v₁₁(γ)−v₉(γ)=0. These are exact index corrections at
good places.

Normalize the singleton anchors in K prime order
(a=1 dyadic, a=0 dyadic, 3,7,17 a=4,17 a=14). The base
S-unit valuation HNF is
  [8,1,0,4,3,5;
   0,1,0,0,0,0;
   0,0,2,1,1,1;
   0,0,0,1,0,0;
   0,0,0,0,1,0;
   0,0,0,0,0,1].
We may choose v₄=r∈0..7, v₁=2, v₆=t∈0..1,
and v₇=v₉=v₁₀=0. The C-unit valuation matrix is
identity except rows1 and5, respectively
  (8,1,1,1,0,0,4,4,5,3,2,6),
  (0,0,0,0,2,1,1,1,1,1,0,0).
Row5 and v₅=2t−2k imply t=0 and unit exponent e₅=−k+l.
Row1 then gives r=6,2,2 for the three placements respectively.
In terms of the C S-unit generators the exponent family is

  (l−2,e₂,e₃,e₄,−k+l,0,0,−2l,0,0,0,1),

where (e₂,e₃,e₄) is respectively (3,3,6), (7,3,2), (3,7,2).
There remain two free valuations k,l and the two fundamental
unit exponents. All these exact HNF and local conditions
are recorded and checked by the replay.

## Exact bounded discovery and small model

The relative linear condition γ∈K+Kα is tested modulo1009
then exactly, for all three placements, −1≤k≤15, 0≤l≤15,
and two unit exponents in [-30,30]. This is 3,036,336
combinations; exactly two modular survivors are exact index
hits. The first (k=1,l=0) does not yield the requested
conductor/signed trace target in the subsequent twist check.
The second, placement1, k=6,l=1, fundamental unit exponents
(3,0), gives

  γ=(19−17a+(23+3a)α)/189.

Thus u=42−14a, v=−23−3a after multiplying by189. The exact
β cubic coefficients are
  A2=87a−1237,
  A4=59017a−65107,
  A6=5178565a+59222233.
Its discriminant support lies above2,3,7,17. The complete
64-element quadratic twist search on this support yields
d=27a−633 for target a. From the twisted square-completed
model with coefficients (d A2,d²A4,d³A6), the exact local-CRT
Weierstrass change
  [u,r,s,t]=[2a+74,3267a+1743,0,−676356a+61932]
gives the displayed integral model. This is a coordinate
change, not another twist. As predicted from k6,l1, its
local minimal discriminant exponents are D₃=15,D₇=3,
multiplicative at both. The global model need not be minimal
at every place; Tate's algorithm removes the extra apparent
discriminant valuation and computes the exact conductor.

This finite discovery search is bounded, not an exhaustive
classification of all possible elliptic curves. The strict
global proof of the particular found models does not depend
on solving the unbounded index form equation.

## Strict global comparison

The exact residue-sign ray computations for each target,
and exact S3 field parity checks for both base embeddings,
identify the common residual 2-division field. In C(S,2)
with primes above2,3,7 only, the dimension is11 (eight
S-prime generators, two fundamental units, −1; S-class
trivial); K(S,2) dimension5. The relative norm squareclass
map has rank5 and kernel dimension6. The exact quadratic
residue rows on this kernel at the following relative
degree-two primes have full rank6:
  base embedding (p,a residue):
  (17,14),(17,4),(19,18),(29,3),(41,37),(41,5);
  conjugate embedding:
  (17,14),(17,4),(19,2),(29,27),(41,37),(41,5).
All six underlying signed target traces agree for each of
the appropriate four candidates, and both rank tests are
replayed independently.

The strict S3 Faltings–Serre discrepancy argument is the
same as D183 61.1-d/g: scalar discrepancy trivial or residual
sign is a removable coboundary (sign via conjugation of a
trace-one order-three matrix); the two-dimensional W
component factoring through residual S3 is also removable
(H¹(S3,W)=0). A nonzero W on the residual kernel yields an
S4 discrepancy extension detected by a nontrivial norm-square
quadratic character of the cubic subfield. The full-rank
degree-two test detects a nonzero bit, forcing a trace
discrepancy at the underlying transposition Frobenius
(δ(g²)=cU and tr(δ(g)U)=c). This contradicts the checked signed
trace equalities. Hence all discrepancy possibilities are
eliminated, proving global character equality. No recent
p-adic-place preprint dependency is needed.

## Reproduction

Run
  python3 restore-input.py --manifest d903-source-manifest.json
  gp -q -f d903-residual-replay.gp
  gp -q -f d903-replay.gp
  gp -q -f -s 100M d903-index-local-sieve.gp
with PARI/GP 2.17.2. The generated d903-data.gp is a local
input restored from pinned public Git bytes, not a distributed
file. All eight exact models, conductors, signed traces,
local discriminant predictions, and both global comparison
ranks are replayed. The contribution is the explicit
geometric construction from automorphic residual constraints
with a strict comparison certificate, not a proof of
generalized Eichler–Shimura in all cases or a priority claim
over all literature.

