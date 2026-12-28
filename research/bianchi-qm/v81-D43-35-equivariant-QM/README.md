# 35 strict quaternionic realizations for the excluded D43 branch

This scope is separate from the frozen 180-label result of v78. It
covers the 35 status −1 rows of Q(sqrt(−43)) excluded from that census
because the earlier catalogue treated this twisted-base-change case.
The 27 discriminant-6 and eight discriminant-10 Jacobian models below
have exact global comparisons with every specified Bianchi eigensystem.
No genuinely non-base-change claim or worldwide priority claim is made;
this is an explicit supplemental construction and verification. The
new practical contribution is the equivariant/exterior-rank Livné
criterion (companion standalone note) which certifies ten of these
labels that fail the ordinary full noncubic test, without computing any
additional target Hecke coefficients.

## 1. Explicit two Shimura models

Write K=Q(w), w²=−43, a=(1+w)/2. The integer polynomial a²−a+11=0
is the field basis used for all displayed twisting elements. K has
class number one (certified by PARI); 2,3,5 are inert, so both
indefinite quaternion algebras B6 and B10 split over K.

Use the Baba–Granath discriminant-6 and discriminant-10 Shimura nets
from v19 and v20 respectively:

| Quaternion discr. | Full Shimura conic point (A,B,C) | norm-descent element h (z²=−D) | j |
|---|---|---|---|
| 6 | (−4,3,w) on A²+3B²+C²=0 | (−18−4w+(−12+w)z)/11 | 1 |
| 10 | (−5,3,w) on A²+2B²+C²=0 | (−30−15w+(−45+w)z)/235 | −2 |

The norms h·hbar, where bar means z→−z, are 2 and 1/5 respectively.
The exact descended primitive sextics F_D, ascending coefficient
pairs (constant,w coefficient), are

    QM6: [(-193968,-20576),(249984,-46176),(175248,29088),
          (-77544,6264),(-828,-2736),(2214,140),(-48,15)]
    QM10:[(6964320,-398912),(8425728,-124672),(5808000,720192),
          (680328,493008),(-774816,133164),(-161658,-9248),(-3084,-1213)].

Define U₆=(a−1) F₆ and U₁₀=(1+2a) F₁₀. The 35 equations are

    C_label: Y² = δ_label U_D(X),

with δ and D listed individually in `twists.json` (the variable y in
these strings means the field generator a, not the curve coordinate).
Their Jacobians are the surfaces claimed. The two displayed total
scalar factors have norms 11 and 47 respectively; each is needed
for the local untwisting at the associated auxiliary prime. Every
one of the 35 exact twisting elements is verified, including both
conjugate labels separately.

The discovery search was bounded, not a theorem of Shimura-point
exhaustion: the 35 signed Hecke rows produce two common squared-trace
fingerprints (27 and 8). In the rational-j branch with C=w C₀, use
base point (4,3,1) for D6 or (5,3,1) for D10 on
A²+q B²−43 C₀²=0, q=3 or 2. The line pencil gives
Q(A₀,B₀,1)−2(A₀u+qB₀v)(u,v,0), Q=u²+qv².
The finite-field tables filter all coprime |u|,|v|≤700, treating
singular charts as unknown, and leave j=1/−2 with 92 smooth
trace-square checks each. The corresponding other placement A=wA₀
had no survivor within the same finite bound. The proof does not
use any exclusion from this search. The optional `discovery-sieve.py`
reproduces the search with the temporary local source JSON.

Baba–Granath, *Genus 2 Curves with Quaternionic Multiplication*,
Canadian J. Math. 60 (2008), DOI 10.4153/CJM-2008-033-7, Theorems
3.10,3.14,3.17, Proposition3.18 for D6 and Theorems4.7,4.8,4.10,
Proposition4.12 for D10 give full geometric maximal-order QM defined
over K under the square-root conditions. For D6,
j=(4B/(3A))²=1, sqrt(j)=1 and sqrt(−(27j+16))=w. For D10,
j=(A²−25B²)/(4A²)=−2, sqrt(1−4j)=3 and sqrt(8j−27)=w. Both satisfy
those conditions. The explicit descent/norm expansion in `net.py`
checks all seven coefficients, smoothness and discriminant exactly;
primitive scalar normalization is an allowed quadratic twist.

