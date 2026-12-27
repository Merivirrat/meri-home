# Explicit rational base-change origins for 74 additional frozen labels

This is the bounded rational-origin branch of the frozen v46
missing-curve census. It addresses the 74 labels with upstream
base-change code ±1 and CM code 0 that were located by the rational
elliptic-curve table pass. The four remaining labels of the same
metadata branch were reconstructed independently in v55 by extracting
rational cubic subfields of their unique residual S3 extension; those
four are not counted here again.

**All 74 explicit curves have exact matching conductor and every stored
good signed Frobenius trace.** The equations and quadratic twisting
elements are in models.json. All are actual modular elliptic curves
because they are quadratic twists of restrictions to imaginary
quadratic fields of elliptic curves over Q; classical rational modularity,
cyclic base change, and automorphic quadratic twisting apply.
They are not genuine non-base-change examples. The proof categories
in status.json distinguish finite arithmetic matching from exact global
labelled comparison. The current verified scope is 70/74 strict global
comparisons: 26 S3, four standard Livné, and 40 independent principal
rank comparisons. Four D952 level81 labels remain candidates only
because their large homology comparison has not yet completed. No worldwide priority claim
is made.

## 1. Finite metadata versus actual descent

In bianchi-progs release 20261210, code/newforms.cc lines 487–775,
the code ±1 is a finite indicator, not a theorem that a rational
classical form actually descends. The exact routine compares
conjugate-prime stored traces (equal for +1 or equal up to sign for −1)
and tests a common squarefree part among 2p±a_P at inert good primes.
The algorithms below reconstruct a specific rational elliptic curve
and its quadratic twist; the independent comparisons are the
mathematical verification of actual descent in the cases proved.

For a rational elliptic origin E/Q the necessary projective constraints
at a good rational p away from the field discriminant and level are

  a_p(E)^2=a_P^2 if p splits,
  a_p(E)^2∈{2p+a_P,2p−a_P} if p is inert.

Both follow from the characteristic polynomial of Frobenius and the
fact that quadratic twists only change its trace sign. At primes in
the discriminant we impose no such projective filter. A rational twist
of E can be chosen with conductor supported at the rational primes
dividing |disc(K)|·Norm(level) whenever the assumed rational descent
exists: at all other primes the projective representation is
unramified, so inertia is scalar of order at most two, removable by
one local quadratic twist. At odd primes use the product of the
corresponding rational primes, and adjust the local dyadic ramified
class if necessary by −1 and/or 2 without introducing any odd ramified
prime. Néron–Ogg–Shafarevich applies after twisting.

The bounded table pass uses the public PARI/Cremona elldata package,
version Debian pari-elldata_0.20210301-1_all.deb, SHA256
426ebe29856d873782c33b109f037c28d5629e350532659f2814bfc0e43311c3.
The table covers all rational isogeny classes of conductor <500000.
We restrict candidate prime support as above and use the standard
rational elliptic conductor exponent bounds 8 at 2, 5 at 3, and 2
at primes ≥5. The original augmented 78-label scan (including
the v55 branch) had 24 projective-signature groups, 1715 possible
conductors and 341 table blocks. Exactly 22 groups, comprising the
74 labels here, had at least one candidate. The remaining two groups
were the v55 four high-conductor results.

This is a bounded discovery method, not a global existence theorem
and not a claim of exhaustion of larger rational conductors. The
optional discovery-scan.py reproduces the projective pass from the
74 source rows and a local copy of the public table. Exact equations
and proof verification need no copy of that table.

## 2. From a rational model to the target twist

