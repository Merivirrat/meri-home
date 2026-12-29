# v102 — Bounded Hecke grid and bounded field of ordered line parameters

30 December 2026. Third GPT-6.3 Astra Ultra research turn, with
independent GPT-6.2 Astra Ultra audit and exact root computations.
The original attempted Hodge-norm bound had a gap (a lower
norm bound does not give an upper bound). We repair it using the
published Matsumoto–Terasoma Thomae identity and invariant-ring
integrality. We also specify the integral normalization and
Galois comparison needed for the field bound. The results apply
to the independent, already known QM6 pair of v36. There is
still no recovered actual numeric parameter for that pair, no
bound on the scalar-twist or correspondence field here, and no
proof of arbitrary Bianchi geometric occurrence.

## 1. A precise rank18 integral model suffices geometrically

Fix the actual full geometric NS lattice S of v88's certified
rank18 rational K3, its ample chamber, the degree-two class H,
15 exceptional classes, 6 ramification classes, and the four
curve classes of the two split conics. Let T=S^perp in the
K3 lattice. A period with exact NS=S and the chosen chamber
keeps the effective roots and the irreducible (-2) curves
(the root walls determine the chamber). H remains big and nef,
and has exactly the same perpendicular root system 15 A1.
The Saint-Donat degree-two criterion depends here on the same
lattice intersections with elliptic classes; the original |H|
is base-point free, so the new |H| is likewise a degree-two map
to P2, contracting the same A1 configuration. This recovers
the six labeled branch lines from
    2R_i=H−sum_{j != i} E_ij.
The six lines have no triple point (otherwise the contraction
would have a different root system). Each conic-lift pair
satisfies H·A_k=H·B_k=2 and
    A_k+B_k=2H−sum_{e in pentagon} E_e.
Their images cannot be lines covered twice: they'd have to
pass through five distinct pentagon vertices, including two
consecutive vertices on a branch line and other vertices not
on that line. Hence each image is a smooth conic, and both
images agree by Bézout on the five vertices. Their residual
intersection with the omitted sixth line is tangency by the
double-cover square condition. The two difference classes
remain perpendicular, thus select the signed branch of v88.

For the latter assertion one can explicitly test the two signed
tangency covers in v88 notation. If k=C+A lambda+2 eps h z,
eps=±1, then the signed quadratic is
    (a−A)z²/u+2(1−eps h)z+c−C=0.
At b=2,s=5 both branches are regular, with affine conic
intersection I=x²−4x+40/7. Ratio of the two lift functions
modulo I and the sign equation is
    eps=−1: (21z/160+7/16)(x−2);
    eps=+1: 21z/80+1/8.
Thus the two signed local intersections cancel for eps=−1,
whereas for eps=+1 they have the same sign and absolute total4.
No intersection is a branch point (the respective resultants
are (−4z,−3z) or (12z/7,−9z/7)).
Both degree-two sign covers have components dominating the
base, and the orthogonality relation is locally constant on
the regular family; this test distinguishes the original branch.
This is a use of integral lattice/chamber recovery, not merely
rational Picard rank. See Huybrechts, Lectures on K3 Surfaces
(Global Torelli and linear systems).

For the independent known QM6 target pair, the W period has no
extra rational (1,1) classes (v99). Identify the target norm
rational quadratic space with T, choose the integral lattice
marking exactly, and use period surjectivity and the fixed
chamber. This produces a complex model with exact NS=S and
the required six lines, without an uncontrolled Hecke shift
merely to get this geometric configuration. Algebraic cycle
spreading as in v99 realizes this choice over Qbar, preserving
the precise integral image of the period comparison (cohomology
classes of the relative cycles are parallel on a connected
smooth base). A shift is useful for additional *open* conditions
such as the specific Prym pencil.

## 2. Global lattice normalization and finite level

B=(-1,3) with basis 1,i,j,ij, i²=-1,j²=3, ij=-ji. Set
    O=Z+Zi+Zj+Z(1+i+j+ij)/2,   L=Z+Zi+Zj+Zij.
