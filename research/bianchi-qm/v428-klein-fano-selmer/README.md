# Fano-septic true-cohomology descent and ordinary dyadic rank bounds for the two Klein controls over Q

This is a source-field arithmetic follow-on to the two level-7
Klein quartics recovered in bianchi-mod7-axis-quartic. It provides
an exact representation/cohomology reduction for any full PGL2(F7)
twist with cyclotomic determinant sign, and unconditional **upper**
Mordell–Weil ranks for the two Q control Jacobians. It does not claim
a complete rational-point classification, exact ranks, or a result
for the Gaussian control yet.

The principal prior art is Poonen–Schaefer–Stoll, *Twists of X(7)
and primitive solutions to x²+y³=z⁷*, Duke Math. J. 137 (2007),
Prop.11.1 and §11, https://math.mit.edu/~poonen/papers/pss.pdf.
Their eight-triangle construction gives the exact 2-torsion module
and a classical degree-eight fake 2-descent. The reduction below
instead uses the two degree-seven Fano sibling fields over the
quadratic determinant-sign field, recovering the **true** H¹ group
as an incidence-norm kernel, without needing a known rational
point or a choice of descent functions. It need not be computationally
smaller in absolute field degree than PSS's degree-eight method. We
do not claim priority for a general finite-module descent principle.

## 1. Exact induced 2-torsion module and incidence kernel

Let K be a number field, r:G_K→PGL₂(F₇) full, and assume its sign
character is the cyclotomic determinant's quadratic character.
Put k=K(q), q²=−7. For either oriented Klein twist C with Jacobian J,
PSS Prop.11.1 identifies the geometric J[2] with the even-subset
module W on the eight flex triangles, modulo the all-ones vector.
Its Weil pairing, in F₂ coordinates, is the ordinary dot product.
The triangle labels are the eight Sylow-7 subgroups (the standard
P¹(F₇) labels): a triangle stabilizer is the order-21 Borel in PSL.
The Galois action on these labels is r, via conjugation on the
modular deck group. The opposite pairing may conjugate the labels
by a determinant-nonsquare permutation, which swaps their two Fano
components. We fix the label convention of v424/v426 in what follows.

The finite certificate group.py enumerates all 168 PSL and 336 PGL
permutations of these eight lines. The 63 nonzero W elements have
PSL orbit sizes 7,7,21,28. The two seven-element orbits, augmented by
zero, are disjoint three-dimensional subspaces V and U; both are
isotropic, their sum is W, and they are swapped by every outer PGL
element. Both are simple, since PSL is transitive on their nonzero
vectors. They are the natural and dual Fano modules (the Weil pairing
between them is perfect). Thus as a G_K module,

    J[2] = Ind_{G_k}^{G_K}(V),
    H¹(G_K,J[2]) = H¹(G_k,V),

by Shapiro. In particular J[2](K)=0. The orientation convention is
fixed more precisely below via the literal deck action traces. The
finite script also verifies equivariant bijections between the
matching orbits used in v426 and the two Fano module orbits, by
matching the stabilizer of a selected matching to its unique fixed
nonzero vector. Matching orbit 0 is U and matching orbit 1 is V.

Let F_U,F_V be the corresponding degree-seven fields over k, and
let F_I/k be the degree-21 incident-flag field (u,v with u and v
nonzero and pairing zero). Over F₂, use the permutation modules
M_U=F₂[U\{0}], M_V=F₂[V\{0}], with augmentation-zero parts M_U⁰,
M_V⁰. Since seven is odd, these are direct summands complementary
to constants. There is the exact sequence

    0 → V → M_U⁰ → U → 0,

where the first map sends v to the function u↦<v,u>, and the second
sends a vector of coefficients (a_u) to sum a_u u. An identical
sequence interchanging U,V also holds. The matrix I with row v,
column u equal to 1−<v,u> has rank three on augmentation-zero parts:

    I(a)_v = <v, sum a_u u>.

This is checked explicitly by group.py for all 64 coefficient
vectors. Its kernel in M_U⁰ is exactly the V evaluation code, and
its image in M_V⁰ is the U code. As U and V have no G_k-invariants,
the two long exact cohomology sequences show, with no lost quotient
or Brauer obstruction,

    H¹(k,V) = ker(H¹(k,M_U⁰) → H¹(k,M_V⁰)).

