# Source-only QM exclusion on 12,936 rational genuine Bianchi catalogue rows

Apply the ten explicit necessary quaternion-discriminant prime cuts of v323 to the pinned John Cremona bianchi-data newforms directory (commit 73d00de01edf963b8ed144f0ac8a9f9460155a96). The official schema states that the weight, base-change code, CM code, and rational eigenfield label are stored; here select exactly weight two rational eigenfield x, bc=0, cm=0. All ten input files and their Git blob SHAs are listed in sieve.py. This is not a new claim that the data are complete over any conductor range beyond the pinned source's own stored rows.

**Result.** All 12,936 selected rows are excluded from the full division-QM branch by at least one of the necessary methods below. On 2,576 rows over the six fields whose v323 cuts are unconditional this uses no hypothesis. In the other four fields the cut depends on ERH; however 8,312 of their rows independently fail the necessary squarefull-level test below unconditionally. Thus 10,888 rows have unconditional QM exclusion, and the remaining 2,048 are additionally excluded conditional on ERH. This is not an elliptic curve construction or proof of their occurrence.

| field disc | rows | QM excluded by cut/Frob | level alone excludes | status of cut |
|---|---:|---:|---:|---|
| −15 |560|560|516|unconditional|
| −20 |496|496|460|ERH|
| −23 |3540|3540|2682|ERH|
| −24 |376|376|364|unconditional|
| −31 |5136|5136|4308|ERH|
| −35 |288|288|272|unconditional|
| −39 |944|944|764|unconditional|
| −40 |192|192|164|unconditional|
| −47 |1188|1188|862|ERH|
| −51 |216|216|196|unconditional|

## Proof of the tests

If an abelian surface A/K with full division quaternion endomorphisms over K realizes a row π, we may enlarge its endomorphism order up to K-isogeny and invoke v323. Let p be any candidate ramified quaternion prime in that cut and let v be a place of good reduction not lying above p. The p-adic Tate module is a rank-one module over B_D⊗Q_p. Hence its Frobenius acts by an element b of the opposite algebra, with reduced characteristic polynomial X²−a_v X+Nv (the full characteristic polynomial is its square; this follows from the compatible system over places away from the conductor). If p ramifies in D, that opposite algebra is a division algebra. A reduced characteristic polynomial with two distinct roots in Q_p is impossible there: Cayley–Hamilton implies (b−λ)(b−μ)=0, so b would be scalar, which has repeated reduced roots. Consequently a NONZERO square a_v²−4Nv in Q_p rules out p as a ramified prime. For odd p check the valuation parity and quadratic residue of the unit; for p=2 check the valuation parity and unit congruence to 1 modulo 8. A zero discriminant is never used.

At any finite place the full QM surface is potentially good. In a split auxiliary-adic Morita system with cyclotomic determinant, finite inertia is semisimple and acts with determinant trivial. If inertia is nontrivial its invariant dimension cannot be one (the other character would also be trivial); therefore a bad place has conductor exponent at least two. In particular, if the *rational norm of the level* has any rational prime to exponent one, the row cannot have division-QM realization, independent of Arai or ERH. This is a necessary, not sufficient, test. Our implementation conservatively uses norms only; it excludes all primes dividing the level norm from Frobenius tests, even when the other conjugate place could have been used.

For each row independently remove a p from its finite candidate prime set whenever a stored good prime supplies that local-square witness. A division quaternion discriminant must have at least two distinct ramified finite primes, so at most one remaining is a strict exclusion. The exact counts above do not require the level test to supplement any of the Arai-cut exclusions; the level test identifies additional unconditional scope under ERH-dependent cuts.

## Reproduction and limitations

The source order of prime ideals used by bianchi-data is by increasing ideal norm (with an ordering convention for equal norms); our criterion only uses the norm and rational underlying prime and thus is independent of the tie-breaker. sieve.py restores prime norms from discriminant symbols and verifies the pinned Git blob for every input, then gives all table counts and reproducible SHA256 digests of derived exclusions. It checks the Hasse bound on every utilized trace. The second implementation audit.py uses PARI/GP ideal-prime decomposition output (norms.gp/log) rather than symbol-based ordering and an independent enumeration of square residues instead of modular powers, and reproduces the per-field exclusions for all selected rows. It never tests a bad prime. The input paths are the files called newforms.* in the pinned source's newforms directory, and schema.txt there describes the fields. Place the exact inputs in a local private directory; no raw AP arrays or whole upstream data files are republished.

The computed cuts are necessary conditions for full division-QM. Under generalized Eichler–Shimura's dichotomy, the excluded packets must have elliptic realizations. The computation alone proves no such realization, and cannot add any of the 12,936 labels to our strictly matched elliptic catalogue or count them as new discoveries. Some were already covered by classical source-level tests or prior explicit curve lists. Novelty for the overall local-square criterion is not asserted; the result is the explicit computed intersection with the field-dependent Arai cuts and reproducible large-scope counts.
