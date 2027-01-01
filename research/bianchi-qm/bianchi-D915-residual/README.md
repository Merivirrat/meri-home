# Exact source-only residual S3 reconstruction for four D915 labels

We treat K=Q(a), a^2-a+229=0, discriminant -915, level (9),
labels 2.0.915.1-81.1-b/c/d/e. These four sources have the
same mod-2 sequence. source.py extracts the exact rows from the
previously verified upstream manifest (file blob
2c5e6856f79177777ec6e953d1a1f7c7212f7535), checks their level
and parity equality, and writes target.gp.

This note establishes unique residual representation over F2;
characteristic-zero occurrence needs the separate first-discrepancy
comparison. The intrinsic coefficient-Schur proof already gives
an actual two-dimensional Q2 form and therefore a stable free
Z2 lattice for these sources.

## 1. Residual image S3, not C3

The odd trace at a good place above 7 implies an order-three
element in GL2(F2)=S3; the representation is consequently
irreducible over F2. Its image is C3 or S3. If the image is C3,
over F4 it is the direct sum of two inverse cubic characters.

At finite v not|2, the Artin conductor of either character is
at most half the source automorphic conductor. In fact a
nontrivial value on any ramification subgroup means that the
two-dimensional residual representation has no invariants
under that subgroup; the characteristic-zero invariant space
then vanishes too (an unramified invariant primitive vector
would survive reduction). With the usual Artin conductor
weights this bounds the character conductor by half the
rank-two conductor. The latter is at most the source conductor
by Mok's local-global comparison: it is exact if the full
Weil--Deligne compatibility holds, and cannot exceed it in
the unresolved special/Steinberg monodromy case. At v|2 the
finite cubic character is tame, with conductor exponent at
most one.

Thus the C3 possibility would yield a character of modulus
rad(2)*3=(6): prime 2 is inert, 3 ramified and has source
conductor exponent 4. But the exact independently certified
class group [4,2] and ray group [12,6] give only 9 cubic
characters. The separate audit-D915.gp in the intrinsic ray
package verifies the following coordinates modulo3 for
both degree-one primes in each indicated rational split pair:

| q | ray exponents | source trace parities |
|---|---|---|
|7| (1,0),(2,0) | (1,1) |
|11| (0,1),(0,2) | (0,0) |
|19| (1,2),(2,1) | (0,0) |

The norm7 condition makes the first character exponent
nonzero; norm11 makes the second zero; norm19 then has
both character values nontrivial, contradicting the even
traces. Hence actual residual image S3.

## 2. Unique quadratic sign field

Every quadratic sign field of a possible S3 splitting field
is unramified outside 2 and 3. Its tame conductor exponent
at 3 is at most one. At the inert 2-place (absolute
ramification index 1), every quadratic character is trivial
on U3: on U2 the 2-adic logarithm identifies squaring with
multiplication by 2, whose image is U3. Thus the sign
character factors through modulus (8)*v3.

sign.gp computes the certified base class group and ray
invariants [24,4,2,2]. It enumerates all 15 nontrivial
quadratic characters. At any source good Frobenius of odd
trace the S3 cycle is order three, so its sign must be
trivial. When a rational prime splits, we conservatively
compare the number of required odd traces with the number
of split sign characters on its two primes; no ordering
of conjugate prime ideals is assumed. Norms 7,29,43 cut
15 -> 7 -> 3 -> 1. The unique sign field has relative
polynomial x^2+5 over K.

## 3. Unique cyclic cubic splitting field over sign field

Put L=K(sqrt(-5)). Its absolute polynomial in the computation
is x^4+2x^3+469x^2+468x+50181, with discriminant 13395600
and certified class invariants [4,4].

Every S3 splitting field over K gives a cyclic cubic extension
over L, unramified outside 2 and 3. At residue 2 its character
is tame, so conductor at most one. For a prime of residue
3 and absolute ramification index e, let m=floor(e/2)+1.
The 3-adic logarithm on U_m identifies cubing with
multiplication by 3, hence U_(m+e) consists of cubes.
Any cubic character is trivial on U_(m+e), giving the
rigorous conductor exponent bound e+floor(e/2)+1.
In this L both places above 3 have e=2, so exponent4
suffices; the unique place above 2 has e=f=2.
The modulus has norm 26244 and ray invariants
[36,36,6,3,3], giving exactly 242 nontrivial characters
of order three.

At each good K-place split in L, a Frobenius order3
(i.e. odd source trace) means its two Frobenius character
values in L are both nontrivial; an even trace means both
trivial. At a K-place inert in L the S3 element is a
transposition and has even trace. At split rational primes
we compare unordered pairs, preserving every possible
ordering of the source. Across all 26 stored source
prime places (at bad coefficient/support places skip the
comparison), cubic.gp eliminates to four characters.

The quadratic automorphism sigma of L/K is identified
exactly by its fixing the embedded K generator. Its action
on the ray group is computed by conjugating each ray
generator and taking its principal-character coordinates.
The S3 condition on a cubic character is
chi(sigma(g))=chi(g)^(-1). Applying this condition leaves
precisely the inverse pair

    (1,2,0,0,0), (2,1,0,0,0)

in the coordinate system of the computed ray group.
They have the same kernel and define a unique cyclic
cubic extension over L; hence a unique S3 residual
splitting field over K. This proves uniqueness, not
merely a bounded search for polynomials.

## 4. Exact actual elliptic control identification

The rational base model is E0:y^2=x^3-(375/61)x-250/61.
Its 2-division polynomial has root
(-25/61)x^2+(40/61)x+250/61 in the cubic
Q[x]/(x^3-15x-16), which is irreducible over both Q
and K. The latter defining polynomial's discriminant
is 6588=36*183. The quadratic sign field over K is
K(sqrt(183))=K(sqrt(-5)), nontrivial since 183 is
not a square in K. Therefore its 2-torsion splitting
field has group S3 also over K; quadratic twists do
not change it. The companion exact model package
verifies the four twists' conductor is (9), so their
2-torsion extension is unramified away from 2 and 3,
and all source parity tests agree. Thus their actual
residual splitting field is the unique one just proved.

An isomorphism of faithful two-dimensional F2
representations with this splitting field follows
because Aut(S3)=Inn(S3). This completes the residual
input to the separate exact global Faltings--Serre
comparison, which must still exclude all higher-lift
discrepancies.

## Replay

Use the exact pinned source blob (source.py), then with
PARI/GP sign.gp, cubic.gp, actual.gp, and the independently
formulated c3.gp in the D915-twisted-elliptic package (run its source.py first).
Each number-field class group used in the computations
is certified by bnfcertify. No unbounded height search
or unproved finite-trace implication occurs in this
residual proof.
