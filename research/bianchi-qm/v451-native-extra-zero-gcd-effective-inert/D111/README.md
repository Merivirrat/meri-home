# Eight exact Schur closures over discriminant -111 using new source Hecke coefficients

For each of the two labels b,c at the four levels 144.1, 144.5,
441.1, 441.3, the preceding intrinsic source Schur sieve left only the
coefficient prime 3 (see the original ray-character check). All eight
are rational non-CM twisted-base-change-coded source labels. This
certificate does not assume geometric realization, twisted-base-change
classification, or a compatibility conjecture at the coefficient
prime. It computes additional actual unramified source Frobenius
traces.

Using the same pinned native bianchi-progs build as the D376 and six
genuine singleton certificates, recover the Hecke eigenbases from the
four exact raw newform-data blobs, fetched externally from
JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96
(raw-manifest.tsv). The original source newforms.111.1-1000 file
has Git blob 528b37d988d4994209d994e4f9d3667197de88cf. No raw input
tables are distributed here.

There are two base rows per level, up to unramified genus-character
twist. Native nflist expands them into all sixteen labelled rational
rows in the four levels. Its exact output agrees with the complete
signed pinned source vectors, including level/label and genus-twist
metadata (verify.py). The two base rows at each level have distinct
absolute vectors, and b,c both match uniquely to the first native
column. Their possible new signs are only the corresponding quadratic
genus-character values; this follows directly from newforms::list
and newform::twist in the pinned implementation. Consequently
squared Hecke traces are independent of that sign and of the
ordering of the two primes over a split rational prime.

The prime 211 splits in the quadratic field of discriminant -111,
and is coprime to the four levels. At all four levels the actual native
traces at the two primes above 211 are, in the first column,

| level | a_{211,a} | a_{211,b} |
|---|---:|---:|
|144.1|4|-4|
|144.5|-4|4|
|441.1|-4|-4|
|441.3|-4|-4|

(The extra q223 traces also have absolute value 8.) In all eight
labelled source systems the discriminant at either prime above 211
is -828 = 3^2*(-92), a nonzero square in Q_3 because -92=1 mod3.
A division quaternion algebra over Q_3 cannot contain a matrix
element with such a split separable quadratic characteristic
polynomial; hence the final candidate coefficient prime 3 is
excluded for all eight. All coefficient-prime source representations
therefore have rank-two rational Q_p models, under the same source
Galois existence/absolute-irreducibility hypotheses as the earlier
intrinsic Schur theorem.

Run replay.sh PATH_TO_NATIVE_BUILD for the exact raw orbit inputs,
native moreap1 and nflist outputs, and arithmetic proof. verify.py
also fetches (or reads from BIANCHI_DATA checkout) the pinned source
catalogue and verifies its SHA1 Git blob. These are modular-symbol
coefficients computed independently of all elliptic models.
The result closes a source Schur obstruction; it is not in itself
a geometric occurrence or a worldwide priority claim.

Released stored AP vectors and regenerated nflist input rows are represented
by SHA256 digests; the replay script regenerates the original source data
from the pinned upstream repository. New modular-symbol eigenvalues are retained.
