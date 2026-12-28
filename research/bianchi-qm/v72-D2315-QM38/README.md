# Four exact discriminant-38 QM surfaces over Q(sqrt(−2315))

These are frozen status −1 labels 2.0.2315.1-9.1-a,b and 9.3-a,b,
upstream metadata −38. We construct Jacobians with all quaternionic
endomorphisms defined over K, verify their good local charts, and prove
their exact equality with the labelled automorphic compatible systems.
No rational-list completeness, conjectural modularity, or p=2 ramified
local-global preprint is used. We make no claim of genuine non-base
change or worldwide-first priority.

## 1. Full Shimura point, reconstruction and quaternionic endomorphisms

Let w²=−2315, K=Q(w), a=(1+w)/2. Guo–Yang,
*Equations of hyperelliptic Shimura curves* (arXiv:1510.06193),
Appendix A Table5 gives the full X38 equation

    y²=−16x⁶−59x⁴−82x²−19,

with w38(x,y)=(x,−y). Their Table11 gives x(CM−19)=0,
x(CM−4)=∞, x(CM−11)=±1, identifying the Lin–Yang Table6
normalized coordinate j=x on X38/w38, up to the chosen sign
of the CM−11 point. The actual full K-point (x,y)=(−2,w)
maps to j=−2. Their canonical model is the reciprocal coordinate
of an alternative González–Rotger presentation. Lin–Yang
*Quaternionic loci in Siegel's modular threefold*
(arXiv:1807.00466), Appendix A [12,4,13], W=2 and Appendix B
X_38^1 give the precise principally polarized component.

The exact Mestre normalized conic/cubic formulas of v65
reconstruct this point. If H is a primitive integral multiple
of the Mestre conic L, the verified rational matrix P satisfies
Pᵗ H P = s diag(1,38,6945), s=det(H)/(114*2315).
The reference K-point is q=(2315,−13w,37).
The rational pencil construction, nonzero discriminant
and exact primitive sextic coefficients are replayed; increasing
degree coefficient pairs (constant,w coefficient) are

[[-17929294604135505920,1629267007675034624],[-112365451894919116800,-1044467490194299392],[33369545297424232320,-1129602707583709632],[11963587398884113280,135842340138449464],[-257903209940818980,31509253250879664],[-90428286069413040,474808517014962],[-1295960650310855,-39075644570872]]

For 9.1-a and 9.1-b respectively use y²=δF(x) where

    δ_a=−193040040473826a−6051580022282907,
    δ_b=−13281643578a−219503323851.

For 9.3-a and 9.3-b use the conjugate equations w→−w,
a→1−a. The independent BigInt transvectant script verifies
all three absolute Igusa invariants directly from Lin–Yang's
formula for this component, with nonzero I2, I10 and covariant
determinant. The bounded Shimura-point search, trace-square
sampling and S-squareclass twist fit were discovery methods only.
The proof below verifies the actual labelled eigensystems.

The geometry has actual full K-defined QM, not only geometric
QM. First, the maximal order in division B38 embeds geometrically
because these precise Igusa invariants are on its indicated Shimura
locus. The good Jacobian reduction at split7 (absolute rank-two
trace2) and smooth good split13 (absolute trace4) are ordinary. Their distinct
ordinary Frobenius fields Q(sqrt(−6)) and Q(i) imply
End⁰(A_barK)=B38: a larger algebra has dimension a higher multiple
of4 as a left B38-vector space, injects into both M₂ of these
quadratic fields (each dimension8), and equality would force
incompatible centers. Thus non-CM. Both primes2 and19 are inert in K; the quaternion algebra B38 therefore splits over K.
Apply Jordan, as stated in Rotger–de Vera-Piquero §2.3 Thm2.13,
DOI 10.4153/CJM-2013-020-3, to the actual full X38 K-point, to get
a K-defined QM pair with a maximal-order embedding into End_K.

The geometric compatible principal polarization of the Lin–Yang
locus has Rosati b→μ⁻¹ bar(b)μ, μ²=−38. It descends as a morphism:
for a K-polarization λ0, λ0⁻¹λ lies in the full K-defined end algebra.
The polarized automorphism group is ±1. A finite-order Rosati-unit
of reduced norm+1 commutes μ and so is a root of unity in Q(sqrt(−38)).
A real matrix of determinant−1 and finite order has square1; in a
division algebra this forces ±1, a contradiction to determinant−1.
Consequently our K-model Jacobian (same geometric pp surface)
differs from that pp pair by a quadratic twist, preserving the
full K-defined quaternion algebra. Morita applied to the compatible
positive Rosati and alternating polarized Tate pairing gives the
rank-two representation with cyclotomic determinant and rank-four
Tate polynomials its square. Faltings and End⁰=B38 imply absolute
irreducibility after every finite field extension.