By Shapiro for a permutation module and ordinary Kummer theory
(char 0, μ₂ constant), H¹(k,M_U⁰) identifies exactly with the
norm-one squareclass group of F_U/k. Under these identifications I
is multiplicative incidence norm: restrict an element of F_U to
F_I then take norm to F_V. This is the standard Shapiro
restriction/corestriction correspondence, or follows immediately
by multiplying over the three incident nonzero Fano points for a
fixed line over a geometric splitting field. Consequently

    H¹(K,J[2]) ≃ { a ∈ F_U*/F_U*² : N_{F_U/k}(a)=1,
                       N_{F_I/F_V}(a)=1 in F_V*/F_V*² }.

For a finite set S containing all dyadic and residual ramified
places, the identical kernel statement holds for classes unramified
outside S: restrictions to inertia outside S have trivial action on
all the modules. In particular injection under the permutation
module map is injection on inertia H¹ there (Hom into finite
constant modules), and Shapiro respects unramifiedness. The
norm-one S-squareclass group can therefore be computed from
S-units and the S-class group. Actual 2-Selmer classes satisfy these
conditions if S also contains the bad reduction primes of J;
local Kummer images remain additional constraints.

## 2. Source Q control and certified S-squareclass basis

The original source is the unmarked octic recovered in v424 for
E:y²=x³−x+1. Its two degree-seven sibling fields over k=Q(√−7)
are independently reconstructed in v426. Our chosen F_U is the
first sibling (matching orbit 0). field.gp checks exact relative
and absolute field transformations, selecting the degree-14
absolute primitive polynomial

    x^14+x^12−138x^11+697x^10−1518x^9+6687x^8−49082x^7
    +229342x^6−675234x^5+1337504x^4−1813504x^3
    +1667680x²−953120x+296576.

Its maximal order has absolute discriminant 2⁸·7¹¹·23¹²,
signature (0,7), and the supplied generator really is the relative
septic root (not an unverified field recognition). The polynomial
discriminant is completely factored, with every prime certified,
then the maximal-order discriminant is computed by PARI nfdisc
and checked against the exact value. The source projective field
is unramified outside {2,7,23} as certified by the octic/septic
field data (unramified stem field implies unramified Galois closure,
since its normal closure has trivial inertia whenever all embeddings
over a place have ramification index one).

The standard Klein plane curve x³y+y³z+z³x=0 is smooth outside 7:
at characteristic 3 the derivative test is immediate; in other odd
characteristics with nonzero coordinates, common derivative zeros
force 27=−1, hence p=7. The case of a zero coordinate is impossible.
At p=2 the common derivative zeros with nonzero coordinates force
all three monomials equal, hence F nonzero; no nonzero projective
point with a zero coordinate can have all derivatives zero. Thus
it is good also at 2. Its automorphisms are defined over Q(ζ₇),
unramified outside 7. Twisting by the unramified finite automorphism
cocycle away from 2,7,23 descends a smooth proper model there.
Consequently take S above the rational primes 2,7,23 (archimedean
places included) for both J and F_U.

PARI's unconditionally un-certified bnfinit is used ONLY to propose
actual S-unit generators and explicit ideal relations. We certify
completeness independently. The 11 S-primes and unit rank give
18 = 7+11 dimensions for E_S/E_S² (one torsion generator, six free
ordinary units, eleven S-generators). independent.gp verifies each
of the 18 generators has ideal support entirely in S, and finds 18
independent rows of exact quadratic-residue symbols at good prime
ideals over p=3,5,11,13,17,29,37, giving full rank 18. This argument
does not rely on certifying the ordinary unit group index.

To certify Cl_S(F_U)[2]=0, suppose a quadratic unramified extension
L/F_U split at all S-primes exists by class field theory. It has
degree 28 over Q, is totally complex, and has the same root
discriminant as F_U. All its primes above any exactly S-principal
ideal of F_U split completely. The script S-principal-big.gp finds
22109 such distinct prime ideals of F_U with norms at most 250000.
For each non-S ideal p it verifies an exact principal generator of
p itself or of p·s, where s is a selected S-prime over 2. The
criterion is the exact equality of the principal ideal's HNF with
the required fractional ideal, regardless of whether the proposed
bnf class group is correct. Distinctness follows from complete
prime ideal decomposition at each distinct rational prime, and S
primes are inserted once separately.

Use the unconditional explicit formula of Kim–Miller, arXiv:
1606.09320 (their totally complex explicit-formula method), with
F(x)=exp(−(x/c)²)/cosh(x/2), c=12. A split prime of F_U of norm N
contributes two primes of norm N in L, so after dividing by 28 its
contribution is 4/14 times sum_m log(N)exp(−(m log(N)/c)²)/(N^m+1).
Discard m>8; all omitted terms are nonnegative. In the archimedean
integral, bound

    I ≤ log(2)+(7/2)ζ(3)/c² < log(2)+4.3/c².

