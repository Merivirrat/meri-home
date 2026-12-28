# D952: four exact remaining rational-source labels via raw Hecke rank

This supplement completes the four candidate-only labels of v59/v73:

    2.0.952.1-81.1-a,b,c,d, K=Q(y), y²=-238, level (9).

They were already given exact modular elliptic models and signed
good-prime trace checks in v59, but full global labelled identification
was pending because the full modular-symbol homology exceeded practical
resources. The new raw-edge calculation isolates their entire principal
eigensystem without first computing full relative homology. All four
are now strictly identified, independently of any published dimension
table and the AHTW local-global compatibility preprint.

## Exact curves and source group

Let E/Q be the classical curve 768b1 with generalized coefficients

    [a1,a2,a3,a4,a6]=[0,-1,0,1,3],  j=64/9.

Over K take quadratic twists by the following squareclasses, as
verified after integral squareclass reduction:

| suffix | delta |
|---|---|
| a | 3y-30 |
| b | -3y-30 |
| c | -3y-6 |
| d | 3y-6 |

The four curves are modular by rational elliptic modularity, cyclic
base change, and quadratic twisting. The source restore and PARI
model replay verify exact conductor ideal (9) and all 24 good signed
stored Frobenius traces separately for each label. They are not
genuine non-base-change forms. The target source manifest is exactly
the four-row subset of the pinned v59/frozen v46 dataset. groupcheck.gp
verifies all four have the same complete stored principal signature
and that their nonzero-trace prime genus classes span the entire
two-dimensional genus group (4 elements). Each comparison with its
own modular curve therefore determines any unramified quadratic
difference character once equality of the principal eigensystem
has been proved.

## 1. Integral raw edge constraints

Use the signed modular-symbol generators and geometric face
relations of public bianchi-progs 20261210 for field radicand 238
and level 81.1. In addition to all geometric face rows use the
first three actual principal operator eigenvalues, common to the
four labels:

    chi(2.1) = 1,
    chi(7.1) = 1,
    T(P2) chi(11.1) = -2.

For a dual eigenfunctional f and every raw generator e_i,
f(T e_i)-lambda f(e_i)=0. These equations are integral necessary
constraints, obtained by expressing each Hecke-transformed edge
as a sum of signed raw edges, using the existing pseudo-Euclidean
modular-symbol correspondence. This is the method of v69.
We impose only indices i=1,17,33,... (stride16) for each operator.
No approximation or inferred coefficient is involved. The skipped
equations cannot make the resulting kernel falsely smaller.

At each residue characteristic p=1000003,1000033, there are
exactly 52,123 raw edge generators, 90,388 geometric face rows
and 3*3,258 nonzero extra rows: in total 100,162 rows.
The raw matrix's bodies at the two primes are byte-identical
(the headers differ only in modulus).

The rational actual joint eigenspace embeds in the dual space
of raw integral generators. Its intersection with the ambient
Z-lattice is saturated, so a basis of this lattice remains
linearly independent after reduction at any prime. Since every
actual vector satisfies the geometric and chosen raw Hecke
equations, the dimension of the exact modular kernel bounds
the characteristic-zero joint eigenspace from above. No claim is
needed that the artificial raw quotient is genuine homology, that
any omitted equation is redundant, or that an operator preserves
the outer space. Only necessity and integrality matter.

## 2. Hybrid exact sparse/dense rank

Ordinary full-kernel elimination stalled. The new finite-field
algorithm in hybrid-kernel.cc uses sparse row dictionaries and
column incidence sets. Pick a shortest nonzero remaining row,
then a nonzero pivot with minimum column incidence. Normalize
its pivot coefficient and use it to eliminate that column in
every other active row. Store the eliminated equation. Each step
adds one independent pivot and is an exact elementary row
operation preserving the kernel up to the explicitly solved pivot.
Lazy heap entries with stale row sizes are ignored; every
current nonzero row has a current-size heap entry.

When at most 3,500 columns remain, switch to FLINT's exact
nmod_mat_rref. To avoid dense storage of all remaining equations,
take a deterministic randomized sample of at most twice the
remaining column count. Its RREF supplies its exact rank and
pivot equations; all active rows, including every unsampled row,
are then reduced using those equations onto the remaining
free coordinates. Retain **every nonzero reduced equation**,
then repeat until no equations remain. The sampled RREF rows
are linear combinations of the active equations and the
substitution preserves each unsampled constraint; the sum of
the sparse pivot count and the exact dense ranks is the rank of
the original row system. This is an exact solver, not a sampled
rank estimate. All modular products are less than 10^18 with
p<10^9 and the signed 64-bit multiplication bound is respected.