At good split primes 13 and 17, the base rank-two traces have
absolute values 3 and 7 for QM6, 5 and 1 for QM10. These are ordinary
elliptic-squared reductions. The two ordinary Frobenius quadratic
fields for QM6 are Q(sqrt(−43)), Q(sqrt(−19)); for QM10 they are
Q(sqrt(−3)), Q(sqrt(−67)). By the usual specialization injection,
any larger geometric endomorphism algebra than B_D, a left vector
space over the division algebra B_D, would have dimension a larger
multiple of four. Each ordinary geometric reduction has endomorphism
algebra M₂ of the stated imaginary quadratic field, of dimension
eight. Thus larger dimension would force equality with both such
algebras but their centers are different. Hence End⁰(Jac(C)_barK)=B_D
and all of B_D is already defined over K; quadratic twists preserve
this property. Faltings then gives a strongly absolutely irreducible
rank-two constituent after splitting the coefficient quaternion
algebra. Positivity of the orthogonal Rosati of indefinite B_D and
Morita decomposition give its alternating cyclotomic pairing, hence
exact cyclotomic determinant. The rank-four Frobenius polynomial is
the square of the rank-two polynomial. This is the same full-QM
determinant argument as v60/v61/v62.

## 2. Exact odd-prime arithmetic and ramification support

The primitive sextic discriminant norms are 2^44·11^60 and
2^52·47^60 respectively. Apart from dyadic primes and those auxiliary
primes, both base equations U_D have smooth reduction. At both
primes above11 for U₆, use the local charts listed here (P identified
by ideal HNF upper-right b):

* b=10, local uniformizer π=a−1: X unchanged, Y=π²Y'.
* b=0, π=a: X=7+πX', Y=π³Y'.

At both primes above47 for U₁₀:

* b=24, π=a−23: X unchanged, Y=π²Y'. Here π is only a local
  uniformizer, not the generator of the global prime ideal; the base
  twist multiplier is 1+2a, not a−23.
* b=22, π=a+22: X=32+πX', Y=π³Y'.

The displayed charts give smooth separable sextics, verified with
exact coefficient valuations and reductions in `model.log`. Base
rank-two traces at the two auxiliary primes are −1,+1 and +6,−6 in
the order above. Thus the Jacobians of U_D have good reduction at
**every odd prime**. For each actual label, δ has even valuation
outside S (dyadic primes and odd level primes), checked by exact
ideal factorization. At every actual bad odd prime its valuation is
odd; all those level exponents are 2. A ramified quadratic twist of
good reduction in odd residue characteristic has scalar tame
inertia −1 and rank-two conductor exponent 2. At all other odd
places the local δ twist is unramified and good.

`model.gp` calculates the rank-two characteristic traces directly
from all 100 positions at smooth odd primes of both U_D, then uses
the local quadratic sign formula at each good odd prime for each
δ. This verifies every stored good odd signed trace (97–99 per row).
For an even local valuation one can instead rescale Y by the extra
half-valuation and count the twisted chart directly; the original
full computation did so and `full-direct-signed-traces.log` agrees
with the compact sign-formula replay. No curve-predicted trace is
substituted for missing target data. Dyadic coefficients are not
used or independently counted. At coefficient prime2, the relevant
geometric system is known unramified outside exactly the allowed S.

## 3. The unique residual cubic field, independently for each label

Rational traces and cyclotomic determinant of the actual automorphic
system extend by continuity and Frobenius density to all Galois
elements. Its semisimplified residual trace has only three possible
image types: trivial, C3, S3. In the absolutely irreducible residual
case rationality of its characteristic polynomials gives descent to
F₂, hence image in GL₂(F₂)=S3. In the reducible residual case the two
characters are inverse, and characteristic polynomial X²+tX+1 with
t∈F₂ forces their values in F₄^*, yielding trivial or cyclic-three.
There are 67 or 68 good odd traces per row, excluding trivial.
For every row the full K(S,2) sign-character calculation has kernel
dimension zero, excluding S3. The SHA-pinned source restoration and
class-field scripts compute the exact C3 ray space including all
possible ramified primes outside 2; at 3 the bound on cubing high
principal units gives local conductor exponent at most 1+floor(3e/2),
elsewhere tame order3 has exponent one when possible. The unique
character line is independently computed each time, with the exact
returned BNR object retained when taking its class field. These
calculations do not assume any geometric or elliptic realization.

For all 35 rows the resulting degree-six absolute polynomial is

    X⁶−3X⁵+10X⁴−15X³+10X²−3X+1,

field discriminant −1272112=−43³·16, certified class number one.
Its actual K embedding comes from the exact `bnrclassfield` result
and is checked by every good odd trace's splitting parity; each
relative Galois group has order three. The same residual image type
and cubic field hold for the geometric system by the exhaustive
classification using its exact signed good trace table and
ramification support. Hence over L both residual traces are zero
and determinant one. No de Rham local-global compatibility preprint
or complete historical newspace-dimension enumeration is required.

