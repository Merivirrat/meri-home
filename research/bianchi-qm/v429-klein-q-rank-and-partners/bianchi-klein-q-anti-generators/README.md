# Exact rank two on the opposite-pairing Q Klein control

Companion to bianchi-klein-q-generators: the identical explicit
Poonen–Schaefer–Stoll triangle descent proves two independent
rational Jacobian classes on the co1 (opposite-pairing) curve.
With the separate rigorous 7-adic refined upper bound of 2
(bianchi-klein-fano-selmer/P7.md), its Jacobian rank is exactly
2. This is an explicit subgroup of odd index, not a proof of
all rational points on the curve.

## 1. Exact small model and points

For E:y²=x³−x+1 the anti-congruent small model from PSS §7.2
eq.(7.6) is

    F = -x⁴+(-2y-12z)x³+(-30y²-6z²)x²
        +(2y³+12zy²+18z²y)x-16y⁴-34zy³
        +6z²y²+8z³y+3z⁴.

The root's exact dual-canonical pairing transformation from the
v424 source co1 is Aanti=[[0,441,0],[0,0,−16464],
[−13,0,−45962]], with F(Aanti·X)=−3 co1(X). The two rational
curve points are P0=[−1:−1:1] and P1=[12:−21:20], checked
by the scripts. No claim about historical novelty of the
second elliptic congruence partner is needed for this rank proof.

## 2. Explicit independent classes

Use the same proof as in bianchi-klein-q-generators (whose
README gives detailed PSS references and the general reasoning).
In particular PSS Prop.11.1–11.4 and §11.2 in
https://math.mit.edu/~poonen/papers/pss.pdf are the primary
prior art for the triangle/fake descent method.

flex.gp checks no flexes on z=0 and computes the irreducible
degree-24 flex resultant with an exact linear y relation. Thus
the eight flex triangles are transitive. triangle.gp computes
the actual tangent three-cycle, checks distinct x-coordinates,
solves the nine exact tangent/P0 conditions for the ten cubic
monomials over the flex field, and checks each of the three
flex contact multiplicities is exactly two and the contact at
P0 exactly three. Here P0 is affine; its gradient in x,y is
(38,20), so the local x-parameter series for y through third
order is uniquely computed by Taylor substitution into F.
As before the normalized cubic is invariant under the
triangle stabilizer and defined over its triangle field A.

residual.gp computes the exact affine intersection resultant
of degree twelve, removes (x+1)³ for the rational point P0,
then the squared product of the three flex x-factors. The
remaining rational degree-three divisor R is explicitly

    288561066221 x³ + 484946242697 x² + 83760067651 x
        - 170547037925 = 0,
    y = (288561066221 x² + 273890579556 x -191546526795)
        / 113270756965,
    z = 1.

The cubic is irreducible and separable, the y-coordinate is
of degree two in x, and exact substitution verifies both the
quartic and the triangle cubic vanish there. Therefore the
residual points are noncollinear, and the divisor is rational.
The cubic and triangle tangent divisor relations again give

    D0 = [R−3P0] = [2T−6P0] ∈ J(Q).

This has the nonzero true Kummer class σ↦[σT−T] since there
is no odd-sized Galois orbit of the eight triangles, and has
zero fake image by PSS Prop.11.3–11.4.

To distinguish D1=[P1−P0], move it by the principal divisor
of (x+z)/(20y+21z). Both lines are transverse at the indicated
point and have no infinity point on F (their infinity
intersections would be [0:1:0] and [1:0:0], respectively,
which are not on F). The two exact residual monic cubics are

    y³+5y²/4+y−1/2,
    x³+21x²/2+363x/8+140841/4000.

Two exact resultants with the normalized triangle cubic give
a representative a in A* for the fake image; both resultants
are nonzero, so the moved divisor is disjoint from its support.

At the rational prime461, independent.gp checks there is no
leading-coefficient, polynomial-discriminant or denominator
exception. The six distinct degree-one roots of the flex
polynomial and exact quadratic symbols of a are

    roots   [115,120,126,177,245,448]
    symbols [ +1, +1, +1, -1, -1, -1].

As in the companion proof, a rational times a square would
have even rational p-valuation here and, after removing that
square power, the same residue symbol at every degree-one
place. Thus a is not in Q* times the squareclasses of the
flex field, a fortiori not in Q*·A*², proving the nonzero fake
image of D1. Therefore D0,D1 are independent mod2.

## 3. Exact rank and scope

The previously certified p7 local quotient refinement gives
rank J(Q)≤2; there is no J[2](Q) by the full transitive PGL2
2-torsion action. The two explicit independent classes just
constructed prove

    rank Jac(co1)(Q) = 2,
    <D0,D1> has finite odd index in Jac(co1)(Q).

Together with the separately certified co2 result, both
orientations in the Q benchmark have exact rank two and
explicit rank-spanning divisors. No corresponding exact rank
is claimed for the Gaussian control. A subsequent Chabauty
calculation can use these divisors, but complete rational point
classification has not yet been shown.

Replay from the common workspace root:

    bash bianchi-klein-q-anti-generators/run.sh
