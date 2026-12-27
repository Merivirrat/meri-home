# Two exact discriminant-14 QM surfaces over Q(sqrt(−1187))

These are frozen status −1 labels 2.0.1187.1-9.1-a and 9.3-a,
whose upstream metadata is −14. The two are exact geometric
realizations with full quaternionic endomorphisms defined over K.
We make no claim of genuine non-base-change forms or worldwide-first
priority. The proof includes a separate two-prime actual Hecke
extraction for each level, followed by full ordinary Livné tests.

## 1. Mestre construction and the full QM field

Let K=Q(w), w²=−1187, a=(1+w)/2. The canonical X14 quartic of
González–Rotger, y²=−x⁴+13x²−128, has point (12,4w). The bounded
rational-x search |u|,|v|≤2500 using -f(u/v)/1187 square gave x=12
as a small candidate. Its quotient Hauptmodul j=x/4=3 in the
Lin–Yang normalization of v23. Both signs of j passed 19 available
smooth absolute trace comparisons; we use j=3, with the proof here
not based on those comparisons.

Apply Lin–Yang Eq.(17) from arXiv:1807.00466 and exact Mestre
normalized conic/cubic formulas (v24). The conic has explicit
rational isometry, computed by successive exact rational quadratic
form norm solves as in D212,

    PᵗLP=s diag(1,14,3561),   s=det(L)/(42·1187).

The reference conic has K-point (-1187,-11w,13). Parameterize by
the pencil of lines through this point with direction (T,1,0),
apply P and substitute in Mestre's cubic; `mestre.gp` checks the
actual isometry and square normalizations, conic-point identity,
nonzero discriminant and each exact reconstructed primitive
coefficient. The resulting F(x) coefficients in increasing degree
as pairs (constant,w coefficient) are

    [(-7800414419,256609276),(1196994540,721099533),
     (18813578469,311295138),(8216803336,-200867513),
     (-1550409546,-75703782),(-394003284,6352500),(14595352,670318)].

The explicit curve for 9.1-a is y²=−42w F(x); for 9.3-a use its
conjugate equation w→−w. The bounded S-squareclass fit of the
first label found one class with all 19 stored good trace signs
outside auxiliary sextic support. The stronger proof is below.
`verify-invariants.js` independently recomputes exact transvectants,
I2,I4,I6,I10, absolute moduli invariants at j=3 and the nondegenerate
covariant determinant, verifying Mestre inversion.

As in D212, the actual full X14 point is K-rational and its
compatible principal-polarized quotient gives the exact same
geometric pp Jacobian, with Rosati ρ_μ(b)=μ^{-1}bar(b)μ, μ²=−14.
Non-CM is independently checked using good ordinary reductions
at split norms11 and13, rank-two traces of absolute value1; their
distinct ordinary Frobenius fields are Q(sqrt(−43)) and Q(sqrt(−51)).
The geometric end algebra contains division B14, so its dimension
is a multiple of4 as a left B14-vector space. Its injections into
both eight-dimensional geometric reduction algebras M₂ of these
different quadratic fields exclude a larger end algebra. Thus
End⁰(A_barK)=B14, non-CM. Both primes2 and7 are inert in K, so the
division quaternion B14 ramified there splits over K by the degree2
local invariant rule. Jordan, as precisely stated in Rotger–de
Vera-Piquero §2.3 Thm2.13, DOI 10.4153/CJM-2013-020-3, gives an
actual QM pair (A,ι:O14→End_K(A)) over K lifting the full point.
A geometric principal polarization λ compatible with ρ_μ descends
as a morphism: choose a K-polarization λ0 on this A, then λ0⁻¹λ
lies in the full K-defined B14. On this polarized surface the
automorphism group is ±1: a finite-order Rosati-unit of nrd=1
commutes μ and lies in roots of unity of Q(sqrt(−14)); a real
matrix of nrd=−1 and finite order has eigenvalues±1, so α²=1,
forcing α central in the division algebra and contradicting nrd−1.
The pp Jacobian from our Mestre sextic is consequently a quadratic
K-twist of the Jordan pp surface, and the cocycle ±1 centralizes
all quaternion endomorphisms. Thus full QM really is defined over K,
not only over an extension after moduli descent. Faltings gives
strong absolute irreducibility after every finite extension; the
compatible positive Rosati and polarization yield an alternating
cyclotomic form on the two-dimensional constituent by Morita,
hence cyclotomic determinant and rank-four Tate polynomial square.

