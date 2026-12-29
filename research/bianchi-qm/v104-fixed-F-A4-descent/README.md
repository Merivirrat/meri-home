# v104 — Fixed-field six-line descent and a universal local obstruction

30 December 2026. Two GPT-6.3 Astra Ultra investigations, independently
audited using GPT-6.2 Astra Ultra, building on v89, v101–v103. The
target throughout is the **already known v36 genuine independent QM6
pair** over K=Q(sqrt(-19)), not an arbitrary Bianchi form. We distinguish
(1) a local obstruction for *any* matching rank-18 double-pentagon
model, (2) existence over the fixed cubic F for the specific v102
integral period construction, and (3) a finite exact search template.
Existence does not mean actual projective coefficients, a numerical
period match, or a new solution of generalized Eichler–Shimura.

## 1. Universal local obstruction for the old parametrization

Let O=O_2 be the maximal order of the division quaternion algebra,
P its radical, P²=2O. Keep E/F and the v36 Tate modules from v101–v103.
The residual image over G_E is the complete V4×V4 on the two O/2O
unit modules. Over G_F its extension by the common C3 rotates each
pure factor transitively on its three nonzero elements. This follows
from the exact p199,p947 Frobenius factorization witnesses of v103,
not just a semisimplified trace test. Use the left-right action
x -> u_g x v_g^(-1) on the norm space; reduced norms are equal.

Suppose H/F defines a geometrically Picard-rank-18 K3 in the regular
double-pentagon component and its entire normalized transcendental
representation potentially matches the target. The rank-four
rational 2-adic representation is absolutely irreducible on every
finite-index open subgroup. A potential isomorphism on a normal
open subgroup descends to Q2 by solving linear intertwiner equations
(the Hom is a one-dimensional line after coefficient extension).
The two full representations therefore differ over G_H by a
scalar finite character by Schur's lemma. Both are orthogonal and
the isometry similarity is scalar, so the character is quadratic.
Twisting does not change the integral mod-2 action.

The transferred 2-adic lattice Lambda has form -Nrd/c
after dividing the original cup-product form by 2, where
c is a nonzero 2-adic scalar. Set r=v_2(c). Choose a
division uniformizer pi with v_2(Nrd(pi))=1.
Integrality gives Lambda subset P^r. The transported lattice
Lambda_0=pi^(-r)Lambda is contained in O and has half-trace
norm pairing times a unit. Since the half-polarization
Trd(x conjugate(y))/2 on O has determinant valuation -2,
and the halved K3 lattice is unimodular at 2 (v102, Gram
<-2,-2,6,6> before halving), [O:Lambda_0]=2.

Its residue in F4 is a totally isotropic F2 subspace
for the residue trace pairing, hence a line t F2:
index 2 excludes zero (P has index 4). Thus Lambda_0 is
the full inverse image of t F2. Multiplication by a unit
lift of t identifies it with L=Z2+P. This normalization
uses only the local integral isometry type, not the period
marking. Over G_E the transported action is automatically
stable: its two unit residues are 1. If the common residue
C3 is nontrivial (H intersect E=F), stability of the
residue line forces r even, because the first-layer
multiplicative action is a^(2^r)/a. The next layer carries
nontrivial common order-three action.

On L/2L the image over G_E has exact graph kernel.
Indeed write u',v for the transported units, both residue 1.
If their action is trivial on x=1 then u'v^-1=1+2b
with b in L. Conversely if u'=v modulo 2O,
equal norms give Trd(b)+2Nrd(b)=0, so b is in L,
and left multiplication by 1+2b acts trivially on L/2L.
Conjugation by v=1+p, p in P, acts trivially as well:
for y in P, [p,y] belongs to 2O and has trace zero;
[p,y]/2 has scalar residue, and multiplication by v^-1
preserves that residue. Therefore
    action trivial on L/2L iff u' = v modulo 2O.
The two pure V4 factors act injectively, and their
joint kernel is the graph of an F2-linear isomorphism.
This reasoning on the entire G_E is valid for the
transferred lattice even when only G_H-stability was
initially required, because the line preimage description
shows stability over G_E automatically.

Over F the graph is equivariant for common C3, so its
isomorphism is one of three (the nonzero F4 scalars,
after compatible choices of cyclic generators).
In particular the full rank-four mod-2 action over F is A4.

In the v89 star-code primitive gluing, T/2T embeds
Galois-equivariantly into M_base/2M_base, whose action
factors through the six branch-line permutation.
Thus no model with six lines individually defined over E
can match the v36 target over F even potentially.
This rules out the original fixed-F two-C3-orbit models
v90, v91, v96–v101, regardless of their trace–norm points,
heights, or quadratic twist. The arithmetic norm lemma
v101 is still valid, but not sufficient.

