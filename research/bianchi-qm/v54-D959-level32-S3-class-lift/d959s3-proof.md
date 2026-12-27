# D959 level32, S3 branch: four final genuine catalogue realizations

## Result

Over K=Q(a), a²−a+240=0 (discriminant −959), consider

  E: y²−axy = x³+(a+62)x²+(297−17a)x+308a+5228.

Its conductor is [16,0;0,2] (norm32), with multiplicative
reduction at a≡1 over2, conductor exponent1 and minimal
discriminant valuation5; at a≡0 over2 it has additive
conductor exponent4, Kodaira I3*, minimal discriminant
valuation11 and v(j)=1. Hence the latter is potentially good
even though its Kodaira symbol is I_n* (a significant dyadic
nuance). The curve realizes 2.0.959.1-32.2-b. Its twist by
255a−3823 realizes 32.2-a; conjugate E^sigma realizes 32.5-a,
and its twist by −255a−3568 realizes 32.5-b. All25 stored
signed entries and the exact conductors are verified for
each. The nontrivial global identification follows from the
strict S3 Faltings–Serre test below; no recent p-adic-place
local-global preprint or Bianchi dimension-table assumption.

The two split good primes over5 have traces −1 and3, both
ordinary, geometric endomorphism fields Q(sqrt(−19)) and
Q(sqrt(−11)); hence E and E^sigma are not geometrically
isogenous. Good prime over3 trace2,q3 gives discriminant
−8 nonsquare mod5 and forward modularity independently by
Caraiani–Newton arXiv:2301.10509v4 Theorem7.1.

Source rows29,30,33,34 of `newforms.959.1-100`, public Git
blob 588f4cdeb3fe6b91235e9bfe247adffacd7fec40. These are
the four remaining S3 labels of D959, distinct from the
12 rational-2 labels handled earlier. They were status −1
in the pinned missing_curves catalogue.

## Residual field and rational 2-adic representation

The exact certified ray enumeration of each target gives
8 odd good-prime entries, no cyclic cubic candidate, a
single S3 sign field and a single anti-invariant cubic
character over it. The cubic subfield C/K is defined by
  f=x³−x²+a x+3a−16,
absolute polynomial
  P=x^6−2x^5+2x⁴−30x³+269x²+1424x+2368,
embedding
  a=(-α⁵+5α⁴−17α³+29α²−304α−512)/52.
It has class number36, absolute discriminant −56446341056,
relative discriminant norm64, so its S3 Galois closure
ramifies only above2. The exact sign squareclass in the
base embedding is δ=−6090208a+289934304, with
  disc(f)=δ(4975a/9437184+8591/589824)².
All23 stored good odd-prime parities are independently
checked in both embeddings.

There is no split-Q2 Frobenius witness among the stored
entries. The rational Q2 form follows instead from cyclic
cubic exclusion as in the D111507 argument. If the rational
trace algebra of the absolutely irreducible 2-adic
representation were division quaternion, its compact
image would lie in maximal-order units, and reduction
in F4^* would be a cyclic cubic character. Reduced trace
mod2 equals finite-field trace in F4, so each odd
Hecke trace forces a nontrivial value. Since all target
levels have support only2, this cyclic cubic field would
be unramified outside2. Its inertia at a dyadic split
Q2-place cannot be nontrivial (order3 is tame and the
local residue field F2 has no tame abelian cubic
quotient). Hence it would be an unramified cyclic cubic
character of the class group of K. Here class number36
does allow such a character; crucially, the exact
ray-parity test eliminates every such cubic character
for the given targets (C3 ray dimension1, zero survivors).
This excludes division without assuming class number
prime-to3. If the global semisimple representation
were reducible, its two distinct characters would be
defined over a field of degree≤2 by evaluating traces
at g,h,gh with distinct eigenvalues at g. Their residual
values either lie in F2 (all traces even) or F4 with
determinant1 (again a cyclic cubic character excluded
by parity). Repeated characters have even trace too.
Thus a split absolutely irreducible Q2 form exists,
with a stable Z2 lattice. Its odd residual trace and
absence of a C3 alternative force S3, and the complete
ray enumeration identifies its unique residual field.
This uses only unramification outside the level and2,
not any dyadic-local compatibility assumption.

## Local index-form constraints: dyadic additive gap