For each rational candidate E/Q, form K and let S contain primes
above the rational conductor and target level. Enumerate the finite
space of quadratic classes with even valuation outside S using the
certified full S-unit group and even-order generators of the S-class
group quotient. At a good prime outside S, the absolute trace match
is known, and a nonzero trace gives a linear equation for the
quadratic sign of the twist. Solve these equations over F2, then
test each resulting twist for the exact conductor ideal and all
signed good traces. A large squareclass representative is reduced
by taking the ideal J whose prime exponents are half the even
valuations, replacing J by an equivalent reduced ideal J0, and
dividing the twisting element by the square of an exact principal
generator of J/J0. This keeps its K-squareclass unchanged.

The opening arithmetic assertions follow by direct independent
replay of models.json using model-replay.gp, which checks all 74
rational models, exact K conductors, and every good source coefficient.
The raw input is the pinned JohnCremona/bianchi-data commit
73d00de01edf963b8ed144f0ac8a9f9460155a96; the manifest gives row
indices and both Git blob and trace-vector digest.

## 3. Conventional 2-adic comparison

The model replay alone is not enough to prove equality with each
labelled eigensystem. The independent ray calculations address the
automorphic representation itself, unramified outside 2 and its
level. Grouping identical parities gives 22 exact sign/cubic-ray
enumerations among these 74 labels. A nonzero odd trace eliminates
a trivial residual trace; the parity equations force zero sign on
order-three Frobenii. All cyclic cubic candidates are excluded.

In each odd-residual case there is exactly one S3 residual ray
extension. In the even-residual cases there are no cyclic cubic or
S3 ray survivors (no elliptic-local-only filter is required for this
exclusion). At odd places of level exponent one, the prime-to-2
semisimplified local-global compatibility bounds residual inertia
to the unipotent Steinberg case. At other bad odd places use the
full tame or wild cyclic-three ray bound. The latter at a
3-adic extension with absolute ramification e is 1+floor(3e/2),
from the p-adic logarithm and the cubing of high unit groups.
If sign inertia is ramified at an odd place other than 3 or at
2, extra cubic inertia is impossible: tame inertia is cyclic and
in characteristic 2 the wild normal subgroup of an S3 inertia
group cannot be a nontrivial 2-group. These are upper bounds
on the ray possibilities and are valid before assuming geometry.

For the 26 odd-residual targets, the cyclic-three exclusion also
proves a split Q2 model of the characteristic-zero target. A
semisimple reducible rational-trace representation has its two
characters in a field of degree ≤2 over Q2 by solving the trace
equations at a group element separating them; its odd trace would
force residue field F4 and a cyclic-three quotient, contradiction.
The same obstruction excludes a division quaternion trace algebra
in the absolutely irreducible case: compact image lies in its
maximal-order units, whose residue field F4 controls reduced trace
modulo 2. The residual image in the resulting split algebra is S3.

The exact norm-square discrepancy method (previous v55 proof)
compares our geometric representation with the unique automorphic
residual S3 extension. For a cubic fixed field C of the S3 extension,
the relative norm-square kernel in C(S_C,2) is computed from its
certified S-unit and S-class basis. At every good odd transposition
prime the degree-2 prime over it supplies a quadratic evaluation.
If these evaluations span the full kernel dual, the usual
Faltings–Serre discrepancy extension S4 cannot occur: for matrix
U=[[1,1],[0,1]] and trace-zero D=[[a,b],[c,a]], squaring the
discrepancy at a transposition gives D+UDU^{-1}=cU and tr(DU)=c,
so a nontrivial evaluation would contradict the known original
Frobenius trace. Scalar differences are controlled by the odd
trace sign constraints, the surviving sign character being a
coboundary. The two-dimensional summand of the trace-zero
matrix module has H^1 and H^2 zero for residual S3 because the
normal odd-order C3 acts without fixed vectors.

The S3 replay computes full kernel ranks for **all 26** of these
targets. No recent local-compatibility preprint or historical
newspace dimensions are needed.

