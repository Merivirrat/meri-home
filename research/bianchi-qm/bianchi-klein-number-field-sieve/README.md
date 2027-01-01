# A joint first-layer coefficient sieve over number fields

This note isolates the criterion used in v430 in a form applicable
to the genuine Bianchi controls over imaginary quadratic fields.
It is a standard Chabauty--Mordell--Weil-sieve argument, not a novel
general proof of geometric occurrence or a claim about the existence
of rank certificates for arbitrary levels.

Let C/K be a smooth projective curve of genus g with a K-point P0,
J its Jacobian, and let D1,...,Dr be rational divisor classes
generating a finite-index subgroup `G` in J(K) modulo torsion.
Fix an odd rational prime p≥3 unramified in K, good reduction
for C at every v|p, and assume p does not divide any
#J(k_v). Let N be a common multiple of these cardinalities prime to
p. Suppose the torsion of J(K) has order prime to p (which in fact
follows from the good reduction and group order assumptions).
In the joint product of formal Jacobians at v|p, use the
abelian logarithm divided by p on the kernel of reduction.
This identifies the first-order kernel with the Fp-vector space

    V = direct sum_{v|p} Lie(J)(k_v),

of dimension g[K:Q]. Choose tangent group coordinates over Z_p
(e.g. exact KM computations over O_v/p² with a tangent basis).
Let h_i = log([N]D_i)/p mod p. Suppose h_i are independent over Fp.

## Lemma 1. Saturation and recovery of global coefficients

The independence implies G is p-saturated in the torsion-free
group J(K)/tors. If pR is in the subgroup with some coefficient
not divisible by p, apply [N] and formal logarithms at every v:
the left side is p times an integral normalized logarithm and is
zero mod p, contradicting independence. Thus for any rational
class D there is a relation dD = sum_i a_i D_i modulo torsion
with p not dividing d; the vector c(D) = (a_i/d mod p) in Fp^r
is uniquely recovered from the joint normalized logarithm. The
torsion term disappears after [N], since for good reduction
prime-to-p torsion injects into the reduction group. Even without
taking [N] to kill torsion, its logarithm is zero.

## Lemma 2. Exact first-layer equations

Let a tuple of residue points Q_v in C(k_v) be fixed and select
smooth O_v lifts and local parameters t_v centered there.
Write t_v=p s_v. The joint abelian logarithm of [N]([P-P0])/p
on this product of residue disks is a convergent power series
with integral coefficients: each degree k≥2 in the one local
integral has p-adic valuation at least k−1−v_p(k)≥1.
Hence its reduction modulo p has the affine form

    b + L(s) in V,  s in T=direct sum_{v|p} k_v,

where b is the actual first-order log of the chosen lifts and
L is the tangent evaluation map multiplied by N. For rational
P, the value lies in H=span_Fp(h1,...,hr), so solve

    b + L(s) = sum_i c_i h_i

over Fp. The solution gives all possible local first digits s
and global coefficient vectors c(D(P)). If none exists, the
residue tuple is impossible.

Assume L followed by the quotient V→V/H is injective. Then
there is at most one rational K-point in that residue tuple.
Indeed choose integral annihilator linear functionals of the
actual joint Q_p log span, lifting an Fp basis of the quotient:
the matrix of the h_i has a unit minor, so the integral span
is a direct summand and such lifts exist. Some square minor of
the resulting first-derivative map has determinant a p-adic
unit by injectivity. On the product of disks in Z_p coordinates,
the annihilator map is its affine linear part plus p times
integral convergent power series. Equality at two points forces,
after applying the inverse unit matrix, their difference to
have strictly larger p-adic valuation than itself unless it
is zero. Thus the common zero is unique. This uses no
assumption of an actual zero in an unknown disk.

For K imaginary quadratic, T has Fp-dimension two. At split
p the conditions must be imposed jointly on the two completions;
at inert p the field k_v=F_{p²} gives two scalar coordinates
over Fp. In particular a useful sufficient transverse rank
range is r≤2g−2. This is a rank condition, not an assertion
that all such residue tuples are transverse. Exceptional tuples
may require higher-order expansions, as in the anti example.

## Lemma 3. Remote coefficient sieve

Let w be a place of good reduction with residue characteristic
different from p. Suppose the p-primary subgroup of J(k_w) has
exponent p. Let M be the prime-to-p part of its cardinality, and
compute the exact finite set of vectors
  S_w = { c in Fp^r : M[Q-P0]=sum_i c_i MD_i
                         for some Q in C(k_w) }.
If the generators do not span the p-primary group, the condition
is still valid: directly test all finite pairs, or discard Q
if its projected image is outside their span. All equalities
are in the actual reduction group. Then every K-rational point
has c(D(P))∈S_w. As in Lemma 1, a denominator d coprime to p
is invertible on this group, so the same coefficients are used
at w and at the p-adic places. J(K) torsion is prime to p and
its image is killed by M, so no correction is necessary.
The intersection of these exact remote constraints with the
joint first-layer list discards residue tuples without a
compatible c. With a known point and transversality in every
surviving tuple, this proves a COMPLETE rational-point set.

If S_w is defined using only some components, the necessary
condition remains valid; it may be weaker. One may incorporate
other saturated primes and higher layers, but the simple
criterion here does not require full Mordell--Weil saturation.

## Scope and relevance

The direct Q control in v430 uses p=5, r=2, g=3, and w=11,
M=56, with all extra coefficient vectors ruled out. Over K
a genuine Bianchi control still requires an unconditional
rank and finite-index generator certificate before applying
this criterion. More general geometric carrier occurrence is
not implied by finitely many successful modular-point solves.
