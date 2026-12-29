# v116 — Actual QM half-spin abelian surfaces over the prescribed sextic field

30 December 2026. Independent native GPT-6.2 Astra Ultra derivation
and root audit. This develops v112–v115 using a published
algebraic Kuga–Satake theorem and Faltings. The outcome is an
**existence and descent theorem for two genuine abelian surfaces
over F**, the prescribed sextic field, whose 3-adic half-spin
realizations are the actual source lifts of the explicit K3.
This is geometric occurrence for the constructed K3, not yet
identification of these abelian surfaces with the previously
known v36 Bianchi target. No equations of the two newly proved
to exist surfaces are obtained here.

Notation: F0=Q(b), b³+172b−516=0, K=Q(sqrt(−19)), F=F0 K,
X the explicit −43-twisted double-six-line K3 of v112, B=(-1,3)_Q.
Its geometric rank18 Néron–Severi lattice and rank4 transcendental
form have been determined (v112/v102). Its normalized T(1)
over F has exact half-spin lifts R1,R2 over B3 with determinant
cyclotomic and specified C8 residues, by v115. These are
actual 3-adic rank-two representations after splitting B3;
c-conjugation exchanges them. At any good F-place the squares
of their traces are exactly the two integer squares in v114,
by the adjoint formula of §2 there. Thus each reduced trace
is an integer, although the two labels need not be known
from point counts.

## 1. Potential half-spin abelian surfaces, with named geometric input

