# v46 — Exact residual arithmetic triage of all 48 genuine targets in the remaining catalogue scope

28 December 2026 (UTC+8). Independent source audit fetched all 36 pinned Git blobs and matched all 180 metadata and trace rows exactly. A separate full arithmetic replay of all 48 targets produced an identical ray-character log byte for byte.

## Scope and source

This census is pinned to John Cremona's public `bianchi-data/missing_curves.txt`,
blob `a964907680bac2b277128d5a7b50dc37caf551cb`. It is a census of this
particular July 2025 catalogue, not of all Bianchi forms or even all levels in
LMFDB. The summary reports 305 status −1 and 71 status 0 labels. The explicit
consolidated status −1 list contains 304 distinct labels. The detailed
209-label list for discriminants at most 700 reveals the missing
`2.0.43.1-961.3-a`, which is one of the 35 field −43 twisted-base-change
labels. The detailed section for larger discriminants also records several
later-found curves separately: these are not restored to the status −1
consolidated list.

We exclude the 40 previously studied Euclidean-field cases (D=3,4,7,8), the
35 cases D=43 which the catalogue describes as twisted base change, the 2
D=19 cases already addressed by v36, and 48 labels in earlier field/level
releases. The exact 125-label exclusion manifest is in
`bianchi-census-exclusions.json`. This leaves 180 labels. The 71 status 0
labels are outside this census, not claimed solved here. For all 180 we
retrieved the exact published row from the public newform files, including
range .1-15 or .1-11 for larger discriminants and .1-1000 for D56. All source
paths, blob SHA-1, row number, level generator(s), Hecke array, and bc/cm
columns are recorded in a metadata-only source manifest, with trace counts and cryptographic hashes. The restore script retrieves each pinned public Git blob, verifies its Git object hash and reconstructs six local JSON chunks and GP data. The generated bulk source arrays are deliberately not distributed, as the upstream repository license has not been established. There are no retrieval gaps in
the 180-label scope.

48 labels have bc=0,cm=0 in these source files; 132 have other source
classification (we do not independently re-prove those metadata assertions).
The 48 are analyzed separately, not just up to twist. A grouping by identical
squared trace sequences, allowing Galois conjugation and removing an
incomplete final split pair, is only a finite-data organizational device. It
does not prove global quadratic twisting.

## Necessary residual alternatives for an elliptic realization

Let K be the imaginary quadratic field, N the level ideal of a target,
and S the finite places dividing 2N. Suppose E/K realizes the target:
conductor N, every recorded good-prime trace equal to the Hecke value.
Its 2-division field K(E[2]) has Galois group a subgroup of GL2(F2)=S3,
so possibilities are trivial, C2, C3, S3. At a good prime away from 2,
the parity of a_P distinguishes a 3-cycle (odd) from identity/transposition
(even). The extension is unramified outside S by good reduction. At an
odd multiplicative prime (conductor exponent one), mod-2 inertia is
unipotent of order at most 2, from the Tate curve description.
Therefore no cubic branch ramifies there. These are necessary conditions
on an elliptic realization; they are not a proof that an elliptic curve
exists, or an obstruction to arbitrary other geometric realizations.

For an S3 field, its unique quadratic sign subfield is M=K(sqrt(delta)),
where delta belongs to K(S,2). Every odd good-prime trace forces split
sign at that prime. We compute K(S,2) exactly via the exact sequence

  1 -> O_S^*/O_S^{*2} -> K(S,2) -> Cl(O_S)[2] -> 1.

The first term uses certified PARI bnf and bnfsunit data. For a generator
P of an even cyclic S-class factor of order n, compute a principalization
P^n * product(S_j^e_j) = (gamma) by solving the finite class-group
congruences in the original class group. gamma has even valuation outside
S and maps to the indicated order-two class (represented by P^(n/2)).
These lifts plus units therefore form a basis. The code checks cardinality
against the class decomposition and principalization. Sign parity imposes
linear constraints over F2 using normalized quadratic residue values.
The whole nonzero sign kernel is enumerated, not sampled.