Let D_total=K(A[2],A^c[2]); Gal(D_total/F) has order 48,
equal to (V4×V4) semidirect C3. For a matching model over H
whose six-line group has order dividing 3, its image I
in this group intersects the V4² in a subgroup of a graph,
hence order at most 4, and |I| divides 12. Thus
    4 divides [H:F].
If [H:F]=4 then H is one of the quartic subfields cutting
out a C3 in an A4 graph quotient below. This is a necessary
minimal-degree result even when the original integral period
normalization is not imposed. Similarly every ordered
realization field containing K must contain E by v89 and
one of the graph fixed fields over E; its degree over K
is divisible by 36. The equality in v103 is for its
specific marking only.

## 2. Three explicit algebraic field templates

Let d1,d2,d3 be discriminants of the three quadratic
factors of the sextic over L (here L denotes the residual
cubic field, not the local lattice); d1',d2',d3' the
conjugate-side discriminants. They are exactly available
in v103/radicands.json. Order the triples compatibly with
the same generator sigma of Gal(E/F). For each of the
three equivariant cyclic pairings pi define m=d1*d_pi(1)',
m2=sigma(m),m3=sigma²(m). Then
    M_pi=E(sqrt(m),sqrt(m2))
is an A4 extension of F, and the three square classes
have product a square; any two independent by the joint
pure-factor image. Let s in F satisfy s²=Norm(m); such s
exists because the norm is square in E, and [E:F]=3.
Set e1=Tr(m), e2=m*m2+m2*m3+m3*m.
The quartic
    Q_pi(Z)=Z^4-2e1 Z²-8s Z+e1²-4e2
is irreducible, splitting field M_pi: its four roots are
the sums of the three square roots with even sign changes,
choosing their product s. V4 acts regularly on the four
roots, and C3 fixes one and cycles the other three.
Changing sign s simply negates Z.
F'_pi=F[Z]/Q_pi is a minimal-degree candidate for the
two-three-line-orbit route. The order-2 fixed fields
J_pi=E(sqrt(m)) are the degree-six fields for the
transitive six-edge A4 action. This specifies the fields
by exact algebraic data; the numerical expanded field
coefficients and correct pairing are not yet selected.

## 3. Brauer–Severi descent for the v102 normalized period point

Here return to the *particular* v102 exact integral Hodge
construction. The unordered branch plane and six-line
divisor admit descent to F. To see it, use the exact
integral isometry j of v102 (including its already
audited cycle realization over Qbar). For each element
g in G_F, compare j and its conjugate. On the 2-primary
discriminant its action belongs to the pointwise two-
pentagon class stabilizer A4 (v89); choose the inverse
permutation when exchanging the direction of the isometry.
Its action on the two 3-primary axes is by signs. On
the NS lattice extend the six-line permutation on the
primitive star lattice and choose signs on the two
difference axes so that the discriminant gluing matches.
The 2-primary axis classes are fixed, their 3-parts
have no gluing to the star lattice, and sign changes
are trivial on the halves at 2. The resulting isometry
preserves the degree-two class H and permutes exceptional
classes; it preserves the chamber, e.g. the nearby ample
class H-epsilon sum E_ij for small positive epsilon.
For directions, let d_g be etale transport from X to X^g,
and r_g the action on W. Then j^g=r_g j d_g^-1;
the comparison (j^g)^-1 j=d_g j^-1 r_g^-1 j.
Glue this on T with the inverse permutation on NS.
Gluing with the Hodge isometry yields a full integral
Hodge isometry, and global Torelli then a polarized
geometric isomorphism X^g -> X sending labeled line i
to its image under the forward permutation (v102).
Its induced PGL3 map is uniquely determined by four
general labeled lines. Uniqueness yields the cocycle
condition because the permutations themselves are the
finite representation action. The ordered coefficient
field M is the exact v103 field, the maps are in
PGL3(M) by construction, and the cocycle is trivial
on G_M. Thus Galois descent gives an F Brauer–Severi
plane (or its dual) with unordered branch divisor.
Its obstruction beta has exponent dividing 3.

We now kill beta, rather than assume the plane splits.
Choose an order-three subgroup of Gal(M/F)=A4 and let
F'=M^C3. The field M is E F', since its degree over F
is 12 and the normal V4 fixed field is E. Accordingly
M/F' is cyclic cubic, everywhere unramified and split
above 2 by base change of the v101 extension E/F.

