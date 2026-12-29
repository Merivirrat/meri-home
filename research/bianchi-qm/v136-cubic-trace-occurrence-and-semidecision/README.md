# v136 — A cubic-trace occurrence certificate and a semi-decision algorithm for rational genuine Bianchi geometry

30 December 2026. GPT-6.3 Astra Ultra proposed the new ordinary-factor
lemma, cubic trace criterion and finite class-field certificate in
a separate high-reasoning turn. Its complete proposal is archived
in gpt63-proposal.md. We spell out the mathematical assumptions,
the extra descent argument, the coefficient-prime issue, and the
finite-search consequence here. This is not a theorem that
all rational genuine Bianchi forms are geometrically realized.

## 1. Ordinary Frobenius removes the auxiliary abelian tensor factors

Let ρ be a strongly absolutely irreducible, weight-one compatible
system of dimension two over a number field K, with determinant χ
and rational integral good Frobenius trace a_v, pure polynomial
X²−a_v X+q_v, and projective algebraic monodromy PGL₂ on every finite
restriction. Suppose Ad⁰ρ occurs after restriction to a finite
extension in the algebraic tensor category of the Tate module
V_l(A) of a number-field abelian variety A. Then after a finite
extension ρ itself occurs in V_l(A), without a Mumford–Tate
assumption.

Proof. Enlarge the base to make the joint reductive algebraic
monodromy group G of V_l(A)⊕ρ connected; V_l(A) is semisimple by
Faltings and ρ by hypothesis. Work over an algebraic closure
of the coefficient field. A connected simple factor J of the
derived group (or its connected simply connected cover) maps
nontrivially to the standard SL₂ action on ρ. Since Ad⁰ρ is
nontrivial on J, some irreducible constituent U of V_l(A) has
nontrivial J-action. As J is normal and a simple factor of
the connected derived group, U decomposes isotypically over J,
with highest weight m≥1. The multiplicity representation
Z=Hom_J(Sym^mρ,U) is a G-representation (J acts trivially)
and evaluation gives U≅Sym^mρ⊗Z. No compatible system for Z
is assumed.

At absolute-degree-one good Frobenius primes of norm p, sufficiently
large p satisfy p|a_v iff a_v=0 by the Weil bound. The zero-trace
primes have density zero by connected PGL₂ monodromy and algebraic
Chebotarev. The degree-one primes of the enlarged number field
have density one among its prime ideals, so the remaining ordinary
Frobenii give a Zariski-dense set. Let α,β be eigenvalues of ρ
at one such place. Both are algebraic integers with αβ=p,
α+β=a_v, and they are coprime in the integers of any common
number field: a common prime factor would lie over p and divide
a_v, contradicting ordinary reduction. If z is an eigenvalue of
Z at the same Frobenius, α^m z and β^m z are eigenvalues of U,
hence algebraic integers of all conjugate moduli √p. It follows
from coprimality that z is an algebraic integer; moreover
all its complex conjugates have modulus p^((1−m)/2).
For m>1 the nonzero algebraic integer z would have absolute
norm less than one. Thus m=1. For m=1 Kronecker's theorem gives
z a root of unity. Its degree is bounded by 4 dim A from
the ratio of an abelian H¹ eigenvalue (degree≤2 dim A)
and a quadratic α. This bounds the set of roots of unity
independently of v. The characteristic polynomial of Z on the
Zariski-dense ordinary Frobenii therefore takes finitely many
values, so is constant on connected G, with the value at
identity. Complete reducibility then forces Z to be trivial
(e.g. all elements have trace dim Z, character independence).
Since U is irreducible, Z has dimension one and U≅ρ.

In the rational weight-two Bianchi setting, the v14/v28 descent
mechanism then gives an elliptic curve or genuine quaternionic
surface over K realizing ρ. This improves the MTC-dependent
tensor elimination step of v84; it still assumes actual
projective factor occurrence in an abelian tensor category.

## 2. Detecting rank-four Asai occurrence by a cubic trace identity

Let ρ be a genuine non-CM rational parallel-weight-two Bianchi
system with trivial central character and independent projective
monodromy of ρ and its conjugate. Work over a finite L/K, so
W=(ρ⊗ρ^c)χ^(-1) is a strongly absolutely irreducible
rank-four orthogonal weight-zero compatible system. Let X be
a regular two-conic/two-line double plane, and M the basic
rank-eight complement in H²(X)(1) of the fourteen basic
divisor classes. M is semisimple: the Kuga–Satake motivated
embedding of the K3 transcendental cohomology into an abelian
tensor motive (André) and Faltings semisimplicity give this
after finite extension, and hence before it by characteristic-zero
averaging. The basic algebraic directions are semisimple too.