For the 48 all-even targets, the residual trace is globally zero
by the exhaustive cubic-ray exclusion. Each has a good odd
Frobenius with distinct Q2 eigenvalues (exact square-discriminant
witness), which proves existence of a rational Q2 model by the
trace-algebra argument (or the same trace equations in the
reducible case). The conventional Livné noncubic test uses all
degree 1–3 squarefree monomials on K(S,2) Frobenius bit vectors.
For D184 levels 9 and 81, each with two labels, the rank is
14/14, giving four further strict comparisons. All other
even cases have rank deficiency with currently stored traces;
no missing values are filled by curve predictions.

## 4. Principal Hecke outer-space certificate

For the remaining even-residual groups we use the principal
Hecke algebra, not a newspace enumeration assumption. The
Cremona–Thalagoda–Yasaki paper arXiv:2502.00141v2, Theorem 3.1
(Theorem 4.1 in Cremona's original cited paper), proves that
two full Hecke eigensystems at the same level with the same
principal eigensystem differ by an unramified class-group
character. As both central characters are trivial, this character
must be quadratic. Proposition 3.6 guarantees nonzero principal
component of a new eigenform; both forms hence contribute to
the homological eigensystem on the principal component.

For a good prime P, use an integral principal operator
T(P) if P is principal, T(P)T(A,A) if P lies in a square class
and A²P is principal, or T(P²)T(A,A) if P lies outside the
square class and A²P² is principal (A may be chosen trivial
if P² itself is principal). Under trivial central character
the required eigenvalues are respectively a_P and
a_P²−Norm(P). Also use the principal character operators
T(A,A) for 2-torsion class generators, eigenvalue +1.
These are exactly the operators constructed in
bianchi-progs code/newforms.cc h1matop. The source HNF prime
order is directly checked against the C++ ideal objects.

The rank bound is computed on **full relative dual modular
symbols**, not inferred from a list of rational eigenforms.
Any characteristic-zero eigenfunctional in the rational
homological space satisfies integral edge/face and Hecke
equations on the finite modular-symbol generator lattice.
Distinct full principal eigencharacters yield independent
eigenfunctionals in the full relative dual via the invariant
cuspidal subspace and simultaneous primary decomposition.
The rational space of common eigenfunctionals intersects the
ambient integral generator lattice in a saturated lattice.
Reducing it modulo a prime preserves its dimension, and the
integral equations still hold. The use of the *dual* generator
lattice avoids any assumption that integral homology has no
p-torsion. Correspondences preserve integral homology, and
the edge relations use only the finite unit/stabilizer
denominators not divisible by the chosen test primes >3.

Compute the modular relative symbol quotient using public
bianchi-progs in the two independent prime characteristics
1000003 and 1000033, with denominator checks. Start with
the full mod-p dual space. At any stage the prior outer
solution space has basis matrix S, with pivot rows the
identity. For each next principal operator T and prescribed
eigenvalue lambda, a true joint eigenvector x=S v must satisfy

  (P_piv T S − lambda I)v=0.

The C++ routine s_calcop_restricted computes the projected
matrix P_piv T S directly by applying the integral modular
symbol correspondence to the pivot generators (homspace.cc
lines543–561). This is a necessary equation even without
assuming this projected action preserves the outer space.
Compute its kernel basis V and replace S by S·V. The exact
rank and kernel basis checks ensure that every true common
eigenfunctional survives. Each stage is exported with pivot
indices and kernel bases; verify-restricted.py independently
checks the rank, concrete nonzero minor, shifted-matrix
times basis equals zero, pivot identity, and cumulative
basis product. A sequence ending at dimension one proves an
upper bound of one on the characteristic-zero joint
eigenspace. The known target and known modular curve each
supply a nonzero eigensystem, so they must have the same
full principal eigencharacter.

Finally principal-groupcheck.gp independently checks the
signed a_P for square classes and a_P²−Norm(P) for nonsquare
classes on every good stored row of each label in the group.
The class-group-mod-squares vectors of primes with a_P≠0
span the full genus group, so no nontrivial quadratic
unramified character can preserve all the already matched
signed traces. This disambiguates the *actual labelled*
newform and not just its twist orbit.

The compact independent rank certificate table is rank-certificates.json
with the readable rank-summary.log. Of the twelve certified representative groups, eleven were independently computed over both primes; D2488 used one prime (a sufficient exact rank upper bound). status.json maps every label to its
representative and proof category. The four D952 level81 labels remain
explicit model-and-trace candidates only pending global identification. No unspecified Hecke trace or curve-predicted
value is used as target input.

## 5. Reproduction and source handling

Use PARI/GP 2.17.2 or compatible and Python 3 with NumPy for
the sparse outer-space rank verifier:

```
python3 restore-input.py
gp -q -f -s 500000000 model-replay.gp
gp -q -f -s 500000000 rays.gp
gp -q -f -s 500000000 s3.gp
gp -q -f -s 500000000 livne.gp
gp -q -f -s 500000000 principal-groupcheck.gp
```

The source raw HTTPS fetch can transiently return 403 (network
transport/rate limitations). Use a local directory of public
raw Git blob bytes, named either by blob SHA or original
file name, with `python3 restore-input.py --blob-dir DIRECTORY`.
All such bytes are checked against the Git blob SHA-1;
the recovered source row metadata and trace-vector SHA-256
are independently checked. No raw blob bytes or generated
source trace arrays are distributed here. The files
private-source.json, models-data.gp, rays-data.gp, local-blobs/,
and principal-local/ are generated local inputs or calculated
matrix data, not needed in the public distribution. The
derived models.json file contains equations and arithmetic
results only.

For principal-rank replays, build public bianchi-progs release
20261210 against eclib 20261210 and its public arithmetic
dependencies (PARI/GP 2.17.2, FLINT 3.6, NTL, GMP, MPFR).
Use SCALAR_OPTION=4 and the matching include/library paths
from its Makefile. Compile principal-restricted.cc as a
small additional program with the same code object files
used for moreap, plus the same link libraries. For a concrete Makefile target see [v57](../v57-CM20-selftwist-and-principal/README.md). From this
folder run:

```
python3 run-principal.py --exe /path/to/principal-restricted \
    --code-dir /path/to/bianchi-progs/code
```

The build code directory is needed to access the upstream
geodata directory. The optional `--only LABEL ...` argument
restricts the replay to listed representative labels.
The run writes exact matrices/bases and their cryptographic
hashes/minors to the local principal-local directory. These
can be large, so only compact certificate metadata is kept
in the release.

References:
* John Cremona, Kalani Thalagoda, Dan Yasaki, arXiv:2502.00141v2,
  especially Theorem 3.1 and the principal homology construction.
* John Cremona, bianchi-progs release 20261210, code/newforms.cc
  h1matop and base-change tests, homspace.cc s_calcop_restricted.
* L. Dieulefait, L. Guerberoff, A. Pacetti, Math. Comp. 79
  (2010), 1145–1170, on Faltings–Serre comparison.
* O. Koutsianas, arXiv:1511.05108, general S-unit construction
  for elliptic curves with prescribed primes of bad reduction.

For the four small levels where full stacked matrices were exported,
compile principal-rank.cc with the same object/library list and run
`python3 run-full-principal.py --exe ... --code-dir ...`.
Their independent verifier is verify-rank.py. The alternative
restricted replay gives the same nullity upper bound. All current
proved principal ranks were calculated in the documented INT scalar
variant (SCALAR_OPTION=4), with exact modular arithmetic. Each
matrix-only verification records the actual finite-field prime,
which is checked prime by trial division, and NumPy int64 arithmetic
uses a bound ambient_dimension × p² < 2^62 for matrix inner products.
A separate documented long-scalar build (SCALAR_OPTION=2) was
successfully controlled on D1336: both prime matrix+kernel output
files were byte-identical to the INT output. It is being tried for
larger homology spaces; this optional control does not enter the
70 current strict comparisons.
