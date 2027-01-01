# Saturated reduction and stronger direct Klein bound: at most three rational points

An additive arithmetic step after the exact rank-two and
p=5 first-order Chabauty certificates bianchi-klein-q-generators
and bianchi-klein-direct-p5. We prove the direct degree-three
plane quartic benchmark has at most three rational points,
with only one remaining disk not represented by a known point.
This is not yet an all-point classification.

## 1. Exact division by 3 of one generator

Use the rational divisors and notation of the preceding
certificates: P0=(0:1:0), P1=(3:−7:2), the degree-three R
with 5x³+x−4=0, y=x², and a hyperplane section H. Let
G0=[R−3P0], G1=[P1−P0]. The exact triangle cubic relation
proved G0=[2T−6P0], for a flex triangle T, and the three
flex tangents give 4T∼3H. Consequently

    2G0 = 3[H−4P0],
    G0 = 3 A,  A=G0−[H−4P0]=[R+P0−H].

This is an actual rational divisor class, not an inferred
3-division from finite reductions. The rank two subgroup
<A,G1> still has finite odd index, smaller than <G0,G1> by
exactly three (the previously verified Jacobian torsion is zero).
Its index is prime to5 by the previous exact p5 formal log
independence proof, which is unchanged by this prime-to-5
index improvement.

The modified km.py implements [H−4P0] as the difference of
section spaces vanishing on H+4P0 and 8P0. For the former
space, multiply cubic sections vanishing to order four at
P0 by the defining hyperplane z. This imposes the actual
intersection multiplicities even though H meets P0. It
checks exact equality [3]A=G0 in every finite ring used.
All the KM group arithmetic and its flatness/primitive-kernel
justification is that of the independent p5 certificate.

## 2. Certify all needed saturations

The small plane model is smooth modulo3,5,11,17 by explicit
Groebner tests. Counts over the first three residue field
extensions and Newton identities give Jacobian orders

    p=3:28, p=5:156, p=11:1400, p=17:4914.

At p3 the formal logarithm calculation modulo9 with the new
basis A,G1 gives coordinates

    log([28]A)/3 mod3 = (2,1,1),
    log([28]G1)/3 mod3 = (1,0,2).

They are independent in the tangent basis defined by the
three noncollinear curve residue lifts (0,1,0), (6,1,1),
(1,1,2). As in the justified p5 computation, enumerate
all 27 formal first-kernel classes and exact comparisons.
Because [28] kills the full reduction, any global rational
division by 3 of a nonzero mod3 combination would give zero
formal coordinate mod9, a contradiction. Thus <A,G1> is
3-saturated. No BSD or analytic rank assumption is used.

For any prime l dividing N=#J(F_p), an l-divisible global
class has zero reduction after multiplying by N/l. Test
all l² residue coefficient combinations of A,G1 by exact
finite-field KM addition and zero tests. The kernels in the
following cases are the stated one-dimensional lines:

    l=7,  p=11: b=a,
    l=7,  p=17: b=5a;
    l=13, p=5:  b=7a,
    l=13, p=17: b=6a.

In each pair the intersection is only the zero vector,
which proves 7- and 13-saturation, respectively. We already
have 2-saturation (independent mod2) and the 5-saturation
from the previous formal log proof. In particular the
index is prime to every prime dividing 156. Therefore the
reduction of the whole Mordell–Weil group in J(F5) is equal
to the image of the known subgroup: if d is the index, d
acts invertibly on the finite reduction group and d times
any global class is already in the subgroup.

## 3. Exact Mordell–Weil sieve at p5 and combination

residue-generic.py computes the exact image in J(F5). Both
A and G1 have order 52 there and generate a single group of
size 52; this is the full global MW reduction, not merely a
known subgroup upper/lower approximation. It enumerates
all cyclic cosets via prime-to-identity primitive comparison
in the section-space arithmetic. For each of the six points
of the reduced curve, test the class [Q−P0]. The compatible
ones in first-unit homogeneous normalization are only

    (0:1:0), (1:0:4), (1:1:4), (1:4:4).

The other two residue disks (1:3:2) and (1:3:3) cannot
contain rational points. The previously independently
verified p5 Chabauty annihilator excludes (1:0:4) (nonzero
constant term and zero linear reduction) and gives at most
one rational point in each other disk (unit linear term).
Combining, the only possible disks are

    (0:1:0) — contains P0,
    (1:1:4) — contains P1,
    (1:4:4) — no rational point found so far.

Each has at most one rational point. Thus unconditionally

    2 ≤ #C_direct(Q) ≤ 3.

The unknown disk's first-order p5 candidate has local
parameter digit 4 with base lift (1,9,4), and its rational
Mordell–Weil coefficients in the saturated basis A,G1 would
be (1,4) modulo5, as verified by the new log coordinates.
This is a useful further sieve constraint, not a proof of
a third rational point or its absence.

## Replay

Run from the common root after the preceding p5 certificate:

    bash bianchi-klein-direct-mw3/run.sh

The previous p5 certificate is immutable and its rank plane
is unaffected by replacing G0 by its rational third. The
new proof independently verifies every arithmetic step
needed for the saturation and residue restrictions.
