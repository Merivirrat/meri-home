# v125 — Two orthogonal nodal-cubic axes of square −14 and a new D14 rank-18 family

30 December 2026. Following the obstruction and geometric proposal
of v124, we now produce an exact finite-field configuration with
two orthogonal splitting rational nodal cubics, each giving a
−14 anti-invariant axis. A full-rank characteristic-23 Jacobian
certificate lifts the incidence configuration to characteristic
zero, and independent fixed-line infinitesimal rigidity proves a
two-dimensional polarized moduli image. The generic member has
Picard number18 and rational transcendental quaternion norm
type B14. The second exact control at p31 certifies an arithmetic
characteristic-zero Picard18 K3 via an étale lift and a
noncyclotomic Frobenius quartic. Matching prescribed Bianchi
traces remains open.
This is a geometric family construction, not a modularity theorem.

## 1. Single rational nodal-cubic axis

A useful explicit parametrization of a nodal cubic is
    phi(s)=[s³+1:s:s²],
with node [1:0:0], preimages0,∞. Any line not through the node
pulls back to a degree3 polynomial with constant equal to
leading coefficient, so its three roots multiply to −1.
Choose distinct nonzero a,b,c for the high triangle's three
vertices. Its third roots on the high sides are
    x=−1/(ab), y=−1/(bc), z=−1/(ca).
The three leaf lines go through x,y,z and are tangent at
t1,t2,t3 satisfying t1²=ab, t2²=bc, t3²=ca.
The pullback of the six-line product is a scalar times
the square of the degree9 polynomial whose roots are
    a,b,c,x,y,z,t1,t2,t3.
The ratio of its values at the two homogeneous node
preimages is t1*t2*t3/(abc). Choosing signs to give −1
puts the local branches of the nodal cubic on opposite
lift components at both points above the node. Thus, for
generic distinct roots and regular branch arrangement,
the two strict lifts are smooth rational curves, meet
at the three simple tangencies and twice over the off-branch
node, and have difference square −4−2·5=−14.
The six branch intersections at the triangle and leaf
nodes do not intersect the two strict lifts with one
another after the standard A1 resolutions.

The computation uses the equally simple parametrization
x=s²−1, y=s(s²−1), z=1 of y²z=x²(x+z), with node
preimages s=±1. A high side through s,r has its third
root U, and a leaf through U tangent at v satisfies
v²+2Uv+1=0. The script nodal_cubic_axis.py finds an exact
single-axis example at p17 (all transversality and sign
conditions checked).

## 2. Search a second cubic in a finite linear/quadratic problem

Given those six lines, select a second triangle of
high lines and a matching of the three low leaves.
Its six marked pair intersections impose six linear
constraints on the 10-dimensional vector space of
cubics, leaving projective P³ in the regular cases.
On each leaf line, restriction of the cubic already
has one specified simple root, so the residual quadratic
must have discriminant zero. These are three explicit
quadrics in that projective parameter space. Enumerate
solutions over a small prime field. Require that a
candidate has a unique rational ordinary node off the
branch, that projection from it gives a nondegenerate
rational parametrization (coprime q2,q3), and opposite
signs over the node. Then compare its splitting signs
with the first cubic at all their remaining intersection
points. For the latter check we work in the residue
algebra of the intersection polynomial, so no need that
the eight off-branch points all be individually rational.
The relative sign ratio has constant square; the gcd or
quadratic conjugation calculation gives the number of
equal/unequal signs geometrically.

The exact control found at p=23 is:
  first cubic y²z=x²(x+z), chosen triangle parameters (4,8,11),
  third roots (3,5,20), leaf tangencies (10,19,16);
  six line row coefficients
    (1,3,12), (1,22,4), (1,21,13),
    (0,1,22), (1,8,5), (1,19,11).
  second cubic coefficients in the monomial order
    x^i y^j z^(3−i−j), i=0..3, j=0..3−i:
    (13,0,12,16,20,19,2,11,1,13),
  second node [1:21:4], second high triple (3,4,5)
  and matched leaves (2,1,0), indices starting at0.

Both cubic nodes are off all six lines and neither lies
on the other cubic (opposite evaluations 11 and13).
The first and second cubic have one shared marked pair
node and eight other geometric intersections, all simple
and off branch. Their square-root ratio constant is 10
in F23, a nonsquare; Frobenius interchanges the two
relative signs, giving four equal and four opposite
intersections, hence zero pairing of their difference
classes. Their tangencies are simple away from the
branch pair nodes; all three high sides pass through
three distinct marked points. At a common branch pair
vertex simple intersection of cubics implies their
strict lifts meet distinct exceptional points. Both
cubics have opposite node signs; the exact normalized
branch-polynomial square roots and pair signs are
checked by nodal_pair_search.py and pair_control.json.
This gives two perpendicular classes of square−14.

## 3. Characteristic-zero lifting and dimension

We impose the defining equations with the first nodal
cubic fixed. Variables are the three triangle vertices
s_i and three tangent parameters t_i, nine projective
coefficients of the second cubic (fix the first
nonzero coefficient), and two projective coordinates
of its node (normalize the first coordinate to1).
There are 17 unknowns and 15 equations:
- three t_i²+2U_i t_i+1=0;
- six marked pair-point incidence conditions for the
  second cubic;