For C3, compute all degree-three ray-class characters over K. For S3,
compute all cubic characters over each candidate sign field M, imposing
anti-invariance under its nontrivial K-automorphism. At a good odd
prime P of K with split sign, both primes of M must evaluate nontrivially
for odd trace and trivially for even trace. At an inert sign prime the
quadratic Frobenius is a transposition; its square must have trivial cubic
character (also implied by anti-invariance).

The ray modulus is a rigorous upper bound for any possible elliptic
2-division field:

* No cubic ramification outside 2N, or at an odd conductor-exponent-1
  prime.
* Away from residue characteristic 3, a ramified cubic character is
  tame and conductor exponent 1, requiring residue cardinality congruent
  to 1 mod 3. In an S3 extension at such a prime, if the sign quadratic
  subextension ramifies, the cubic part cannot also ramify: the inertia
  group would be all S3. For residue characteristic different from 2,3,
  tame inertia is cyclic; in residue characteristic 2, S3 has no
  nontrivial normal 2-subgroup, so it cannot be an inertia group there
  either. This justifies the relative e=1 restriction in the code.
* At a bad prime over 3 whose conductor exponent is at least two, use
  the bound k=floor(3e/2)+1 for the cubic character conductor in M
  (or K in the cyclic case), where e=v(3). Indeed k-e>e/2, so the p-adic
  logarithm/exponential identify U^(k-e), U^k with their additive ideals,
  and cubing sends the first onto the second. Thus every U^k unit is a
  cube and every character of order three kills U^k.

PARI bnrinit(...,1,3) computes the ray class quotient modulo cubes.
We enumerate the complete F3 character kernel, then impose all
nonvanishing odd-trace conditions and quotient by the inverse character.
The anti-invariance condition is checked on all ray-class generators.
For each surviving character the actual conductor and quotient subgroup
are computed via bnrconductor. Good dyadic local conditions are then
tested on the actual, not enlarged, modulus.

At ordinary good dyadic reduction, or at dyadic multiplicative reduction,
an elliptic curve's local 2-division cubic has a linear factor (local
splitting degree at most 2). Hence no cubic component in the local
S3 decomposition group is permitted. At good supersingular reduction
over an unramified dyadic local field (absolute ramification index e=1),
a minimal Weierstrass equation has v(a1)>=1, a3 unit. Completing the
square gives monic cubic with one Newton segment of slope -2/3:
v(b2/4)>=-2/3, v(b4/2)>=-4/3, v(b6/4)=-2. All three roots have
valuation -2/3, forcing ramification index divisible by 3. Thus the
cubic part must ramify. This last assertion is applied only when e=1;
it is not asserted unconditionally for ramified dyadic fields. See the
prior local-index-form lemma for root-difference constraints.

## Exact results

All 48 computations have certified base and quadratic fields and no
errors. No C3-only residual field survives. 26 labels each have exactly
one S3 candidate (up to inverse cubic character); all their dyadic local
checks pass. Consequently any elliptic realization of a label in this
branch must have this particular residual field. For six representative
sign/ray classes, the explicit degree-six absolute polynomial of a cubic
subfield over K, the embedding of K, discriminant, and class number are
computed in `bianchi-census-cubics.log`. The 26 labels were independently
tested even when their squared traces appear related.

For the remaining 22, every stored good odd-prime trace is even, and
the entire sign and cubic ray enumeration rules out both C3 and S3.
Thus any elliptic realization has a K-rational point of order 2
(action of trivial or C2 subgroup fixes one nonzero vector). This is a
necessary conditional result, not a proof of nonexistence. It turns
those inverse searches into rational-2-torsion S-unit problems.
There was no local incompatibility ruling out every elliptic realization
in the 48-label scope.