## 2. Good odd local charts and all signed trace data

The exact untwisted discriminant norm is
2^92·3^60·5^34·7^24·37^60·191^60·463^10. Both multipliers
introduce no extra prime support. At every auxiliary odd place
outside the actual bad split3, the following charts verify good
reduction of the Jacobian.

* At good split3 (HNF b=2), divide y by π^29; smooth sextic.
* At ramified5, the two disjoint triples have centers4 and a+5;
  x=center+π²X, divide y by π⁴. Both normalized cubics are
  separable and their identical rank-two traces are 0.
* At split7 HNF b=5, triple centers5 and3; at HNF b=1,
  centers5 and1. Use x=center+πX, divide y by π². Both
  normalized cubics are separable, with equal elliptic trace
  +2 for the first multiplier (twist signs verified independently).
* At split37 HNF b=20, x=31+πX, and HNF b=16, x=6+πX;
  in both divide y by π³. Smooth normalized sextics.
* At inert191, x=145a+108+191X, divide y by 191³; smooth sextic
  over F_(191²). At ramified463 divide y by π; smooth sextic.

The code checks each coefficient valuation and each smooth
polynomial. For the double triple charts it checks separate
centers and integral depths, and Hensel gives all roots in
these disjoint discs over an unramified extension. The standard
odd-residue cluster semistability criterion (Dokchitser–
Dokchitser–Maistret–Morgan, arXiv:1808.08580, Thm1.8) yields
stable compact type, from integral principal depths and the
even ν in the square chart normalizations; the Jacobian has
good reduction there. The equal elliptic component polynomials
are directly checked. At all other good odd places the original
sextic is smooth. Each of the four labels has 24 good odd
stored signed traces and 15 added signed traces verified;
the dyadic conductor is derived after global comparison.

## 3. Two-prime principal rank, true Hecke probes, and exact conjugate transport

At the original level9.1, compute relative Bianchi homology and
actual principal operator actions with trivial central character.
Its dimension is160, cuspidal dimension107, denominators1; the
successive projected necessary equations for χ(5.1)=1 and
T(P3b²)χ(59.1)=−2 reduce 160→80→1 at both test primes
1000003 and1000033. The actual nonzero-trace genus span is 2/2.
The integral dual saturation and independently verified exact
matrix minors/kernels establish the unique characteristic-zero
principal eigenline, and its nonzero reduction at each test prime.
The a,b labels satisfy all the same imposed principal equations:
all actual stored good traces on square ideal classes are equal
and all trace squares on nonsquare classes are equal, checked
in model.gp.

Each added genuine target coefficient is computed by the same
rank-one modular-symbol procedure as v65: for a square-class
prime P, T(P) or T(P)χ(A) gives a_P. For nonsquare class find
same-genus known good Q with a_Q≠0 and P≠Q, and the principal
coprime mixed operator T(PQ) (possibly corrected by χ(A))
gives a_P a_Q. The scalar is lifted uniquely as a signed
integer by Hasse's bound; divide by each label's actual known
a_Q. Both modulus computations check the same added scalars.

The exact 15-prime augmentation used at level9.1, by (norm,HNF b),
is (121,0),(131,24),(137,19),(193,0),(229,38),(257,94),
(257,162),(271,71),(359,51),(359,307),(361,0),(389,72),
(389,316),(409,89),(439,77). A preliminary noncubic plan
included the costly mixed prime307. A purely field-arithmetic
rank re-planning, independent of curve prediction, replaced it
by the cheaper square-class prime439 and established the same
full rank63. This is documented in probe-plan.gp and its log.

No redundant independent full Hecke extraction at the conjugate
level is needed. The exact ideal conjugation permutation identifies
ALL 26/26 actual stored rows at level9.3-a,b with their respective
a,b conjugates from 9.1. Conjugating the actual level9.3
eigenforms back to level9.1 by the exact field automorphism
identifies the integral relative homology and principal Hecke
operators; their known eigenvalues satisfy every imposed
principal equation, so they share the unique original principal
line. They have the same full principal eigensystem. By
Cremona–Thalagoda–Yasaki, arXiv:2502.00141v2 Theorem3.1
(and Cremona arXiv:2601.17524 Theorem4.1), full eigensystems
with the same principal restriction differ by an unramified
class group character. Equal trivial central characters force
the character quadratic, and equality of the nonzero actually
known trace values spanning the genus group (2/2) forces it
trivial. Therefore the actual 9.3-a,b forms are the conjugates
of their respective actual 9.1 forms. This is NOT a conclusion
from finite trace matching alone. The additional true Hecke
values transport exactly along the verified conjugate-prime
permutation, with corresponding conjugated Q factors; every
one matches the conjugate geometric curve. The resulting direct
residual field and Livné checks are also replayed on all four
labels.

