# Four exact discriminant-6 quaternionic realizations over Q(sqrt(−129))

The target labels are the four frozen status −1 rational weight-two
Bianchi forms 2.0.516.1-64.1-b,c,d,e (v46 census; upstream metadata
base-change code −6). All four are **exact geometric realizations with
independent ordinary Livné global comparison**. They are not claimed
as genuine non-base-change forms, or as worldwide-first results.
The metadata is only a discovery hint. This improves the D91 procedure:
we obtain THIRTEEN missing signed Hecke coefficients independently on a
single principal homological line, enough to raise an otherwise very
incomplete trace comparison to a full certificate.

## 1. Explicit construction and local geometry

Let K=Q(w), w²=−129. On the discriminant-6 Shimura conic
A²+3B²+C²=0 use (A,B,C)=(9,−4,w), and over z²=−6 take

    h=(-30-6w+(-30+w)z)/21,       h hbar=2.

Then j=(4B/(3A))²=256/729, with sqrt(j)=16/27 and
sqrt(−(27j+16))=4w/9 in K. The v19 Baba–Granath descent gives
primitive F(x) with ascending coefficients (constant,w coefficient):

    [(-1215000,151632),(-6045840,-243000),(429300,-773712),
     (6977520,-174960),(1553850,272340),(-709740,40122),
     (-48555,-5756)].

Its discriminant is exactly 2^46*3^32*7^30. The four equations are
 y²=d F(x), with d respectively 30−w, w−30, 3(w−30), 3(30−w).
`net.py` independently expands the linear net and the discriminant.

Bounded discovery used the conic A²+3B²−129C₀²=0 with C=wC₀, rational
point (9,−4,1), and parameter pencil

    (A,B,C₀)=(-9u²+24uv+27v²,-4u²-18uv+12v²,u²+3v²).

At 20 selected split places, projective residue lookup compared the
squares of the rank-two traces. Singular reductions were unknown,
not falsely rejected. Search |u|,|v|≤2000, gcd=1, gave four equivalent
parameters (1:0),(0:1),(4:3),(−9:4), all at the single j=256/729
with all 20 actual smooth comparisons. This is a bounded search,
not exhaustive of the Shimura curve. The global proof below is
independent of the search and uses actual signed Hecke coefficients.

By Baba–Granath (2008), DOI 10.4153/CJM-2008-033-7, Theorems 3.10,
3.14, 3.17 and Proposition 3.18, the smooth non-CM family has geometric
QM by the maximal quaternion order of discriminant6, fully defined
over K under the two displayed square-root conditions. Non-CM and
absence of extra geometric endomorphisms are verified independently:
at good split primes of norms5 and11 the rank-two traces have absolute
value1, with ordinary quadratic Frobenius fields Q(sqrt(−19)) and
Q(sqrt(−43)). The geometric reduction end algebras are M₂ of these
respective fields, as their elliptic factors are ordinary. A larger
geometric end algebra would have dimension a multiple of4 (left
vector space over the division algebra B), and inject into each of
the eight-dimensional reduction end algebras. If larger it must have
dimension8, an impossibility since the two reduction centers differ.
Thus End⁰(A_barK)=B fully defined over K. As in D91, positivity of the
orthogonal quaternionic Rosati involution gives a rank-two alternating
cyclotomic form via Morita. The rank-two determinant is cyclotomic
and strong absolute irreducibility follows from Faltings on every
finite extension. This does not make the surface an elliptic product.

All odd primes are good for the Jacobians, including the superficially
bad primes in the displayed sextic. At both primes over7, model.gp
explicitly verifies smooth sextic charts: for w=2 mod7 divide y by
the cube of a local uniformizer; for w=5 use x=1+7X and divide y by
the cube of the other local uniformizer. Target b traces are +3 and
−3 respectively (actual HNF order checked). The other three are
even-valuation local twists at these places, and checked separately.