| Representative | Labels in finite squared-signature cluster | Level ideal exponents | Dyadic reduction if elliptic | Odd good-prime traces | Residual branch |
|---|---:|---|---|---:|---|
| D2159 4.2-b | 2 | 1,1 | mult/mult | 0 | rational 2-torsion necessary |
| D959 16.1-a | 4 | 4 | add/ord | 0 | rational 2-torsion necessary |
| D903 21.1-a | 8 | 1,1 | SS/ord | 9 | unique S3 |
| D111 27.1-a | 4 | 3 | SS/ord | 31 | unique S3 |
| D183 27.1-a | 4 | 3 | ord/ord | 31 | unique S3 |
| D959 32.2-a | 4 | 4,1 | add/mult | 8 | unique S3 |
| D959 32.2-c | 4 | 4,1 | add/mult | 0 | rational 2-torsion necessary |
| D183 61.1-d | 2 | 1 | ord/ord | 38 | unique S3 |
| D959 64.1-a | 4 | 6 | add/ord | 0 | rational 2-torsion necessary |
| D915 83.1-a | 8 | 1 | ord (inert 2) | 0 | rational 2-torsion necessary |
| D111 507.1-a | 4 | 1,1 | SS/ord | 11 | unique S3 |

Here "odd good-prime traces" excludes all primes above 2 and dividing
N. Add=additive, mult=multiplicative, ord=ordinary, SS=supersingular. A
conjugate label may exchange the two dyadic places; see full table.
40 labels have at least one odd level exponent; under the earlier
principal-series-only theorem for division-QM forms this rules out
a division-QM realization, not arbitrary geometry. Eight D959 labels
at levels 16 and 64 have square level ideal, so the QM alternative is
not eliminated by this shape restriction. The positive good inert
prime Schur witness of v32 was also checked against all available good
p>=5 Hecke rows: no such marker occurs in these 48. Absence is not
evidence of split Schur class in general.

The census scope was frozen before the subsequent D915 construction:
all eight D915 labels remain in the input/census, though the next
release supplies an explicit elliptic realization using the rational
2-torsion branch.

## Reproduction

Run from the directory containing all supplied files, with certified
PARI/GP (tested 2.17.2). First restore local data with `python3 restore-input.py` from the pinned public blobs (optionally using verified raw Git blobs cached under their SHA names). No network or external API is needed after input retrieval. `python3 bianchi-census-check-input.py` verifies all exact
source labels, pins and matching generated GP data. Then
`gp -q -f bianchi-census-table.gp`,
`gp -q -f bianchi-census-rays.gp`,
`gp -q -f bianchi-census-cubics.gp` and `gp -q -f bianchi-census-markers.gp` reproduce the tables and logs.
Every arithmetic assertion here is conditional on the pinned source rows
being correct; no claim of universal Eichler–Shimura or priority is made.
The underlying S-unit/index-form and class-field methods are standard
(e.g. Koutsianas, arXiv:1511.05108); the contribution here is the exact
automorphic-target census with local pruning and reproducible input
provenance.


## Retrospective scope check (28 December, after v47/v48)

The fixed 180-row census includes two D2159 4.2-b/c control labels which a later archive check confirmed were already constructed in our private v03 (alongside a/d). They were inadvertently retained rather than counted among the previously handled exclusions. This does not alter their independently replayed residual classification, or the 48-entry arithmetic table: exactly 46 of its 48 genuine entries had not previously been addressed in this project at the census freeze. The 22 rational-2 branch consists of those two prior controls, eight D915 labels now realized in v47 (using the published full dimension), and twelve D959 labels now realized in v48 (using the cited July 2026 local-global compatibility preprint). Consequently every one of the 22 rational-2 entries in this *fixed census* has an explicit project construction, and the remaining 26 unaddressed entries lie in the unique S3 branch. These counts are by source label, not isogeny class, and do not prove the general conjecture.
