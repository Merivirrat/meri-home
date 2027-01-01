# Closing ten previously zero-gcd source Schur cases via actual additional Hecke coefficients

An original exact paired-prime/inert-prime/ramified-prime Schur sieve
on the pinned Bianchi catalogue found some rows for which every
available gcd term vanished. An empty finite candidate set had NOT been
proved for these rows. This supplement closes ten such rows independently
of geometric occurrence, using additional original modular-symbol
coefficients at good inert rational primes.

We work with the source Schur theorem under its established
Galois-representation and absolute-irreducibility hypotheses. For an
inert rational prime q at which a source is unramified, put Q=q²,
t=a_v and T_n(t,Q)=alpha^n+beta^n for roots of X²-tX+Q.
A possible division Schur coefficient prime p must divide

    q * ( T_12(t,q²) - 2*q^12 ).

The factor q covers the case p=q. The gcd of any finite group of
such nonzero cuts bounds all division primes. We still exclude
all p split in the base field by the rational coefficient Hodge
argument, and any p for which an actual good Frobenius with residue
characteristic not p has nonzero square discriminant over Q_p.
No global quaternion parity assertion about an unrealized representation
is used.

The exact target labels are in groups.json (only labels, source URLs,
blob hashes, and rational primes, no raw source AP arrays).
The initial source files and raw orbit-representative data are all
from the pinned public bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96. The source catalogue vectors
are re-read by verify.py; raw blobs are fetched by replay.sh and their
Git hashes verified. We use the pinned native bianchi-progs build
also used for the earlier source certificates, commit
76354437fef9effe08328441e8d09aab3a0388d4.

Each of the three native levels is first expanded by nflist into its
full set of rational genus-character twists. The complete signed
rows (2,4,14 respectively) agree exactly with the pinned original
catalogue. The target rows match a unique base row by all absolute
traces. Thus all added squared traces and T_12 powers can be read
from this base row without sign ambiguity; native newforms::list
and newform::twist give the unramified quadratic character
multiplication. The native Hecke computations are not curve data,
and the integer eigenvalues lie in the Hasse interval well inside
the auxiliary modular-symbol prime. Every rational prime used for
an added inert cut is independently checked inert and good.
The initial full available gcd is independently recomputed zero.

| field abs disc | level | closed labels | gcd of six added inert cuts | nonsplit p candidates | witnesses (Nv,t) |
|---:|---|---|---:|---|---|
|356|8.1|a,b|518400|2|(121,-6)|
|516|8.1|a,b,c,d|103680|2,3|(149,10) for p2; (11,±3) for p3|
|804|9.1|e,f,i,j|34560|2,3|(121,-6) for p2; (2,0) for p3|

The square discriminants are respectively -448=2^6*(-7),
-496=2^4*(-31), -35 (unit 1 mod3), and -8 (unit 1 mod3).
All are nonzero. The first two are square in Q_2 since the remaining
odd units are 1 mod8. Each candidate list becomes empty. Thus all ten
actual source representations have Q_p-rational rank-two models at
every coefficient p. This is not a proof of their geometric realization.

Run replay.sh PATH_TO_NATIVE_BUILD (prior exact D376 build package)
to fetch pinned inputs, reproduce all native moreap1/nflist outputs,
and recompute the exact arithmetic certificate. BIANCHI_DATA can
point to the pinned public catalogue checkout; otherwise verify.py
downloads and hash-checks its three small text files. Full native
output logs are included. Some exploratory extra q are unnecessary
for the final certificate but their logs allow independent checks.
No raw input tables are distributed in the package.

Existing catalogue AP arrays and nflist rows are replaced by canonical SHA256 digests
in the released native logs. The replay regenerates those raw inputs locally.
