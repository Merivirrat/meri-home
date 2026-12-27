# v47 — D915: eight elliptic realizations at level 83 following the residual census

28 December 2026 (UTC+8). Independently restored original trace data by exact Git hashes, replayed discovery and the all-26/8-label conductor and trace verification, and read the pinned full dimension table. The global identification uses that published full dimension, not independently recomputed Hecke homology.

## Result and scope

Let K=Q(a), a²−a+229=0 (discriminant −915). Define

  E: y²+xy = x³+(41+3a)x²+(27a−180)x.

Its rational 2-torsion point (0,0) is nonzero. The exact conductor ideal is
N₁=(83,a+4), HNF [83,4;0,1]. Its j-invariant is
(49576212−3852441a)/6889. The conjugate conductor N₂=(83,a−5) has
HNF [83,78;0,1]. The conjugate E^sigma is not geometrically isogenous to E:
at the two good split primes over 43 the traces are 10 and −6,
both ordinary, with ordinary geometric endomorphism algebras
Q(sqrt(−2)) and Q(sqrt(−34)), respectively. A geometric isogeny would
specialize at a common good prime after finite extension and force these
algebras to agree. Thus this is a genuine, geometrically non-Q-curve
construction, not a base-change example.

All 26 stored signed Hecke entries match the source target
`2.0.915.1-83.1-a`, including the bad-prime trace. The exact global
identification uses known modularity plus the published FULL newspace
dimension, not finite trace matching alone. In particular:

