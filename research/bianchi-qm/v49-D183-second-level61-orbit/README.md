# v49 — D183 level 61, second genuine missing orbit (d,g)

28 December 2026 (UTC+8). Independent discovery and arithmetic replays passed, and the source rows were among those independently checked in v46. Only d/g count as missing new labels; e/f were already catalogued.

## Exact result

Set K=Q(a), a²−a+46=0 (discriminant −183). The explicit curve

  E: y²+(1−a)xy=x³+(a−4)x²+(69−8a)x+20a−74

has conductor ideal [61,30;0,1] and minimal discriminant exponent 3
at this ramified prime over 61, with good reduction elsewhere.
It realizes 2.0.183.1-61.1-d; its quadratic twist by
δ=15−a realizes 2.0.183.1-61.1-g. All 100 signed stored Hecke
entries and exact conductors for both are verified. These are the
second missing genuine orbit of this level, distinct from the
previously constructed a,b,i,j orbit. The already catalogued e,f
are not new missing labels: direct checks also give E^sigma→f and
its twist by 14+a→e. Those are controls only.

At the two good split primes over 11 the traces are −2,−4, both
ordinary; the ordinary geometric endomorphism algebras of the
reductions are Q(sqrt(−10)) and Q(sqrt(−7)). They differ, so E and
E^sigma cannot be geometrically isogenous. This also gives a
distinct-root Q2 Frobenius polynomial at the trace −4 place:
discriminant −28=4(−7), and −7≡1 mod8 is a square in Q2. The
rational Hecke Galois trace algebra therefore splits over Q2
(or, in the reducible case, its two characters are rational by
the two-trace formula). This yields a rank-2 Q2 representation
for the automorphic target without the recent p-adic-place
compatibility preprint. Caraiani–Newton Theorem 7.1
(arXiv:2301.10509v4) independently gives forward modularity
using good dyadic trace ±1, q=2, discriminant −7 nonsquare mod5.

The global target identification below uses a full S3
Faltings–Serre comparison; no Bianchi full-dimension or
rational-list completeness assumption is used.

## Pinned source and residual field

The two source entries are in
`newforms/newforms.183.1-100`, public Git blob
8dc1233924182a35514c085d99fd8fa619f8307f, lines 46 and 49.
They are status −1 in the pinned July 2025 missing_curves catalogue.
Controls e,f are source lines 47 and 48. The source manifest contains
only row metadata, digests and blob pins; no bulk upstream Hecke
arrays are distributed.

The certified residual sign and cubic-ray replay, applied to d
and g separately, yields:
* 38 odd traces away from 2 and level; cyclic C3 candidate absent.
* unique quadratic sign δ=a−31, M with absolute polynomial
  y^4+61y²+976 and discriminant 32685264.
* unique anti-invariant cubic ray character, actual conductor one
  over M, yielding the S3 field whose cubic subfield C/K has
  relative polynomial f(x)=x³+5x−2a−12 and absolute polynomial

  P(x)=x^6+10x^4−26x³+25x²−130x+352,

  with embedding a=(α³+5α)/2−6.

The exact product f·f^sigma=P, irreducibility, discriminant
disc(f)=(a−31)(2a+10)², and class number of C are replayed.
C has absolute discriminant −5981403312, class number 8,
relative discriminant norm 976=16·61. Its Galois closure is
unramified outside 2 and 61. All 97 stored good odd prime parities
match the splitting type. In particular the known elliptic
candidate's 2-division field is the unique residual S3 field of
the automorphic target: see the explicit construction below.

For the automorphic representation at ℓ=2, prime-to-ℓ local-global
compatibility (I. Varma, arXiv:1411.2520) gives trivial finite WD
inertia at the odd level-exponent-one prime 61 (Steinberg
unramified twist), hence residual inertia group of order at
most two. Thus cubic ramification cannot occur there. The exact
sign/ray enumeration is valid for the automorphic representation
itself, not only for an elliptic hypothesis. A stable Z2 lattice
exists as usual. Odd good traces and absence of cyclic cubic
possibilities force residual image S3. Rationality at 2 was
proved above using the Q2 split Frobenius polynomial.

## New local index-form correction at a good odd prime

Take β=uα+vα² in the cubic field. Its relative index form factor
is γ=u−vα (because Tr α=0): for conjugates i,j,k,
  β_i−β_j=(α_i−α_j)(u−vα_k).
After multiplying β by a base-field scalar, γ is an S-unit where
S contains every prime above 2,61,19. The extra prime 19 is
essential, despite the desired curve having good reduction there:
disc(f) has valuation 2 at the base prime over 19 with a≡14,
so the chosen integral α is not maximal at that good place.
Ignoring the index-form correction there would discard the
actual solution. The S-class group of K is trivial for this
S-support, so a common base scalar can remove any uniform outside-S
valuation of the index factors.

