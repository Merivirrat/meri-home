# v118 — Explicit inverse Prym pencil and a function-field construction of the degree-16 correspondence

30 December 2026. Root symbolic/finite-field calculation and
independent native GPT-6.2 Astra Ultra geometric review.
This follows the exact six-line model v112 and the existential
half-spin QM descent v116. We turn the inverse Prym route of
v99 into explicit arithmetic input for the actual candidate:
a genus-five cyclic-four cover, coordinates for the degree-16
map from its product to the K3, and an exact finite reduction
square witness which lifts by a 2-torsion specialization
argument. Algebraic elimination of the resulting correspondences
on the Jacobian/Prym to get genus-two equations remains undone.
The v36 target is not yet identified.

## 1. The paired-line pencil works for the exact model

In v112's triangle coordinates, set Y=1,Z=t,X=r.
Let c_i^±=beta_i(1±sqrt(r_i)) be the six slope constants,
with the branch forms X_(i−1)−c_i^±X_(i+1).
Omit the first pair. Write
    A=c1+, B=c1−, C=1/c2+, D=1/c2−.
The four other intersections in the pencil fiber are
    A t, B t, C, D.
The omitted fibers are t=c0+,c0−. Put
    N(t)=(B t−C)(D−A t),
    H(t)=(B−A)(D−C)t,
    ell=lambda(t)=N(t)/H(t),
    Delta(ell)=(BD+AC−ell(B−A)(D−C))²−4ABCD.
These are explicit algebraic expressions in the splitting field
of the v112 line model. The critical values ell_+,ell_− are the
two roots of Delta; u_+=lambda(c0+), u_−=lambda(c0−).
The exact mod6047 test on all three b-embeddings gives
degree2 lambda, no repeated critical roots, and the four
values ell±,u± distinct and outside 0,1,∞. In particular
all the corresponding characteristic-zero nonvanishing
conditions hold. See prym_pencil.py/log. No numerical period
evaluation is used.

Construct
    E: y²=Delta(ell)(ell−u_+)(ell−u_−)
    E': v²=(N−u_+ H)(N−u_− H).
E'→E is an étale double cover, with
    ell=N/H, y=(N'−ell H')v/H,
