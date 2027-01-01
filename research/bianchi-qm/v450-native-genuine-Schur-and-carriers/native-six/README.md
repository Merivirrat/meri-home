# Six native extra-Hecke certificates for actual local Schur splitting

This finishes the six genuine (non-CM, not twisted-base-change)
singleton candidates left by the previous exact source Schur sieve.
It uses no geometric occurrence hypothesis, no elliptic model, and
no July-2026 local-at-p compatibility assumption.

The earlier intrinsic source proof bounded the only possible division
Schur coefficient prime by p=2: the pinned rows, their global
paired-prime bound, local square-discriminant exclusions, Steinberg
criterion and ray-character tests were already verified independently.
In a nonsplit quaternion algebra over Q_2, a characteristic polynomial
of a noncentral element cannot have distinct Q_2 roots (otherwise
(a-r)(a-s)=0). Thus an unramified Frobenius element with nonzero square
D=a_v^2-4Nv excludes the remaining prime.

The original catalogue published only 26 traces per row. We obtain
one extra *actual source modular-symbol Hecke trace* at each of the
two primes above a new rational prime, using the independently pinned
JohnCremona/bianchi-progs commit
76354437fef9effe08328441e8d09aab3a0388d4 and exact Debian libraries
recorded in the prior D376 native build package. Original raw orbit
representative blobs are fetched from the public bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96, with exact Git hashes in
raw-manifest.tsv; no raw catalogue input is distributed here.
moreap1 recovers the eigenbasis from the stored AP and inputs and
computes added eigenvalues via exact modular-symbol linear algebra.
The actual integral values lie inside the Hasse bounds far below
half the auxiliary modular linear algebra prime 1073741789.
All six independently supplied catalogue vectors agree exactly with
the recovered native column vectors (verify.py). Stored source AP
arrays in the released native logs are replaced by SHA256 digests
(canonical compact JSON integer lists); raw replay regenerates them.

| field discriminant | levels | rational split prime | two native values (one label) | square discriminant |
|---|---|---:|---|---|
| -547 | 64.1 |139|20,12| -156 = 2^2*(-39) |
| -643 | 1.1 |191|0,-24| -764 = 2^2*(-191), -188 = 2^2*(-47) |
| -643 |81.1 |191|0,24| the same |

In each row both labels a and b occur, with the two places interchanged.
The 2-adic units -39,-191,-47 are 1 mod 8. All discriminants are nonzero.
Therefore each of the six source compatible systems (conditional only on
the established source Galois representation and its absolute
irreducibility as in the preceding Schur theorem) admits a rank-two
Q_p model at EVERY coefficient prime p.

The additional APs are actual independently computed modular-symbol
data, not curve traces inferred by matching. The exact native inputs
and fixed source blob declarations, execution logs, AP comparison and
arithmetic certificate make the claim reproducible.

Run replay.sh PATH_TO_NATIVE_BUILD (prepared by the earlier D376
build script) to recompute just the witnessing primes and compare the
output. Set BIANCHI_DATA to a checkout of the pinned public catalogue
if available; otherwise verify.py downloads the two small text sources.
The full logs include unused exploratory primes for reproducibility.
No geometric realization or general Eichler--Shimura result follows
from Schur splitting alone.
