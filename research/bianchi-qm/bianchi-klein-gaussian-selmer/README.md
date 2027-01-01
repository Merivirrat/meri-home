# Conditional rank upper bounds for the genuine Gaussian Klein controls

Extension of the true Fano incidence descent in
bianchi-klein-fano-selmer to the genuine Q(i) Bianchi control
reconstructed in v425 and its two oriented modular Klein twists.
**Global completeness depends on Cl_S(F_U)[2]=0, verified only
conditionally by the PARI bnf computation (under GRH).** All
unit independence, norm/finite symbol arithmetic, local
constraints and group-theoretic ramification arguments below
are exact; no unconditional global rank assertion is made.

## 1. Exact field, squareclasses and incidence

Put K=Q(i), k=K(q), q²=−7, τ=(1+q)/2. Use the two Fano fields
from the verified Gaussian sibling computation v426, in the same
q sign/label convention as the v425 axis quartics. The algebraic
2-torsion decomposition and exact incidence norm kernel are
proved generally in bianchi-klein-fano-selmer §1 (using PSS
Prop.11.1). Our chosen first matching field F_U/k corresponds
to the cohomology component V. The exact co1/co2 canonical
trace orientation calibration is unchanged over the Gaussian
field: at the dyadic place τ=0, co1 has V étale and co2 V
connected; at τ=1 the roles are reversed. This follows from
literal PSL action and the order-seven trace −τ versus τ−1,
as in the Q proof.

field.gp verifies the relative/absolute polynomial transformations
for the first septic. Its absolute degree28 and signature (0,14),
maximal-order discriminant 2⁵²·7³⁰·41¹², rootdisc ≈143.12,
are exact field data. The chosen S contains 2,7,41 (all places
above them, and archimedean places). Outside this support the
octic field is unramified and the source residual projective
extension is unramified (faithful stem action); the Klein twists
have good reduction there by unramified descent from the
standard good model.

The provisional bnf computation gives Cl(F_U)=1 and therefore
Cl_S=1 under its class-group completeness hypothesis. The nine
actual S-primes and Dirichlet unit rank give 23 S-unit mod-square
dimensions. units.gp produces 23 generators with exact S-ideal
support and exact conversion into relative field coordinates
(rnfeltabstorel and inverse identity checks); independent.gp
verifies their full independence by quadratic residue symbols,
using finite primes through 37. Hence they are a basis of the
actual S-unit mod-square group without any unverified unit index.
They span the entire S-squareclass Selmer input **if and only if**
Cl_S(F_U)[2]=0, the remaining certification assumption.
The base k class/unit group is directly certified by bnfcertify.
Exact relative norms give a 16-dimensional norm-one space.
The fully split prime test reuses the labelled matching roots
and exact q=Vandermonde/c convention; 100 split prime ideals
produce seven independent incidence rows (already at the first
three accepted primes). Thus the global incidence-norm kernel
is contained in the resulting dimension-nine space of 512
vectors. This is only an upper sieve, not equality of true H¹.

A prior bounded unconditional class-certificate attempt using
9375 actual principal prime ideals and the explicit-formula
method of Kim–Miller (as in the Q case) leaves a negative
margin, about −1.27 even including all S-primes. This does not
establish an unramified extension exists; it just fails to
certify that none can exist. The present conclusions therefore
retain the conditional global basis assumption.

## 2. Exact elementary local conditions

At 7 the absolute septic factor is of e=14,f=2, so its relative
inertia over k has seven-point orbit of size7. The wild normal
7-subgroup must be C7 (tame order prime to7 alone cannot give
such orbit); the two simple Fano modules have no invariants
under this C7. Hochschild–Serre with trivial positive cohomology
of a group of order7 on an F₂ module yields zero local H¹ of
V. Thus the local septic squareclass is square. At 41 one
k-place has a relative ramified seven-orbit (e7), so tame
inertia C7 similarly acts without invariants; it has zero
local H¹, since the wild 41-group contributes nothing and
tame inertia is procyclic with prime-to-2 order-seven image
(for a tame generator T, T−1 is invertible on V). At the
other 41-place the source is unramified, and actual Kummer
classes are unramified, equivalent to even valuations at all
septic factors. These exact conditions can be applied even
when one does not compute the rest of the local image.

Both k dyadic places have residue field F₂ and absolute
ramification index2 (Q₂(i) locally). Their septic factors have
absolute e,f = [(2,1),(12,1)] at τ=0 and [(6,1),(8,1)] at τ=1,
so relative inertia orbit lengths 1,6 and 3,4. Inertia at τ=0
fixes a point, hence lies in its order24 S4 stabilizer. Its
order is divisible by6; order6 would be S3, with no normal
nontrivial 2-group, impossible for wild inertia and an
odd cyclic tame quotient. Order24 S4 is impossible too:
quotient by its largest normal 2-subgroup V4 is S3, not
cyclic of odd order. Thus it is A4 of order12, wild V4.
At τ=1 the dual Fano field has corresponding orbit1,6
(the two fields are exchanged by conjugation), so the
inertia is again A4. inertia.py checks both permutation
actions of the A4 subgroup and its normal V4, explicitly.