verified by the discriminant identity. Apply Paranjape's
inverse construction, [Compositio Mathematica 68 (1988),
§§2–4, especially pp.18–20](https://www.numdam.org/item/CM_1988__68_1_11_0.pdf).

For convenience use Legendre coordinates on E:
    x=k(ell−ell_−)/(ell−ell_+),
    k=(u_+−ell_+)/(u_+−ell_−),
    kap=k(u_−−ell_−)/(u_−−ell_+),
    y_E²=x(x−1)(x−kap).
Choose O at ell_+, M=(0,0) at ell_−. Take points s12,s13,s14
over infinity,1,0. Pick p1 with 2p1=s12+s13+s14, and
p2=s12−p1,p3=s13−p1,p4=s14−p1. Then sum p_i=O.
Take Q with 2Q=M. For a chord/tangent line ell_AB and
vertical v_S=x−x_S, let f_AB=ell_AB/v_(A+B).
If S=p1+p2, define
    f_D=f_(p1,p2) f_(p3,p4) v_S
        =ell12 ell34/v_S,
    f4=(f_(Q,Q))² v_M=(f_(Q,Q))² x.
The explicit genus-five curve is
    C: u⁴=f_D²/f4
over the displayed Legendre E, normalized and completed.
The divisor of the right side is 2 sum(p_i)−4(O+Q);
the associated nonsquare class gives the étale intermediate
quadratic E', and four inertia-2 branch points give genus5.
All choices are finite separable algebraic operations.

## 2. Rational coordinates on C×C and the moving-line norm identity

Let (P,u_P),(Q0,u_Q0) be two independent points on C,
using Q0 to distinguish the variable from fixed Q above.
Set R=P+Q0 on E. On the dense open with finite distinct
x coordinates, write the chord through P,Q0,−R as
    y_E=m x+d, d=−y_R−m x_R.
Let g=f_D/f_(Q,Q) = x ell12 ell34/(v_S ell_QQ).
On C we have z_P=sqrt(x_P)=g(P)/u_P², and likewise z_Q0,
directly from u⁴. The monic quadratic for x_P,x_Q0
is obtained by dividing
    x(x−1)(x−kap)−(m x+d)²
by x−x_R. Its constant is d²/x_R. Hence
    z_R=d/(z_P z_Q0), z_R²=x_R,
a rational function on C×C (choice of sign only affects
the deck translate of the étale intermediate cover).

The derivative sqrt of Delta(ell(R)) is
    delta=(B−A)(D−C)(ell(R)−ell_+) z_R / sqrt(k).
Using the quadratic formula in N(t)−ell(R)H(t)=0 with this
sqrt yields a rational function t on C×C. The base point
(R,z_R) is in E', with y_E(R) determined by v as
    y_E(R) = sqrt(k(k−1)(k−kap)) (N'−ell H') v
              / ((B−A)(D−C) H (ell−ell_+)²).
This identifies the explicit quartic E' with the intermediate
elliptic double cover z_R²=x_R.

For each fixed p_i put
    m_i = (y_(p_i)+y_R)/(x_(p_i)−x_R).
Then the four sections in the chord-slope coordinate m
have cross ratio ell(R). Indeed the collisions occur at
the pairs of opposite sums ±s12,±s13,±s14, giving exactly
the specified pole, one and zero of the degree-two function
ell. This also follows from the ruled-family construction
in Paranjape; the finite-field replay below verifies the
rational function equality. Let r_i=(At,Bt,C,D).
The inverse Möbius transformation
    m=(alpha r+beta)/(gamma r+delta0)
taking r_i to m_i is given by
    a_m=(m2−m3)/(m2−m1), a_r=(r2−r3)/(r2−r1),
    alpha=a_m m1−a_r m3, beta=−a_m m1 r3+a_r m3 r1,
    gamma=a_m−a_r, delta0=−a_m r3+a_r r1.
Its inverse gives r on C×C; equality at the fourth
section follows from the cross ratio.

Let U=u_P u_Q0 and m_Q be the analogue of m_i for fixed Q.
There is the exact identity
    U² = −g(R)/z_R · ∏_i(m−m_i)/(m−m_Q)².      (*)
To prove it, compute the norm of rational functions on
the moving quadratic algebra for x_P,x_Q0. If
q(x)=x²+q1 x+q0 is that algebra's polynomial, then
    N(a x+b)=a²q0−ab q1+b².
As u_P²u_Q0²=g(P)g(Q0)/(z_P z_Q0) and
z_P z_Q0=d/z_R, this gives
    U²=(d/z_R) N(ell12) N(ell34)/(N(v_S) N(ell_QQ)).
The roots of the line norms are the slopes through their
three intersection points with E, counted with multiplicity.
The roots corresponding to S,−S cancel the vertical norm;
the root from −M=M in the tangent norm cancels d.
The remaining roots are the four m_i and the double pole
m_Q. As m→∞, one moving point tends to O and the other
to R. The leading coefficients of the line and vertical
norms are the corresponding function values at R, giving
−g(R)/z_R. This proves (*). The independent p137
integer-field test norm_formula_control.py verifies 9,580
exact evaluations of the identity, including both signs
of various R on the finite curve.

## 3. The base squareclass and a verified specialization witness

Define C_m=∏(alpha−gamma m_i). In the r coordinate (*)
becomes
    U² = −g(R)/z_R · C_m · ∏(r−r_i)
         / [(gamma r+delta0)²
            ((alpha−gamma m_Q)r+beta−delta0 m_Q)²].
The actual double-plane polynomial is V(t)∏(r−r_i) with
    V(t)=−43 c2+ c2− (t−c0+)(t−c0−).
The sole remaining squareclass is a scalar function on E':
    G = V(t) / [−g(R)/z_R · C_m].
A square root of G in the E' function field (after a
constant extension) gives the explicit cover coordinate
    w = sqrt(G) U (gamma r+delta0)
        ((alpha−gamma m_Q)r+beta−delta0 m_Q).
Substitution gives w² exactly the v112 polynomial.

An actual finite reduction was found at p=137, b=99,
the resolvent roots (86,13,37), slope pairs
    (49,18), (8,59), (128,133),
critical values (136,122), omitted images (17,120).
The Legendre coefficients k=129, kap=136, with four
branch points
    (6,22),(21,46),(117,69),(92,132)
