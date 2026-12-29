# v99 — Potential occurrence with a terminating positive search; explicit genus-five Prym route

30 December 2026. This continues the geometric branch of v87–v97.
The high-level second GPT-6.3 Astra Ultra research turn was independently
audited by GPT-6.2 Astra Ultra and root (including exact rational
cross-ratio computation and new explicit Miller-function formula).
The conclusions are about an already geometrically realized, independent
QM6 pair, over arbitrary finite number-field extensions. There is
NO new specific six-line parameter realizing v36, NO proof for
the prescribed F, and NO proof of general Eichler–Shimura.

## 1. A positive occurrence theorem on the whole two-dimensional family

Let B=(-1,3)_Q, and A1,A2 be known geometrically simple QM abelian
surfaces with specified B action, nonisogenous over Qbar. Assume
the known target's rank-four normalized compatible representation
is absolutely irreducible after every finite restriction. This is
the independent v36 pair (A,A^c) in the hypotheses of v87, not
an arbitrary Bianchi form with unknown geometric realization.
Work over a number field containing the target surfaces and endomorphisms.

For every nonempty algebraic open of the (geometric) regular
double-pentagon parameter surface of v88 there is a point over
Qbar whose K3 X has geometric Picard number exactly 18 and
whose rank-four transcendental realization is isomorphic to the
target cross Hom_B after a finite number-field extension.
There is a positive, provably terminating search for such a point
with a nonzero algebraic correspondence. No bound for the field
degree or search time is asserted here.

Proof in five steps.

**Quadratic form.** Let W=Hom_B(H¹(A1),H¹(A2)) (with consistent
right B-actions) of weight zero. Each H¹ is a right regular B
module and its Hodge complex structure is left multiplication by
I_i with I_i²=-1 in B_R. On W=B the Hodge circle acts by
e^(theta I_2) x e^(-theta I_1), preserving Nrd. The K3-type polarizing
form is ±Nrd, with the sign making the oriented period plane
positive; equivalently W(-1) has Hodge numbers (1,2,1).
No rational (0,0) Hodge class is present, since such a map would
be a B-linear Hodge homomorphism of nonisogenous surfaces.
The v88 actual rational complement T0=<6,6,-2,-2> is of this
quaternion norm type up to scale. Since B is split at the real
place, Hasse–Schilling–Maass gives Nrd(B^×)=Q^×. Multiplication
by an appropriate element absorbs any nonzero rational scale.
Thus obtain a rational isometry of the underlying quadratic
spaces (after the Tate twist convention), and matching oriented
period plane. A rational reflection chooses the desired component
if necessary.

**Open period image and rational density.** The two parameters of
v88 are genuinely independent in quasi-polarized moduli: ordering
the first five lines recovers b,s after normalizing, and the
degree-two linear system recovers the double-plane. Thus on a
finite lattice-marked cover local Torelli gives an open analytic
period image at a generic point (not merely a count of parameters).
For SO(T0)(Q), the rational Cayley transform (1-X)(1+X)^(-1)
on skew-adjoint X shows density in a neighborhood of the identity
in SO(T0)(R), hence density in its real identity component.
It acts transitively on the connected oriented period domain
H×H. The rational isometry orbit of the target period consequently
meets the local period image of EVERY nonempty algebraic open.
This produces a complex candidate with W(-1)≅T_X as rational
Hodge structures. The target has no rational (1,1) classes,
so at this point the known rank18 complement is exactly T_X.

**Half-spin identification.** In rank four, C⁺(T0)=B×B and the
GSpin equal-norm pair group acts on B by x↦a x b^(-1).
The Hodge circle lifts through the equal-norm pair
(e^(theta I_2),e^(theta I_1)); the lift on the connected circle
agrees with the standard spin lift (no nontrivial continuous map
from the circle to mu2). Weight-one half-spin factors therefore
have the rational Hodge structures of A1 and A2, up to exchange.
Rational Hodge identifications in weight one come from isogenies.

