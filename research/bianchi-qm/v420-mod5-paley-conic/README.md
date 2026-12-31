# Explicit source-only reconstruction of the two level-5 conics and actual elliptic references

The existence of an elliptic curve realizing a cyclotomic-determinant
two-dimensional mod-5 Galois representation is **classical**:
[Shepherd–Barron and Taylor, Mod 2 and mod 5 icosahedral representations,
JAMS 10 (1997), Lemma 1.1](https://virtualmath1.stanford.edu/~rltaylor/klein.pdf)
proves the twisted level-5 modular curve is rational. The purpose here is
a concrete arithmetic implementation through a degree-12 residual field:
construct both oriented twists by a trace form, recover their j-map
from ordinary binary covariants, and then resolve the remaining quadratic
scalar twist directly by signed source Hecke traces. No existing elliptic
reference is required as an input. The Klein/icosahedral invariant theory
and the underlying genus-zero existence theorem are classical; no
worldwide priority claim is made for this specialization.

## 1. The signed six-line representation and its Paley operator

Let K be a number field and r:G_K→GL2(F5) a continuous representation
of full image with det r equal to the mod-5 cyclotomic character. Write
V=F5² with a chosen determinant pairing, and chi for the quadratic
character of F5^*, extended by chi(0)=0. On the six-dimensional space W of
functions on nonzero vectors satisfying f(av)=chi(a)f(v), choose one
representative v_i for each of the six lines. Define
```
q(f)=sum_i f(v_i)^2,
T_ij=chi(det(v_i,v_j)).
```
These are independent of the representative choices in the signed sense.
The bilinear form is nondegenerate. T is symmetric because chi(-1)=1,
T²=5I, and tr T=0. For the diagonal of T², each of the five distinct
lines contributes 1. For off-diagonal entries take the two basis vectors
by an invertible change of coordinates; summing chi(xy) over lines gives
zero. For g∈GL2(F5), acting by pullback f(v)→f(g^-1 v), its signed
permutation matrix U_g preserves q and satisfies
```
U_g T U_g^-1 = chi(det g) T.
```
The exact all-480-element verification is included in group.py.

Over a splitting field containing sqrt(5), T has two three-dimensional
eigenspaces for ±sqrt(5), with nondegenerate restricted q since T is
self-adjoint. The normalized S=T/sqrt(5) is invariant for the semilinear
action of G_K on the signed function space: the arithmetic character of
sqrt(5) is chi(det r). Thus both eigenspaces descend to three-dimensional
K-vector spaces W_±, with nondegenerate ternary forms q_±. Let C_± be the
smooth null conics q_±=0.

## 2. These are the two oriented level-5 modular twists

Over an algebraic closure, PSL2(F5)=A5 acts faithfully on each conic.
Indeed the upper unipotent's trace on the two three-dimensional spaces is
(1±sqrt(5))/2, verified directly as the trace of the two projectors times
its signed matrix (group.py). Both A5 representations are nontrivial and
faithful by simplicity, and their projective conic automorphism actions
are faithful as well (a scalar orthogonal element in dimension three is
±I and no nontrivial central quotient occurs). These are the two
inequivalent geometric icosahedral actions, corresponding to the two
A5 embeddings in PGL2 up to labeled inner conjugation: the finite
subgroup classification of PGL2 in characteristic zero gives one
unlabeled A5 subgroup, and Aut(A5)=S5 has outer quotient of order two.
The differing order-five traces distinguish the two labeled actions.
Equivalently their tangent characters at an order-five fixed point
are the two cyclotomic pairs ±1 and ±2 in Z/5.

The ordinary geometric connected full-level modular curve X(5) is P¹
with faithful deck A5, and changing the Weil-pairing identification by
a nonsquare reverses its labeled action by the outer automorphism. Hence
each C_± is geometrically equivariantly isomorphic to one of the two
oriented X_r(5) twists. This equivariant identification descends over K:
on moduli points representing a symplectic identification of the fixed
residual plane with E[5], arithmetic conjugation of its deck action is
conjugation by r(g). The same equality holds for the semilinear signed
function construction. Thus the Galois conjugates of an equivariant
isomorphism are equivariant for the same labeled action. Its uniqueness
follows because the centralizer of faithful A5 in PGL2 over an algebraic
closure is trivial (a centralizing nonidentity transformation would have
to have the fixed pairs of two distinct order-five groups). If the
standard cusp-labeling uses det(r)^-1 r rather than r, it differs here
only by a scalar in the signed action, with no effect on the conic.
The two signs can be assigned to a prescribed Weil pairing by the
order-five tangent character; if not assigned, the unordered pair of
oriented twists is sufficient to find a reference for either compatible
choice. The control below calibrates orientation independently.

In particular both conics are K-rational by the cited classical
Shepherd–Barron–Taylor theorem. There is no semistability assumption
needed for pure mod-5 existence. Stronger local exact-trace interpolation
still uses the separate local hypotheses of bianchi-global-mod5-occurrence.

## 3. Construction from a degree-12 field, not a division splitting field

Let F/K be the degree-12 field of the stabilizer of a nonzero vector
class ±v under r. Its unique nontrivial K-automorphism iota corresponds
to doubling the vector label; the normalizer of its stabilizer is the
line stabilizer, with quotient of order two. Then
```
W = {f in F : iota(f)=-f},
q(f)=Tr_{F/K}(f²)/2.
```
After geometric embeddings this is exactly the signed function space and
trace form of §1. It uses only the degree-12 field and its automorphism.

The ordered pair of ±vector labels decomposes into the two proportional
orbits (second label ±v and ±2v) and the single independent-pair orbit.
Thus F⊗_K F over the first F factors F×F×M with [M:F]=10. The independent
pair stabilizer has determinant square, so sqrt(5) belongs to M. Over
F(sqrt(5)) the two quintic factors distinguish the determinant-pairing
square classes. Choose either quintic first. If P(Y) is a primitive
degree-12 polynomial for F/K, its factorization over E=F(sqrt(5)) has
degrees 1,1,5,5. For f∈W written as a polynomial in the F generator set
```
S(f) = [ Tr_{E[Y]/Q_plus/E}(f(Y))
         - Tr_{E[Y]/Q_minus/E}(f(Y)) ] / (2 sqrt(5)).
```
Conjugation of sqrt(5) swaps the two quintics, so this trace expression
lies in F. In the geometric permutation basis it is precisely the
Paley normalized operator: the coefficient on any independent ordered
pair is chi(det(v,w))/sqrt(5), up to the one global sign from factor
order. The factor 2 compensates the two ±vector classes per line,
whose function values and chi signs both change under doubling.
Proportional pairs contribute zero. Thus S maps W to W, has eigenvalues
±1 each with multiplicity three, is self-adjoint, and its eigenspace
trace Gram matrices give the two desired conics. The arithmetic only
requires a degree-24 extension over K, not the full degree-480
5-division field or even the degree-120 projective splitting field.

One may construct F from just the projective representation and its
known cyclotomic determinant: the natural map
```
GL2(F5)/{±I} ≅ { (g,d) in PGL2(F5)×F5^* : sign(g)=chi(d) }
```
is an isomorphism by kernel and order. Consequently the projective
representation together with determinant determines the ±vector action.
More explicitly, over the degree-six line-stabilizer field the ratio
alpha=a/d of the two projective Borel characters is defined. The
quadratic character of its vector-class extension is a²=alpha·det(r)
in F5^{*2}={±1}; this is the desired degree-two extension over the
line field. The control takes the resulting F as the residual-field
input, rather than reconstructing all residual data from traces alone.

## 4. j-map from the cusp norm and binary Hessian, again without a splitting field

For each of the six line labels, the projection e_v→W_± of the
corresponding signed coordinate vector has q-norm 1/2 (the diagonal
of T is zero). It is fixed by the associated order-five unipotent
group, and spans that group's nonisotropic fixed axis. The orthogonal
hyperplane f(v)=0 intersects the null conic at its two nontrivial
eigenlines, both isotropic. These are the two order-five fixed points.
There are six such groups, their two fixed points are all distinct
(point stabilizers of a finite subgroup of PGL2 in characteristic zero
are cyclic), and these twelve points are precisely the X(5) cusps.

Find any K-isotropic point and parametrize the conic by a basepoint-free
quadratic homogeneous parametrization. For example if P is isotropic
and D is a variable vector in a two-dimensional complement to P, use
q(D)P−2B(P,D)D; nondegeneracy gives no base point. In the resulting
element f(lambda,mu) of W⊗K K[lambda,mu], its degree-24 norm is the
square of the product of the six signed coordinate linear functions
(on the conic they are quadratics), because each vector class and
its double have opposite function values:
```
Norm_{F/K}(f(lambda,mu)) = product_{six lines} f(v)^2.
```
Thus squarefree extraction of that norm gives, up to nonzero constant,
the degree-twelve binary form D whose simple zeros are the cusp divisor.
There is no rational cusp in the full-image case, so an arbitrary
rational affine parameter has infinity outside the cusp divisor.

The raw binary Hessian H=det(second derivatives of D) has degree 20,
nonzero (at a simple root of D the mixed derivative is nonzero).
Its divisor is A5 invariant, and the only possible invariant divisor
of degree 20 is the orbit of the twenty order-three fixed points.
Indeed the exceptional geometric orbit sizes of the icosahedral action
are 12,20,30 and generic size 60. The Jacobian binary form
J=D_lambda H_mu−D_mu H_lambda has degree 30 and is nonzero because
H³/D⁵ is a nonconstant rational function. Its divisor similarly is the
order-two orbit of size 30. These three divisors are disjoint. The
quotient function H³/D⁵ has degree 60 and is A5-invariant: its divisor
is invariant, so each translate differs by a constant, and the resulting
character is trivial because A5 is perfect. Its branch
values are 0, infinity, and the same nonzero finite value k at the
order-two orbit. Hence the homogeneous identity
```
H³ = k D⁵ + l J²,      k,l nonzero,
j = 1728 H³/(k D⁵)
```
holds. It is enough to compute k,l by exact two-column linear algebra on
coefficients and verify the identity, as in the control. The invariant
quotient has the standard ramification of X(5)→X(1), and normalization
of the three branch values uniquely identifies it with the modular
j-map. This avoids explicitly labeling order-three axes or constructing
their splitting fields.

## 5. Recover the remaining scalar character by signed Hecke mod5

Choose a non-special K-point parameter (j≠0,1728). Its modular
projective representation is the prescribed one. A standard elliptic
short model E_j with that j-invariant has an isomorphic projective
mod-5 representation; fixing the corresponding projective
identification, its linear representation therefore differs from r by
a scalar continuous character chi0. Both determinants are cyclotomic,
so chi0²=1. Thus a single quadratic twist gives actual linear
congruence. Its paired orientation is the chosen conic component, since
all the geometric identifications there are symplectic relative to the
corresponding pairing; a scalar quadratic twist does not change the
multiplier of the chosen mod-5 identification.

To compute chi0, put S over all bad primes of E_j, residual ramification
support of r, and 2,5. This character belongs to finite K(S,2).
Use a complete basis by ordinary S-unit/S-class computation. At each
good prime outside S with source trace nonzero mod5, the ratio of the
source signed trace to E_j's trace in F5 is exactly ±1 and is the
quadratic residue symbol of chi0. This gives a finite linear equation.
The equations separate all candidate characters: by Chebotarev a
difference character trivial at all such Frobenius is trivial on all
g with tr r(g)≠0; in particular on ker r, since the identity has trace 2.
Thus it factors through GL2(F5), whose only nontrivial quadratic
character is Legendre(det). That character is nontrivial on diag(1,2),
which has trace 3, a contradiction. Consequently a full-rank system
occurs for some finite good trace set and uniquely recovers the actual
quadratic twist. A finite initial list must achieve the full proved
basis rank, rather than merely give a candidate.

Over an imaginary quadratic field and with full residual image, every
reference so constructed is actually modular by Caraiani–Newton
[Theorem 7.1(1)](https://arxiv.org/abs/2301.10509), which only requires
irreducible mod-5 action. Genuineness can be checked independently by
unequal trace squares at a pair of conjugate good primes. This is not
a guarantee that a chosen finite-depth realization equals the target's
full compatible system.

## 6. Exact blinded control over K=Q(w), w²−w+1=0

Inputs to the inverse stages are only the compact absolute-degree-24
field polynomial and embedding of w in d3-field-input.gp (no original
torsion x-coordinate or curve), the involution z→−z, and 412 signed
residual Hecke rows with the target conductor norm 73 in d3-source.gp.
The latter is generated by a separate source control
(d3-make-source.gp); it is never read as an elliptic equation by the
inverse. This is a genuine non-base-change Bianchi control of full
mod-5 image (as proved in the companion bianchi-mod25-hecke-D3 note),
not a claim of a missing unknown form.

d3-field.gp recovers the relative polynomial
```
P=x^12+10x^10+35x^8+60x^6+55x^4+(-9w+27)x²+5.
```
It factors over F(sqrt(5)), absolute degree 48, as 1,1,5,5. Exact
trace computation gives a 6×6 involution on the odd-power basis
z,z³,...,z^11; S²=I and self-adjointness for Tr(f²)/2 are checked.
Both exact eigenspaces have dimension three. d3-reduce.gp uses the
maximal-order lattice and Minkowski LLL to choose shorter bases.
The exact reconstructed Gram matrices are
```
G1 =
 [[5(w−1)/8, -15/4, 5(w−1)/4],
  [-15/4, -5/2, 5w/4+5/2],
  [5(w−1)/4, 5w/4+5/2, 5(w−1)/2]],
G2 =
 [[-5/2, 0, 5w/4],
  [0, 45w/8−5/8, 0],
  [5w/4, 0, 5w]].
```
The first has explicit isotropic point (-2,0,1), the second
(-3,-2,3−2w); both tested exactly. The reduced bases and matrices
are saved (LLL is only used to make coefficients small, not to
certify anything by approximation). d3-jmap.gp parametrizes them,
computes the cusp norm and its monic degree-12 square root D, the raw
Hessian degree 20, Jacobian degree 30, disjointness of all three
divisors, and the exact Klein identities with l=−121/400 in both cases.
The constant k is computed by coefficient comparison, not inferred
from the known reference j. See d3-jmap-data.gp for each complete
binary polynomial and normalized j-map.

The blind reference script considers both j-maps at the 65 distinct
parameters (a+bw)/c with |a|,|b|≤2 and 1≤c≤3, discarding special
j. It sorts the values by the **exact** rational relative height
H(j)^2=max(N numerator ideal,N denominator ideal), which is
max(1,|j|²)N denominator ideal for this imaginary quadratic field.
It then uses the two smallest values (distinct), with no target
equation or target j supplied. The computed candidates are:

1. Conic 2, t=w, j=(9927w+20960)/73.
   The standard j-curve has conductor norm 476449215126913.
   Its complete quadratic-twist basis (base class number one
   independently certified) has dimension 13. The first full
   rank is at p=127 after 18 tests and all 319 tests pass.
   The recovered twist is represented by 1845w−881, and its
   exact minimal model is
   ```
   [1+w,1,1,0,0], conductor norm 73.
   ```
   This **recovers the original target elliptic curve** from the
   residual-field and signed-residual Hecke inputs.

2. Conic 2, t=(1−w)/2,
   j=(66812215990887w−164658429165798)/10731616339.
   The standard j-curve's norm conductor is 9122821319655721303147611.
   Its complete quadratic class basis has dimension 12, first full
   rank at p=67 after 12 tests, all 322 pass. The twist class is
   −90668w−173171. Its exact minimal curve is
   ```
   [w,2,1+w,25w−18,−35w−3], conductor norm 3139 = 43*73.
   ```
   It has the prescribed *actual linear* mod-5 Galois action by the
   conic + scalar-recovery proof. It is non-CM by full projective
   image and modular by Caraiani–Newton; at the two primes above 7
   its traces are 2 and 1, proving genuine non-base-change.
   It is not isogenous to the first curve (different conductor).
   This is a distinct mathematical reference for the next-level
   inversion, not a worldwide discovery claim for that curve.

All base K prime ideal generators used in the scalar-sign basis
are checked by exact principal-ideal equality, and units/class
completeness follows from certified class number one and mu6.
All held-out signed traces are checked again on the resulting
quadratic twists.

The posthoc-only d3-posthoc.gp reads the old control equation and
its historical 5-division x-coordinate. It independently checks
the original minimal model, both j-map inverse equations at the
known target j (no K-root in orientation 1; exactly t=w in
orientation 2), the equality of actual torsion doubling with
z→−z, and the distinct second curve's 5-division factorization
over the original residual field: degrees [1,1,10], with exact
linear-root substitution. This both calibrates the pairing choice
and confirms the abstract residual field calculation. It does
not supply any input to the forward inverse.

The source-only method constructs actual elliptic models at the first
finite level and supplies a practical previously missing reference
stage for the Hecke-only mod-25 track. It does not prove that an
arbitrary compatible system occurs at all higher levels.

## Replay

From common workspace root: bash bianchi-mod5-paley-conic/run.sh.
The supplied compact residual field and target trace packet are the
only inverse inputs; the wrapper regenerates the latter from the
separate control equation for reproducibility. The posthoc checks use
the published companion D3 control data. All proof stages require
explicit PASS markers and reject GP error output.
