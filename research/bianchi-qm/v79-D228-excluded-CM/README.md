# Supplemental exact comparison for D228 level 81 CM labels c and d

The frozen 180-label ledger remains unchanged. Its earlier-scope exclusions
include four D228 level81 labels c,d,e,f, but v34 actually verified the
non-CM quaternionic rows a,b,e,f. The excluded c,d are the distinct CM=-3,
base-change code 1 rows of the pinned public data. This supplement closes
the two labels that were not among those earlier strict certificates.
No novelty claim is made for these classical CM base changes.

Over K=Q(sqrt(-57)), the exact models are

* 2.0.228.1-81.1-c: E: y^2=x^3+16.
* 2.0.228.1-81.1-d: E: y^2=x^3-16.

Their rational conductors are 27 and 432 respectively, and their K
conductors are both (9), of norm 81. PARI verifies all 101 stored
signed coefficients for each, including bad-prime coefficients.
Classical modularity and cyclic base change give actual modular curves;
finite trace agreement alone would not identify the exact target label.

## Strict comparison

Apply the S3 discrepancy argument developed in v55/v59. The attached
semisimple 2-adic target has determinant cyclotomic and rational trace.
Its sign character, if its residual image is S3, is unramified outside
2 and 3. There are 25 good odd traces, and the complete certified
K(S,2) enumeration leaves exactly one nontrivial sign class, -3.
The cyclic cubic ray calculation leaves zero possibilities; the S3
calculation over K(sqrt(-3)) leaves exactly one character line,
[0,1,1,0,0] in the actual bnrinit basis.

The residual trace cannot be trivial. A nonsplit quaternionic
Q2 trace algebra would force a cyclic F4^* residual trace image,
and the same would hold for a nonsplit semisimple reducible
rational-trace representation. Therefore the target has a Q2 model
with residual S3. Ray bounds and their proof are as in v59; no
elliptic-only local test is used to eliminate alternatives.
`rayfield.gp` uses the exact same ray object returned by the character
calculation, and checks that each separately constructed degree-12 absolute class field
contains K and all three roots of X^3-2. This identifies each field with K’s
compositum with the rational splitting field of X^3-2, which is
the actual 2-division field of both displayed curves. (For the plus
curve rescale x by -2, and for the minus curve by +2.)

The cubic field fixed by a residual transposition has polynomial
X^6+171X^4-4X^3+9747X^2+684X+185197 and certified class group
[6,2]. Its S-unit/S-class squareclass space has dimension 5; the
relative norm-square map to K(S,2) has rank 3, hence kernel dimension
2. The degree-2 primes above the two split primes over 11 give the
vectors (0,1),(1,1), both for c and for d. Thus the exact S4
Faltings–Serre discrepancy kernel dual is spanned. The scalar
part is eliminated by the odd-trace sign character, which is the
residual sign and hence yields a coboundary, and the trace-zero
nontrivial two-dimensional summand has H^1=H^2=0 for S3. See
v55/v59 for the full proof. This proves equality of the two pairs
of semisimple compatible systems, not merely agreement of their
finite trace signatures. All calculations use only the original
pinned data and conventional prime-to-2 comparison; no recent
local-global compatibility preprint or catalog completeness assumption.

## Replay

Use PARI/GP, Python 3. Restore the two exact source rows by
`python3 restore-source.py`, or `--blob-dir PATH` with pinned raw
Git blob bytes; `source-data.gp` is temporary and is not distributed.
Run `gp -q -f model.gp`, then `rays.gp`, `rayfield.gp`, `s3.gp`.
The four included logs are the exact outputs. The upstream source
manifest records Git blob, row, and trace digest; no raw bulk Hecke
array is redistributed.