Over M consider the semilinear lift G of the generator
sigma of Gal(M/F') on the dual plane's line coordinate
space. It satisfies G³=mu I, mu in F'^×; centrality
forces sigma(mu)=mu. The class beta restricted to F'
(up to sign for duality) is the cyclic algebra norm
class of mu. We prove mu is a norm.

The C3 line action has two three-cycles, and by an
A4 relabeling the two pointwise pentagon classes are
those of v90; transported curve classes retain their
smooth conics, five incidences and residual tangencies
by v102 chamber recovery. First orbit lines give
independent basis X,GX,G²X, with G(G²X)=mu X.
The second orbit is generated by aX+bY+cZ; all abc
nonzero by general position. In the row order of
v90 (L4,L6,L5) the coefficient matrix is
    [a,             b,             c           ]
    [mu*sigma(c),   sigma(a),      sigma(b)    ]
    [mu*sigma²(b),  mu*sigma²(c),  sigma²(a)   ].
Its three even permutation products are
p=N(a), q=mu*N(b), r=mu²*N(c), and its odd products
are x0=mu*a*sigma(b)*sigma²(c) and conjugates.
Normalize P=p/q, R=r/q, y=x0/q and T=Tr(y).
Therefore
    N(y)=P R,
    P=mu^-1 N(a/b),    R=mu N(c/b).
The two v90 tangencies, homogeneous in these products,
give (T-P)²=4R and (T-R)²=4P.
If P=R, N(y)=P², so P is a norm (the norm quotient
has exponent 3). If P != R, subtraction gives
2T=P+R+4; put z=(R-P)/4. Then
    P=(z-1)², R=(z+1)², T=z²+3,
    N(y)=(z²-1)².
All quantities are nonzero as required, and v101
applied to M/F' gives z-1 a norm. Thus P again is
a norm. In either case mu is a norm from its
displayed expression in P. So res(beta)=0 in Br(F').
Restriction-corestriction gives 4 beta=0, hence
beta=0 since 3 beta=0. This establishes splitting
over the original F for the selected period point.
No unproven synthetic or tensor geometry theorem
is needed in this argument. Under restriction to F',
J tensor_F F' is M x M, exactly the two cubic-norm factors.

## 4. Consequence and limits

The split plane has degree-six branch divisor over F
and line bundle O(3), so the double cover and its
minimal resolution have an F-model. Geometrically
it is the normalized period target (ordinary double
points resolve over F). Its entire transcendental
representation potentially matches W by the cycle
comparison. By the same strong absolute irreducibility
and symmetric pairing argument of section 1, the
remaining scalar character is quadratic. A quadratic
twist of the double cover multiplies the transcendental
representation by that character: the deck involution
acts as -1 on the transcendental lattice, since the
invariant cohomology is algebraic. Hence one twist
over F realizes W at the comparison prime, and compatible
systems extend equality by Frobenius and Chebotarev.

The unordered plane now splits but the order-six field
of a single line cannot collapse to E. Choose the actual
graph pairing among the three and set J=E(sqrt(m)).
An equation has the form
    Y² = delta Norm_{J/F}(aX+bY0+cZ),
or, writing the coefficients over E+E sqrt(m),
    Y² = delta Norm_{E/F}(ell0² - m ell1²).
This is a *fixed-F existence result for the known v36
target*, with the correct A4 descent and a finite list
of coefficient field types. It is not yet an algorithm
with bounded search time, no actual a,b,c,delta are
computed, and it does not prove Eichler–Shimura for
unknown Bianchi forms. With the known algebraic target
projector one can nevertheless dovetail exact enumeration
of the line vectors and algebraic correspondence
certificates as in v99: the existence proof provides a
positive termination witness, not a practical bound. Once
a correspondence is found over a finite normal extension,
compare its Galois conjugates on the one-dimensional Hom
line to recover the quadratic character, and twist.
The three-primary discriminator axes also give a useful
twist check: since the two pentagon classes are fixed, the
two axis characters of the NS lattice at 3 must agree;
the ratio with the scalar target character at 3 is the twist. The next task is explicit
algebraic coordinates over one of the J_pi and
a direct Euler/half-spin comparison.

## References and dependencies

See v89 (star gluing), v90 (two tangencies), v99/v102
(algebraic period construction and integral Hodge
comparison; André/Floccari, K3 global Torelli),
v101 (classical Hasse norm theorem), v103 (exact
residual computation). The synthetic arithmetic
cohomology preprint motivated the v100 descent work,
but the proof here invokes classical theorems only.
Independent internal audits do not establish global
priority or substitute for external peer review.
