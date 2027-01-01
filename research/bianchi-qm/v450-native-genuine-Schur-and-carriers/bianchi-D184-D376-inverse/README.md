# Rational-j inverse controls for D184 and D376

This package finds explicit modular elliptic curves with the exact
level ideals and all available signed source Hecke traces for four
labels over each of K=Q(s), s^2=-46 and s^2=-94. The source
missing-curves record calls the D184 labels “No curve has the given
traces” and the D376 labels “No curve found”. These are catalogue
corrections and inverse controls, not a global priority assertion.

**All eight labels are now strictly identified globally.** The D184
forms use a full Livne test in the stored source data. D376 additionally
uses genuine Hecke coefficients independently computed from the pinned
upstream modular-symbol source by building bianchi-progs, and both
level9 and level81 have an exact global comparison.
These reconstructions reinforce earlier project computations; we make
no new-label or first-priority claim. D184's four labels were already
proved using Livne in the project's v59. The older public v55/v59/v78
files surveyed did not list these D376 labels, but earlier status-0
work may well have included them.

## Models

Take the non-CM rational elliptic curve

    E0: y^2 = x^3 + (3/242)x + 1/121,  j=64/9.

Over the indicated K its quadratic twist by delta has rational
short coefficients (3/242)*delta^2 and (1/121)*delta^3.

| K | source short label | delta |
|---|---|---|
| s^2=-46 | 9.1-a | 66s-924 |
| s^2=-46 | 9.1-b | 33s-462 |
| s^2=-46 | 81.1-a | -11s+154 |
| s^2=-46 | 81.1-b | -22s+308 |
| s^2=-94 | 9.1-a | 561s-1518 |
| s^2=-94 | 9.1-b | 1122s-3036 |
| s^2=-94 | 81.1-a | -374s+1012 |
| s^2=-94 | 81.1-b | -187s+506 |

They are modular by the rational elliptic modularity theorem,
quadratic base change and quadratic twisting. The conductors
are the HNF ideals (3) and (9) respectively, of norms 9 and
81. Their finite trace matches use exact source prime-ideal
ordering by norm and HNF (conjugate labels may exchange if
one chooses the conjugate field generator, without affecting
the two-label occurrence statements). PARI ellap checks all
100 stored D184 traces and all 25 D376 traces.

Source-only inverse search jsearch.py employs good-prime
trace-square restrictions on rational j, with inert prime
relation a_q^2=2q plus or minus a_(qO_K), using good
reductions of rational j and allowing j=0,1728 modulo q.
For D184 the bounded search |numerator|<=10^10 and
denominators 3^k, 0<=k<=20, leaves the three non-CM
candidates 64/9,85184/3,-873722816/59049. This is a
bounded inverse heuristic only. The exact check of the
actual candidate models does not depend on completeness
of that rational-j search. For each of those j's the
twists.gp search enumerates the finite S-squareclass
possibilities (S containing the rational bad support of
the selected model, 2 and 3). The output finds all
eight labels for each of the three j-values, consistent
with rational isogeny class alternatives. Proof uses
the displayed j=64/9 models only.

## Strict residual proof, common to both fields and levels

The intrinsic source Schur sieve already proves that
all eight source systems have free rank-two Z2 forms.
At all good stored primes away from 2 and 3 their
traces are even. We must first prove this globally.

The residual image is a subgroup of GL2(F2)=S3.
If it contains an element of order3, it is C3 or
S3. Both are ruled out by residual.gp.

At the sole prime over 3 the source conductor
exponent is one or two. The original 2-adic Artin
conductor is at most that exponent by published
local-global compatibility (Mok 2014, Thm1.1; the
special case can only reduce the local monodromy
term, not increase it). A residual wild inertia
image containing order3 would have invariant
codimension two (an element of order3 in GL2(F2)
has no eigenvalue1). The characteristic-zero
invariants inject on reduction of a primitive
invariant lattice, and therefore also vanish
for the corresponding group. Wild nontrivial
inertia further contributes positive Swan
conductor, contradicting the upper bound two.
Thus no order3 inertia at 3 (the tame inertia
has prime-to-3 image). In particular any cubic
character over the quadratic sign field of an
S3 residual extension is unramified above 3.
It is tame above 2 and factors through the ray
modulus consisting of each prime above2 once.

If the image itself is C3, its cubic character
is unramified above 3 by this argument and also
above 2 because K has residue field F2 there
(tame abelian characters kill the pro-2 units,
and F2^* is trivial). The certified K class
groups [4] and [8] have no 3-part, so this is
impossible.

For S3 enumerate its 15 possible quadratic
sign fields. Their characters have conductor
modulus dividing v2^5*v3: at the ramified
2-place e=2, the 2-adic logarithm on U3 gives
surjective squaring onto U5; at 3 quadratic
characters are tame and have exponent at
most one. The certified base ray class group
is [16,4,2,2] for both fields. For each
sign field L, all order3 ray characters of
modulus rad(2 O_L) are enumerated. If the
cubic extension gives S3 it must be
anti-invariant under L/K. At K primes
split in L, source even trace implies
both characters over the two L places
are trivial. At inert sign places the
S3 transposition already has even trace.
Use unordered pairs at rational split
primes and handle a partial last pair
conservatively.

For D184, only the sign field K(sqrt2)
has cubic candidates (ray [6]), two
inverse anti-invariant characters; the
even source trace at norm31 eliminates
both. For D376, only K(sqrt(-6))
has cubic candidates (ray [24]), again
two inverse anti-invariant characters;
the even trace at norm5 eliminates
both. Every class group is certified
using bnfcertify; all other sign
fields have zero cubic characters.
Thus globally both source residual
representations have trivial
semisimplification. The elliptic
control also has trivial residual
semisimplification: the rational
2-division polynomial factors as
(11x+2)(22x^2-4x+1) up to a rational
scalar, so it has a rational 2-torsion
point, preserved under every quadratic
twist.