Indeed I with Gaussian omitted correction has log2, and the
correction is at most c⁻²∫x²/sinh(x)dx=(7/2)c⁻²ζ(3), by
expanding 1/sinh(x) in positive exponentials. The explicit formula
must have B ≤ 2c√π/28, where B is the usual archimedean constant
minus log root discriminant and the integral plus the retained
prime terms. The directed-rational computation S-class-bound.py
finds instead

    B−2c√π/28 ≥ 854137731648809/6300000000000000 > 0.

The rational code uses a convergent atanh logarithm series with
explicit tails, integer-rounded lower bounds for exp(−u), and
elementary rational bounds for γ, π and ζ(3). This is a direct
contradiction, proving Cl_S(F_U)[2]=0 without GRH or bnf certification.
Therefore the 18 supported independent unit classes give the entire
S-squareclass group. The base k class/unit computation is directly
certified by bnfcertify (quadratic tiny field). Exact norms of these
18 elements in the base S-unit coordinates have rank six, so the
norm-one space has dimension twelve.

## 3. Incidence upper sieve

A true incidence-norm kernel class necessarily has square residue
at every good split prime of the line field. qsplit-tests.gp takes
fully split rational primes, uses the exact relative reduction map
from the matching polynomial to the septic generator, and evaluates
all 18 units at the reduced roots. The v424 exact unmarked block
invariant gives the PGL marking. The sign field embedding is
q=Vandermonde(beta_i)/c, identical to v426. This identifies the
seven actual source matching labels of orbit 0, and the Fano
incidence matrix from §1 identifies each triple of their values
whose product must be square. The script checks exact equality
of the matched root sets and their norm-one parity for every
basis vector. At p617 and 1289 these give five independent rows
on the twelve-dimensional norm kernel, leaving a seven-dimensional
upper space (128 vectors). No claim of equality with H¹ is made:
fully split primes can miss an inflated S₄-sign squareclass.

## 4. Ordinary dyadic local conditions and exact orientation

There are two places of k above 2. At each the faithful septic
permutation action of inertia has three orbits of lengths 1,3,3
(its exact prime decomposition in F_U has e=1,3,3 and f=1).
The wild inertia 2-subgroup is normal, so its orbit sizes inside
an inertia orbit are all equal powers of 2 dividing that odd length.
It fixes every label, hence is trivial; tame inertia is cyclic of
order exactly three. Over a local Galois splitting field of the
projective representation, inertia is killed and the relative
ramification index is three. The original deck/cyclotomic field
is unramified here; extend further unramified if needed to obtain
the standard good model and all deck endomorphisms. All the septic
local factors embed into this splitting field, so the ramification
indices over them are 1 or 3, in particular odd.