- three discriminants of the residual leaf quadratics;
- three partial derivatives of the second cubic at its
  node (Euler's identity implies incidence).

The script lift_jacobian.py uses exact first-order dual
numbers mod23 and verifies that all 15 equations hold,
and the 15-by-17 Jacobian has rank15 with pivot columns
0..14 (the node coordinates are free). This proves a
smooth relative two-dimensional local incidence family.
Fixing those two free coordinates to integral lifts,
Hensel/étale algebraic specialization produces a
characteristic-zero point over a finite number field
with the indicated reduction. In particular the
nonvanishing regularity conditions (all 20 triple-line
determinants, separation of branch nodes, tangencies,
ordinary off-branch nodes, coprime normalization
forms, and simple off-branch cubic intersections)
persist. The branch restrictions are square because
all intersection multiplicities on the normalizations
are even; the relative lift signs specialize unchanged
(after finite extensions adjoining the constant square
roots). Thus the two perpendicular square−14 classes
occur on genuine characteristic-zero double-plane K3s.

To see that the family moves in two independent moduli
directions one cannot merely count cubic equations:
indeed the first graph's three projective tangency
quadrics alone may have a positive-dimensional fiber
before imposing nodality. Instead fix the six lines
and require each marked *nodal* cubic separately.
The incidence system now has eleven variables
(nine cubic coefficients, two node coordinates) and
twelve equations (six incidence, three tangency,
three gradients). Exact dual-number calculations
in nodal_rigidity.py give rank11 for BOTH marked
graphs at the finite example. Thus each marked nodal
cubic is infinitesimally rigid when the branch lines
are fixed. If a tangent direction of the two-dimensional
family were a projectively trivial deformation of the
line configuration, an infinitesimal projectivity
could freeze the lines, and both nodal cubic/node
deformations would then be zero. But our first
nodal cubic is fixed, and its projective stabilizer
has zero Lie dimension (normalization G_m, preserving
the two node preimages and the degree3 embedding,
gives just the cube-root scaling group and inversion).
The infinitesimal projectivity is zero; the triangle
and tangent parameters are determined by their marked
vertices, so that tangent direction is zero. By the
full-rank condition in characteristic23 the same
maximal moduli differential rank holds after lifting.

Consequently the characteristic-zero polarized
K3 moduli image has dimension2. The sixteen basic
divisors and two perpendicular anti-invariant axes
are independent, hence Picard rank at least18.
The Picard≥19 rank-strata in the complex K3 period
domain have dimension at most1, so a very general
member in our 2-dimensional incidence family has
exact Picard18. Its rational transcendental form,
after scaling by1/2, is
    <-1,-1,7,7>=−Nrd((-1,7)),
using the v124 Witt computation. The indefinite
quaternion algebra (-1,7) has discriminant14.
Thus an explicit algebraic incidence family for
D14 is now constructed, not just a rational lattice
existence assertion.

## 4. Arithmetic boundary

For the particular p23 control, direct finite plane
point counts give axis signs (-1,+1), determinant
of normalized T +1, S1=0,S2=3174, t1=0,t2=2116,
quartic (X−23)²(X+23)². It cannot prove an upper
bound18 on the Picard number of a chosen arithmetic
lift; this example is used for the smooth local
incidence and intersection certificate only.
A second finite-field configuration has now been found at p=31
after 211 candidates (108 nodal), independently checked by
p31_independent_count.py using a different normalization and
direct norm-character counts on F_31 and F_(31²).

    first vertices (2,10,20), thirds (6,15,8), tangencies (23,26,24)
    six lines (1,12,18),(1,11,16),(1,1,22),
              (1,28,6),(1,6,14),(1,26,8)
    second coeffs (23,8,3,28,2,3,20,18,1,7)
    second node [1:20:30]
    high triple (3,4,5), matched leaves (0,2,1).

The full pair data are pair_rank18_control_more.json. Both node
branches have opposite signs, each homogeneous square root has
nine simple zeros, the cubics meet once at a common branch
vertex and eight times simply off branch. The ratio squareclass
is nonsquare, giving four equal and four unequal signs.
The same 15×17 Jacobian has rank15 with columns0..14;
both fixed-line rigidity matrices have rank11.
Fix the second node coordinates to 20 and30 and the fixed cubic
coefficient to23. These explicit incidence equations and
the specified residual root define an algebraic étale point,
not merely a formal power series: after clearing denominators
the étale local solution over Z_31 embeds a number field in Q_31.
All marked geometric divisors extend after a finite extension;
the six-line double plane has simultaneous smooth resolution
at p31 since all fifteen pair nodes are ordinary and distinct.

The independent counts give S1=0,S2=−1178; the two axes are
exchanged by signs +1,−1 respectively. Removing the sixteen
basic divisor eigenvalues and the two axis eigenvalues gives
T1=0,T2=−3100. Orthogonal reciprocity forces determinant+1
since e2=1550≠0 (also checked by the 20-minor product).
The characteristic polynomial on the four-dimensional remainder is

    P(X)=X⁴+1550X²+923521.

P(31X)/31⁴ has no common factor with any cyclotomic polynomial
of degree at most four (orders 1,2,3,4,5,6,8,10,12).
Consequently the geometric Picard rank of the reduction is
exactly18: there are eighteen independent geometric divisor
classes and every divisor class over the algebraic closure
must have root-of-unity normalized Frobenius eigenvalue.
Injectivity of specialization on rational Néron–Severi
therefore forces Picard18 for the specified characteristic-
zero lift as well. Its transcendental rational form is B14
as above. The number field and coefficients are specified
implicitly by a finite étale system and selected residue root;
we do not yet give a minimal polynomial or a numerical
Bianchi identification.

## Scope and priority

This establishes an explicit arithmetic six-line K3 construction
with two orthogonal −14 axes and geometric Picard18. No
global priority claim is made; it implements the project’s v124
nodal-cubic proposal. It does not prove the generalized
Eichler–Shimura conjecture or identify an Asai representation.