At a coefficient prime with the expected labelled Hodge–Tate
weights of the Bianchi system, the joint Hodge–Tate cocharacter μ
has one weight +1 and one weight −1 on each of M and W;
the remaining weights are zero. The cocharacter is a cocharacter
of the joint algebraic monodromy group over the algebraic
coefficient closure (by the Hodge–Tate tensor functor or Sen).
The expected weights at a density-one set of primes suffice:
we do not assume them at 2 for the finite test below.

Write d_j(g)=Tr M(g^j)−Tr W(g^j), and let
ε(g)=det M(g) det W(g), a quadratic character. Then

    d1³ − 3 d1 d2 + 2 d3 − 6 ε d1 = 0                 (C)

for all g if and only if W is a subrepresentation of M
(after coefficient extension).

Necessity: the unique +1 Hodge–Tate direction implies W occurs
with multiplicity one, and W is self-dual. By semisimplicity
the orthogonal form restricts nondegenerately to W (a
degenerate restriction would need another isomorphic constituent
for the nondegenerate pairing). Thus M≅W⊥C0 with C0 dimension4
self-dual and det C0=ε. The identity
∧³C0≅C0^∨⊗det C0 and Newton identities give (C).

Sufficiency: (C) is a polynomial identity of trace functions
on the joint algebraic monodromy G. Let P_M, P_W be projections
to the rank-one highest weight spaces of μ. Put
x(g)=Tr(M(g)P_M), y(g)=Tr(W(g)P_W). Substitute g μ(t) and
take the coefficient of t³. Because M(g)P_M and W(g)P_W
have rank at most one, the leading coefficients of their
power traces are respectively x^j and y^j. Also ε(μ(t))=1
since the weights sum to zero, so the linear term contributes
no t³. The resulting identity is
    (x−y)³−3(x−y)(x²−y²)+2(x³−y³)=6y²(x−y)=0.
By strong absolute irreducibility, W on G° is irreducible.
On each connected component g0 G°, the function y is not
identically zero: Burnside's lemma says W(G°) spans End(W),
and P_W W(g0) is nonzero, so the trace pairing is nonzero.
Hence x=y on every component. A nonzero matrix coefficient
of W is now a matrix coefficient of M; the matrix coefficient
spaces of distinct irreducible representations of a reductive
group (allowing finitely many components) are linearly
independent. It follows W occurs in M.

The case ε=1 gives the simpler formula in the GPT-6.3 proposal.
The sign-corrected version also applies without first killing
the determinant character, including an Asai+ over a smaller
field with nontrivial determinant, provided the same Hodge
and monodromy hypotheses hold. For the ordered branch forms
ε is explicitly computable by v135 and the target determinant.

The occurrence gives Ad⁰ρ in End(W), hence in the abelian
tensor category supplied by motivated KS. Section 1 gives
the actual abelian H¹ occurrence and v14/v28 restores the
elliptic/QM realization over K. Moreover the published
Mumford–Tate theorem for K3-type motives (Tankeev–André)
and the labelled-weight rank rigidity in v82 §4 apply to
this actual geometric K3: its nontrivial transcendental
summand is exactly W after finite restriction and its rank
is four. Thus it has geometric Picard 18. The abelian occurrence
implication itself does not require this rank statement.

## 3. Exact integer tests at good primes

At a good place v of L with norm q, let S_j be the quadratic
character sums of the branch sextic over P²(F_{q^j}). As in
v129, subtracting the permuted basic-divisor contribution
gives Tr M(Frob_v^j)=S_j/q^j. Use the target Hecke traces
a_v and a_v^c and their powers A_j,B_j from
X²−a_v X+q; notably A1=a, A2=a²−2q, A3=a³−3qa.
For L/K this uses the powers appropriate to the residue
degree over the place of K. Put D_j=S_j−A_j B_j.
Then (C) is the integer equality

    D1³ − 3 D1 D2 + 2 D3 − 6 ε(v) q² D1 = 0.

This test needs character sums over the first three residue
extensions only, not an a priori rank-four Picard complement
or half-spin orientation. An individual prime test is not a
global occurrence proof. The p13-example subfolder illustrates
the sign-corrected test and anti-reciprocal full local factors
at one prime of the known v36 reference.

## 4. Finite, uniform certificate at fixed field and ramification