**Algebraic correspondence.** Use the specified j_w and algebraic
half-spin projector of v97 (or more directly Floccari, *K3 surfaces
associated to varieties of generalized Kummer type*, Geometry &
Topology 30 (2026) 1129–1154,
[Theorem 5.11](https://msp.org/gt/2026/30-3/gt-v30-n3-p08-p.pdf),
with the rational quadratic embedding of v97). Its algebraic
Kuga–Satake embedding, followed by the isogenies and the B-linear
cross-Hom projector, produces an algebraic cycle Gamma of
codimension2 on X×(A1×A2), inducing an isomorphism from the
rank4 known divisor complement to the target cross block.
Equivalently one can use the earlier v87 target K3 period
realization and Buskin's algebraicity of rational Hodge isometries
as an alternate geometric bridge; the direct cycle to the known
abelian surfaces is convenient for the certificate below.

**Spreading the cycle, not merely the period.** Spread the complex
cycle, the finite list of divisor classes defining the rank18
projector, and their maps in the family over a connected smooth
finite-type base over Qbar, refining to flat cycle parameter strata
with smooth proper source/target families. The induced Betti actions
are locally constant under parallel transport, or equivalently their
nonzero polarized adjoint square trace is a constant intersection
number. The base has a Qbar point. At this point the known divisor
complement still has rank4 and the cycle action remains an isomorphism
to the target. Any additional NS class would have nonzero component
in that complement of type (1,1) and give a target Hodge class,
contradiction. Hence geometric Picard rank exactly18. Comparison of
algebraic cycle classes gives the target compatible realization
over a finite extension containing the parameter and cycles.

This is the existence/termination result. It is not an arithmetic
descent statement for a prescribed K or F, and it allows changing
both the point and the finite field of definition; it cannot
replace the global geometric occurrence assumption for unknown
Bianchi forms. Nor is it a priority claim for period theory or
six-line moduli.

### A positive certificate with finite algebraic verification

Enumerate increasing bounds on degrees/heights for algebraic number
encodings, coefficients and polynomial equations for parameter
points and finite lists of projective subvarieties with rational
cycle coefficients (a dovetail enumeration; each encoded layer is
finite). Verify regularity, 18 divisor classes and the intersection
matrix, build algebraic projectors pi_M, pi_H onto the known source
rank4 complement and the target cross-Hom block. Let
C=pi_H Gamma pi_M. Both blocks are primitive weight2 spaces:
source M orthogonal to the polarization, target H in H¹(A1)⊗H¹(A2)
for the product polarization. A polarized adjoint is obtained by
transpose C together with cup product by L_Z² on Z=A1×A2 dim4,
and the source/target projectors (matching primitive H² signs).
Consequently Tr(C^dagger C)>0 iff nonzero by Hodge–Riemann,
and is an exact finite intersection number (trace via diagonal).
An algebraic/nonzero correspondence supplies the positive certificate
by absolute irreducibility of the target after finite restriction and
equal rank. No period equality needs to be tested numerically.
The proof above guarantees some finite encoding succeeds; an
effective upper bound for that encoding is not provided.

## 2. A fixed-candidate decision with a two-sided halting argument

Under the same known-target and exact rank18 assumptions, for
a fixed algebraic candidate X over a number field enlarged to
contain the target, compare two semisimple rank4 representations
with rational good Frobenius polynomials (same weight normalization).
Set
    N = lcm{m : phi(m)<=16}=24504480.
If potential isomorphism holds then at any good place, the two
Frobenius spectra agree after a positive power (pass to the common
finite extension); any matched eigenvalue ratio is a root of unity
of degree at most 4*4=16 by their polynomial degrees. Its order
divides N. The displayed set can be enumerated up to 512 because
phi(m)^2 >= m/2 by prime factorization (the sole possible factor
less than one in phi(p^a)^2/p^a is p=2,a=1). Consequently their
Frobenius Nth-power traces, indeed multisets, must agree.

Conversely agreement of the Nth-power traces at ALL common good
places is a polynomial character condition on the joint Zariski
monodromy group by Chebotarev. Its identity component has dominant
Nth-power map (derivative N times identity at 1 in characteristic
zero). Thus the restricted ordinary traces agree; by semisimplicity
and Brauer–Nesbitt the representations become isomorphic after a
finite extension. This gives a genuine negative certificate:
one good prime with different Nth traces suffices; a finite list
of positive tests never suffices by itself. For practical tests
one may compare the finite algebraic root multiset up to cyclotomic
ratios instead of materializing coefficients of enormous powers.

To turn this into a terminating two-sided algorithm, a potential
ell-adic isomorphism has a positive algebraic correspondence
certificate in this case. The joint MTC for the K3 motive and
the known abelian surface motives follows from the established
individual theorems and Commelin,
[Theorem 10.3, Remark 10.4](https://content.algebraicgeometry.nl/2019-6/2019-6-028.pdf)
(abelian motives for which MTC holds form a Tannakian subcategory;
K3 and geometrically simple prime-dimensional abelian varieties
are listed). Thus the dimension of invariant Hom agrees with
the rational Hodge Hom; there is a rational Hodge isomorphism
by rank and simplicity. The independent target has endomorphism
ring Q as Hodge structure, so a Hodge isomorphism is a positive
polarization similitude; the equal-norm spin identification and
Floccari algebraic KS input yield the same positive algebraic
correspondence as in §1. Dovetail positive-cycle enumeration and
negative-prime enumeration. Under the stated assumptions one
terminates. This does not assert an efficient decision bound or
that a specific non-realized Galois representation can be tested
by this method. v97's actual p59 mismatch was already a negative
certificate even under arbitrary powers.

## 3. Explicit reverse Prym construction and a rational control

Paranjape, [Abelian varieties associated to certain K3 surfaces,
Compositio Math. 68 (1988), 11–22, §§2–4](https://www.numdam.org/item/CM_1988__68_1_11_0.pdf)
already gives the genus-five/quaternionic-Weil Prym route and
describes inverse cross-ratio construction on p.20. We record
coordinate steps toward an executable specialization.

Pick two lines L5,L6 with O their intersection, and the pencil
through O with coordinate t. In a coordinate r along a pencil
line, the four other intersections r_i(t) are fractional linear.
Let lambda=(r2-r3)(r4-r1)/((r2-r1)(r4-r3)).
Require degree2 and unramified above 0,1,infinity, and the two
critical values r+,r− and lambda(t5),lambda(t6)=u5,u6 distinct
and avoiding 0,1,infinity. These are explicit open conditions.
Then
    E: y²=(l-r+)(l-r−)(l-u5)(l-u6)
and E'=normalization(E×_l P1_t) give a connected degree2 étale
cover E'→E (common branch cancels, remaining four points on the
t-line); over finite extension choose origins to make it an isogeny.
Let M be the nonzero two-torsion kernel of pullback on Pic^0(E),
the difference of the two critical branch points. Take origin
one of these so M is the other. Pick s12,s13,s14 over infinity,1,0.
Choose p1 with 2p1=s12+s13+s14, then p2=s12−p1,
p3=s13−p1,p4=s14−p1. Sum is zero, and the four branch points
are distinct since their three pair-sum images are distinct.
Pick Q in E with 2Q=M. There are four choices, and a degree2
line bundle represented by O+Q satisfies L²=O(D)⊗M for
D=p1+p2+p3+p4.

New practical Miller formula (no generic Riemann–Roch solver):
in monic Weierstrass coordinates let f_{P,Q} be a chord/tangent
line divided by the vertical line at P+Q, extended in the usual
limiting cases. Its divisor is (P)+(Q)−(P+Q)−(O).
Put
    f_D=f_{p1,p2} f_{p3,p4} v_{p1+p2}
where v_S is the vertical function with divisor (S)+(−S)−2(O).
Then div f_D=D−4(O). As 2Q=M, put
    f4=(f_{Q,Q})² v_M ;
    f=(f_D)²/f4 ;
    C: u⁴=f on E (take normalization).
Here div f4=4(Q)−4(O); div f=2D−4((O)+(Q)).
The half-divisor class D−2(O)−2(Q)=−M is nonzero; thus f is not
a square over the geometric function field. It gives a connected
cyclic4 cover ramified only at the four marked points, inertia2
at each; Riemann–Hurwitz yields genus5. J:u↦iu acts on the Prym
ker(Nm:J(C)→E)^0; J²=-1 there and the dimension is4.
This is a finite algebraic construction of four candidate curves,
not yet an evaluated explicit genus2 QM factor.

**Exact rational control.** For v88 (b=6,s=−2,z=−19/4) take
omitted lines L1=y=0 and L5=x−6=0, O=(6,0), slope t with
y=t(x−6). Ordered remaining lines (2,3,4,6) give
    lambda=(1035 t²−426t+27)/(9747t²+426t−73);
    r+=−2/25, r−=−242/841, u5=−27/73, u6=115/1083.
All nondegeneracy hypotheses hold.
Writing lambda=N/D, the derivative d=N'−lambda D' satisfies
d²=disc_t(N−lD)|_{l=lambda}. An exact isogeny-cover formula is
    E: y²=48(25l+2)(73l+27)(841l+242)(1083l−115)/26353,
    E': v²=−16t(28227t−1633)(127587t−9409)/26353,
    pi(t,v)=(lambda,d*v/D).
Over finite constant extension transform E to Legendre
Y²=X(X−1)(X−kappa), with
    kappa=189805729/25411681,
    X=529(841l+242)/(5041(25l+2)).
The origin corresponds to r+, M=(0,0); the three s-points can
be taken with
    X(s12)=444889/126025,
    X(s13)=190969/45369,
    X(s14)=64009/5041
and either root of the explicit cubic for Y. The four halves of
M have X²=kappa. Thus only finite algebraic field operations,
three square roots, two elliptic halving steps and Miller
functions are needed for the candidate list. control_prym.py
checks the norm/discriminant and all numbers; prym_input.py
explores thirteen valid pencils. The exact twist choice and
Prym QM factor equations have not yet been evaluated in this
control.

### Why one of the four choices gives the correct geometric twist

The six-line elliptic pencil has six I2 and two I0* fibers in the
stated nondegenerate situation. After pulling back to E'→P1_t
branched over the four points above u5,u6, the two I0* become
smooth and the I2 split into twelve I2. Paranjape's W1/E' likewise
has twelve I2 (p19). The common marked cross ratio gives quadratics
differing by a scalar twist in the base function field. Its
valuation cannot be odd anywhere (would exchange smooth/I0*
or I2/I2*), so the ratio class is in Pic^0(E')[2].
The scalar on the original pencil in Legendre coordinates has
squareclass l5(t)l6(t)Delta12(t)Delta34(t), with Delta the
intersection determinants; the norm of the last two factors
is square (pole fiber), and norm of the first two is
(l-u5)(l-u6). Pullback to E makes this precisely the squareclass
of E'/E. A cyclic4 extension with quadratic intermediate E'/E
has the same norm squareclass: if sigma(d)/d=a² and N(a)=-1,
then sigma(ad)=-ad and sqrt(N(d))=ad. Thus norm of the twist
ratio is trivial. On the two-torsion of the étale degree2
isogeny, ker Norm = pi^*E[2]. Replacing L with L⊗T for
T∈E[2] changes the upper quadratic coefficient by pi^*T:
if div(h)=2D_T, the cyclic4 f changes by h^-2, and
the product h(P1)h(P2) represents the addition pullback
squareclass. Hence one of the finite choices matches after
constant extension. To determine it for a given specialization,
test squares directly in the function field of Sym²E×_E E'.
This argument requires the stated stable fiber types and
nondegenerate data, not arbitrary degenerations.

## 4. The Prym quaternionic projection (geometric formulas)

Use Paranjape's geometric correspondence g:C×C→X of degree16
(rational map, resolved in pulling back classes): the order8 group
generated by (J,J^-1) and transposition, then quotient of degree2.
On V=p^-H¹(C,Q)=H¹(Prym,Q) use the actual curve cup product psi,
not a separately rescaled Prym form. Let M0 be rank6 complement of
the usual 16 divisor classes of a six-line model. Pull back
alpha∈M0, project its cross-degree part to V⊗V, write beta_alpha
=sum u_k⊗v_k, and define
    A_alpha(x)=sum psi(v_k,x)u_k.
For each algebraic alpha this is an actual divisor correspondence
of curves projected to the Prym. The flip and (J,J^-1)
invariance imply beta∈wedge²V and J⊗J beta=-beta; hence A is
self-adjoint for psi and anti-commutes with J.

Normalization requires more than an abstract Hodge embedding.
For a very general SIX-line model (not the rank18 specialization),
the full four-dimensional period map is open and M0 is a simple
K3 Hodge structure with End_Hdg(M0)=Q: nonscalar rational Hodge
endomorphisms each impose a proper period locus. Paranjape's
p16 Lemma3 gives an explicit flat anti-linear Hodge-star t on
wedge² over Q(i); the actual quotient involution tau is
anti-linear and its fixed part is the copy of M0, with the
six-dimensional Q(i)-space decomposing as M0⊕i M0.
Thus tau*t is a Q(i)-linear Hodge endomorphism, hence a scalar
eta∈Q(i)^× since End_Hdg(M0)=Q, eta*bar eta=1.
The two skew 4×4 matrices in the J=i and −i eigenspaces
are therefore related by the eta-scaled Pfaffian adjugacy.
The identity B*PfAdj(B)=Pf(B)I implies A_alpha² is scalar.
The cup-product identity for the tensor convention above is
    Tr(A_alpha A_beta)=-<g^*alpha,g^*beta>=-16(alpha,beta).
The first sign is the odd-degree cross-cup sign. At a general
parameter any remaining components are algebraic and vanish
on M0=T by simplicity/nonalgebraicity; the second equality
follows from projection formula and degree16 (exceptional
resolution classes are orthogonal to the pulled-back
transcendental part). Polarizing gives the flat identity
    A_alpha A_beta + A_beta A_alpha = -4(alpha,beta) I.
It extends on connected smooth opens of the actual geometric
Prym construction where the maps and projectors extend,
and specializes there to double-pentagon fibers; no assertion
is made for degenerate maps. The explicit control above proves
the nondegenerate inverse open is nonempty on this locus.

For the two pentagon differences E_i, squares −6 and
orthogonal, set A_i=A_Ei. Then A_i²=12, A1A2=-A2A1,
JA_i=-A_iJ. Consequently
    K=JA1A2/12,   e±=(1±K)/2
have K²=1, K^dagger=K; K commutes with J,A1,A2. Each
nonisotropic t perpendicular to both differences gives
an invertible A_t anti-commuting with K so the two eigenspaces
have dimension4. The quaternion algebra generated by J,A1/2
is (-1,3) and preserves both factors. Clearing denominators
of these algebraic projectors produces the two image QM abelian
surfaces up to isogeny. For t in rank4 complement,
    t -> e− J A1 A_t e+
is a B-linear map between halves (commutation with J,A1
checked directly); in rank18 it is a Hodge isomorphism on the
four-dimensional Hom_B block. This proof checks the algebraic
operators, not explicit matrix values or cycles at a specific
numeric control point. A natural next step computes the actual
pullback divisor correspondences on the genus5 Jacobian,
then their image surfaces, polarizations and maximal-order
saturation before interpreting Baba–Granath Igusa invariants.
Do not identify arbitrary induced Prym polarizations with the
principal/maximal-order Shimura level.

## 5. Learning new arithmetic tools: specific useful limits

Published papers relevant here include Paranjape (1988);
[Schlickewei, arXiv:0907.2503](https://arxiv.org/abs/0907.2503)
on HC for self-powers of six-line K3s, [Lombardo–Peters–Schütt,
arXiv:1209.5997](https://arxiv.org/abs/1209.5997) on periods,
moduli, divisors and Kuga–Satake, Floccari GT 2026 above,
[Poon 2026](https://doi.org/10.1002/mana.70173) on a rank14
modular map with totally definite quaternionic eightfolds
(different Clifford factors from rank4 B6), and
[Floccari–Fu 2026](https://doi.org/10.1016/j.matpur.2026.103876)
on OG6 correspondences. The reverse cross-ratio existence is
already in Paranjape; do not claim world-first results.
The concrete normalized formulas and project-specific
termination/certificate are new to these project notes,
not a comprehensive worldwide novelty assertion.

From the [OpenAI period orbit preprint, Dec11 2026](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026),
Theorem label thm:period-orbit, any algebraic-coefficient polynomial
vanishing on an admissibly presented comparison matrix is claimed
to vanish on the orbit of the rational connected dyadic monodromy
group. Conditional on this not-yet-independently-validated theorem,
a discovered algebraic *joint* period relation for X and target
restricts their possible joint monodromy. It requires compatible
realizations including the maps; it cannot conjure an arithmetic
correspondence from a numerical complex period relation.
The related arithmetic tensor geometry/adelic comparison are
techniques for controlling tensors, not yet a direct inverse map
producing six-line parameters.

The [Synthetic arithmetic cohomology II, Dec25 2026](https://github.com/openai/math/blob/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex),
theorem label c:spanning, provides a concrete possible application
to fixed elliptic fibers. For C=A(k)/P where P is the subgroup
of already found points, the finite Kummer quotient B_m of
Sel_{p^m} by the Kummer images of P fits the ordinary exact sequence
    0→C/p^m C→B_m→Sha(A/k)[p^m]→0.
Its successive log_p lengths differ by
    rank(C)+dim_Fp(p^m C[p^∞]/p^(m+1) C[p^∞])
      +log_p[ Sha[p^(m+1)] : Sha[p^m] ].
This is nonnegative term by term. Equality b_(m+1)=b_m,
with the actual finite Selmer groups certified, proves spanning
of the rational Mordell–Weil space without assuming Sha finiteness.
The converse existence of a plateau when rank(C)=0 additionally
uses finiteness of Sha[p^∞] (the preprint uses its companion
finiteness claim); we do not assume it. This particular implication
already follows from the classical Kummer sequence.
For example the second-fibration v91 seed q-parameter=0 and
trace-zero direction v0 have c=-3,n=-22/43; after scaling the
v96 explicit Weierstrass model has
    E: y²=x³−455x²−123904x+31719424, P=(576,704),
    discr=2^30·11²·43⁴.
This is a concrete potential fixed-fiber Selmer certificate problem.
We have NOT computed the full Selmer levels or shown P spans,
and any such certificate would address only this one fiber,
not global occurrence. Synthetic arithmetic cohomology I, III, IV
construct lengths/periods/heights and compare leading terms for
given abelian motives; none of their stated inputs supplies
the missing Bianchi-to-geometry occurrence in this argument.

No result here depends on a new unvalidated OpenAI preprint.
The next task is numerical/explicit algebraic computation of
actual half-spin image surfaces or bounding the Hecke search,
not repeating proofs of rank-four abstract occurrence.
