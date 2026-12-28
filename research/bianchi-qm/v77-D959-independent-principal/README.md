# D959: independent principal-Hecke certificates for the eight remaining v48 labels

The eight frozen genuine labels at levels 32.2/32.5 and 64.1/64.7
were already explicitly realized by v48's rational-2 construction,
with exact conductor and every stored signed coefficient. v48's
global comparison depended on AHTW arXiv:2607.11763v1
local-global compatibility at the coefficient prime. The present
independent integral modular-symbol rank check is the alternative
comparison; it requires no such preprint and no published dimension
table. The earlier four level16 labels were already upgraded in
v60 and are not counted again.

Over K=Q(a), a²−a+240=0, use the base curve

    [0,159a+2690,0,1887a+420545,0]
    j=(238623a−16612303)/64.

Let G=[−1,a−17,2,182032a+5957616], the exact four squareclass
generators used in v48. For a bitmask m, the twisting element is
the product of G_i for its set bits. The following map has
conjugation flag 0 for the base curve as displayed and 1 for its
coefficient conjugate (the global G_i remain in the fixed basis):

| label suffix | conjugation | bitmask |
|---|---:|---:|
| 32.5-c | 0 | 1 |
| 64.1-c | 0 | 7 |
| 32.5-d | 0 | 11 |
| 64.1-a | 0 | 13 |
| 32.2-c | 1 | 1 |
| 64.7-a | 1 | 3 |
| 64.7-c | 1 | 9 |
| 32.2-d | 1 | 11 |

The construction and model-replay.gp establish every exact
conductor ideal and all 25 stored signed values for each label.
At split5, the original E has traces -4 and 0 (ordinary versus
supersingular), so E is not geometrically isogenous to its
conjugate, excluding CM and twisted base change. At a good
prime over3, trace2 determinant3 gives discriminant -8 nonsquare
mod5, so the Caraiani–Newton criterion proves modularity. The
twists and conjugates are modular and retain genuine geometry.

The source manifest is the eight-row exact subset of frozen v46
and v48; restoration verifies each original row's pinned Git
blob / trace digest before generating local-only input.

## Independent raw and projected rank proof

Use the necessary integral raw-edge equations and exact
hybrid elimination developed in v69 and v74, with normalized
outer-kernel import and projected necessary equations as in v76.
For each raw generator e_i, the eigenfunctional equation
f(T e_i)−lambda f(e_i)=0 is an integral necessary equation
on every actual rational eigenfunctional. Use only a
deterministic stride subset; exact field arithmetic in the
public bianchi-progs 20261210 geometric / Hecke correspondence
generates every retained row. Nothing is inferred from
candidate-predicted coefficients.

### Level32.2

There are 88,930 raw signed generators and 166,778 geometric
face rows. At stride128 the three initial actual principal
operators

    chi(7.1)=1,
    T(P3a²)chi(3.2)=1,
    T(P3b²)chi(3.1)=1

give 3*695 extra rows, total 168,863. The hybrid-wide exact
solver switches to dense at 6,500 remaining columns and
selects at most 1.5 times that many rows in each dense block.
All unsampled residual rows are reduced and retained as before.
At both p1000003 and p1000033 the exact rank is 88,684 and nullity246; the raw row bodies are identical.

Import that normalized outer kernel (identity on its free raw
generators) and independently verify the geometric relations
against it, with the full original augmented rows verified
by verify-outer.py. Compute projected necessary equations
using all free generators for the first three operators
above and the fourth actual operator

    T(P5a²)chi(5.2)=-5.

Exact dimensions are 246→115→14→7→1. The shifted matrices,
kernels, pivot identities and nonzero minors are independently
replayed. The actual common rational eigenspace has a saturated
integral lattice in the raw dual generators, whose reduction
is injective as a lattice quotient into the verified modular
outer space. Thus dimension1 bounds and identifies the actual
common eigenspace, not merely the space of predicted eigenvalues.

Both independently regenerated prime-characteristic systems produce the
identical projected rank chain; compact exact rank certificates retain
all nonzero minor determinants and matrix/kernel digests.

### Level64.1