O is a maximal order (closed under multiplication, norm
trace discriminator 6 verified by lattice.py). With form
−2Nrd the lattice L is <-2,-2,6,6>. Locally L_2=Z2+P2
in the ramified algebra, and L_l=O_l for l≠2.
The local lattice of v92 is this one: at 2 the norm
integrality and determinant index give the inverse image of
a residue F2 line in F4, adjustable by a norm-one unit;
at 3 the norm integral lattice is the maximal order and
elsewhere self-dual. Determinants agree.

To globalize, choose equal-norm quaternion pairs for local
orientation-preserving isometries (change orientation by a
stabilizer if needed). The pair (unit,unit) in the local
stabilizer has arbitrary common unit norm; at 2 diagonal
conjugation preserves Z2+P2, so there is no extra residue-line
condition on this norm adjustment. Choose positive rational n
with the required common local valuation parity, adjust the
unit parts accordingly, and use Hasse–Schilling–Maass to find
a rational pair of common norm n. The remaining local pairs
are norm one; strong approximation for the indefinite simply
connected Spin=SL1(B)×SL1(B) outside the real place gives
a rational pair in all specified open stabilizer cosets.
Thus the lattice is globally isometric to L with −2Nrd.
The same argument (Eichler condition) gives principal right
ideal class set for indefinite B/Q and hence the right regular
O module description for full QM Tate/Betti lattices.
Reference: Voight, Quaternion Algebras, chapters 17,28.

On the norm-one Shimura group Gamma=O^1/{±1} define
    Gamma^dagger={g∈O^1: g≡1 mod 2O,
                               g mod P3∈{±1}}/{±1}.
The index is at most 12·2=24: (O/2O)^× has size12,
and norm-one residue units at3 form a C4, reduced up to sign.
At 2 write g=1+2u. N(g)=1 implies Trd u=−2N(u);
its residue trace vanishes so u∈L_2. Hence g acts trivially
on the discriminant L_2/2L_2. At 3 choose the sign representative
with residue1 (unique), acting trivially on the discriminant
P3^-1/O3. These representative choices are compatible
multiplicatively and 2-adic signs are trivial. The two
separate factor actions therefore extend on the full K3
lattice fixing S by discriminant gluing.
An order-three projective elliptic element has nontrivial
F4^× residue at2. An order-two element lifts to g²=-1,
which is impossible when g≡1 mod2O, since its square is1
mod4O. Thus Gamma^dagger torsion-free. The full Gamma
quotient has signature (0;2,2,3,3), so the compact curve
Y=Gamma^dagger\H has
    2g(Y)-2=[Gamma:Gamma^dagger]/3,     g(Y)≤5.
On the product of two such curves the marked rank-four K3
period line has weight(1,1). In particular its even power
H^{2d} restricts on either factor to degree
    d*(2g(Y)-2)≤8d.
The quaternion norm is anisotropic over Q so this compact
Shimura product has no cusps.

## 3. Repair to the automorphic degree bound

For six line coefficients write [ijk] for the triple determinant.
A balanced determinant polynomial M of common multidegree
(d,d,d,d,d,d) has covariance such that
    M Omega^{2d}
is invariant under the six scalings and plane coordinate changes,
where Omega is the natural homogeneous holomorphic 2-form.
Indeed GL3 acts on the two determinant factors per d and on
Omega by the inverse corresponding weight.

