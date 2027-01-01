# Native zero-gcd source controls, independent audit

Use the pinned bianchi-data source and native v451 setup. Run this
folder's verify.py from a checkout containing
bianchi-source-all-catalogue/manifest.tsv and sieve.log; it expects the
pinned source checkout at /tmp/bianchi-source-pinned-v445. Then run
audit.gp in PARI. The temporary GP input is generated from the verified
pinned source and is not redistributed. Each native log records the
source orbit-vector digests and the genuinely new inert Hecke values.
To independently regenerate, use moreap1 with the indicated field and
level, input the rational primes listed in each log and reconstruct the
corresponding nflist by the original source row length. Original source
rows' expansion is checked against each saved SHA256 digest.

Ten known QM certificates agree with v65/v66/v72, and four D431
certificates exclude every nonsplit rational prime. Counts refer to
intrinsic rational Schur splitting, not new geometric objects.