The standard Klein is ordinary at 2: the usual plane quartic Cech
basis of H¹(O) has reciprocal monomial exponents (a,b,c)>0 with
sum 4, and p-Frobenius coefficient at p=2 is the coefficient of
(2a−a',2b−b',2c−c') in F^(2−1). ordinary.py checks its matrix is
a 3-cycle permutation, rank three. The connected geometric generic
subgroup of the ordinary Jacobian's finite flat J[2] has dimension
three and is stable under all geometric deck endomorphisms,
which extend over the good abelian scheme. It must therefore be
one of V,U, since these are simple inequivalent (their order-7
traces differ). The other component is its étale quotient.

It is important that this generic splitting actually extends as
finite flat group schemes. group.py checks the F₂ linear span of
all deck matrices on V⊕U has rank 18, the full block diagonal
Mat₃(F₂)×Mat₃(F₂). Hence both generic projectors on J[2] are sums
of actual algebraic deck endomorphisms with coefficients 0 or 1.
They extend to the good abelian scheme and remain idempotent on
J[2] by flatness and equality on generic fibers. Their direct product
splitting is a finite flat splitting (the generic subgroups have
rank8, both special ranks are at least8 and their product rank64).
The connected group is multiplicative type in ordinary reduction;
a further unramified extension splits it into μ₂³. The étale quotient
also becomes constant after unramified extension.

A local Jacobian point is integral by properness. Its Kummer class
extends in fppf H¹ of the finite flat J[2] (multiplication-by-two
is finite faithfully flat), and the projectors preserve integrality.
The étale coordinate is therefore unramified after the local good
extension. The connected coordinate maps through the Fano code into
μ₂^7, and this generic map extends over the splitting local valuation
ring as a map of multiplicative-type groups. Its Kummer classes
come from units there. These restrictions descend to the original
septic local factors because the extension's ramification index is
odd: quadratic ramification cannot vanish under an odd ramification
extension, and valuation parity is preserved. Thus at the étale
side all relevant squareclasses must be unramified, and at the
connected side all valuations must be even. These are only
necessary conditions; we do not assert they give all local images.

For the precise orientation, put τ=(1+q)/2. The two dyadic places
are labelled by τ=0 and τ=1 in their residue fields; this is
exactly the order in local-both.gp. The chosen Fano component V
has mod-2 trace 1 on the order-7 deck generator g=[[1,1],[0,1]];
U has trace 0 (group.py). The v424 source-only compact data co1
comes from (7P+qT)SM=7(P−T/q)SM, the minus canonical representation
with characteristic-0 trace −τ on g. The co2 comes from
(7P−qT)SM=7(P+T/q)SM, the plus representation with trace τ−1.
These are the exact v424 characters on the same labelled g.
The projective point action in canonical coordinates is the literal
matrix action on that eigenspace; its determinant equals one
(PSL perfect) and the quartic is invariant. Pullback on canonical
residue differentials thus acts on the linear forms by transpose,
with no extra scalar or inverse. For divisor pushforward on J the
Lie trace is the same as the trace on differentials (dual
transpose). Good reduction preserves this trace; on the finite flat
connected subgroup Lie(J[2]^0) = Lie J in characteristic 2, and
for the split multiplicative group μ₂³ the generic F₂ matrix
reduces to the same Lie matrix. Therefore the connected Fano
component is determined by the residue of the characteristic-0
trace. At τ=0, co1 has connected U and V étale, whereas co2
has connected V. At τ=1 their roles are reversed. This proves the
orientation calibration with the identical q sign from v424/v426.

The exact local square test at each dyadic F_U factor (residue
field F₂) is: unramified class iff a or −3a is a square. Indeed the
nontrivial unramified quadratic extension is generated by a root
of x²+x+1 whose discriminant is −3; the script also checks −3 is
locally nonsquare. The connected test is even ideal valuation.
Among the 128 global incidence-upper classes, the exact local
necessary tests leave just 8 classes for co1 and 4 for co2.

## 5. Consequences and replay

All Mordell–Weil Kummer classes satisfy the preceding exact global
and necessary local requirements. Because J[2](Q)=0, the rank of
J(Q) equals dim_F₂ J(Q)/2J(Q). Hence unconditionally

    rank Jac(co1)(Q) ≤ 3,
    rank Jac(co2)(Q) ≤ 2.

The co2 orientation is the one whose single reference-j rational
point was found by the independent exact v424 fiber check. It has
rank strictly below genus 3, so the usual rational Chabauty method
is now available in principle. We have not computed the exact
rank, generators, a Chabauty annihilator, or all rational points.
No corresponding bound is yet claimed for Q(i) or arbitrary source
fields. The theoretical Fano incidence reduction applies generally
under the stated full-image hypotheses; the explicit certified
rank computation concerns these two Q controls only.

Place v424 and v426 in their existing directories
bianchi-mod7-axis-quartic and bianchi-mod7-septic. Run from the
common workspace root:

    bash bianchi-klein-fano-selmer/run.sh

The wrapper regenerates every numerical input from verified source
fields, including the exact S-Hilbert splitting-prime certificate,
all finite local tests and rational bound. It does not require
access to a target elliptic curve equation or a supplied Jacobian
point. The existing v424 posthoc fiber is cited only to identify
which rank bound applies to the known point orientation.

### Independent replay and norm check

An independent clean replay regenerated the degree-14 field, 22,109 certified S-splitting prime norms, rational explicit-formula bound, all 18 independent S-unit rows, 12-dimensional norm kernel, split-prime incidence rows and two dyadic lists. Nine key output files were byte-identical. The auxiliary norm-audit.gp verifies that all 12 supplied norm-kernel basis products are actual squares in the quadratic base field, using exact field roots. Its class number is one by Minkowski (bound <2), and the five finite S-primes give base S-squareclass dimension six. Norm is surjective because the relative degree is odd, hence the verified 12-dimensional kernel is complete independently of the coordinate algorithm. The finite-h1.py script also checks both finite PSL cocycle spaces by enumerating generator values (16 cocycles, 8 coboundaries, H¹ dimension one), explaining the split-prime limitation. The long S-principal-big.log is regenerated by the wrapper; its full norm list is provided once and exact hashes are recorded in S-principal-summary.log.