## 4. Unconditional global comparison

We use the actual two-dimensional 2-adic representation of each
weight-two rational Bianchi system with trivial central character,
unramified outside 2 and its level, trace a_P and determinant
N(P) at good odd primes. For a rational-trace degree-two
representation, its irreducible Q2 trace algebra is either split
or quaternion division (trace pairing); in the first case its
residual image lies in GL₂(F₂)=S3. In the division case a compact
group in the division algebra preserves a maximal order, and
the semisimplified residual trace character factors through its
residue field F4×, cyclic order3. In the reducible case the
characters either have repeated rational eigenvalues or lie in a
common degree≤2 extension, as follows by solving for each
character from tr(h),tr(gh) with g having distinct eigenvalues.
Reduction therefore gives the same alternatives for odd trace:
nontrivial C3 in residue F4× or a 3-cycle in GL2(F2).
This applies also to the characteristic-zero QM constituent,
without any elliptic-realization assumption.

For all four labels, the 24 stored good odd traces give
15 odd values. A possible S3 quadratic sign character would
vanish on all of these odd-trace Frobenii; the complete
K(S,2) basis obtained from certified class arithmetic has zero
annihilator. Thus the residual trace field must be a cyclic cubic
L/K. Cubic ray characters at the permitted support are enumerated
exactly (at residue3 conductor exponent ≤floor(3e/2)+1 by local
unit cubes; at residue2 any cubic ramification is tame).
Every good odd Hecke parity imposes either trivial or nontrivial
value in this ray group. There is a unique candidate line.
The code preserves the exact BNR group object from which the
character coordinates were computed, since rebuilding a ray class
group may change its generator basis. It independently checks that
the generated field has exactly three automorphisms fixing K,
relative discriminant norm16, and the correct *split versus inert
parity at every actual stored good odd prime*.
Here the exact residual field is
L: x⁶+88x⁴+1936x²+37040=0, disc=−16·2315³.
The certified class group is C18×C6×C2. There is one totally ramified relative prime over inert2 and one inert relative prime over the designated bad3. L(S,2) has dimension7, obtained from unit and S-unit generators and the remaining even class relations.
Every stored and added test prime is explicitly lifted to all
prime ideals of L above it, with actual residue degree1 or3.
Restrict both 2-adic systems to G_L: residual traces are identically
even, determinant equal and all Frobenius traces at these primes
agree by the actual comparisons. At relative degree3 convert a to
a³−3qa; determinant becomes q³. The vectors of quadratic evaluations
of an exact S-squareclass basis have monomials of degrees1,2,3
forming a matrix of rank 26 on the stored probes, and rank63/63
after the true additional Hecke probes, separately for each label.
This is the full noncubic hypothesis in Livné's theorem (not a
weakened statistical criterion). It proves equality of semisimple
restrictions. Strong absolute irreducibility of the geometric
side on G_L gives Clifford descent; a difference character on
Gal(L/K)=C3 with equal determinant is trivial.

Compatibility and Chebotarev now also identify the odd-coefficient
Tate representations. Division QM forces potentially good
reduction (a semistable toric part of rank≤2 cannot carry B38 on its
rational character lattice). At any finite place choose a different
odd coefficient prime for ordinary local-global compatibility.
Even semisimplified compatibility suffices to establish the exact
conductor: geometric WD monodromy is zero, and after potential good
reduction its Frobenius is pure weight1. Any hidden Steinberg
monodromy would give eigenvalue ratio q or q⁻¹, impossible.
Thus the exact rank-two conductor is the stated level9.1 or9.3,
with rank-four conductor its square. In particular its good
dyadic trace follows from the established global equality.
The proof does not depend on any recent unverified p-adic LGC
preprint.

## 5. Reproduction

Python3, NumPy, Node.js BigInt, PARI/GP and the public bianchi-progs/
eclib versions 20261210 (FLINT3.6, NTL, GMP, MPFR). First restore
the exact public source rows with restore-source.py, using optional
--blob-dir for independently retrieved SHA-pinned bytes. Do not
publish generated source-data.gp or rank inputs; upstream licence
was not established.

Run gp -q -f -s 1000000000 for mestre.gp, model.gp, livne.gp and
node verify-invariants.js. Generate rank.in from input.gp. Compile the C++ source
like v59/v64 using public bianchi-progs object files and libraries
(SCALAR_OPTION=2 long; arbitrary precision INT field/ideal
arithmetic independent), and execute from its code/ folder.
Run verify-restricted.py on each of the two generated .rows files;
the compact rank certificates preserve the exact minor ranks and
matrix/kernel file digests. The numerical outputs can be regenerated
without relying on an external form-dimension catalogue.