## Exact characteristic-zero comparison

Apply the Faltings--Serre--Livne theorem
in the even-trace case; see
Dieulefait--Guerberoff--Pacetti,
*Proving modularity for a given elliptic
curve over an imaginary quadratic field*,
Math. Comp. 79 (2010), arXiv:0804.2302.
Both representations have cyclotomic
determinant, globally even mod-2 traces,
and ramification support in the primes
above 2 and 3. The required finite test
is a noncubic subset of the Frobenius
vectors in the maximal elementary
abelian 2-extension unramified outside S.

The exact S-squareclass dimensions are four.
For D184 a basis is (2,3,-1,2s+4);
for D376 it is (2,3,-1,8s+272).
The S-unit component and the extra
S-classgroup 2-torsion are obtained by
certified class-group principalization;
the S-class invariants are [2] and [4].
The extra generator's principal divisor
has even valuations outside S and its
outside-S half-divisor is the nonzero
class of order2 in the corresponding
S-class group. All these bases have
the expected rank by the standard
S-squareclass exact sequence.

Homogeneous cubics on F2^4 as functions
are spanned by the 14 squarefree
monomials of degrees one through three.
livne.gp evaluates these monomials on
all supplied S-good Frobenius vectors
and prints exact independent rows.
For D184 rank=14 exactly; hence its
four source systems agree with their
explicit elliptic models globally,
by the theorem, not by finite matching
alone.

For D376 at level9, the independent
published dimension table
dims/dimtabnew.94.1-100, pinned blob
d3be8aa350f471e07daa16db1d12f2d5c4279330,
certifies that the entire cuspidal-new
space at level9.1 has dimension two.
The two explicit already modular curves
of exact conductor (3) have distinct
signed spectra, so exhaust this space
and give strict geometric realizations
of the two source labels. No assumption
about completeness of rational forms
inside a larger-dimensional space
is needed.

For D376 level81 the stored 25-prime set alone gives rank11/14.
The 15 quadratic extension attempts also give insufficient noncubic
ranks. We therefore compute **additional original Hecke coefficients**,
not estimates from the matching elliptic curve.

Using original JohnCremona/bianchi-progs commit
76354437fef9effe08328441e8d09aab3a0388d4 (2025-06-26), with exact
Debian library versions recorded in build-packages.sha256, we build
moreap1 and nflist. The raw upstream newform-data/2.0.376.1/81.1
pinned blob c95d7f14cc5a9f54fda3361eb4246094a4c5b219 is fetched
from the original public repository (not distributed here). nflist reconstructs the two exact source rows from that
one stored orbit representative; the released digest D376-nflist.sha256 checks the two original catalogue rows without republishing their arrays. The code's newforms::list constructs
genus-character twists, and newform::twist explicitly multiplies each
stored eigenvalue by that genus character. Here b is the stored
representative and a its unique nontrivial unramified quadratic twist
by the discriminant 8 character (K(sqrt2), unramified since 8 and -47
are the relatively prime discriminant factors of -376). This is also
exactly the relation between the two displayed actual curve twists.

The native moreap1 program reads the stored eigenvalue data, recovers
the modular-symbol eigenspace via makebases, and computes the Hecke
operator eigenvalues at the requested actual prime ideals. The
output D376-moreap.log records both primes above each rational prime.
A second independent run at verbosity2 (D376-moreap-verbose.log, excerpt retaining dimension and new-eigenvalue records)
returns the same values and explicitly records eigenspace recovery
dimensions 175 -> 49 -> 1. The pinned implementation uses sparse
modular linear algebra (default auxiliary prime 1073741789 in the
matching eclib header), then recovers the eigenvector; the dimension-one
eigenspace and Hasse bound far below half this modulus make the
bounded integral Hecke eigenvalues unambiguous. This is the standard
modular-symbol method in the source code, not a numerical approximation:

| rational prime | original modular trace at each prime |
|---|---:|
|89|-10|
|103|-6|
|191|-8|
|241|-2|

All have trivial genus character, so these are also the new traces of
label a. At these norms HNF prime-ideal tie order is irrelevant since
the two eigenvalues are equal. D376-extra-verify.gp independently
point-counts the elliptic candidates, checks all the original 25
signed source traces and all eight new source traces, and evaluates
the four new Frobenius classes on the exact squareclass basis.
The new classes are precisely the previously missing nonzero vectors
(0,1,0,0), (0,1,1,1), (0,0,1,1), (0,0,0,1). The augmented set has
all 15 nonzero vectors and degree-at-most-three evaluation rank14/14.
By the global residual-even proof above and Livne, both D376 level81
models now agree with the source entire compatible systems exactly.
The build and original source data are independent of the candidate
curve models; no candidate point count is substituted for a Hecke
coefficient.

The prior insufficient-rank extension experiments are retained in
livne-over-quadratic.gp/log only as reproducible negative attempts.

## Replay

Run source.py with the pinned manifest
and newforms files available to regenerate
the original exact source vectors.
Run jsearch.py for the bounded j search,
twists.gp for model extraction, residual.gp
for all residual exclusions, and livne.gp
for the noncubic rank checks. No model
training, approximate period recognition,
or conjectural Selmer ranks are used.

The additional D376 AP construction is replayed by build-moreap.sh;
D376-extra-verify.gp then checks the exact noncubic augmented set.
The independent basis-audit.gp verifies that both S-squareclass
bases have the exact expected dimension and independent S-torsion
half-divisor classes.