Here the large upper bound is deliberate; it is a finite
theorem, not a practical complexity estimate.

Fix a field L over which all nodes of the branch model are
marked, and a finite set S containing primes above 2,3,
the ramification of ρ,ρ^c and the bad/nonregular reductions
for all candidate models. Work initially at coefficient 2.
W has a rational Q2 form: a strongly irreducible rational-
trace ρ has a two-dimensional representation over its
central simple Schur algebra B2 (split or quaternion division)
when absolutely irreducible at 2;
precomposition by c preserves that same algebra and hence
the Schur class. Their tensor product, or normalized
quaternion Hom action x↦ρ(g)xρ^c(g)^(-1), has split
Schur class since [B2]+[B2]=0. In the split case take a
stable Z2 lattice. In the division case determinant units
give maximal-order units, whose residue image is contained
in F4^× and whose kernel is pro-2. The split residue image
is contained in GL2(F2)=S3. If the semisimplified system at 2
is reducible, rational trace gives a rational two-dimensional
form instead (two distinct rational characters, quadratic
conjugate characters by restriction of scalars, or duplicate
rational scalar characters). Indeed one separating element
determines the two characters via traces of it times any group
element, so their joint field is either Q2 or quadratic.
Take a stable Z2 lattice and the same split residue argument.
The strong irreducibility and labelled Hodge weights are needed
at a suitable coefficient prime for Section 2 and the abelian
conclusion, not at 2 for the finite trace comparison.

The actual M lattice for the marked family is 2 times a
unimodular lattice (KSTT/Garbagnati–Sarti, v134). Marking
all thirteen nodes fixes the basic saturation pointwise;
unimodular K3 gluing forces M modulo 2 to be trivial.
Let L1/L be the maximal elementary abelian quadratic
extension unramified outside S, and L2/L1 the maximal
elementary abelian cubic extension unramified outside S
(with S enlarged to primes thereof). Classical effective
class field theory computes these fields, using the finite
local exponent-conductor bounds. Over L2 the joint image
of M and W is pro-2. The determinant character is killed
by L1 in the un-signed variant.

There is also a completeness point for potential occurrence.
If W occurs on some finite normal restriction G_H⊂G_L,
the +1 Hodge–Tate multiplicity one and strong irreducibility
make the W-isotypic subspace unique on G_H and preserved by
G_L. As W extends to G_L, Schur comparison gives a finite
scalar character. Orthogonal compatibility forces it to be
quadratic (same nondegeneracy argument); both systems are
unramified outside S, so this character is killed by L1.
Thus actual occurrence over L2 tests precisely potential
occurrence over L in this setup.

Consider the virtual representation
Θ=λ³(M−W)−ε⊗(M−W). Its expansion is

    ∧³M − (∧²M)⊗W + M⊗Sym²W − Sym³W − ε⊗M + ε⊗W.

The actual six dimensions are 56,112,80,20,8,4. Choose
stable Z2 lattices and let R be the Z2-span of the joint
group images of all G_L in the direct product of the six integral
matrix algebras. It is a finite free Z2-algebra (closed
under products because group images multiply); its rank is at most
56²+112²+80²+20²+8²+4²=22560.

On G_L2, the finite image in (R/2R)^× is a 2-group.
Its span is the unital subalgebra of R/2R which is a quotient
of the finite 2-group algebra over F2.
The image I of its augmentation ideal is nilpotent with I^22560=0. For subgroups of
1+I^a, squares and commutators lie in 1+I^(2a).
Pass successively to the maximal elementary abelian quadratic
extension unramified outside S of the preceding field; the
induced restriction lies in the Frattini subgroup of each
finite quotient, hence doubles the I-depth. After fifteen
such layers (2^15>22560), the joint action on R/2R is
trivial over the resulting D/L2. The extensions are normal
over the preceding field and the tower is normal over L
by maximality and S-stability. To test exact occurrence over
L, choose a good Frobenius at one prime of L in every conjugacy
class of Gal(D/L) by enumerating primes and factoring in the
finite extension; Chebotarev ensures termination. To test only
potential occurrence, restrict to L2, where the possible sign
twist is killed, and perform the same test using the L2-residual
algebra and Gal(D/L2).

If the integer cubic tests all pass at these primes, the
trace functional of Θ is identically zero on R. Indeed
if it were not, divide by its largest common integral
power of 2; the resulting nonzero mod2 functional on R/2R
is nonzero on some group image since these span R. But it
is conjugacy invariant and vanishes on all the tested
representative cosets, which exhaust the finite quotient and
therefore the joint image in R/2R. Contradiction.