Write β=uα+vα²; since Tr α=1,
γ=u+v(1−α) gives
β_i−β_j=(α_i−α_j)(u+v(1−α_k)).
Use S all primes of C over2,13: 13 is only an auxiliary
good-place index correction, not target conductor support.
Both K and C have trivial enlarged S-class groups, so
common base scalar normalization of γ into these S-units
is valid. The true strict-comparison S-support over2
is smaller, and its class group is nontrivial; it will
be handled separately below.

The C primes over2 are:
|i|relative e,f|a residue|α residue|
|---:|---|---|---|
|1|2,1|0|0|
|2|2,1|1|1|
|3|1,1|1|1|
|4|1,1|0|1|

At the multiplicative a≡1 dyadic place the α cubic has
all roots coinciding in residue, a local singleton and
ramified conjugate pair, and discriminant valuation5.
The equal crossing distances κ and pair distance λ are
positive half-integers, λ≥κ, with 4κ+2λ=5. Necessarily
κ=1/2, λ=3/2. A multiplicative minimal β at this dyadic
place has crossing valuation −2 and pair valuation
2+D_mult/2. Hence the normalized C index factor difference
  v₂(γ)−2v₃(γ)=−D_mult−6=−2k−7,
where D_mult is odd (integrality at singleton) and k≥0.

At the additive a≡0 place, α has pair λ_α=13/2
and crossing κ_α=0, from discriminant valuation13
and distinct simple/pair residues. Denote β's local
cross and pair valuations by κ_β,λ_β. They satisfy
λ_β≥κ_β by the ultrametric inequality, and are invariant
in their difference under twist/scaling by a base scalar.
Write the integral relative-index gap
  J=v₁(γ)−2v₄(γ)=13−2(λ_β−κ_β)≤13.
If β is potentially multiplicative, it is a local
quadratic twist of a multiplicative Tate curve, for
which the gap of pair and cross valuations is
4+D_Tate/2 (absolute dyadic ramification index1).
Therefore J=5−D_Tate≤4. If potentially good, do NOT
use the odd-residue Kodaira restriction here:
in residue characteristic2 a potentially good curve
can have Kodaira symbol I_n*, and this very example
does. Working in any integral minimal β chart,
completed-square cubic roots have valuation at least−2:
for an x-root of smaller valuation the x³ term would
be uniquely least valuation. Thus κ_β≥−2 and
  D_β=4+4κ_β+2λ_β=17−J+6κ_β.
The actual β discriminant and Kodaira type are checked
after construction. In the discovery sieve we simply
search all integers J in [−30,13], not a falsely
exhaustive potentially-good type list. This is a
bounded range, with rigorous upper bound J≤13;
the lower cutoff is search-only, not a theorem.

At good13 with a≡5 the two α roots reducing to2
give λ=2 from disc valuation4, cross0. β has all
unit differences in a good odd minimal chart.
Therefore v₈−v₇=v₁₀−v₇=2 (C-prime indices 7,8,10,
singleton and split pair). At the other good place
a≡9, f is maximal; the three γ valuations v₅,v₆,v₉
are equal. These exact good-prime corrections are
needed for the true hit.

The base singleton scaling HNF in order (dyadic a1,
dyadic a0,13 a5,13 a9) is
  [9,1,1,0; 0,1,0,0; 0,0,4,1; 0,0,0,1].
Normalize v₃=r∈0..8, v₄=0, v₇=t∈0..3, v₅=0.
Rows1 and5 of the C S-unit valuation matrix are
(9,1,1,8,1,1,0,0,1,0), (0,0,0,0,4,3,1,1,3,1);
other rows are identity.
Row5 gives 4e₅=−3t−4, so t=0 and e₅=−1.
The exact normalized C S-unit exponent vector is
  [(J−3r+2k+8)/9, 2r−2k−7, r, 0, −1, 0, 0, 2, 0, 2],
with integrality of the first exponent imposed.
Remaining variables are J≤13, k≥0, r mod9 and
the two fundamental unit exponents.

## Discovery and exact model

Search all integers J∈[−30,13], k∈[0,20], r∈[0,8]
subject to first-exponent integrality, unit exponents
within [-35,35], using the modular relative index
condition γ∈K+Kα. Total 4,657,884 tests, nine modular
survivors, exactly one exact hit:
J=6,k=2,r=6, unit exponents(3,0), giving
  γ=16+a+9α.