* At the good (ramified in K/Q) prime over 3, the Frobenius polynomial
  has a=0,q=3, discriminant −12, nonsquare modulo 5. Consequently E[5]
  is irreducible over F5. Caraiani–Newton, [arXiv:2301.10509v4](https://arxiv.org/html/2301.10509v4),
  Theorem 7.1(1) gives modularity of E over this imaginary quadratic field.
  Every conjugate and quadratic twist is modular as well.
* John Cremona's `dims/dimtabnew.915.1-100`, blob
  `fe64aecc7c8421cbb549bffe434ff00e474805e6`, lines 69–70, explicitly
  labels its dimensions as GL2 weight-2 cuspidal and new cuspidal spaces
  with trivial character. At both levels 83.1 and83.2, it records total
  cuspidal dimension 20, newspace dimension **4**.
* The source `newforms/newforms.915.1-100`, blob
  `2c5e6856f79177777ec6e953d1a1f7c7212f7535`, lines 70–77,
  lists four distinct rational Hecke eigensystems at each level.
  Distinct signed traces imply distinct simultaneous eigencharacters
  and hence linearly independent eigenvectors. Four such lines exhaust
  the published full dimension four. Since the candidate has the
  same conductor and weight, it must be among these four, and its
  26 signed entries distinguish it from the other three.
* The principal newform file `newform-data/2.0.915.1/83.1`, blob
  bbf48eaff3277d542cd7844b887fc2146ea5b194, begins `1 0`, consistent
  with the calculation, but is not needed for the full-dimension argument.

Thus the stated identification is exact **conditional on the correctness
of these published complete dimension and Hecke computations**. We did
not independently recompute the Bianchi homology matrices. An attempted
independent Livné comparison using only the 26 stored entries has rank
11 of the required 14 for the degree-at-most-three noncubic test, so it
does not provide a standalone global comparison. We explicitly do not
claim that finite traces by themselves prove modularity or equality.

The four quadratic twists of E and their conjugates give all 8 labels:

| Base | twist δ | label |
|---|---:|---|
| E | 1 | 83.1-a |
| E | −3 | 83.1-c |
| E | 5 | 83.1-d |
| E | −15 | 83.1-b |
| E^sigma | 1 | 83.2-b |
| E^sigma | −3 | 83.2-d |
| E^sigma | 5 | 83.2-c |
| E^sigma | −15 | 83.2-a |

Every conductor and all 26 signed traces for each of the eight are
replayed independently. The labels appear in the July 2025 public
missing_curves catalogue as “No curve has given traces,” which is not
a mathematical nonexistence proof. These explicit constructions fill previously missing entries of that pinned catalogue; they do not contradict a mathematical theorem. Prior
priority outside the searched literature is not asserted.

## Construction from the automorphic residual target

The [preceding exact residual census](../v46-residual-census-48-genuine/) excludes C3 and S3 mod-2 fields
for this target, by complete K(S,2) sign enumeration and certified ray
class cubic character enumeration. Thus any elliptic realization must
have rational 2-torsion. Place that point at the origin and complete
the square, writing

  y²=x³+A x²+B x,  B(A²−4B)≠0.

Set z=A²/B and η=z−4=(A²−4B)/B. Then
j=256(z−3)³/(z−4). At every good odd place a minimal model has all
root differences units; hence η has valuation zero. Changing scale
or twisting leaves η unchanged. At the good ordinary inert dyadic
place (e=v(2)=1), the completed-square cubic has one root of valuation
−2 and two integral roots whose difference has valuation 2; this
follows from b2 unit and discriminant Δ/16. If the chosen rational
2-torsion point is the isolated nonintegral root, the other two roots
relative to it have valuation −2 and mutual difference valuation 2:
v(B)=−4, v(A²−4B)=4, so v(η)=8. If the chosen point is one of the
integral pair, the other roots relative to it have valuations −2,2
and mutual difference valuation −2: v(B)=0, v(A²−4B)=−4,
so v(η)=−4. This is a local necessary condition independent of integral
global coordinates.

With S={P₂,N₁}, PARI bnf and bnfsunit certify the exact S-unit group
generated by −1,2,g, where g=71−3a, Norm(g)=83²; the valuation matrix
for 2,g is diag(1,2). Therefore the invariant search becomes

  η=±2^m g^n, m ∈ {−4,8}, n∈Z.

A bounded exact finite-field sieve over |n|≤10000 checks the squared
Hecke traces at every stored good odd prime away from 83, discarding
only nonsingular finite-field models which fail. If a model is singular
mod p it is not discarded, since nonminimal reduction/twist may
change its good model. There are two surviving parameter choices:
(m,sign,n)=(-4,+1,1) and (8,+1,−1).
This is a bounded discovery search, not a proof ruling out all other
parameters at unbounded exponents.

Choose η=g/16, z=4+g/16=3(45−a)/16, and base curve
y²=x³+z x²+z x. Its discriminant support is contained in the primes
over 2,3,47,83. A realizing quadratic twist must be unramified at
every other good odd place, hence lies in the exact expanded
K(S',2), of dimension 6. All 64 twists are enumerated; one matches
the conductor and all signed traces, d=121a+3391. The twisted
completed-square coefficients are (dz,d²z). Applying the Weierstrass
changes [u,r,s,t]=[1/4,0,0,0], [a−45,0,0,0] gives
y²=x³+(165+12a)x²+(432a−2880)x. Applying [2,0,1,0] yields
the displayed small generalized model. All these are coordinate
changes, not additional quadratic twists. Its discriminant ideal is
P₃^12 P₇^12 N₁² (P₇ the relevant split prime); local minimization
removes the apparent bad support at 3 and7, while N₁ has multiplicative
conductor exponent one. The exact field/ideal arithmetic and
local/global conductor tests are in the replay.

## Reproduction

The provided source manifest contains only upstream row metadata and
trace digests, no bulk Hecke arrays, since the upstream data license
was not established. Run

  python3 restore-input.py --manifest d915-source-manifest.json
  gp -q -f d915-replay.gp

from the directory; source restoration verifies the pinned public Git
blob hash. The generated d915-data.gp is a local input, not for
publication. The discovery sieve `d915-rational2-sieve.gp` uses the
same restored data. PARI 2.17.2 was used. The modularity theorem and
published complete dimension are independent external mathematical
inputs; this is not an unconditional independent recomputation of
those tables.


The source manifest was checked against the exact upstream Git blob for these eight rows. D915 is absent from the earlier 61+10 preprint label set (see the [priority comparison](../priority-audit-v36-v43/)). The 26 signed trace matches and full dimension 4 are verified here as published input; an independent Hecke-rank computation remains a useful follow-up. No absolute priority claim is made.
