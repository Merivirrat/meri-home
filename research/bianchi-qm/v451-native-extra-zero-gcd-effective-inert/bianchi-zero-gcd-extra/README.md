# Closing 22 formerly zero-gcd cases in five native source levels

This supplement closes the indicated 22 local Schur candidate sets
without any hypothetical geometry or July-2026 at-p theorem.
All 22 had zero available rational-prime character gcd in v447.
We compute actual additional modular-symbol eigenvalues at inert
rational primes, using the pinned native build from v450,
then apply v444's exact source-only gcd and square tests.

As in v450, the native build is JohnCremona/bianchi-progs commit
76354437fef9effe08328441e8d09aab3a0388d4, and raw input is
JohnCremona/bianchi-data at 73d00de01edf963b8ed144f0ac8a9f9460155a96.
The archived native logs record input Git hashes and the actual
new eigenvalues. Existing catalogue arrays are replaced by SHA256
digests of canonical compact JSON signed and absolute vectors.
The regenerated full signed nflist input rows are also represented
by exact hashes. Every regenerated list matched the complete
corresponding pinned catalogue row list byte-for-byte (2,4,8,8,10
rows). The program newforms::list at the pinned code lines
1254ff constructs the genus-character twists of the representative
orbits, and newform::twist at 795ff explicitly multiplies the
prime eigenvalues by those unramified quadratic characters.
Thus squared new Hecke eigenvalues are common to the unique matching
orbit, independently of signs. The source rows match unique native
orbits by the entire absolute trace vector. This is an exact
orbit reconstruction, not a new label identification by finite
coincidence with elliptic curves.

| D | norm of level | labels closed | added gcd | nonsplit candidate primes |
|---:|---:|---|---:|---|
|1284|8|a-d|103680|2,3|
|2084|8|a,b|103680|2|
|420|100|a-h|103680|2,3,5|
|104|676|a,b|51840|2|
|104|676|g,h|1140480|2,11|
|84|576|c,d,g,h|16150337280|2,3,7|

Every listed candidate is removed by an explicit good-prime
nonzero square discriminant in its own Q_p. The two independent
proof logs show each witness for every label, with exact
integer gcd and candidate factorization checks. The GP replay
uses quadratic algebra powers and independently generated
prime ideal order (rather than the Python Lucas recurrences),
and matches all 22 gcds, candidate lists and signed witness pairs.

Replay from the common parent workspace with the v447 source
directories, this directory named bianchi-zero-gcd-extra, and the
pinned source checkout in /tmp/bianchi-source-pinned-v445.
Use tools-bianchi-2025 as the native build path from v450.
run.sh fetches a raw file by exact blob hash and runs native
moreap1. To reproduce each signed AP list, run with the primes
in the corresponding released native log; the D84 list has 100
stored source coefficients and the D2084 list 25 (26 otherwise).
The native nflist digests are obtained by running nflist at that
level with the corresponding number of coefficients, and using
sha256sum on stdout only.

    python bianchi-zero-gcd-extra/verify.py
    gp -q bianchi-zero-gcd-extra/audit.gp

The released digest logs suffice for the two arithmetic replays,
without redistributing the original catalogue input arrays.
The raw native programs can regenerate those arrays locally
from the original public source if needed. No priority claim
about earlier geometric realizations is made, and all-p Schur
splitting does not on its own give a geometric carrier.