and Q=(37,36) on E/F137. Each s choice and halving
condition is obtained by exact elliptic arithmetic;
2Q=M, sum p_i=O. The function-field arithmetic
in prym_map_control.py verifies the exact cross ratio
and produces a square root of 3G in F137(E'). Since
3 is nonsquare in F137, this is a square witness over
the quadratic constant extension. The full rational
functions for the root and G are stored in
prym_square_witness.json and checked by multiplication.
The coefficients are finite-field data, not claimed as
characteristic-zero rational functions.

## 4. Why the squareclass lifts, geometrically

This is the geometric lifting step, not inference from
a finite trace match. Lift the explicit finite choices to
characteristic-zero algebraic numbers with their specified
prime above137: the cubics and square-root equations are
separable in the relevant loci, E is smooth and [2] is
étale, so Hensel gives the indicated choices (and they lie
in a finite number-field extension). All denominators of
the construction give nonzero rational functions after
reduction; E' has smooth projective good reduction.

The Schoen quotient W of C×C by (J,J^(-1)) and interchange
of factors, in Paranjape §3 pp.17–20, is a level-two
elliptic fibration over E' (with the usual resolution).
Its singular fibers are the twelve I2 fibers at the
four preimages of each of 0,1,∞; it is semistable.
The base coordinate obtained from z_R is one of the
two deck translates of the addition law on E', which
does not affect semistability.

The double-six-line fibration of X has six I2 fibers
at the remaining pair intersections and two I0* at
the two omitted lines, by the regularity in §1.
Base-changing it along E'→P1_t ramifies at precisely
the two omitted fibers and the other roots above u±;
the I0* become good and the twelve I2 are unchanged.
Thus this is also an everywhere semistable elliptic
fibration over E'. Over the function field of E' the
two branch-point sets on the projective fiber are
identified by the Möbius transformation above. The
two elliptic double covers therefore differ by the
quadratic twist G. At a characteristic-zero base
place, an odd twist valuation changes semistable
reduction into additive (I0↔I0*, I_n↔I_n*) and so
cannot occur when both elliptic fibrations are semistable.
Consequently div(G) is even everywhere; its half defines
a class of order dividing2 in Pic^0(E').

Use the smooth good reduction at the chosen place 137.
The displayed functions reduce to the nonzero finite
function G; specialization of their half-divisor class
is the half-divisor class of reduced G (vertical
constant factors do not affect the class, and horizontal
divisor multiplicities specialize). The exact finite
square witness makes that special class zero, even
over the residue algebraic closure. Specialization
is injective on prime-to-residue-characteristic torsion
of an elliptic curve, in particular on 2-torsion.
Therefore the characteristic-zero class is zero.
The divisor G has a square root up to a constant in
the E' function field; the constant can be adjoined by
a finite extension. This proves existence of the
specified rational function on the actual E', unlike a
mere numerical guess. To calculate it explicitly one
may compute half div(G) and solve its degree-zero
Riemann–Roch problem (principal divisor), then extract
the constant square root.

The functions (t,r,w) now give a dominant map C×C→X
over a finite number field. Dominance follows because
t varies with base point and r is a Möbius coordinate
on a generic fiber. The quotient construction has
degree8 onto W and degree2 from W to X after the
E' base change, hence degree16. This is a concrete
rational-function description up to a specified
principal-divisor square root, not merely a cohomological
existence result for a cycle.

## 5. Next exact geometric step

The two split pentagon conics in v112 can be computed in
the triangle chart from their five pair intersections
(solve a 5-by-6 homogeneous linear system). Match the
normalized compact-chart labels by the exact line
normalization of v112. Their two lifts to the double
plane are specified by the conic square constants
verified there (adjoin sqrt(−43) if needed).
Pull their difference divisors back via the explicit
(t,r,w) above. The resulting literal correspondences on
C×C act on J(C), and the genus-five Prym is the image
of the explicitly known cyclic-four projector.
The earlier half-spin endomorphism projector can then
be evaluated by composition of correspondences using
the group law and effective elimination. That computation
and resulting genus-two equations have not yet been done.
It is a promising constructive route to identifying
the geometric surfaces of v116 with the known target.
