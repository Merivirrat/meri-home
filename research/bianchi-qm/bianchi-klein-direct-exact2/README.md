# Complete rational point classification of the direct Q Klein benchmark

For the direct level-seven twist co2 of the Q control, the rational
point set is exactly the two known points on the small
Halberstadt–Kraus model:

    C(Q) = { [0:1:0], [3:−7:2] }.

This is a complete unconditional arithmetic proof for this specific
modular genus-three curve, not a bounded search or a statement
about all twists. Both points represent previously known mod7
congruence examples. No corresponding all-point result for co1
or the imaginary-quadratic controls is claimed here.

The proof uses the exact rank-two Mordell–Weil result in
bianchi-klein-q-generators, the already verified first-order
p=5 Chabauty calculation in bianchi-klein-direct-p5, and one
additional exact reduction at p=11. In fact it needs **only**
5-saturation of the original known generators, not the more
extensive odd-prime saturation results of the separate MW
certificate. The entire numerical p5 and p11 calculation is
reproducible here.

## 1. Curve, original basis and 5-saturation

The exact small model is

    -x⁴+7x³z+3x²y²-3x²z²-6xyz²
      +5xz³+2y³z-3y²z²+2yz³-4z⁴=0.

The rank-two basis is the ORIGINAL pair (not its later 3-division):

    G0=[R−3P0], G1=[P1−P0],
    P0=(0:1:0), P1=(3:−7:2),
    R: 5x³+x−4=0, y=x², z=1.

The exact independence proof in the cited companion package gives
finite index in J(Q). Good reduction of the displayed model at
5 and 11 is independently verified by Groebner smoothness checks.
Exact exhaustive residue root counts over first three finite-field
extensions give:

    p=5:  [6,36,126],   #J(F5)=156;
    p=11: [12,122,1536], #J(F11)=1400.

The full section-space arithmetic is as justified in the p5
certificate (same code, exact unit pivots/rank/primitive membership
checks over F_p and Z/p²). The p5 formal tangent basis is defined
by the three noncollinear residue point lifts (0,1,0),(1,0,4),
(1,23,2) modulo25. Its full 125-element kernel is enumerated.
The actual formal logs after multiplying by156 are

    h0=log([156]G0)/5 mod5 = (2,2,3),
    h1=log([156]G1)/5 mod5 = (3,4,2).

Their independent reductions imply the annihilator line mod5 is
(2,0,2), as well as 5-saturation: a global rational division by5
of a nonzero coefficient combination modulo5, multiplied by156,
would be five times a formal element, hence zero modulo25, which
these independent vectors exclude. Thus for any rational Jacobian
class D, its coefficients with respect to G0,G1 are 5-integral
in the sense that there is an integer d prime to5 and integers
a,b with dD=aG0+bG1. Its two coefficients modulo5 are well-defined
by division by d modulo5.

## 2. Actual p=5 local candidate coefficients

The previous exact log annihilator calculation implies no rational
point in disk (1:0:4) and at most one in each of five remaining
disks. This follows from the normalized local integral equation
in the parameter 5s: all coefficients of degree≥2 are divisible
by5 (k−1−v5(k)≥1), so the computed mod5 constant/linear terms
give either no zero or a unique possible digit with a transverse
unit coefficient. A primitive lift of the annihilator exists
because the two logs' first-layer coordinates are independent.

The present formal.py additionally reads off **the global
Mordell–Weil coefficient pair modulo5** in each allowable disk.
If the base lift has normalized formal class v and one parameter
step has tangent vector e, the allowable digit s determines the
vector v+156*s*e modulo5. Express it in the independent plane
spanned by h0,h1: the unique coefficient pair equals the actual
rational D=[P−P0]'s pair modulo5 by the preceding saturation.
The precise results are:

    F5 disk        first digit s    (a,b) mod5 in G0,G1
    (0,1,0)               0                 (0,0)
    (1,0,4)          no candidate
    (1,1,4)               1                 (0,1)
    (1,3,2)               4                 (1,1)
    (1,3,3)               2                 (0,2)
    (1,4,4)               4                 (2,4).

The first and third disks contain P0 and P1, respectively;
transversality proves there is at most one rational point in
each. It remains only to exclude the three final coefficient
pairs (1,1),(0,2),(2,4). This does not require computing any
higher-precision p-adic point or unknown rational point heights.

## 3. Exact independent 5-primary projection at p=11

The entire 5-primary subgroup of J(F11) has order25 because
#J(F11)=1400=56·25. Multiplication by56 annihilates the prime-
to-5 part of J(F11). Let X=[56]G0 and Y=[56]G1. lastdisk.py
computes these actual group classes by the same exact section
space arithmetic over F11. It verifies [5]X=[5]Y=0 and **all 24
nonzero combinations** modulo5 are nonzero. Thus they generate
all 25 elements of the full 5-primary group, which has exponent5.

For any rational point P with D=[P−P0] and pair (a,b) modulo5
as recovered from p5, the reduction of [56]D at F11 is aX+bY.
Indeed multiply the equality dD=a'G0+b'G1 by56 and reduce;
d prime to5 is invertible on the 5-primary subgroup of exponent5.
Therefore the identical coefficient pair must occur among the
5-primary projections of the **twelve actual F11 curve points**.
No saturation at any other prime is needed.

The independent computation lastdisk.py visits all twelve points,
projects each [Q−P0] by56 and compares it against every group
combination of X,Y. The set of coefficient pairs occurring is

    {(0,0),(1,0),(4,2),(0,1),(3,4),(0,3),(4,0)}.

None is (1,1),(0,2),(2,4); all three possible extra p5 disks
are thus ruled out. These are actual finite-field group equality
checks, not the absence of small integral coordinates or a
heuristic point search. Combining with the transverse p5 disks
containing P0 and P1 proves precisely the rational-point set stated
at the beginning.

## Replay

    bash bianchi-klein-direct-exact2/run.sh

The program checks the finite reduction orders, the exact p5
formal coefficient pairs, and all F11 5-primary point projections.
Its conceptual inputs are the independently proven rank and the
specified rational divisors, with all local integration and
section-space identities reviewed in the companion proof.