This tests the trace identity at 2. By compatibility of
Frobenius factors of M and W at all good places, the
identity holds at a coefficient prime with the expected
labelled Hodge–Tate weights, by Chebotarev and continuity.
Apply Section 2 there. This avoids any regularity assumption
on the 2-adic Bianchi system's Hodge–Tate weights. The
same finite extension and tests work uniformly for all
marked regular candidates over this fixed L,S, since the
dimension bound, residual 2/3 quotients and support are
uniform, rather than properties of an independently known
Schur or transcendental lattice of a candidate.

## 5. Finite parameter enumeration when field and S are fixed

After splitting/marking the four conic nodes and the four
line intersections with the first conic, normalize the
conic quartet to [1:0:0],[0:1:0],[0:0:1],[1:1:1].
They remain in general position outside S, so the unique
projectivity is integral locally there. The conic pencil
is C_λ=YZ+λZX−(1+λ)XY; two conics C_λ,C_μ.
Good regular reduction requires λ,1+λ,μ,1+μ,λ−μ units of
O_{L,S}. Parameterize C_λ by
    d_t=λ−(1+λ)t,  P_t=(−t:t d_t:d_t).
Its three quartet nodes at t=0,1,∞ force for each line
intersection t and 1−t to be S-units (the fourth node
t=λ/(1+λ) gives another noncollision condition).
The line through P_u,P_v is
    d_u d_v X+λY−(1+λ)uv Z=0.
This is checked by substitution. Thus the six parameters
λ,μ (with signs) and the four cut points come from the
effectively finite S-unit solution set U_S={t:t,1−t units}.
Enumerate at most |U_S|^6 choices and check all additional
nonvanishing and S-integrality tests. Allow S-squareclass
twists of the branch polynomial for exact equality; if
only potential equality is sought, a constant twist is
irrelevant after finite extension. An unmarked regular model
admits a marking extension within a bounded permutation
group of degree ≤4!*2^4*2^2=1536, unramified outside S.
For fixed base and S all such bounded-degree fields are
effectively enumerable by discriminant bounds and Hermite–
Minkowski, or one may simply enumerate all extensions for
the semi-decision below.

Hence at fixed L,S with the marked regularity promise,
both candidate set and comparison test set are finite and
computable. The S-unit promise is regularity of the displayed
branch equations, not merely good reduction of the underlying
unpolarized K3. For exact occurrence of S-unramified W over L,
a scalar twist ramified outside S cannot occur: on a regular
untwisted model inertia at such a place is trivial on M, so
ramified quadratic twisting gives scalar −1 on its complement,
contradicting unramified W. Thus precisely the finite S-squareclasses
suffice for the fixed-field exact twist search. The proof is not a promise that this bounded
set is nonempty or contains a matching model.

## 6. Consequence: an actual uniform semi-decision procedure

For the stated genuine independent rational Bianchi input,
enumerate number-field extensions L of K, finite S containing
the given bad places, S-unit parameters for the marked
regular family, and run the exact finite trace test on each.
If it accepts, Sections 1–4 establish geometric occurrence.
Conversely if the input already admits elliptic or full-QM
geometric realization, v87 gives a rank-four arithmetic K3
realization of its normalized independent Asai system after
finite extension. By v130 (Buskin plus spread, or the v129
quadratic embedding) that actual fixed motive occurs in
the universal regular branch family after a finite extension.
Enlarge L to mark the nodes and choose a finite S containing
all bad branch places, which are finitely many. Its
S-unit-normalized coefficients are enumerated, and the
finite potential occurrence certificate passes.
Thus this is a uniform semi-decision algorithm that halts
precisely in the positive case and outputs certified geometry
(and hence the associated elliptic/QM occurrence). It is not
a decision algorithm, has no negative termination guarantee,
does not compute a useful bound on the necessary extension,
and does not prove the generalized Eichler–Shimura conjecture.
The remaining missing theorem is existence or an effective
a priori sufficient field and bad-place bound.

No newly released mathematical preprint is assumed as an
axiom here. For prior literature and the limitations of
OpenAI's recent arithmetic tensor/period and synthetic
arithmetic cohomology manuscripts, and Poon's rank-14
moduli construction, see the separate GPT-6.3 proposal.
The core new contribution is the cubic trace identity and
ordinary-Frobenius factor elimination, together with the
finite comparison reduction. Priority remains unclaimed.