We use Salvatore Floccari, *K3 surfaces associated with varieties
of generalized Kummer type*, Geometry & Topology 30 (2026),
1129–1154, [arXiv:2501.02315](https://arxiv.org/abs/2501.02315),
Theorem 5.11 and Remark 3.4. This theorem applies to a
projective K3 whose rational transcendental quadratic space V
embeds in U³⊕<-m>, m a positive integer, and proves the
algebraicity of the Kuga–Satake map. Remark 3.4 permits use
of the small KS' from the transcendental space.

Our V has signature (2,2), and V⊕(−V) is the hyperbolic
eight-dimensional rational space U⁴. Choose a positive
vector in −V, scaled to have positive integer square m.
Its orthogonal complement in U⁴ is isometric to U³⊕<-m>
over Q by Witt's theorem, and contains V. Thus the precise
published hypothesis is satisfied, as already used in v97/v99.

The classical rational even Clifford algebra is B×B. The
small Kuga–Satake H¹, the regular even Clifford module,
splits by two central right-idempotents into dimension-four
polarized weight-one rational Hodge structures, each with
right action of B. These are two complex abelian surfaces
Y1,Y2 up to isogeny, since the projectors/right multiplication
are Hodge endomorphisms on H¹ and hence algebraic. The signed
normalization of the Clifford embedding
    v -> (x -> v x v0)
for fixed nonisotropic v0 yields the B-linear off-diagonal
Hom block (interchanging the central summands, with right
actions identified using conjugation by v0). It is a
rank-four isomorphism of Hodge structures on that block.
Under the equal-norm pair group this is the standard
left-right action on B. Floccari's algebraic correspondence
makes this a geometric map, not an arbitrary Hodge similarity.

Spread Y1,Y2, their polarizations, right B actions and
idempotents, and the algebraic correspondence over a smooth
connected finite-type base over Qbar with X fixed. Specialize
at a Qbar point in a locus where the abelian schemes and cycles
are defined; cohomological linear identities and ranks
are preserved by parallel transport. Thus after a finite
extension M/F the surfaces and data are defined over M,
and the rank-four B-linear Hom identification holds in
l-adic cohomology (in particular at l=3).

After splitting B3, the two Tate modules of dimension4
are respective rank-two constituents S_i repeated twice.
Their determinants are cyclotomic up to quadratic characters
from the polarization (the fourth-dimensional determinant
is chi²). Enlarge M to kill these characters. The
off-diagonal Hom correspondence identifies their two
projective factors with the source R_i, up to ordering
and dual convention (the determinant convention fixes the
covariant Tate version). Equal determinant makes the
remaining discrepancy quadratic and another finite
extension kills it. Consequently
    V_3(Y_i)|G_M ≅ (R_i|G_M)^{⊕2}
after splitting coefficients, with the full right B-action.
This potential statement uses published algebraic KS, not
any unverified comparison or synthetic-cohomology conjecture.

## 2. Certifying no CM and geometric nonisogeny, without labels

Use three exact full local factors already certified:
       p        t       e2         unordered trace squares
       101      121     4040       121,121
       137     −256     32606      256,256
       199      −40    −56118       16,100
The first is forced by v114's Hasse-bounded factorization
and the others are counted directly in v112.
See frobenius_controls.py/log for exact quadratic and
squareclass calculations. All three rational primes split
in K and have degree-one places in F0, giving q=p in F.

Neither potential abelian surface Y_i can be geometrically
nonsimple except the CM case E²: a product of nonisogenous
elliptic curves has commutative endomorphism algebra, and
E² for non-CM E has split M2(Q), which cannot contain the
dimension-four division algebra B. A simple CM abelian
surface also has commutative endomorphism algebra. To rule
out the remaining CM E² case, at 101 and137 both possible
spin traces are nonzero modulo p, so the Frobenius roots
are ordinary with respective quadratic fields
    Q(sqrt(121−4·101)) = Q(sqrt(−283)),
    Q(sqrt(256−4·137)) = Q(sqrt(−73)).
At these good F primes the representations are unramified;
after the finite potential extension Y_i has good reduction
by Néron–Ogg–Shafarevich. Ordinary roots retain their
imaginary quadratic field under every positive integer
power (the ratio of the two roots is not a root of unity,
as is seen from the differing p-adic valuations).
An ordinary CM elliptic reduction has the fixed CM field
as its rational geometric endomorphism algebra. The two
different fields rule out CM of either half-spin surface.

Therefore Y_i are geometrically simple with End_geom^0=B
(B already has dimension4 and a division endomorphism
algebra of an abelian surface acts on its dimension-four
H¹, so no enlargement is possible). Faltings gives strong
absolute irreducibility of the rank-two constituents under
every finite extension: their repeated-two commutant after
scalar extension is M2, coming just from full B.

Moreover Y1,Y2 are not geometrically isogenous. Otherwise
the two strongly irreducible rank-two reps become
isomorphic over a finite normal extension. Schur's lemma
then makes their difference on G_F a scalar character;
equal determinants force a quadratic twist. The distinct
squared traces 16 and100 at 199 contradict this.

## 3. Descent to the exact field F, without constructing cocycles

We give the general rational-trace argument used here.
Let M/F be finite, Y/M an abelian variety with
V_l(Y) ≅ (r|G_M)^{⊕2} after coefficient splitting, where
r is an actual strongly absolutely irreducible rank-two
l-adic representation of G_F with rational Frobenius
traces at all but finitely many primes. Consider
D=Res_(M/F) Y. Its Tate module is induced. Frobenius
reciprocity gives exactly multiplicity two of r:
    Hom_G_F(r,Ind_G_M^G_F(r|G_M^⊕2))
    ≅ Hom_G_M(r|G_M,r|G_M^⊕2)
has dimension2. Faltings supplies semisimplicity and
identifies its commutant with End_F^0(D) ⊗ Q_l after
base change of scalars.

In the center choose e, the projector onto this single
r-isotypic summand. It is defined over Q_l: its coefficient
Galois orbit fixes r since its trace is in Q_l on all
Galois elements (by Chebotarev density and the rational
good Frobenius traces), and r is absolutely irreducible.
We show that e is in fact rational in Z(End_F^0 D).

Take any rational basis f_j of this center. For every
good F-prime, Tr(f_j Frob_v) is rational. To see this
without a preexisting labelled compatible system, clear
denominators in f_j, reduce it over the finite field, and
compose with Frobenius (or its rational inverse in the
opposite convention). For any integral abelian
endomorphism alpha, det(n I−V_l(alpha)) agrees with
deg(n−alpha) for all sufficiently large integers n by
the cohomological degree formula, so its characteristic
coefficients are rational by interpolation. This applies
to the composed rational endomorphism after scaling.

The functions of v given by these central traces are
linearly independent over Q_l (and after scalar extension):
the central elements act by scalar on distinct irreducible
constituents, with their positive multiplicities;
linear independence of irreducible characters and
Chebotarev density give injectivity. Thus finitely many
good primes make the rational trace matrix invertible.
For e the right-hand side is twice the rational trace of
r, also rational. Solving the linear system expresses e
with rational coefficients in the chosen center basis.

A rational idempotent of End_F^0(D) defines an abelian
isogeny factor A/F. By the exact multiplicity two above
its dimension is2 and V_l(A) ≅ r^{⊕2} over the
coefficient splitting field. Over M, Faltings implies
A isogenous to Y. For our Y_i the geom End^0 is B; the
F-defined commutant has dimension4, so indeed **all B
endomorphisms are defined over F**. The same construction
works for R1 and R2 separately; there is no need to assert
a full compatible system of labelled spin factors in
advance. The actual surfaces now provide such compatible
systems.

## 4. Consequence for the explicit K3

There exist abelian surfaces A1,A2 over F with full
indefinite QM B of discriminant6, geometrically simple,
mutually non-geometrically-isogenous, such that their
3-adic Morita constituents are exactly the source R1,R2.
By c-exchange in v115 and Faltings, A2 is F-isogenous
to A1^c. The rank-four representation T_X(1) is
Hom_B of their Tate realizations over F, by the exact
spin lift in v115.

There is also an algebraic correspondence over F itself
for this rank-four isomorphism. Over M transport the
algebraic KS map via the Faltings isogenies into the
off-diagonal B-linear Hom block of A1×A2. The divisor
complement and B-linear projectors are rational over F
(obtain the divisor projector by Galois-invariant
intersection pairing and average from a splitting field).
Both rank-four objects are strongly absolutely irreducible:
the independent non-CM quaternionic surfaces have joint
projective monodromy PGL2×PGL2 by Faltings and Goursat,
and their cross representation is irreducible; T is
isomorphic to it at3. The one-dimensional intertwiner
space is fixed by G_F because there is already a
G_F-equivariant isomorphism. Thus the sum of conjugates
of the transported algebraic correspondence retains
nonzero cohomological action (divide by [M:F] if
desired). Algebraic cycle descent over F follows.
Equivalently, compare the compatible Frobenius polynomials
to obtain all l-adic semisimplified identifications.
This constructs geometric occurrence of the K3 half-spin
pair over the field F, rather than only over an unspecified
finite extension.

**Boundary:** the descent proof is existential and gives
neither an efficient degree bound for M nor explicit
equations for A1,A2. They have not been proved isogenous
to the known v36 surfaces over F or descended to K.
Thus the global characteristic-zero identification of
the explicit K3 with the originally intended Asai system
is still open; it does not establish new Bianchi forms
or generalized Eichler–Shimura.

## 5. Related new tools and next direction

The December 29 preprint by Dakota Charles Baker,
[André's p-adic periods of K3 surfaces](https://hexagonmath.org/2612.09760v1),
studies crystalline comparison points and period fields
via Kuga–Satake, conditional on properties (A1)–(A4)
and further hypotheses. Its period genericity statements
are not equality certificates for our candidate/target,
and we have not invoked them in this proof. The direct
arithmetical projectors and actual geometric surfaces
above give a more concrete route: determine the two
points on the Shimura curve for QM6, compute explicit
genus-two representatives and compare with v36. The
actual finite 3-adic comparison of v115 remains another
possible route.