In the order S1..S10 used by the replay, the primes of C are:

| i | rational p | absolute e,f | a residue | α residue |
|--:|--:|--|--|--|
|1|2|2,1|0|1|
|2|2|2,1|1|1|
|3|2|1,1|1|0|
|4|2|1,1|0|0|
|5|61|4,1|31|10|
|6|61|2,1|31|41|
|7|19|1,1|14|14|
|8|19|1,1|6|10|
|9|19|1,2|14|12|
|10|19|1,2|6|t|

At each dyadic prime the α cubic has a singleton root and a
quadratic pair. Cross differences have valuation zero; the
pair-difference base valuation λ is 5 for a≡1, 1 for a≡0,
as the corresponding valuations of disc(f) are 10 and2.
At good ordinary reduction of β, the two pair roots are integral
and their mutual difference has valuation 2, while the singleton
root has valuation −2 and both cross differences valuation −2.
(The ordinary 2-division Newton polygon and discriminant
Δ/16 give these.) In the quadratic-pair prime of C the index
factor corresponding to a cross difference is scaled by relative
ramification index 2. Thus
  v_2(γ)−2v_3(γ)=2,
  v_1(γ)−2v_4(γ)=−6.
Here subscripts indicate S-indices, not rational primes.

At the good p19 place a≡14, α has one simple root and two roots
reducing to a double root in an unramified quadratic extension;
the α pair-difference valuation is 1 and crossing valuations
zero. All β differences are units in a good odd minimal chart.
Thus v_9(γ)−v_7(γ)=1. At the conjugate base place the α discriminant
is a unit, giving v_10(γ)−v_8(γ)=0.
At bad prime 61 the α pair-difference base valuation is 1/2,
cross differences zero. For the desired multiplicative β, the
pair-difference valuation is D/2 where D is the minimal
discriminant exponent; the other two differences are units.
Consequently v_5(γ)−2v_6(γ)=−(D−1)=−2k, where k≥0 is integral.
This parity restriction follows from integral valuations of the
index factor at the relative singleton, not from the conductor
alone.

The base S-unit valuation lattice, on the singleton primes in
order (3,4,6,8,7), has HNF
  [8,1,4,6,2; 0,1,0,0,0; 0,0,1,0,0; 0,0,0,1,0; 0,0,0,0,1].
Thus normalize v_3=r∈[0,7] and v_4=v_6=v_7=v_8=0.
The C S-unit valuation lattice is identity except for first row
(8,1,1,7,4,4,6,2,4,4). The local difference equations imply
  v(γ)=(-6,2r+2,r,0,-2k,0,0,0,1,0).
Integrality of the first S-unit exponent gives 8|(3r+12), hence
r=4, and therefore the only remaining valuation parameter is k:
  γ=S1^(k−3) S2^10 S3^4 S5^(−2k) S9 ε1^m ε2^n,
where Si here denotes the corresponding exact PARI S-unit
generator and εi the two fundamental units of C.

The modular relative-index-form test in the six-dimensional
absolute algebra, requiring zero coordinates on α²,aα², searches
0≤k≤60, |m|,|n|≤50 (bounded). Its exact hit k=1,(m,n)=(-2,5)
is

  γ=(31−a)/61 + (171−37a)α/488.

Taking u=248−8a, v=−171+37a after multiplication by 488 gives β.
Its exact cubic coefficients (A2,A4,A6) are
  370a−1710,
  −559309a+3314435,
  −1012502400a+973727872.
Enumerate twists unramified outside 2,19,61; the matching twist is
d=−25a−201. These are discovery calculations, not claims of an
unbounded completeness theorem. The resulting actual model has
D=3 at 61, exactly predicted by k=1.

## Small integral model via local CRT normalization

Starting from the square-completed model with coefficients
(d A2,d² A4,d³ A6), use exact Weierstrass changes [u,r,s,t]:
  [a−31,0,0,0],
  [1,−270−3a,0,0],
  [2a+10,−234a−79,1−15a,0],
  [1,0,5,0].
Their composition gives the displayed small generalized model.
These are coordinate changes, not additional twists.

The third change was found by a reusable local-to-global
normalization. If locally suitable changes are [u_P,r_P,s_P,t_P]
and a principal global u has v_P(u)≤v_P(u_P) at all places, the
local model with u replacing u_P remains integral. Choose global
r,s,t using ideal CRT with congruences
  r≡r_P mod P^(2v_P(u)),
  s≡s_P mod P^v_P(u),
  t≡t_P+s_P(r−r_P) mod P^(3v_P(u)).
