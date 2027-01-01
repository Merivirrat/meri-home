# Removing sixteen coefficient-place compatibility dependencies using actual extra Hecke data

The earlier intrinsic source Schur sieve and finite ray-character
computations had left one possible local division coefficient prime
for each of these sixteen rational non-CM labels. A later
Hodge--Newton coefficient-place argument (using the July 2026
semisimplified local-global compatibility preprint) removed it.
Here we remove the dependency on that new preprint for these
sixteen, by direct source modular-symbol computations at good
primes away from the coefficient prime. No geometry of the
source is assumed.

The inputs are the original orbit-representative raw blobs from
the public bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96 and the corresponding
pinned text-catalogue blobs (groups.json; no raw AP arrays).
The exact native bianchi-progs build is the earlier independently
pinned one at 76354437fef9effe08328441e8d09aab3a0388d4.
Its nflist expansion of every level into all rational genus
character twists agrees byte-for-byte with the signed pinned
catalogue rows at that level: 2,8,4,4,4 rows, respectively.
For each target label the complete absolute trace vector identifies
a unique native base column. Other members of that orbit multiply
the good traces by signs from unramified quadratic characters,
as in the pinned newforms::list and newform::twist code.
The discriminant depends only on the square of the new trace.

| abs disc K | level | labels | candidate p | new split q | witness abs trace | discriminant |
|---:|---|---|---:|---:|---:|---|
|471|1.1|a,b|3|331|8| -1260=3²*(-140)|
|516|2.1|a,b,g,h|2|193|18| -448=2^6*(-7)|
|579|3.1|a,b|3|139|5| -531=3²*(-59)|
|804|2.1|a,b,c,d|2|101|6| -368=2^4*(-23)|
|996|2.1|a,b,c,d|2|137|10| -448=2^6*(-7)|

All indicated primes really split, are good for the level,
and differ from the proposed coefficient p. The discriminants
are nonzero local squares (remaining units are 1 mod3 or
1 mod8, respectively). A nonsplit division quaternion trace
algebra cannot contain a Frobenius element with such a split
separable characteristic polynomial. Thus each remaining
candidate is impossible, and all coefficient-prime trace
algebras split for each of these sixteen source systems,
under the same established source-Galois absolute-irreducibility
hypotheses as the earlier intrinsic Schur theorem. This proof
does not rely on local compatibility at the coefficient
prime, or on a geometric model.

Each source AP was independently computed by exact modular-symbol
linear algebra in moreap1, not inferred from a curve. The full
logs capture some exploratory prime requests (which are not needed
for the final witnesses). In a few long-running cases the snapshots
end before those exploratory requests complete; both required
split-prime traces are present and independently reproducible.
replay.sh obtains only the five witnessing rational primes and
checks their actual native AP against these exact logs.
The fixed input blobs, full label expansions, and arithmetic
witness verification make a standalone exact certificate.
Set BIANCHI_DATA to the pinned source checkout if available
(otherwise verify.py fetches and hashes its five small text files).
Run replay.sh PATH_TO_NATIVE_BUILD with that earlier pinned build.

Existing source AP arrays and nflist rows in the release logs are replaced by
canonical SHA256 digests; the pinned native replay reconstructs the raw data.
