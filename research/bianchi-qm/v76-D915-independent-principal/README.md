# D915: eight strict genuine elliptic identifications, removing v47 dimension dependence

The eight frozen labels 2.0.915.1-83.1-a,b,c,d and
83.2-a,b,c,d were explicitly constructed in v47. Their exact conductor
and signed traces were verified there, with global identification
relying on the published full-newspace dimensions. The present
independent raw-edge plus projected principal-Hecke calculation
removes that dependence for all eight. No AHTW local-global
compatibility preprint or dimension table is needed.

## Exact geometry and target rows

Over K=Q(a), a²−a+229=0, the small base curve is

    E: [a1,a2,a3,a4,a6] = [1,41+3a,0,27a-180,0].

Take its quadratic twists by 1, -3, 5, -15 for suffixes a,c,d,b,
respectively at level83.1. Their conjugates have labels b,d,c,a,
respectively at level83.2. The replay checks the full exact
conductor ideals and all 26 stored signed coefficients for each of
the eight. At the split prime43 the base curve has traces -6,10
and distinct ordinary Frobenius fields Q(sqrt(-34)),Q(sqrt(-2)).
This proves nonisogeny to its conjugate (and excludes CM), hence
genuine non-base-change. At the good prime3 the trace0 polynomial
has discriminant -12 nonsquare mod5. By the Caraiani–Newton
modularity criterion (Theorem 7.1(1), arXiv:2301.10509v4) E is
modular, and its twists and conjugates are modular.

The pinned source restoration and direct model-replay.gp certify
this independently of the new principal-rank test. The original
v47 stored-prime Livné comparison only had rank11, not14;
this supplement uses independent modular symbols instead.

## Raw outer rank and projected necessary equations

Using v69/v74 methods, at level83.1 the public bianchi-progs
signed edge presentation has 37,633 generators and 61,607
geometric face rows. Impose the actual known principal equations
on every 64th raw generator (stride64), for

    chi(3.1)=1, chi(5.1)=1, T(P3^2)=-3.

Each contributes 589 nonzero integral rows, for 63,374 total
rows. They are necessary equations on every actual dual
eigenfunctional. The exact hybrid sparse/dense solver at each of
p=1000003,1000033 gives rank37,627, nullity6. Both raw row
bodies agree exactly. The independent verify-outer.py checks
every raw equation against the explicit six-dimensional
pivot-normalized kernel, and the hybrid elimination verifies
the matching rank lower bound.

The six-dimensional kernel is an **outer space**, not an
assertion of honest entire relative homology. Regenerate the
geometric relations and import this previously certified
normalized outer kernel into the modular-symbol chain evaluator.
The imported basis has identity on its six free-generator rows;
the implementation checks every regenerated geometric relation
against the imported basis. The extra raw equations are
independently verified via the exact exported raw matrix and
kernel hashes. For each actual eigenfunctional f in this
outer basis, its value on every transformed free edge is
computed by the genuine signed-edge Hecke correspondence.
The projected necessary eigen-equations are therefore valid
even if the artificial outer space is not invariant under the
operator. Restrict the next equation to the prior outer kernel
by its pivot-normalized basis. The exact three projected
equations at both primes give dimensions

    6 -> 3 -> 2 -> 1.

The independent verify-restricted.py checks the shifted matrices,
kernel identities, pivot normalization, composition and
nonzero minors; both moduli give minor determinants -1,-1,24.
No claim that omitted projected rows are redundant is used.

The rational actual common eigenspace embeds in the raw
integral dual-generator lattice, where its saturated lattice
basis reduces independently modulo either prime. Thus the
final modular dimension1 is an upper bound on the actual
rational common eigenspace. Every actual target and candidate
with the imposed eigenvalues lies there, so it is exactly one
line. They share the full principal Hecke character.

Cremona–Thalagoda–Yasaki arXiv:2502.00141v2 Theorem3.1 says
that equality of principal eigensystems implies difference by
an unramified class-group character. Equal trivial central
characters force it quadratic; the exact nonzero signed
traces span the entire two-dimensional genus group for every
label, so the character is trivial. All four level83.1 labels
have identical stored principal signatures and satisfy the three
imposed equations. Exact ideal conjugation gives the actual
source permutation a→b,b→a,c→d,d→c to level83.2, with equal
stored traces and the same full principal restriction after
pullback. The same rank-one and genus test proves true
conjugation transport, not an inference from matching finite
rows alone. Strong multiplicity one identifies all eight.

This changes the v74 frozen comparison totals to 172 strict
(including two prior-project controls), zero
published-dimension-dependent, and eight remaining AHTW-dependent
D959 labels. No candidate-only rows remain. The scope is the
same frozen 180-label experiment.

## Reproduction

Restore source data using restore-source.py and source-manifest.json
(optional --blob-dir). Run model-replay.gp, groupcheck.gp and input.gp
with GP; input.gp generates the exact representative arithmetic
input, with prime field in the first header line. All generated
source arrays are local-only and not distributed in this release.

Build as v74 with consistent SCALAR_OPTION=2 long linear-algebra
objects, public bianchi-progs/eclib 20261210, FLINT3.6, NTL,
GMP, MPFR. Use the supplied face-relations-export.patch and
homspace-precut.patch for the raw exporter, and the alternative
face-relations-import.patch for the projection driver; the latter
adds a normalized-kernel import mode and skips regenerating
expensive raw Hecke rows. Both patches are against the original
public face_relations.cc. Compile the common principal_export.cc
driver against each patched build; other driver main objects
must be excluded.

For each supplied modulus p, from public bianchi-progs code/:
    
    PRECUT_EXPORT_ONLY=1 PRECUT_COUNT=3 PRECUT_STRIDE=64       ./principal-export input-p.in d915-quick
    ./hybrid-kernel d915-quick-p.rows.pre
    python verify-outer.py d915-quick-p.rows.pre d915-quick-p.rows.pre.hybrid.kernel
    PRECUT_COUNT=3 PRECUT_IMPORT_KERNEL=d915-quick-p.rows.pre.hybrid.kernel       ./principal-import input-p.in d915-projected
    python verify-restricted.py d915-projected-p.rows

Build hybrid-kernel.cc with standard C++17 plus FLINT exact
nmod_mat. Compact rank-certificates.json records the exact
ranks, pivot and minor witnesses and file hashes. The raw
matrices, kernels and projected matrices can be regenerated,
rather than distributing upstream raw vectors. See v74 for
the complete hybrid elimination and saturated-lattice proof.
No claim of worldwide priority is made.