## 2. Good odd support and exact signed traces

The discriminant norm of the untwisted F has support 2,3,7,13,1187.
The multiplier −42w contributes no further prime. The following
explicit charts account for all auxiliary odd primes, with y
division by the indicated uniformizer exponent and all normalized
coefficient valuations checked in model.gp:

* inert7: x=7X, divide y by 7³, separable degree-five polynomial
  (homogeneous sextic including infinity), rank-two trace0;
* split13, w=3 or10: x=−5+13X and x=−8+13X, respectively, y
  divided by the cube of the corresponding uniformizer. Both
  separable sextics and exact stored trace+1;
* ramified1187: divide y by the local uniformizer, giving a
  smooth degree-six reduction, verified independently despite
  that prime lying beyond the stored Hecke list;
* good split3 (w=1, HNF [3,2;0,1]): two disjoint triples centered
  at x=1 and x=7, depth2; x=center+9X, divide y by 3⁵. This gives
  separable cubics 2X³+X²+X and X³+X²+1, each with Euler polynomial
  X²+2X+3 (trace−2). The centers differ at valuation1; root discs
  contain all six roots by Hensel over unramified extension. The
  odd-residue cluster semistability criterion applies (integral
  principal cluster depth2 and even valuation10), and the stable
  reduction consists of two elliptic components of compact type,
  so the Jacobian has good reduction over K. Cf. Dokchitser et al.,
  Arithmetic of hyperelliptic curves over local fields.

The other split prime3 (w=2; HNF [3,0;0,1]) is the target level9.1
place. No dyadic conductor or exponent of the designated bad3
is guessed. For coefficient prime2 the geometric and actual target
systems have allowed ramification S={unique prime above2,{
actual prime above3 in the level}}. `model.gp` directly checks all
23 stored good odd signed traces per level, including exact pullback
of the conjugate-level primes through K/Q. At good dyadic2 the
stored trace is −4 over F4; it is omitted from the test and follows
from global equality and ordinary away-from-coefficient local-global
compatibility, not from an independently claimed dyadic chart.

## 3. Residual cubic field, missing test primes and actual Hecke computations

By the rational residual trace/determinant and finite-field descent
argument of D91/D516, the actual characteristic-zero target's
nontrivial residual trace comes from C3 or S3 in GL₂(F₂). For each
actual level, the exact K(S,2) sign-kernel enumeration (16 odd
stored good traces) excludes all S3. Exhaustive cubic ray character
calculation with the full tame/wild conductor bound leaves a
single C3 kernel. The geometric constituent has the same residual
possibility, also following from the division B14 at coefficient2
and its residue F₄. Let L denote this cubic field over K for the
first level, absolute polynomial

    X⁶−60X⁴+900X²+4748,

class group C18×C6, discriminant −16·1187³. The cubic is tame at2,
unramified elsewhere over K; its conjugate is the unique conjugate
residual kernel for level9.3. The certified L(S_L,2) basis has
dimension7, with correct S above actual bad3 and2 only. The actual
stored good K-primes produce monomial rank **21/63** (not enough).
The next sixteen norm-ordered test places yielding full rank are
listed below; all squareclass evaluation and rank computations are
exact in `livne.gp`.

K class group is C9, odd order, so every ideal class is square.
At level9.1 the full relative principal homology has dimension71,
cuspidal dimension45; just T(P3b)chi(13.1) eigenvalue−2 leaves a
one-dimensional space, independently modulo 1000003 and 1000033,
denominator1. This is an upper bound in the saturated integral dual
lattice as proved in v59. The actual target eigensystem contributes
a nonzero principal eigenfunctional by Cremona–Thalagoda–Yasaki
arXiv:2502.00141v2 Prop.3.6, so it lies on the unique necessary line.
For each new P, directly compute T(P) if principal, otherwise
T(P)chi(A) with A²P principal and A coprime to the level. Their
integer scalar eigenvalues are actual signed a_P under trivial
central character. Since the Hasse bound 2sqrt(NP)<42 and both
modular denominators1, residues give a unique centered integer lift.
The same entire extraction was independently performed at conjugate
level9.3 in both characteristics. Its corresponding one operator
cuts dimension71 to1; each extra actual signed trace is independently
computed there, with conjugate prime upper-right entry p−1−b.
The exact results (NOT curve-predicted coefficients) are:

| norm p,HNF b at 9.1 | extracted trace at P (and conjugate at 9.3) |
|---|---:|
|103,3|5|
|199,43|−20|
|199,155|−20|
|241,87|20|
|241,153|20|
|277,102|−24|
|277,174|−24|
|281,180|0|
|293,105|−4|
|293,187|4|
|347,151|−14|
|367,160|−22|
|367,206|−22|
|379,110|10|
|397,197|26|
|431,128|22|

`model.gp` independently computes the square of each degree-two
Euler polynomial from the sextic modulo these exact primes and
confirms all sixteen signed values. Pulling back conjugate primes
to the first field gives exactly the same independent geometric
computations. Both rank computations have two independently checked
finite-field certificates and ordinary Hasse unique lifting.
No catalogue dimensions or missing Hecke values supplied by the
geometric model are used as proof inputs.

## 4. Full ordinary global comparison

Add the sixteen **actual independently computed target traces**
for each level to the stated arithmetic test. The degree1–3
noncubic monomial evaluation rank grows to **63/63** for the actual
first-level target, and separately to **63/63** for the conjugate
actual target using its own source and the separately extracted
conjugate Hecke coefficients pulled back to K. All relative-degree
3 traces in L are exactly a³−3qa. Over a common finite splitting
coefficient field, the ordinary Livné criterion for even residual
traces and equal determinant gives equality of semisimplified
restrictions on G_L. Strong absolute irreducibility makes the two
systems over K differ by a character of Gal(L/K)=C3 (Clifford);
equal determinant forces it trivial. For the conjugate result
conjugate back after the independent pullback comparison. This is
exact global modularity and labelled realization of both surfaces.

Equality of good Frobenius polynomials and compatibility yield
also the same odd-coefficient-prime representations by Chebotarev.
Ordinary away-from-coefficient local-global compatibility, at p=2
using an odd coefficient prime, then gives the exact conductor and
local Euler factors. Division QM forces potentially good reduction
(a nonzero semistable toric part of rank≤2 cannot carry the full B14
on its Q-character space). Geometric WD monodromy is zero and
Frobenius after potential good reduction pure weight one; a target
Steinberg N≠0 with eigenvalue ratio q or q^{-1} is impossible.
Thus semisimplified local-global compatibility suffices, without
July2026 p-adic LGC or a wild curve conductor calculation. The
rank-two geometric conductor is exactly9.1 or9.3, rank-four its
square, and stored dyadic good trace−4 follows from equality.

## 5. Reproduction

Python3, NumPy, Node.js BigInt, PARI/GP2.17.2 and public bianchi-progs/
eclib20261210 with FLINT3.6, NTL, GMP, MPFR. Run:

    python3 restore-source.py
    gp -q -f -s 500000000 mestre.gp
    node verify-invariants.js
    gp -q -f -s 500000000 model.gp
    gp -q -f -s 500000000 livne.gp
    gp -q -f -s 500000000 input.gp > rank.in
    gp -q -f -s 500000000 input-conj.gp > rank-conj.in

Compile both extract-hec.cc and extract-hec-conj.cc in the same way
as the D516/v59 principal-Hecke tools, with public object files and
libraries (SCALAR_OPTION=2 long; arbitrary precision INT field/ideal
arithmetic independent). Test field products <2^40, independent rank
verifier checks accumulated dimension×p²<2^62. Run each from bianchi-
progs code folder with corresponding generated input and output prefix.
Verify four output .rows files with verify-restricted.py and compare
exact scalar outputs with the two rank-summary logs. Compact rank
certificates record each minor and matrix/kernel file SHA digest.
Source manifest pins all actual input rows by Git SHA and trace digest;
restore with locally retrieved blob bytes if HTTPS is rate limited.
Do not publish generated source-data.gp, rank.in or rank-conj.in or
bulk upstream trace arrays. The published derivations are independently
reproducible from the pinned public source.
