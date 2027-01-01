# Exact p=5 Chabauty first-order annihilator for the direct Q Klein curve

This is a further arithmetic certificate on the exact rank-two
Jacobian of the direct Klein benchmark co2 (v429). It improves
its upper number of rational points to **five** (two known).
It does not yet classify all rational points.

## 1. Finite reduction and explicit generators

The small direct Halberstadt–Kraus plane model F and the exact
Mordell–Weil generators are those of bianchi-klein-q-generators:

    P0=(0:1:0), P1=(3:−7:2),
    R: 5x³+x−4=0, y=x², z=1,
    G0=[R−3P0], G1=[P1−P0].

The rank is exactly two, and their span has finite odd index.
The present argument does not assume saturation at 5.
The exact Groebner smoothness test good.py verifies good
reduction of the small plane quartic mod5. count5.gp counts
all affine roots and infinity points over F_{5^m} for m=1,2,3:
6,36,126. Newton identities and the genus-three reciprocal
Weil polynomial give #J(F5)=156. In particular [156] of
**any** Q5-rational Jacobian point lies in the formal kernel,
and 156 is prime to 5.

## 2. Exact Khuri–Makdisi section-space group computations

km.py is the same section-space method used in the earlier
negative genus-three curve certificates, here over Z/25 or
F5. All arithmetic is modulo the chosen ring; unit-pivot
checks, dimension checks and exact subspace containment are
used, not floating precision. Let H be the hyperplane section
of the plane quartic, L=2H of degree8≥2g+1. Use V_n=H⁰(nL),
with homogeneous plane polynomials of degree 2n reduced
modulo the quartic and a unit leading coefficient. Represent
an effective degree8 divisor D by W_D=H⁰(2L−D); its relative
class is [D−L]. The zero representative is a section of L
times all V_1. Standard Khuri–Makdisi multiplication uses
surjectivity of the product for two degree8 line bundles
(≥2g+1). Specifically, from A=W_D and B=W_E:

- their products span W=H⁰(4L−D−E), dimension14;
- divide by the basepoint-free V_1 using exact multiplication
  containment, obtaining U=H⁰(3L−D−E), dimension6;
- choose a primitive section s in U. Its residual divisor C
  has degree8 and D+E+C∼3L;
- compute H⁰(2L−C) as all v∈V_2 with vU⊂s V_2.

This is the flip (negative sum); flipping again gives addition.
The last containment is equivalent to vanishing on C because
U as the full degree8 line-bundle section space is basepoint-free.
The same line-bundle arithmetic works over Z/25 by reduction,
flatness of the high-degree section spaces (H¹=0), and
Nakayama. All products' expected ranks and exact bases are
verified; the computed kernels are checked by multiplication.

A divisor class is zero iff a primitive section f∈V_1
exists with f V_1⊂W_D, since then its divisor is D of degree8.
For comparison, precompute W_C of the inverse class of E,
then D and E are equal as classes iff there exists primitive
f∈V_2 with fV_2⊂W_D·W_C. Both tests are exact linear tests:
modulo the residue field the candidate line of sections has
dimension at most one (degree-zero line bundle). If it has
dimension one, fix one free unit coordinate to 1, solve
unit pivot rows over Z/25 and check all remaining rows. This
also tests equality over Z/25, not only equality of reductions.

The representative for [Q−P0] is the difference of the
spaces vanishing on 7P0+Q and on 8P0. In a disk containing P0
where the two sections coalesce, conditions are imposed by
the exact length8 local divisor t⁷(t−δ), using jets (δ∈5Z/25,
so δ²=0). It is not treated incorrectly as two disjoint
conditions. For G0 there is a similar important denominator
issue at 5: R's x-polynomial is not monic integral in z=1.
Instead write s=1/x and use the chart y=1, where

    R=(s:1:s²),   s³−s²/4−5/4=0.

This is a monic flat length-three algebra modulo25, and exact
coordinate ring evaluation imposes all multiplicities. Its
reduction has a double point at P0 and a distinct remaining
point, but neither equals the reduction of P1. Therefore use
representatives 5P1+R and 5P1+3P0 (disjoint supports in the two
summands, rather than padding R with P0). Their difference
is G0. The computed spaces have dimension6 as required.