## 4. Global comparison: ordinary, equivariant, exterior-rank

The compared traces at any prime of L above a K prime in our stored
good list are known: if the residue degree is 1, use the actual
Hecke coefficient and matched geometric one; if it is 3, use
tr(A³)=tr(A)³−3det(A)tr(A). For each row the certified S_L-unit and
S_L-class calculation gives the full quadratic Kummer basis.
Every local evaluation is exact (even uniformizer valuation,
then quadratic residue in the appropriate finite field).

The full degree≤2 row rank is maximal for all35. The ordinary
Livné complete degree≤3 evaluation test proves 25 labels. The
companion equivariant and exterior-rank theorem then proves the
remaining 10 without acquiring additional Hecke values:

| Level | labels | ordinary cubic rank | invariant rank | final certificate |
|---|---:|---:|---:|---|
| 2209.1/.3 | 2 | 61/63 | 23/23 | invariant full |
| 3481.1/.3 | 2 | 61/63 | 23/23 | invariant full |
| 6241.1/.3 | 2 | 60/63 | 22/23 | cubic contraction rank5 |
| 9801.1/.3 | 2 | 79/92 | 33/34 | cubic contraction rank5 |
| 11449.1/.3 | 2 | 62/63 | 22/23 | cubic contraction rank6 |

For the six last labels, the actual C3 action on Kummer evaluation
vectors is computed by taking a nonidentity Galois automorphism
fixing K, tracking its exact permutation of relative primes, and
solving the full-rank linear action equation. The resulting matrix
has order3 and the expected nonfixed-space dimension. The complete
linear system of polynomial invariance (at every F₂ⁿ vector) and
all actual good trace evaluation rows has nullity one. Its cubic
leading part has the indicated contraction rank, which excludes
its occurrence as the required decomposable leading cubic (rank3)
of a nonzero trace discrepancy. These are universal algebraic
obstructions rather than numerical likelihood arguments.

The independent Python verifier `verify-ranks.py` rebuilds all
quadratic, ordinary cubic and Reynolds cubic ranks from derived
quadratic-character orbit bits and checks the explicit invariant
nullspace and contraction rank for each last label. It verifies
the action has order3 and that each listed orbit is its correct
orbit. The GP scripts reconstruct the exact bits from certified
class fields and primes; the derived bits are not raw upstream
Hecke arrays. The standalone theorem's proof gives the sufficient
criterion underlying these calculations, including the full
nonquadratic precondition.

Thus the two representations agree semisimply over L. Strong
absolute irreducibility of the geometric constituent and Clifford
descent imply the full K systems differ by a character of C3;
equal determinant makes this character trivial. Therefore each
label is actually realized by the displayed genus-two Jacobian,
not merely matched on a finite table.

For dyadic local compatibility use the matching compatible systems
at an odd auxiliary coefficient prime (e.g. 7), where standard
prime-to-coefficient local-global compatibility provides the
semisimplified Weil representation. A full division-QM surface has
potentially good reduction everywhere: after semistable extension
any nonzero torus of rank≤2 would admit a unital action of the
four-dimensional division algebra on its rational character space,
impossible. Thus N=0 on the geometric side. Purity under potentially
good reduction rules out the Frobenius eigenvalue ratio q required
for a nonzero monodromy on the matching automorphic Weil side, by
absolute values. This recovers the actual dyadic conductor exactly
from the labelled level, and the full Jacobian conductor is the
square of that ideal. It uses only prime-to-coefficient compatibility,
not a recent ℓ=p preprint.

## 5. Reproduction

Python 3 + SymPy and PARI/GP. First run `python3 restore-source.py`
(option `--blob-dir PATH` for a local cache of exact pinned public
Git blob bytes). `source-data.gp` and `source-local.json` are local-only
outputs, not distributed because upstream licensing is unestablished.
The manifest pins the public upstream commit, exact blob SHA,
row indices, trace counts and digests. Then:

    python3 net.py
    gp -q -f model.gp
    gp -q -f rays.gp
    gp -q -f livne.gp
    gp -q -f invariant-livne.gp
    gp -q -f cubic-obstruction.gp
    gp -q -f rank-bits.gp > rank-bits-local.log
    python3 export-rank-bits.py
    python3 verify-ranks.py

The logs show the exact outputs. `export-rank-bits.py` checks the
regenerated arithmetic certificate byte-for-byte against
`rank-bits.json`. `discovery-sieve.py` is optional and not part of
the global comparison proof. Remove generated source-data files
before redistributing this release. All 35 are strict within the
specified exclusion scope; never count them as new members of the
frozen180 denominator.