At both test primes the arithmetic is:

    48,623 sparse pivots, 3,500 columns remain
    dense block 7,000 x 3,500: rank 3,435, leaves 65
    dense block 130 x 65: rank 54, leaves 11
    dense block 22 x 11: rank 9, leaves 2
    dense block 2 x 2: rank 1, leaves 1
    final rank 52,122; nullity 1.

The stored sparse and dense pivot equations are back-substituted in
reverse order to give an explicit pivot-normalized one-dimensional
kernel. The solver verifies every original matrix row against that
basis. A separate Python streaming verifier independently checks
all 100,162 rows and the nonzero normalization at each prime.
The verifier checks the kernel witness; the lower rank bound is
provided by the exact pivot/rank elimination, not inferred merely
from a displayed kernel.

For an additional calculation at p=1000003, hybrid-alternate.cc
chooses a different tie-order of sparse pivots, different dense
threshold (4,500), and different deterministic sample seed. It
gives a distinct rank path but the same exact rank 52,122.
The independent kernel verifier proves the resulting differently
normalized kernel is proportional to the first. The companion
JSON records SHA256 of both full raw matrices, the two kernels,
and the alternate kernel. The raw matrices and kernels can be
regenerated, rather than distributing bulk row data.

## 3. Strict global identification

By section 1 the actual rational common principal eigenspace for
the three chosen eigenvalues has dimension <=1. The actual source
form supplies a nonzero characteristic-zero vector, so this
dimension is 1. Each of the four actual labelled target forms and
its explicit modular elliptic curve lies in that line (their
actual known three principal eigenvalues agree). They therefore
have the same full principal Hecke eigensystem, not just the
three imposed eigenvalues.

Cremona–Thalagoda–Yasaki, arXiv:2502.00141v2 Theorem 3.1
(and Cremona arXiv:2601.17524 Theorem4.1) proves that full
eigensystems with the same principal restriction differ by an
unramified class-group character. Equal trivial central
characters force that character quadratic. The actual signed
Hecke values at nonzero-trace primes agree, and those genus
classes span the entire two-dimensional genus group, verified
for every label. Thus the character is trivial. Strong
multiplicity one proves the exact automorphic equality globally
for all four.

This removes the final four candidate-only statuses of v73. At
this snapshot **164/180** frozen labels are strictly compared
(2 of those are earlier project controls), 8 remain reliant
on published complete newspace dimension, and 8 on AHTW
preprint-dependent local augmentation. There are no candidate-only
labels in that frozen scope after this supplement. It is not
a universal generalized Eichler–Shimura existence theorem.

## 4. Reproduction

1. Restore local-only source data with restore-input.py and the
   exact source manifest (optional --blob-dir supports verified
   cached raw blob bytes). Run model-replay.gp, groupcheck.gp and
   principal-input.gp with PARI/GP. All raw source data generated
   by restoration are local-only and must not be redistributed.
2. Use the v69 build conditions: public bianchi-progs/eclib
   20261210, SCALAR_OPTION=2 long, FLINT3.6, NTL, GMP, MPFR.
   Apply face-relations-export.patch and homspace-precut.patch
   to a temporary public checkout. The former includes the
   `PRECUT_EXPORT_ONLY=1` option to exit after writing raw
   rows, before running the original huge kernel calculation.
   Compile principal_export.cc against the same long-scalar
   object files and patched objects, excluding any other driver's
   main. (The long build must be consistent, not mixed with the
   original arbitrary-precision linear-algebra object files.)
3. The first line of principal-input.gp output contains the
   label followed by the exact five-field input header.
   Strip the initial `INPUT <label>` prefix. Set the test
   prime field of the header to the chosen p. From public
   bianchi-progs code/ (for geodata), execute:
   
       PRECUT_EXPORT_ONLY=1 PRECUT_COUNT=3 PRECUT_STRIDE=16            ./principal-export rank.in d952-stride16

   The driver chooses the modulus supplied in rank.in. It writes
   d952-stride16-<p>.rows.pre. Repeat with the other modulus.
4. Compile the hybrid solver with `g++ -std=c++17 -O3
   hybrid-kernel.cc -lflint -o hybrid-kernel` (include/library
   paths as necessary for FLINT3.6), and analogously the alternate
   solver. Run each on the generated .rows.pre file. The explicit
   normalized basis is emitted to .rows.pre.hybrid.kernel or
   .rows.pre.alternate.kernel. Use verify-kernel.py with the raw
   matrix, kernel file, and optional alternate kernel file.
   The compact rank-certificates.json records exact hashes,
   ranks and the proportionality and all-row checks.

This is a practical exact hybrid solver for large sparse Hecke
systems; no asymptotic complexity or worldwide priority claim
is made.
