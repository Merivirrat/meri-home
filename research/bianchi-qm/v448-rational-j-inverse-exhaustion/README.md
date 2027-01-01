# Exact elliptic realizations by full-newspace exhaustion, plus a rational-j inverse screen

**Strict revalidation:** twelve previously verified rational parallel-weight-two
Bianchi eigensystems at level (3) have a short independent proof using
full-newspace exhaustion. The other 48 labels in the inverse screen have
finite matching evidence from this package, but were already strictly
realized in the earlier v55, v59 and v74 project results. No additional
labels are claimed. The advance here is independent reconstruction of
all sixty rational-j origins without a rational elliptic-curve database,
and reuse of full-dimensional spaces for the twelve short proofs.

## Full-newspace criterion

Let a known finite-dimensional cuspidal newspace have dimension m, and
suppose its catalogue gives m distinct rational Hecke eigenlines (their
good Hecke eigenvalues distinguish every pair). Those eigenlines exhaust
the space. If a modular elliptic curve has exactly this conductor, and
its signed traces at the catalogue's distinguishing good primes coincide
with one row, it necessarily realizes that eigensystem at every prime.
This is an exhaustion argument, not an inference from a generic finite
Frobenius coincidence. It uses the pinned exact newspace dimension tables
and exact source eigenvalues as inputs.

Write K=Q(a), a²=-D/4, with D positive. All twelve curves are
quadratic twists of the same non-CM elliptic curve over Q

    E0: y²=x³+(3/242)x+1/121, j=64/9.

Its j-invariant is not integral, hence it is non-CM. Modularity over Q,
cyclic base change (cuspidal here because a non-CM elliptic curve's Tate
representation remains irreducible under the quadratic restriction)
and quadratic automorphic twisting give modularity of every displayed
E_d/K. The model is y²=x³+(3/242)d²x+(1/121)d³.

| D | label(s) at norm 9 | twist d, in order | exact newspace dimension |
|---|---|---|---:|
| 2296 | a,b,c,d | 231a+1122; 483153a+35753322; 462a+2244; 966306a+71506644 | 4 |
| 1528 | a,b | -33a+5610; -66a+11220 | 2 |
| 1336 | e,f | -7392a+128832; -14784a+257664 | 6 |
| 568 | a,b | 66a+660; 33a+330 | 2 |
| 2488 | a,b (previous v59-v60 controls) | -4818a-31548; -2409a-15774 | 2 |

Each checked model has conductor HNF diag(3,3) and 25 or 26 exact
signed source traces; all good trace vectors in each complete rational
newspace differ pairwise, including the four non-target D1336 lines.
Thus all twelve have the claimed global equality, independently
of the earlier v59 principal-outer-space certificate. Input files and Git blob hashes
are recorded in input.log; verify.gp independently recomputes minimal
conductor and all signed traces from the displayed twists using PARI.
No need for any conjectural occurrence theorem or Livné rank hypothesis.

The current upstream missing_curves.txt (blob
a964907680bac2b277128d5a7b50dc37caf551cb) still lists all twelve under
the fake/no-given-traces category. Current ecnf-data D1336 file
7e40a100a5779e98fac816274d3256b1dc7e4ac9 contains only the four distinct
9.1-a/b/c/d classes at this level; D568 file
afbd80134c43b3d268eb53aca9178ab643b8534c contains no norm-9 class.
D1528 and D2296 IQF curve-file lookups returned not found.
This is a correction relative to the source, not a claim of global
priority. No upstream changes or external messages were made.

## Discovery screen (60 candidates, only 12 strict in this package)

The accompanying inverse scripts (in the inverse/ directory)
select the 60 pinned fake labels with bc=-1 and cm=0 in the remaining
16 groups, excluding the separately treated D184, D376, D903 and D915.
Use the squared traces at good split or inert primes to bound the
rational j-invariant via CRT. The inert trace is the square of the
rational good trace minus 2p, up to quadratic twist sign. Retain the
special j residues conservatively, except the separate mod-2
ordinary/supersingular parity filter. Search numerators of absolute
value at most 10^8 and denominators at most 10^6 supported on bad
rational primes; this is a discovery bound, not a uniqueness theorem.
The script then tests quadratic twists of up to three j values by
S-squareclasses, including the S-class group 2-torsion generators,
with certified class groups. Each of the 60 listed HIT models matches
the exact conductor and all stored signed trace values. Forty-eight do not have a new independent global comparison in this
package. Prior-project audit: v59 status.json already lists 56 of the
60 (40 principal, 12 ordinary-S3, 4 then-candidate-only). The four
D952 level81 candidates were closed by v74. The remaining four D1803
and D2019 level4 were strictly verified by v55. Hence no new labels.
Likewise the v445 D915 four and v446 D903 eight are independently
reconstructed and rigorously revalidated, but v59 had already closed all
twelve. Prior-project proofs, not global priority claims, are the
relevant count. Neither the 60 finite matches nor the 12 strict cases prove generalized
Eichler--Shimura for arbitrary input.

## Replay

Clone JohnCremona/bianchi-data at commit
73d00de01edf963b8ed144f0ac8a9f9460155a96 into
/tmp/bianchi-source-pinned-v445 with newforms/ and dims/.
The inverse script reads the pinned missing-curves list directly.
The generator additionally uses the public v447 manifest of source Git
blobs. The discovery group order may vary with directory traversal.
The scripts use Python (with sympy), and PARI/GP 2.17 or compatible.
Run from the parent workspace with the indicated directories; input.py
and verify.gp use the frozen discovery output, verify pinned Git blobs,
and generate temporary GP input which is not redistributed.