The independently generated raw signed system has 118,894
generators, 223,282 geometric rows and 3*465 extra rows at
stride256, total224,677. Its initial actual operators are

    chi(7.1)=1,
    T(P2b)chi(11.1)=-1,
    T(P3a²)chi(3.2)=1.

The hybrid-large exact solver switches to dense at 9,000 remaining
columns, selecting at most 1.25 times the remaining column count for
each RREF stage. Both independently regenerated moduli give identical
raw row bodies, exact rank 118,685 and nullity209: 109,894 sparse
pivots, then dense ranks 7,805,917,69. The projected necessary
operators after the three above are

    T(P3b²)chi(3.1)=1,
    T(P5a²)chi(5.2)=11,
    T(P5b²)chi(5.1)=-5,
    T(P7)chi(42.3)=0,
    T(P11a)chi(45.5)=4,
    T(P11b)chi(47.1)=-4.

At both moduli the verified exact projected dimensions are

    209 → 101 → 14 → 8 → 4 → 4 → 4 → 4 → 4 → 1.

Every nonzero rank has an independently checked nonzero minor,
and the repeated dimensions also have verified kernel identities.
All original augmented raw rows and the pivot-normalized
209-dimensional bases are independently streamed and checked.

## True conjugate transport

The two labels at each representative level satisfy identical
complete stored principal signatures and their nonzero-trace
genus classes span the full one-dimensional genus group. The
exact source ideal and prime permutation gives 32.2-c→32.5-c,
32.2-d→32.5-d, 64.1-a→64.7-c, 64.1-c→64.7-a.
When a representative common principal line is shown unique,
every actual conjugate source eigensystem pulled back belongs
to it. Cremona–Thalagoda–Yasaki arXiv:2502.00141v2 Theorem3.1
implies the actual target and the modular curve forms with the
same principal restriction differ by an unramified class
character; equal trivial central characters force it quadratic,
and the verified nonzero signed genus span makes it trivial.
Strong multiplicity one gives actual labelled global equality.

The global comparison is independent of finite trace equality
alone and of the AHTW coefficient-prime compatibility.


## Final scope and reproduction

This removes the final eight AHTW-dependent statuses of v73/v76.
Together with v74 D952 and v76 D915, all 180 retained frozen v46
labels now have strict global comparisons (including two earlier
project controls). No candidate-only, published-newspace-dimension
or AHTW local-augmentation dependence remains in that particular
scope. This is not a universal generalized Eichler–Shimura result or
a claim of worldwide priority.

Run restore-source.py against the supplied manifest, with an optional
SHA-verified blob directory. Then GP model-replay.gp, groupcheck.gp,
input32.gp and input64.gp; the last two create the representative
inputs for actual public Hecke correspondences. Their first-line
modulus field may be changed to the second prime. In a temporary
consistent long-scalar SCALAR_OPTION=2 build of public bianchi-progs
and eclib 20261210 with FLINT3.6, use the same export/import driver
and source patches as v76. The source geometry is preserved.
At level32 use the following commands from public code/:

    PRECUT_EXPORT_ONLY=1 PRECUT_COUNT=3 PRECUT_STRIDE=128 ./principal-export input32.in prefix32
    ./hybrid-wide prefix32-p.rows.pre
    python verify-outer.py prefix32-p.rows.pre prefix32-p.rows.pre.hybrid-wide.kernel
    PRECUT_COUNT=3 PRECUT_IMPORT_KERNEL=prefix32-p.rows.pre.hybrid-wide.kernel ./principal-import input32.in projected32
    python verify-restricted.py projected32-p.rows

At level64 substitute input64.in and prefix64, stride256,
hybrid-large and suffix .hybrid-large.kernel. Repeat both level groups
at the two primes. The hybrid solvers use exact FLINT nmod_mat RREF
after sparse elimination (compile as C++17 linked to FLINT3.6).
All omitted equations in the raw subset are only omitted necessary
constraints, not assumed false or redundant. Rank upper-bound
validity follows from the saturated actual dual-generator lattice.
Rank lower bounds follow from exact independent sparse pivots and
dense RREF plus substitution of every row, while the separate
Python verifiers check the complete normalized raw bases and all
projected rank/kernel/minor certificates. No bulk upstream trace
arrays or raw matrix files are redistributed. Regenerate those
local-only inputs from the pinned source and public geometry.