With Tr α=1 this means u=a+25,v=−9. The exact β
cubic coefficients are
  A2=−19a−16, A4=−905a−1872, A6=−183637a−3397456.
The square-completed base's discriminant support is
only2,13. Complete supported twist enumeration gives
d=−2 for label b. From the twisted cubic model the
global integral coordinate transformation [4,−6a,−2a,0]
yields the displayed small generalized equation.
There is one nonminimal dyadic contribution removed
locally. The predicted multiplicative D_mult=2k+1=5
is exactly verified. The additive gap J=6 rules out
potential multiplicative reduction; the actual
curve has v(j)=1 and Kodaira I3*, D=11, f=4, as
directly checked by local minimization. This discovery
scan is bounded; the resulting model is proved
by exact arithmetic and global comparison, not by
exhausting all unbounded S-unit configurations.

## Strict S3 comparison: nontrivial S-class lift

For the global comparison use the true S-support over2
only. Here C has class group cyclic36 and S-class
quotient cyclic4, not trivial. The complete Kummer
squareclass group must include the S-class 2-torsion
lift, not just the ordinary S-units. It has dimension8
(two fundamental units, −1, four S-unit generators,
one lift). The base K(S,2) dimension is4.

In the certified class group coordinates for C the four
dyadic prime class vectors are [4,32,32,4] modulo36.
A generator I₀ of C's S-class quotient has the exact
integral-basis HNF
  [6,5,4,5,4,2;
   0,1,0,0,0,0;
   0,0,2,0,0,1;
   0,0,0,1,0,0;
   0,0,0,0,2,1;
   0,0,0,0,0,1].
The class of I₀^4 is4 in C36. Multiplying by the fourth
dyadic prime to power35 gives a principal ideal,
since 4+35·4≡0 mod36. Its explicit generator is
  Γ=16593α⁵/676−3403α⁴/26+137129α³/338
    −42039α²/26+7058317α/676+1077585/169.
The exact ideal identity (Γ)=I₀^4 S₄^35 is verified.
Outside S the valuations of Γ are even, with half
divisor corresponding to I₀², the nontrivial order-two
S-class. This is the required lift. All 255 nontrivial
products of the eight proposed generators are directly
checked nonsquare in C. In the fixed base basis
  HK=(-1,a−17,2,182032a+5957616)
the norm of this lift is nontrivial squareclass mask13:
  N_C/KΓ=2912512a−98234368
       =(-2(182032a+5957616))
         (-11377a/147456+23983/9216)^2.
In particular, ignoring the S-class lift would have
given an incorrect norm computation even though the
resulting kernel happens not to use Γ in this basis.

The exact relative norm squareclass matrix rank is4,
hence kernel dimension4. Use normalized local quadratic
residue symbols for kernel elements at good places
(remove even valuations using a local uniformizer;
this avoids treating a nonunit as a nonsquare just
because a class lift has an even valuation there).
Relative-degree-two primes over the following
base K primes provide rank4:
  (3,a=0),(7,a=4),(41,a=39),(41,a=3).
Both embeddings' matrices are independently replayed,
each rank4. Exact signed target traces agree at all
these places for the appropriate candidate, as well
as the remaining stored entries. By the S3
Faltings–Serre discrepancy lemma proved in the
D18361-d/g release, the scalar part is removable
(sign coboundary or trivial), and a nontrivial W
part would give an S4 extension corresponding to
a nontrivial norm-square character on C. The full
degree-two residue rank detects such a character,
forcing a trace discrepancy at the original
transposition Frobenius, impossible. Thus the
representations have globally equal characters.

## Reproduction

Run
  python3 restore-input.py --manifest d959s3-source-manifest.json
  gp -q -f d959s3-residual-replay.gp
  gp -q -f -s 100M d959s3-replay.gp
  gp -q -f -s 100M d959s3-index-local-sieve.gp
in the release directory, tested PARI/GP 2.17.2.
Generated d959s3-data.gp is local pinned-source input,
not a distributed file. All four exact models, local
multiplicative and additive reduction data, source
traces, class-group lift, norm squareclasses and
both strict rank comparisons are checked. There is
no new preprint dependence. The exact local classes
and bounded discovery search are not a general
solution of all additive dyadic levels.