These ensure the difference of the two coordinate changes is an
integral Weierstrass change after dividing by u. Consequently the
global result is integral. This technique works even when there is
a nontrivial ideal-class obstruction to a globally minimal model.
For this example, maximization among available principal scale
ideals produced u=2(a+5); the reduced CRT representatives are
exactly r,s,t displayed above. The remaining apparent dyadic
discriminant exponent 12 is nonminimal and removed locally; the
conductor is nevertheless exactly the target.

## Strict global comparison

For the two rank-2 Q2 representations with common residual S3
representation and equal determinant, use the usual
Faltings–Serre discrepancy method. Suppose their traces differ and take the smallest 2-adic valuation r of a trace discrepancy. Absolute irreducibility of the common residual S3 representation and equality of traces modulo 2^r give matrix conjugacy modulo 2^r by the Serre–Carayol trace-determination lemma (as in [v37](../v37-D399-genuine-elliptic-inverse/)). At the next precision, the difference cocycle with values in M2^0(F2) decomposes into scalar
and irreducible two-dimensional W components. Here
  W={[[a,b],[c,a]] : a+b+c=0}.
The scalar component is a quadratic character. At an order-three
residual element the W component contributes zero to the trace
discrepancy; equality of traces at all odd-trace tests forces the
scalar character to vanish at them. The exact sign-kernel
calculation shows it is trivial or residual sign. The sign
cocycle is an inner coboundary in M2(F2): conjugate by a lift of
a trace-one order-three matrix, whose difference under a
transposition is I. Also H¹(S3,W)=0, since the normal C3 has odd
order and W^C3=0. If the W restriction to the residual kernel is
zero, its cocycle factors through S3 and can thus be removed.
Otherwise its kernel image is all W by irreducibility, giving an
S4 extension W⋊S3.

Any such S4 discrepancy extension gives a nontrivial norm-square
quadratic character of the residual cubic field C (see also the block-swap transfer proof in [v39](../v39-D260-genuine-elliptic-inverse/)): identify W
with the three-coordinate sum-zero module over F2, and on the
point stabilizer of the specified cubic field project to the
fixed coordinate. The induced quadratic character has trivial
corestriction because the coordinate sum is zero. It is
unramified outside primes over 2 and61. At a prime of C of relative
residue degree two over a K prime (residual transposition), its
quadratic residue bit, if nonzero, means δ(g²)≠0 on this
coordinate. For the residual matrix U=[[1,1],[0,1]] and trace-zero
δ(g)=[[a,b],[c,a]], we have δ(g²)=cU and
tr(δ(g)U)=c. Hence a nonzero degree-two bit forces a trace
discrepancy at the original K Frobenius. Exact signed trace
agreement forbids this.

The certified C(S,2) dimension for S above 2,61 is 9 (two
fundamental units, −1, six S-prime generators; S-class trivial);
K(S,2) dimension 4. The exact relative norm squareclass matrix
has rank 4, hence the norm-square kernel has dimension 5.
Exact independent quadratic residue rows on that kernel are
supplied by the relative-degree-two primes of C above (p,a mod p)
  (11,5), (13,11), (13,3), (17,8), (19,14).
These have rank 5, eliminating every nonzero norm-square class.
The scalar and W discrepancy possibilities are therefore
eliminated at every 2-adic precision; characters are equal globally.
The same residual field and test rows apply to both d and g,
whose signed traces are independently checked. This is the strict
comparison, not a finite-trace-only inference.

## Reproduction and scope

Run
  python3 restore-input.py --manifest d183d-source-manifest.json
  gp -q -f d183d-residual-replay.gp
  gp -q -f d183d-replay.gp
  gp -q -f -s 100M d183d-index-local-sieve.gp
with PARI/GP 2.17.2. The generated d183d-data.gp is a local
input restored from pinned public blobs, not for publication.
The upstream data licence is not established. Our model resolves
the two indicated previously missing catalogue labels by a strict
global comparison. This is not a universal proof of
generalized Eichler–Shimura and no priority over all literature
is asserted.


This is a direct no-preprint-dependency comparison for the two remaining D183 level-61 labels. The earlier December 12 D183 preprint addresses different levels (9 and 16, as documented in our [priority audit](../priority-audit-v36-v43/)). The arithmetic replay was performed independently, including the 622261-tuple constrained sieve and five independent norm-kernel rows. The local CRT normalization is a standard coordinate-integrality technique used here to recover a practical model; no priority claim is made for CRT or index-form arithmetic.
