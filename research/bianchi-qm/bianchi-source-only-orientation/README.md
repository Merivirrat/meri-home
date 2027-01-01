# Source-only local oriented Frobenius realization and global sign-conflict obstruction

Let K be a number field, p≥5, and let a finite rank-two representation
R_n:G_K→GL₂(Z/p^nZ) have cyclotomic determinant, equipped with a fixed
G_K-equivariant alternating pairing to μ_{p^n}. The two pairing orientations
for elliptic occurrence are the square and nonsquare multiplier classes.
Assume the full marked representation is available (e.g. by a residual
field/trace reconstruction). **A Hecke trace alone is not an orientation
label.** We give a source-only local test at ordinary unramified places
where the target has exact integer Hecke trace t and norm q, and a global
obstruction if allowed local orientation labels conflict. We do not assert
that a conflicting genuine Bianchi source has already been found.

Underlying results: ordinary finite-field existence (Deuring–Waterhouse,
W. Waterhouse, *Abelian varieties over finite fields*, Ann. Sci. ENS 2
(1969), 521–560, <https://www.numdam.org/article/ASENS_1969_4_2_4_521_0.pdf>),
Tate's integral Hom theorem (Invent. Math. 2 (1966), 134–144), and standard
prime-to-residue Tate modules and Weil pairings. For first-level local
orientation criteria see Freitas–Mocanu, arXiv:2509.04294. The present
note combines these with an explicit finite-matrix compatibility and
orientation readout, using the sufficiently deep ordinary local
criterion in the preceding versions; it is not a priority claim.

## 1. Exact finite local lifting compatibility of an unramified source

Fix an unramified finite place v of R_n of residue characteristic l≠p,
q=#k, and let M_n be its arithmetic Frobenius matrix. Suppose

    |t| ≤ 2√q,   gcd(t,l)=1,   t²−4q=D<0,
    tr(M_n)≡t, det(M_n)≡q mod p^n.

Thus t is an admissible ordinary trace. We first decide if there is a
local **good-reduction elliptic witness with exact trace t**, without
requiring a full p-adic lift of R_n or a global elliptic equation.

Write k for the greatest scalar depth of M_n (0≤k≤n). If k<n, put

    A_n = (2M_n−tI)/p^k ∈ M₂(Z/p^(n−k)Z).

This expression is well-defined by the scalar congruence and trace
condition; it has trace zero and is nonscalar modulo p by maximality
of k (p is odd). Then a good-reduction witness exists if and only if

    v_p(D) ≥ 2k,
    A_n² = (D/p^(2k)) I mod p^(n−k).            (1)

The second condition is stronger than merely comparing trace and
determinant of M_n when k>0. If k=n, a witness exists if and only if
v_p(D)≥2n (and the stated trace congruence, so the scalar is t/2 mod p^n).
These tests use only finite matrix arithmetic and the exact integer t,q.

**Necessity.** A true integral Frobenius lift M has exact t,q. If it is
scalar modulo p^k then X=2M−tI is divisible by p^k; Cayley–Hamilton gives
X²=DI. Division proves (1) or the scalar-case divisibility condition.

**Sufficiency, exact matrix lift.** A nonscalar 2×2 matrix over F_p
has a cyclic vector. Choose v such that v,A_n v is a basis mod p and
hence over Z/p^(n−k). In this basis A_n has matrix

    [[0, D/p^(2k)], [1, 0]],

by (1). Lift this basis arbitrarily to GL₂(Z_p), and in that basis
choose the exact integral matrix A with the displayed entries. The
matrix M=(tI+p^k A)/2 then has exact trace t, determinant q and agrees
with M_n modulo p^n. If k=n, use this same formula with k=n (the
companion entries are integral by the scalar-case condition); it
agrees with the scalar t/2 modulo p^n. The matrix M is invertible
because p∤q. This constructs the required integral Frobenius lattice
explicitly. In particular any compatible p-adic representation with
ordinary trace automatically passes (1).

**Elliptic realization of the stable lattice.** By ordinary finite-field
existence there is an elliptic curve E0/k of trace t. Its rational
p-adic Tate module and Q_p² with M are isomorphic Frobenius modules:
both characteristic polynomials are T²−tT+q with nonzero discriminant,
so the two-dimensional operator is cyclic and has the same companion
form. Transfer the requested M-stable lattice to V_p(E0), then multiply
it by a scalar power of p so it contains T_p(E0). It is still a lattice
with the same abstract linear Frobenius action and lies in
p^(−a)T_p(E0) for some finite a. Its quotient by T_p(E0) is a finite
Frobenius-stable subgroup of V_p(E0)/T_p(E0)=E0[p^∞], hence an actual
finite étale subgroup scheme over k. The elliptic quotient E1/k by
this subgroup has precisely the prescribed lattice via the rational
Tate-module identification of the quotient isogeny. Thus its p^n
Frobenius representation agrees with M_n. Any integral smooth lift
of its Weierstrass equation to O_F gives good reduction and has the
same unramified prime-to-l torsion module. This is an actual local
elliptic witness, not merely a local representation with guessed trace.

This argument is constructive as a finite algorithm: enumerate finite-
field Weierstrass equations to find E0, compute finite p-power division
fields to identify a stable subgroup/lattice, or simply enumerate all
finite-field isomorphism classes of the given trace and test their
finite modules. The latter terminates by the proof. No practical
complexity bound is claimed for very large q or n. The matrix test
(1) itself is small even when the witness construction is expensive.

The word “exact” in this section refers to good-reduction witnesses
with the stated integer trace t. If an arbitrary local witness could
instead have a different integer trace congruent mod p^n or be
potentially multiplicative, this test alone is not a nonexistence
criterion for all local witnesses. The rigid conditions of §2 exclude
these alternatives.

## 2. Rigid places: exactly one local orientation, determined from a nilpotent sign

Suppose in addition that L=Q(√D)=Q(√p*) is imaginary and that every
prime r≠p dividing fπ=[O_L:Z[π]] is a quadratic residue modulo p.
Assume a sufficient high-depth condition:

    n+k > v_p(D),    p^(n+k) > |t|+2√q.        (2)

Here k may be the certified scalar depth from §1. The same determinant
identity of the preceding high-depth criterion shows that a mod-p^n
congruence with fixed determinant q improves trace congruence to
modulo p^(n+k): writing M'=M+p^nY and M=aI+p^kA, the determinant
difference forces tr(Y)∈p^kZ_p. (For a finite source we first use the
exact lift just constructed.) Because v_p(D) is odd in this case,
potentially multiplicative diagonal Frobenius discriminant (q−1)² cannot
be congruent at that precision. A potentially good unramified mod-p
module has actually good reduction. Hasse and (2) thus force every
elliptic witness to have the same integer trace t. The preceding
Tate-interpolation and isogeny-degree proof shows that all such
witnesses have the same pairing orientation relative to R_n.
If (1) passes, §1 supplies one witness and an exact matrix lift with
trace t, which is the anchor for the enhanced trace congruence in this
argument. If (1) fails, it excludes a good elliptic witness of the
specified exact trace t. For a finite source without a prior exact
lift of this trace one must not use the *enhanced* Hasse bound alone
to exclude other possible actual traces: use the stronger ordinary
modulus p^n to force t (and n>v_p(D) to exclude potentially
multiplicative reduction), or enumerate all Hasse-compatible integer
traces and test them. For the reduction of a genuine compatible
unramified p-adic system with trace t, (1) necessarily passes.

To compute the allowed orientation, fix a primitive ζ_p transported
from the global pairing. Since v_p(D) is odd, (1) and (2) imply k<n
and v_p(D)>2k. Reduce

    N = (2M_n−tI)/p^k mod p.

This is a nonzero square-zero 2×2 matrix. Define η_R as the Legendre
symbol of the pairing exponent of v,Nv for any v outside ker N,
using the chosen pairing to ζ_p. In a symplectic basis this is
simply (det(v,Nv)/p). Indeed v,Nv are independent; any other vector
outside the kernel is a v+b Nv with a≠0, so its pairing exponent
is multiplied by a². The sign is independent of v. Under transport
by an invertible intertwiner C the sign is multiplied by the
Legendre symbol of its Weil multiplier (det C in symplectic bases).

Construct any local good witness E1 as in §1. On E1[p] let P be a
point outside the kernel of the normalized nilpotent N_E. Its image
can be computed without an entire level-p^n model. Choose any
Q∈E1[p^(k+1)] with p^k Q=P and calculate

    N_E(P) = (2π−t)Q.

It is independent of Q, because scalar depth k makes 2π−t kill
E1[p^k]; it lies in E1[p] and is exactly the normalized Tate-operator
reduction. Choose P with N_E(P)≠0. Compute d by the Weil pairing

    e_p(P,N_E(P)) = ζ_p^d,

and let η_E=(d/p). This computation uses torsion through depth k+1,
not through the entire depth n. An actual finite field algorithm
uses division polynomials and finite extension arithmetic, and may
check the normalization and the pairing directly. The allowed local
orientation sign is then

    σ_v = η_E / η_R  ∈ {+1,−1}.                 (3)

It is independent of E1, by the rigid-place theorem, and of the
auxiliary vector/point choices. This is a local orientation readout
from a marked source and a finite-field witness, without knowing an
elliptic equation over K.

A subtlety: changing the chosen primitive root ζ_p changes both
pairing exponents by the same inverse unit, hence does not change
(3). Restricting a global source pairing to any embedding of the
local algebraic closure transports the same roots of unity; replacing
Frobenius by a globally conjugate representative transports this
pairing as well. Thus no independent unexplained sign choice can be
made at different places. A change of the globally chosen orientation
flips **all** the labels simultaneously, leaving conflict invariant.

## 3. Global consequence

Suppose two places v,w satisfy the rigid hypotheses and both pass the
local good-realization test, but the signs (3) are different. Then
there is **no elliptic curve over K whose full mod-p^n Galois module
is isomorphic to the source R_n**, in either pairing orientation.
Indeed any global isomorphism has a single fixed Weil multiplier
squareclass under restriction to all completions. One orientation
fails at v and the other at w. Equivalently both oriented twists of
X(p^n) have an empty local point set at at least one place: as before,
a lone rational cusp is impossible without nearby smooth noncuspidal
points. This also rules out characteristic-zero elliptic occurrence
with the same compatible system and specified stable residual lattice.
Where the char-zero comparison is only known up to isogeny and the
target integral lattice was not canonical, one must apply the test
to **all relevant target stable lattices**, not infer nonexistence
from one chosen lattice. In particular the obstruction is not by
itself a proof of a QM surface's existence.

Likewise a place failing test (1) prevents both orientations if the
ordinary modulus p^n itself forces the integer trace and rules out
potentially multiplicative reduction as explained above. Conversely if every locally rigid
place yields the same sign, this is a necessary consistency check,
not a Hasse principle or a global point construction. The source-only
mod-p^n inverse remains a Diophantine problem for the surviving twist.

The source basis or projective field marking must be consistent
across all primes. The ordinary Hecke traces and determinants alone
can determine which places are rigid, but not the relative nilpotent
signs; individual GL-conjugacy classes forget the determinant
squareclass between two conjugacies. A full marked p^n representation,
or an equivalently consistent projective marking with the cyclotomic
identification, supplies the missing data.

## 4. Executable scalar-mod-seven control and an artificial incompatible local matrix

Take p=7, q=128, t=13, n=3, k=1. Then D=−343, L=Q(√−7), fπ=7,
and n+k=4>v₇(D)=3 with the sharp Hasse bound. The ordinary curve

    E0/F₂: y²+xy=x³+1

has trace −1 over F₂, so its Frobenius z satisfies z²+z+2=0. Over
F128 the Frobenius is z⁷=10+7z and has trace 13. Thus exactly

    (2π−13)/7 = 2z+1,

which is a genuine endomorphism over the finite field, and is nonzero
nilpotent on 7-torsion. This is an example where mod-seven Frobenius
is scalar and the first-level pairing orientations are not rigid,
but depth three suffices for orientation rigidity. The normalized
operator can be evaluated on E0[7], without constructing E0[49].

`control.gp/log` independently counts E0(F₂), checks the Frobenius
identity symbolically, splits the degree24 x-division polynomial
over F_(2^42), chooses a torsion point P with (2z+1)P≠0,
verifies its nilpotence, and computes the actual Weil pairing. For the
chosen primitive ζ₇ the exponent is 4, hence η_E=+1. The companion
source matrix M=(13I+7[[0,−7],[1,0]])/2 modulo343 passes (1) and
has η_R=+1. Its nonsquare GL-conjugate by diag(1,3) has η_R=−1.
They have identical trace and determinant and the same unpaired
Frobenius module, but opposite allowed pairing orientation. This is
a direct finite control of the sign readout, not a pair of globally
incompatible source representations.

In contrast the artificial matrix

    M_bad=(13I+7[[0,0],[1,0]])/2 mod343

has exactly the same trace and determinant modulo343, but its
normalized operator squares to zero modulo49 instead of −7. Thus
(1) fails. No good-reduction ordinary elliptic witness of this
trace can give M_bad. Here the trace is forced by even the ordinary
mod343 Hasse bound, and a potentially multiplicative Frobenius has
distinct reduced eigenvalues (±1,±q, q≡2 mod7), unlike the scalar
mod7 matrix. Consequently this artificial unramified finite local
source has no elliptic witness in either orientation. This is not
a compatible Hecke system and not a counterexample to generalized
Eichler–Shimura; it demonstrates exactly why finite trace/determinant
checks without normalized scalar-depth compatibility are insufficient.