Pass to a local projective splitting field and a further
unramified field defining the deck automorphisms. The twist
has the good ordinary Klein model (ordinary as proved by
Hasse–Witt in the Q case) there, and the integral splitting
of J[2] into its connected and étale components is the
actual deck-idempotent splitting proved there. The CM/Fano
orientation is determined by the residue of the same
canonical order-seven trace. An étale-side Kummer class
must become unramified over this splitting extension; a
connected-side class is represented by units after the
extension. Since wild ramification may be even, we do NOT
infer general descent of these conditions to the old fields.

Instead use the actual inertia stabilizers. At τ=0's orbit1,
the stabilizer is A4, with no homomorphism to C2 (its
abelianization has order3). Any quadratic character becoming
unramified in the splitting extension was therefore already
unramified at this fixed septic prime. At τ=1's orbit4 the
stabilizer has order3, again no such homomorphism. Moreover
the connected-side valuation condition descends at orbit4
because the extension's relative ramification index is
12/4=3, odd. At all other even-degree cases we discard the
connected valuation condition rather than making an invalid
odd-index descent argument. Over the dyadic septic fields
with residue F₂, an unramified quadratic class is represented
by 1 or −3; finite local units modulo pr^(2e+1) and valuation
parity give exact local squareclass vectors by idealstar and
ideallog (Hensel implies higher principal units are squares).
The local-linear.gp arithmetic was also independently
cross-checked by direct quadratic-power tests on products.

The odd local constraints leave 256 vectors; the partial
dyadic test leaves co1 size32, co2 size16. In particular
conditional rank upper bounds at this stage are five/four.

## 3. Wild conductor refinement and local image dimension

The exact relative septic discriminant has exponent12 at each
of the dyadic k places (v426). For inertia A4, the two Fano
permutation actions both have two orbits (codimension5),
while wild V4 has four orbits (codimension3). Wild filtration
subgroups are normal under inertia's C3 and cannot be a single
nontrivial proper subgroup of V4 (the three such subgroups
are transitively permuted). There is therefore a single
lower-numbering wild break b. The conductor–discriminant
formula for the permutation representation reads

    12 = 5 + sum_{m=1}^b (4/12)·3 = 5+b,

so b=7. Unramified decomposition-group extension does not
change this relative conductor or the inertia filtration.
For the orbit6 stabilizer C2 at τ=0, or the orbit3 stabilizer
V4 at τ=1, lower ramification groups of the splitting field
over the septic completion are obtained by subgroup
intersection. They stay constant through lower index7,
which is now also the upper break (there is no odd tame
part in these stabilizers). Thus a quadratic character of
this septic local field whose restriction to the splitting
field is unramified has local conductor exponent ≤8.
It must annihilate U₈ by local reciprocity, i.e. have
trivial Hilbert symbol against its generators. The residue
field is F₂, so U₈ modulo squares is generated by
1+π^j, 8≤j≤2e (where absolute e is 12 or6 respectively);
U_{2e+1} consists of squares by Hensel. This is a necessary
condition that does not require computing the actual local
squareclasses of the splitting field.

The script dyadic-conductor-fast.gp computes a basis of these
local unit classes using exact finite local unit logarithms,
and a basis of the actual surviving global candidates. To
make local Hilbert symbols efficient, reduce each class
representative after removing an even valuation power to a
small equivalent representative modulo π^{2e+1+v}, with
v=0 or1. Exact ideal valuation verifies that the relative
ratio lies in U_{2e+1}. The resulting small-representative
nfhilbert computations are exact and bilinear. For co1 there
are nine local test basis vectors and five global basis
vectors, with Hilbert row rank two; for co2 three local
basis vectors, four global and rank zero. The new conditional
upper spaces have dimensions 3 and4.

A final elementary image-dimension argument strengthens co1.
At the étale orbit6 prime its local inertia stabilizer is C2.
Any quadratic character that becomes unramified in the full
splitting extension gives a character of C2 on inertia.
Hence the actual local *ramified* squareclass image modulo
unramified classes has dimension at most one. For co2 at
orbit3 the corresponding upper dimension is at most two
(stabilizer V4); any Frobenius invariance can only reduce it.
The exact squareclass matrix at these primes gives ranks of
the global candidate image modulo the unramified line equal
to three for co1, one for co2. Thus for co1, any actual
Selmer subspace in the dimension-three global candidate
space has dimension at most 3−(3−1)=1. For co2 no extra
dimension is lost by this argument.

## 4. Precisely conditional scope

Because the full PGL action has J[2](K)=0, under the explicit
hypothesis Cl_S(F_U)[2]=0 (in particular under the verified
GRH-conditional class computation), these arguments give

    rank Jac(co1)(Q(i)) ≤ 1,
    rank Jac(co2)(Q(i)) ≤ 4.

They are upper bounds, not exact ranks. The direct control
has two independent rational divisor classes already proved
in bianchi-klein-gaussian-rank, but this is not an upper rank
two certificate. A separately computed joint Chabauty sieve
conditional on exact rank two is not made unconditional by
these results. In particular we do not infer complete
rational point classification or general Bianchi occurrence.

Replay from the common workspace root with v425/v426 and the
Q Fano group certificate available:

    bash bianchi-klein-gaussian-selmer/run.sh

The class calculation is explicitly provisional. All subsequent
unit support, relative norms, independence, split residue,
finite local unit groups and Hilbert/dimension calculations
are exact. No expensive unconditional class-group certification
is included in the replay.