## 3. Actual formal logarithm plane, no unknown parity assumption

The group kernel J(Z/25)→J(F5) is canonically a three-dimensional
F5 tangent space via normalized logarithm log/5. For a lift Q
of a smooth F5 curve point, a change by 5 in a local parameter
represents its Abel–Jacobi tangent vector in this kernel.
formal.py chooses the lifts

    (0,1,0), (1,0,4), (1,23,2)  in Z/25.

Their reductions are noncollinear (exact rank-three matrix),
so the three corresponding Abel–Jacobi tangent vectors form
a basis: canonical differential evaluation on a smooth plane
quartic is given, up to a nonzero local scalar, by its
projective canonical coordinates. The script lifts each tangent
move by unit-derivative Hensel and checks its group order
annihilated by 5. It enumerates all 125 combinations as actual
section-space classes in the formal kernel, checks unique
matches for every formal class used below, and obtains

    log([156]G0)/5 mod5 = (2,2,3),
    log([156]G1)/5 mod5 = (3,4,2)

in this very basis. They are independent; the nonzero
annihilator covector modulo5 is (2,0,2). Since G0,G1 span
J(Q)⊗Q, their actual logarithms span the full two-dimensional
Q5 linear space of all rational Jacobian logarithms even if
the index were divisible by 5. The independent normalized
reductions also ensure that this annihilator has a primitive
integral lift with exactly the displayed reduction. Thus
all rational points satisfy this annihilating logarithm equation.

As an additional consequence this calculation **certifies
5-saturation of <G0,G1> in J(Q)**: if a nonzero combination
mod5 were 5R0 for a rational Jacobian point R0, after multiplying
by 156 the point [156]R0 is in the formal kernel. Its fivefold
multiple is zero modulo25 in that formal kernel. The two
independent computed log coordinates rule this out. This
argument uses all-reduction annihilation, not any assumed
rank of a finite reduction subgroup.

## 4. Every Q5 residue disk and exact upper bound

For each of the six F5 points, lift Q to Z/25 using a unit
partial derivative, and compute the formal class [156](Q−P0)
and the formal tangent of a one-step move of Q (parameter
increment 5). Evaluate both via the exact kernel comparison
above. For the logarithm annihilator, normalize by 5 and
write the local parameter as 5s. The reduction of the resulting
analytic equation is the displayed constant plus its displayed
coefficient times s, the tangent coefficient multiplied by
156 mod5. All computations use the same tangent basis and
normalization.

    disk         constant   coefficient    possible digit s
    (0,1,0)         0            2                0
    (1,0,4)         3            0                none
    (1,1,4)         1            4                1
    (1,3,2)         2            2                4
    (1,3,3)         2            4                2
    (1,4,4)         1            1                4

The analytic assertion here has a direct integral justification.
Over the good abelian scheme a primitive invariant differential
pulls back to an integral regular differential on a smooth
curve disk. The logarithm of [156] of a relative Abel–Jacobi
path is 156 times the intrinsic local integral, with a constant
given by [156](Q−P0) in the formal group. In the scaled
parameter 5s, after dividing by 5 its degree-k integral
coefficient for k≥2 is divisible by 5, since
k−1−v5(k)≥1. Thus the normalized analytic expression is a
restricted integral series whose constant and linear terms
reduce to exactly the computed first-order equation. A disk
with nonzero constant and zero linear reduction has no
zero at all. A disk with unit linear coefficient has at
most one Q5-zero by Strassmann (or the strict Hensel uniqueness
of this function; all higher coefficients divisible by 5).
This argument uses no uncomputed global Coleman periods or
assumption on the rational residue subgroup.

Consequently

    #C_direct(Q) ≤ 5.

The known two points occur in transverse disks; the other
three allowable disks may or may not contain rational points.
The certificate is not an all-point classification or a claim
of three additional points.

Replay from the common workspace root:

    bash bianchi-klein-direct-p5/run.sh

All auxiliary input is the exact F model, R and the explicit
P0/P1 divisors already certified by v429.
