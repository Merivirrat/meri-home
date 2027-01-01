# Twelve more zero-gcd source Schur closures at D516, level 72.1

The prior rational-prime cut sieve on the pinned Bianchi source
catalogue left all twelve rational non-CM labels of this level
with gcd zero. Here six actual additional modular-symbol Hecke
traces per underlying orbit give three different nonzero gcds.
All proposed division primes are then excluded using already
stored good-place squared-discriminant witnesses. This proves
the existence of rank-two Q_p models of these twelve sources
at every coefficient prime p, under the source-Galois
absolute-irreducibility hypotheses of the earlier intrinsic
Schur theorem, without geometric realization or local
compatibility at p.

This uses the same exact source-only procedure as the preceding
ten zero-gcd-label certificate: original raw orbit representatives
from the public pinned bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96, exact native build
bianchi-progs at 76354437fef9effe08328441e8d09aab3a0388d4.
The original catalogue blob and raw input blob hashes are in
groups.json (no distributed raw AP arrays). Native nflist exactly
reproduces all twelve complete signed source rows and metadata.
Their absolute vectors identify one base column each, and the
native genus-character expansion is by quadratic sign twists.
Consequently the even trace powers and squared-discriminants
are unaffected by the twist sign or conjugate-prime tie order.

At the added good inert rational primes 17,31,37,41,53,61,
of place norm q², the native first orbit column gives traces
(-15,-53,58,1,81,58), the second (25,-37,58,33,105,118),
and the third (-2,-46,58,-18,6,106). The earlier theorem says
that a possible division coefficient prime p must divide every
integer q*(T_12(t,q²)-2*q^12). The old gcd is independently
recomputed zero by verify.py. The new gcds and final witnesses are:

| orbit column | labels | six-cut gcd | p candidates nonsplit in K | square witness for p2 (Nv,abs t) | square witness for p3 (Nv,abs t) |
|---|---|---:|---|---|---|
|1|e,f,g,h|1693440|2,3|(19,4)|(5,0)|
|2|b,c,j,k|34560|2,3|(47,0)|(11,3)|
|3|a,d,i,l|172800|2,3|(19,4)|(11,6)|

The witness discriminants are -60=4*(-15), -188=4*(-47)
(square Q2), and -20, -35, -8 (square Q3).
All are nonzero. There is no remaining p candidate. The
conclusion is actual local Schur splitting, not merely a
geometric or parity exclusion.

Run replay.sh PATH_TO_NATIVE_BUILD; it fetches only the
pinned raw input blob, verifies the exact hash, reproduces
native AP and nflist output, and verifies the original
source rows (via external BIANCHI_DATA checkout or download).
No old raw source table is published in this note.

Existing catalogue AP arrays and nflist rows are replaced by canonical SHA256 digests
in the released logs; the native replay regenerates them from the pinned source.