At the ramified prime3 take uniformizer w. For b, the six roots are
two triples centered at 2w² and w+w², each of radius depth3; the
centers differ at valuation1. Substituting x=center+w³X and y=w⁷Y
gives respectively the two separable residue cubics X³+2X and
2X³+X over F3, each with elliptic trace0. Explicit normalized
valuation table in model.log verifies precisely these polynomials and
all higher terms vanish. Hensel's lemma over an unramified extension
places three separated roots in each disc, accounting for all six.
The odd-residue-characteristic hyperelliptic cluster semistability
criterion applies: all roots are unramified, clusters invariant,
both principal triples have integral depth3 and even cluster
valuation14. The stable reduction is compact type, with two smooth
elliptic components attached at their infinities, hence Jacobian good
reduction over K. See Dokchitser et al., *Arithmetic of hyperelliptic
curves over local fields* (semistability criterion and dual graph
of the stable special fibre). The other twists have even valuation
relative to b at this prime and preserve this good reduction; the
replay checks both elliptic charts for each twist. In particular the
rank-two Euler factor at3 has trace0 for all four. All remaining odd
places are good by the sextic discriminant and multiplier support.

`model.gp` checks **all 24 stored good signed traces for every label**
with the above normalizations, and separately checks the thirteen
additional traces derived from actual Hecke operations below. No
wild dyadic conductor is guessed. For coefficient prime2 the exact
ramification support is contained in the prime above2 for both geometry
and target, sufficient for the comparison.

## 2. Residual cubic field and full arithmetic test

The semisimple residual 2-adic trace/determinant descend to F₂ (see
D91 proof, by semisimple Brauer–Nesbitt and finite-field descent).
The sign character of a possible S3 extension is in K(S,2), where
S is just the prime above2, and annihilates all 16 odd-trace good
Frobenii. The exact enumeration gives sign-kernel dimension0; thus
only a nontrivial cyclic C3 residual field is possible. The assertion
is before assuming geometry, so applies to the actual automorphic
system. For the QM geometric systems the same trace argument or
quaternion division residue F₄ gives the result. The cubic ray
characters have exponent≤1 at2 by tameness; exhaustive computation
leaves only the unramified Hilbert class cubic. Absolute polynomial:

    x^6−2x^5+7x^4+18x³+114x²+72x+144,

with discriminant −516³, class group C2×C2. Let L be that field and
use its three dyadic primes as support. The certified S-unit and
S-class basis of L(S,2) has dimension7. The standard Livné noncubic
test uses all 63 squarefree monomials of degrees1–3. The 24 stored
good K-primes, using all primes above them in L, give rank only30/63.
No exact labelled realization would follow from those finite data
alone. Norm-ordered arithmetic Frobenius evaluation identifies 13
additional K-places that together raise ordinary rank to63/63, as
printed by livne.gp. We now obtain their actual signed target values.

## 3. Thirteen independent mixed Hecke calculations

K has class group C6×C2. The four target eigensystems have identical
prescribed principal signatures from the source values, checked in
livne.gp. Their nonprincipal genus classes with nonzero traces span
the full two-dimensional genus group. Use the exact integral modular
symbol outer-space proof of v59, applying the public principal Hecke
operators to full relative dual homology. For level64.1, the ambient
dimension is540, cuspidal421. The same sequence holds over both
independent primes 1000003 and 1000033, denominator1:

    540 → 296 → 139 → 62 → 5 → 5 → 1.

The successive operators with eigenvalues are chi(89.1)=1,
chi(3.1)=1, T(P3²)=−3, T(P5a²)chi(5.2)=−4,
T(P5b²)chi(5.1)=−4, T(P7a²)chi(5.2)=2.
Each true eigenfunctional survives the necessary projected equations;
the saturated integral dual lattice ensures the characteristic-zero
joint eigenspace dimension at most one. Each actual Bianchi newform
has nonzero principal component (Cremona–Thalagoda–Yasaki,
arXiv:2502.00141v2, Prop.3.6); all four therefore prescribe the same
one-dimensional line. The exported matrix/kernel certificates have
been independently verified with exact finite-field arithmetic, in
both primes. This is not an appeal to a catalogue dimension table.

For a new good prime P in a square class, use principal T(P) or
T(P)chi(A) for A²P principal. For a nonsquare class, select a
known good prime Q in the same genus class with nonzero actual
stored a_Q, using Q=5.1,7.1 or11.1. P and Q are distinct, and PQ
has square class. Use T(PQ) if principal; otherwise use T(PQ)chi(A)
with A²PQ principal, A coprime to the level. Under trivial central
character the eigenvalue is a_P a_Q (for square class the factor is
1). These are the public `HeckePQOp`/`HeckePQChiOp` correspondences
in bianchi-progs 20261210, hecke.cc. Because the relevant eigenspace
is one-dimensional, the single projected eigenvalue computes the true
scalar modulo the test prime; integer Hasse bounds on a_P or a_P a_Q
and denominator1 give a unique exact lift, since every bound here
is <400. We independently calculate both primes, not using any curve
prediction as an input to these operations. The following exact
results are recorded in rank-summary.log:

| N(P), HNF b | principal scalar | known Q or none |
|---|---:|---|
|113,53|-7|5.1|
|149,13|-14|5.1|
|151,18|36|7.1|
|151,133|-36|7.1|
|193,8|-6|none|
|193,185|-6|none|
|199,95|-12|7.1|
|229,10|-18|none|
|289,0|10|none|
|359,45|20|11.1|
|541,268|-10|none|
|563,57|-40|11.1|
|613,22|30|none|

For b,c,d,e the actual stored a_Q rows respectively are:
5.1=(-1,-1,+1,+1), 7.1=(-3,+3,-3,+3), 11.1=(+1,-1,-1,+1).
Dividing the exact scalar by the actual corresponding a_Q (or 1)
produces each signed target trace. `model.gp` independently compares
all 52 extra signed values by genus-two finite-field characteristic
polynomial computations. This technique extends a short Hecke list
without inventing missing values or requiring a second enumeration
of all rational forms at the level.

## 4. Strict global comparison and conductor

`livne.gp` computes the **ordinary full noncubic rank63/63** after
adding these 13 actual target P's. Primes above P of relative
residue degree3 have trace determined by a³−3qa and determinant q³.
The semisimplified restrictions to G_L of the actual automorphic and
geometric rank-two systems have even residual traces, equal determinant,
and equality on a noncubic set, hence are equal by the ordinary
Livné theorem. The argument works over a common finite splitting
coefficient field of characteristic zero. Strong absolute
irreducibility of the geometric restriction implies by Clifford theory
equality over K up to a character of Gal(L/K)=C3; equal determinant
forces that character trivial. This is a global equality of Galois
systems (modularity and exact labelled realization), not just finite
trace matches. No recent p-adic LGC preprint or published newspace
completeness assumption is used.

Compatibility then yields the same global representation at an odd
coefficient prime. At every finite place use ordinary away-from-
coefficient local-global compatibility up to WD semisimplification.
If necessary at the dyadic prime choose an odd coefficient prime.
QM guarantees potentially good reduction: a nonzero semistable toric
part would have a faithful B action on a Q-vector space of dimension
≤2, impossible for the four-dimensional division algebra. Its
geometric WD monodromy is zero and Frobenius after potential good
reduction has pure weight one, so a target Steinberg monodromy
(with Frobenius eigenvalue ratio q or q^{-1}) is impossible. Thus
full Artin conductors agree with the automorphic conductor, exactly
64.1 for each rank-two system and its square for the rank-four
Jacobian. We have recovered the wild dyadic conductor by a global
comparison rather than guessing from cluster depths or traces.

## 5. Reproduction and source handling

Python 3, NumPy, SymPy and PARI/GP 2.17.2, public bianchi-progs/eclib
20261210 with FLINT3.6, NTL, GMP, MPFR. Run:

    python3 restore-source.py
    python3 net.py
    gp -q -f -s 500000000 model.gp
    gp -q -f -s 500000000 livne.gp
    gp -q -f -s 500000000 input.gp > rank.in

Compile extract-hec.cc with the same objects/link libraries and
include paths as public moreap, SCALAR_OPTION=2 (documented long
linear-algebra variant controlled against INT in v59). Field and
ideal arithmetic still arbitrary precision INT; finite-field
linear algebra reduced modular operands have products <2^40,
and independent verifier bounds dimension×p²<2^62. From the public
code folder for geodata, run `extract-hec /absolute/rank.in
/absolute/prefix`, then independently run verify-restricted.py on each
output .rows. Exact rank digests and nonzero minor witnesses are
recorded in rank-certificates.json; every additional scalar in both
primes is recorded in rank-summary.log. The source manifest pins
public Git blobs and trace SHA-256; if raw HTTPS is rate-limited,
use local public blob bytes with `--blob-dir DIR`, still verifying
Git hashes. Do not commit generated source-data.gp, rank.in, or raw
upstream source blobs. Compact verifier metadata only is distributed.