The proposed proof via `lower` bound on the Hodge norm of
Omega does NOT establish holomorphic extension (an upper bound
would be needed). Instead use the published exact formula of
Matsumoto–Terasoma, [Thomae type formula for K3 surfaces given
by double covers of the projective plane branching along six lines,
J. reine angew. Math. 669 (2012), equation (4)](https://arxiv.org/abs/1001.4865).
For complementary triples J,Jc their formula identifies the
period expression [J][Jc] Omega², in local period coordinates,
with a holomorphic theta square up to a nonzero constant.
Thus every degree-one balanced invariant extends in the
automorphic H² line. This avoids any incorrect boundary-norm
estimate. For general balanced M an elementary integrality
argument suffices:

Take R_inv=⊕_d H⁰((P²)^6,O(d,…,d))^{SL3}, a finitely
generated graded invariant ring. Hilbert–Mumford semistability
for the equal-weight six-point (dual line) configuration is
|I|≤2 rank(I) for every subset of columns. By the matroid base
packing theorem this is exactly partitionability into two
independent triples (rank3). Hence the common vanishing of
the complementary products [J][Jc] is the unstable locus:
the ideal generated by these degree-one elements has radical
the positive-degree ideal in R_inv. Therefore the graded ring
is finite over their generated subring (quotient by
degree-one ideal finite-dimensional, graded induction on
degree gives finite module generators). Each balanced M is
integral, satisfying a monic homogeneous equation over that
subring. Multiplying its relation by the correct power of
Omega gives a monic equation for M Omega^{2d} over locally
holomorphic sections. Local boundedness of roots and removable
singularity in the normal period domain extend it. The
automorphic meaning is fixed by the NS marking; the Thomae
sections are evaluated on the full 6-line period domain and
restricted to the rank4 product. See also LPS
[arXiv:1209.5997, §3.1/Thm3.5](https://arxiv.org/abs/1209.5997)
for complementary invariants and the period map/association
involution. We retain the polarization/ordered lines, not
only the coarser association quotient.

It follows that every nonzero balanced degree d invariant
has a zero-divisor of degree at most 8d on either Shimura
factor (unless identically zero on that fiber).
Basic cross ratios [iab][icd]/([iac][ibd]) become ratios of
balanced degree2 elements by multiplying both by [jab][jcd],
using j the remaining index. Consequently each basic six-line
coordinate ratio on the marked period product has bidegree
at most (16,16). Also H⁴ is the exterior product of 2K_Y
on the factors, with h⁰≤12 on each and ≤144 on the product.
These are finite function-space bounds, not by themselves a
proof that all formal solutions of a coordinate polynomial
system are actual period maps.

## 4. One 73-Hecke step in each factor avoids six Prym degeneracies

For omitted lines 5,6 put R=t0 L5+t1 L6 and
D_ij=[R,L_i,L_j]=t0 A_ij+t1 B_ij. Set
    N=−D23 D14, D=D12 D34, lambda=N/D.
The minus sign gives the cross-ratio convention with collision
values 0,1,infinity: D−N=D13 D24 by Plücker.
Let U0,U1,U2 be the (N,D) coefficient vectors at t0²,t0t1,t1².
Use the six-factor discriminant
    P = product_(12|34, 13|24, 14|23)
            (A_ij B_kl−B_ij A_kl)
        ·det(U0,U1) det(U0,U2) det(U1,U2).
The first three ensure lambda is unramified over the three
collision values; the other three ensure t5,t6 are
noncritical and have different images. For regular six
lines no other coincidences with collision fibers at t5,t6
occur. A degree-two cover in characteristic0 has two distinct
critical values. Thus P nonzero gives exactly the nondegeneracy
conditions used by v99's Prym inverse.

The first three factors have line multidegree (1,1,1,1,1,1);
the last three are (2,2,2,2,3,1), (2,2,2,2,2,2), (2,2,2,2,1,3).
Total=(9,9,9,9,9,9). brackets.py independently verifies
these degrees by rescaling each line and evaluating exact
factors on v88 control; the six values there are
    738,2856,2214,−51408,−1354896,−39761712,
all nonzero. Therefore P is a nonzero H^18 section with at
most 72 zeros in each factor.

Use the full norm-one Shimura quotient of marked QM surfaces
with compatible polarization type, not the coarser Atkin–Lehner
j-line. At an unramified split prime ell, the Hecke double
coset gives ell+1 O-stable isogeny kernels of abelian degree ell².
Their endpoints on the marked quotient are distinct for no-CM
QM surface A: if two quotient targets are B-equivariantly
isomorphic, compose the inverse second isogeny, isomorphism
and first isogeny to get a scalar in End_B^0(A)=Q. Degrees
force scalar^4=1, so the two kernels coincide.
For ell=73 take 74 different endpoints on EACH factor and
any lifts to Y. P cannot vanish at all 74×74 points:
fix one factor, its 74 zeros exceed degree72; then in the
other factor too, making P identically zero. Thus one such
pair avoids all six conditions, and by independence of the
original QM surfaces after any isogenies the exact NS rank18
argument still applies. This proves an explicit sufficient
one-step grid of 5476 pairs for this geometric open condition.
For additional balanced polynomial conditions of total degree d,
the same argument uses ell+1>8d. It does not solve the
arithmetic coordinate inverse map or force a point over F.

## 5. Field degree bound for the ordered line configuration ONLY

We state exactly what the arithmetic bound means. For the
specific v36 conjugate target pair over K with full QM
endomorphisms and known local conductor/residual fields as in
v36/v90, there exists an ordered projective six-line tuple of
the integral-period type of §1 whose normalized coefficients
are defined over an extension of K of degree at most 36.
This is a field-of-moduli/coefficients bound for lines, not
a field-of-definition bound for the needed K3 scalar twist,
the correspondence cycles, or the Galois isomorphism itself.
We do not assert a model with the comparison over that field,
nor over the previous F. The proof uses actual full QM
endomorphisms, not an unproved assumption for a missing target.

Choose right O integral Betti modules of the two target surfaces
as O (principal right ideals as in §2), so W=Hom_B is B with
integral lattice L and norm form −2Nrd after orientation
adjustment (1+i+j has norm −1 and is a unit stabilizing L).
All G_K acts on each local right O module through left unit
multiplications, with equal reduced norms given by the
cyclotomic determinant convention. On W it acts by
equal-norm left/right multiplication. Let E=LL^c and F
have the meaning of v90 (E degree9 over K).

At I=2, the discriminant of T is L_2/2L_2. Its mod4 norm
q in the basis 1,i,j,ij is minus Hamming weight, so the
finite orthogonal group is S4 permuting the four weight1
vectors. The characteristic vector c=(1,1,1,1) corresponds
to 2(1+i+j+ij)/2. Then c^perp=P2/2L2 and
c^perp/<c>=P2/2O2≅F4 as F2 spaces.
Under G_F the two residual units agree, so L2 is stable.
Under G_E both residues are1, so the action on the
two-dimensional quotient is trivial (multiplication by
units1 on P2 mod2O2). The kernel S4→S3 on that quotient
is V4 (independently enumerated in lattice.py), hence
after an extension of E of degree at most4 the action on
the whole 2-discriminant is trivial. This argument uses the
actual integral representation, not just its residual
semisimplification.

At I=3, let mu,nu be the two residue characters into F9^×,
so mu^4=nu^4=bar chi3 by the determinant condition.
The two marking choices for the second QM module give
projective discriminant quadratic characters
    eps0=(mu/nu)^2,  eps1=(mu/nu^3)^2,
    eps0 eps1=bar chi3.
The change of marking by Ad(k), k=j(1+i+j), Nrd(k)=3,
normalizes O, has odd uniformizer valuation at3, so
changes nu to nu^3; at2 it is a unit and residue conjugation
on F4 is trivial. The local structure is the usual
P3^-1/O3 discriminant with conjugation on the residue.
At all places outside3 the squares of these residual
characters are unramified: v36 good reduction except the
two respective 43-primes, and at43 inertia order6 has
image order dividing gcd(6,8)=2. Since K has class number1
and 3 inert, there are only two quadratic characters
unramified outside3 (ray group F9^×/{±1} cyclic order4,
quadratic characters tame at3). Thus they are 1 and bar chi3,
exactly one trivial by their product. Use that marking.
Then on the 3-discriminant the remaining action is scalar
±1, removable by a sign on the T isometry, without changing
the trivial 2-discriminant action.

For field descent choose the exact rational Hodge isometry j
from T_X(1) to W with the integral image L by the period
argument and spread preserving that integral image; algebraic
cycle realization from v97/v99/Floccari. For sigma in the
index≤4 subgroup of G_E just found, compare the rational Hodge
isometries j and j^sigma (the target W and B-projector are
defined over K). The composition f=(j^sigma)^−1 j is a
rational Hodge isometry T_X→T_{X^sigma}. On l-adic realizations
    (j^sigma)_l=g_sigma^W j_l (g_sigma^X)^(-1).
Since g_sigma^W preserves L_l and (g_sigma^X) transports the
integral lattice, f is integral at every l. This is why exact
integral image of j is required, not merely a rational
compatible isomorphism. Its discriminator action relative
to transported S is the inverse target action just computed.
Use an overall sign on f to make the 3-action trivial.
At 2 this sign acts trivially. Pair with the transported
NS marking via sigma; by discriminator gluing the two
maps extend to a full integral Hodge lattice isometry, and
transport the chosen ample chamber. Global Torelli yields
a geometric isomorphism preserving H and the ordered branch
lines, so their uniquely normalized projective tuple
(b,s,lambda,k) is unchanged by sigma. Therefore the field
of those coefficients over E has degree ≤4 and over K ≤36.

If the two degree73² Hecke isogenies of §4 are used, their
kernels have definition-field orbits of size≤74 each, and
their integral 2- and 3-adic Tate modules are unchanged
under prime-to-6 Hecke isogeny. Over the resulting fields,
the same marking/residue comparison applies, giving the
conservative ordered-coefficient bound 36·74²=197136.
These are not bounded fields for the cycles or an effective
height/search-time bound. In particular field degree alone
does not bound the heights of line parameters. On E the
allowed 2-discriminator image is a 2-group; any corresponding
six-line permutation descent has an orbit of length1 or2,
which can split the associated Brauer-Severi plane via its
zero-cycle of degree prime to3, IF the actual descent
cocycle is supplied. Fixed F descent still needs the
permutation/intertwining cocycles and scalar squareclasses;
it is not furnished by these estimates. Compare the concrete
F trace–norm simplification of v101, a different route.

## 6. A concrete conditional application of effective Zilber–Pink

The Dec11 OpenAI [Effective Zilber–Pink for mixed Shimura varieties
preprint, theorem label thm:list](https://github.com/openai/math/blob/main/preprints/Effective-Zilber-Pink-for-mixed-Shimura-varieties-December-11-2026/build/main.tex)
claims an effective list of optimal subvarieties for a given
canonical-model subvariety with the required period/level record.
A potential direct use is the v91 ONE-dimensional subfamily
once its actual algebraic half-spin image D in X6×X6 is known.
Assume D has both nonconstant projections, is not contained
in a proper special subvariety (the two generic half factors
are independent), and target P=(A,A^c) is independent non-CM.
Then Z=D×{P} inside (X6×X6)² has special closure dimension4:
a fixed non-CM pair has no special point coordinates,
and no Hecke relation can couple a nonconstant D-coordinate
to a fixed P-coordinate. Defect δ(Z)=3. A point (Q,P) whose
two Q coordinates are respectively in Hecke orbits of P's
coordinates lies in product of two Hecke correspondences;
special closure dim≤2, defect≤2<3. On an irreducible curve
such a point is optimal. CONDITIONAL on the preprint and
its effective-input requirements, its list would exhaust
the possible hits on D. It neither supplies D's unknown
modular map nor produces the geometry from an arbitrary
Bianchi form. For the entire two-dimensional parameter
surface the strict defect inequality generally fails.
The finite classical Hecke grid of §4 does not rely on
this preprint.

Vojta's claimed bounded-degree effective height estimates
(Dec11 OpenAI preprint) might use the coefficient-degree
bound of §5, but we lack a bound on truncated boundary counts,
so no claimed height bound follows. Adelic comparison and
arithmetic tensor geometry remain methodological tools; no
direct Hecke denominator estimate is inferred from their names.
The v100–101 application of classical Kummer and Hasse norm
methods is separate and unconditional.
No global novelty claim.

Replay brackets.py for exact factors/multidegrees/sign and the
v88 control, lattice.py for order and finite discriminator group.
The third research batch's lower-norm argument was rejected in
audit and replaced by §3. The next step is explicit calculation
of the automorphic inverse (e.g. theta data or actual Prym image
factors) and concrete field-of-definition comparison, not claiming
that the grid already enumerates known six-line coordinates.

The finite-dimensional section ansatz alone does not prove a
finite enumeration of inverse maps: topological Hardt stratification
would still require effective identification of the correct monodromy
and marked-family extensions. We specifically do not claim that
argument. Matsumoto–Terasoma §2.5 already gives finite quadratic
reconstruction of normalized line coordinates from the ten theta
products; evaluating these on the known quaternionic period
matrix and recovering algebraic values with certification is a
particularly direct route. It is classical prior work, not a
new formula by the project.
