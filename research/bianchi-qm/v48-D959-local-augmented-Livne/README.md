# v48 — D959: twelve explicit genuine elliptic realizations and dyadic local augmentation of Livné comparison

28 December 2026 (UTC+8). Independently replayed the full residual exclusions, local squareclasses, discovery sieve and all 12 exact conductor/trace tests. The mathematical local augmentation relies on a clearly identified July 2026 preprint; it is not a claim to an independent proof of that preprint.

## Result and dependency

Over K=Q(a), a²−a+240=0 (field discriminant −959), the curve

  E: y²=x³+(159a+2690)x²+(1887a+420545)x

has rational 2-torsion (0,0), conductor ideal (2,a)^4 with HNF
[16,0;0,1], and j=(238623a−16612303)/64. It matches the target
2.0.959.1-16.1-c. At the two split good primes over 5 its traces
are 0 and −4: respectively supersingular and ordinary. Therefore E
and its conjugate cannot be geometrically isogenous, because this
property of good reductions is preserved under isogeny even over
the algebraic closure. All twists of E are geometrically in the same
isogeny class, hence give genuine non-base-change curves as well.

We give explicit twists (below) realizing 12 source labels at levels
16,32,64 and exact all25 signed Hecke checks and conductors. The
global comparison does NOT rely on rational-list completeness or
dimension of any Bianchi newspace. Instead, it uses Livné's
group-theoretic comparison with a new exact local input from a
dyadic decomposition group. The argument depends on the July 2026
preprint of A'Campo–Hevesi–Thorne–Whitmore, [arXiv:2607.11763v1](https://arxiv.org/html/2607.11763v1),
Theorem 1.2.1 and Corollary 1.2.2. We make that dependency explicit:
the proof is valid given this recent p-adic local-global compatibility
result, not an independent proof of that preprint. Forward modularity
of the constructed E is also independently available by
Caraiani–Newton, arXiv:2301.10509v4 Theorem 7.1 (good prime over 3:
a=2,q=3, discriminant −8 nonsquare mod5).

## General local augmentation

Let two 2-adic rank-2 representations over Q2 of G_K be unramified
outside S, have equal determinants and even trace everywhere, and
suppose their traces agree on a finite test subset T of G_K. Let
K_S^(2) be the compositum of all quadratic extensions unramified
outside S. Livné's noncubic comparison theorem applies to arbitrary
elements of G_K: T need not consist only of good Frobenius lifts.
If the image of T in Gal(K_S^(2)/K) is noncubic, the representations
have equal characters and isomorphic semisimplifications. See
Livné, "Cubic exponential sums and Galois representations",
Contemp. Math. 67 (1987), Theorem 4.3; the arbitrary-element
formulation is explicitly given in K. Kedlaya, Weil cohomology
notes, Theorem 10.2.4
(https://kskedlaya.org/weil-cohom/chapter-10.html).
We use the usual even-trace, equal-determinant hypotheses.

Hence, whenever two representations have the same local traces on
an entire decomposition group G_{K_v}, the image of that decomposition
group can be appended to the Frobenius test. No local element need be
chosen explicitly: by definition each vector in its image has a
representative, and all such local representatives have matching
traces and determinants.

Here is how to obtain the requisite exact local character equality
from a weight-2 rational Bianchi form and a candidate elliptic curve (using the 2-adic dual Tate module of the latter in the cohomological convention).
Use the common cohomological normalization: Hodge–Tate weights 0,1
(the AHTW convention assigns −1 to the cyclotomic character),
determinant cyclotomic inverse, geometric Frobenius Hecke polynomial
X²−a_v X+q_v at good unramified places. The determinant follows from
the standard Hecke polynomial and Chebotarev. The parallel weight-2
cuspidal representation of GL2 over an imaginary quadratic (CM)
field is regular algebraic of weight (0,0), satisfying the hypotheses
of AHTW Theorem 1.2.1 without an odd-prime assumption.

**Good ordinary dyadic places.** At unramified local automorphic
component, Theorem 1.2.1 supplies de Rhamness and semisimplified
Weil–Deligne compatibility; Corollary 1.2.2 bounds its monodromy by
the spherical parameter, whose monodromy is zero. The WD inertia
is trivial (a finite characteristic-zero inertial representation
with trivial semisimplification is trivial), so the Galois
representation is crystalline. To see the last implication, choose
a finite Galois semistable extension L/K_v. Trivial WD inertia
means the inertia subgroup acts trivially on D_st,L; the remaining
unramified Galois action is semilinear over L_0/K_{v,0}, so descent
keeps its full dimension. N=0 then gives crystalline descent.
For the elliptic candidate at good reduction the same crystalline
description holds by the p-adic comparison theorem.

Suppose the common a_v is a 2-adic unit, so X²−a_v X+q_v
has a unique unit root α∈Q2 and the other root of valuation
v_2(q_v). Its crystalline module has Newton slopes 0,1.
The slope-zero line is φ-stable, with Newton number zero. Its
induced Hodge filtration has nonnegative weight(s), since the
ambient weights are 0,1 (for each coefficient embedding). Weak
admissibility gives its Hodge number at most its Newton number,
hence zero. Consequently this line is a weakly admissible
subobject, giving a crystalline character of weight zero. Such a
character is unramified, and its geometric Frobenius value is the
unit root α in the geometric-Frobenius/φ^f normalization above.
The other character is determined by the common determinant.
Thus the semisimplified local characters of both representations
are identical, so the traces agree on all G_{K_v}.

This reasoning applies over a finite coefficient extension: the
unit-root φ^f eigenspace is a line stable under the semilinear φ
(the eigenvalue is rational); weak admissibility and descent hold
with coefficients. The actual local representation may be a
nontrivial extension; its trace is still the sum of the two
characters. No assertion of splitting the local extension is
needed.

**Multiplicative/Steinberg dyadic places.** At conductor exponent
one and trivial central character, the local GL2 component is
Steinberg times an unramified quadratic character (principal-series
inverse characters have even conductor exponent, supercuspidal
exponent at least two). The WD semisimplified eigenvalues in the
same normalization are α,q_vα with α=a_v=±1, finite WD inertia
trivial. AHTW yields semistability by the descent just described.
Monodromy may or may not be the full Steinberg monodromy; it does
not matter for traces. The slope-zero line is stable under N,
indeed Nφ=2φN and N lowers slopes by one, so N vanishes there.
It is therefore a weakly admissible (φ,N)-subobject by the same
argument, and gives the unramified character α. The quotient is
again determined by determinant. The elliptic candidate is
multiplicative (conductor exponent one), with the corresponding
semistable character description. Thus local traces agree on the
whole decomposition group also in this case.

**Rationality at 2.** Rational Hecke coefficients imply rational
Q2-valued traces everywhere by density; the property of taking
values in Q2 is closed under limits. The Galois representation
initially exists over a finite 2-adic coefficient extension.
The local character argument above shows that for an inertia
element with nontrivial cyclotomic character its two eigenvalues
are distinct and both in Q2: one is 1 and the other is cyclotomic
inverse. In the absolutely irreducible case, the Q2 trace algebra
of the global representation is a degree-two central simple
algebra (Burnside and trace duality: select four matrices from the
image spanning over the coefficient field; their nonsingular trace
Gram matrix is rational, hence all other matrices are rational
linear combinations). The local element with two distinct Q2
eigenvalues gives a nontrivial rank-one idempotent by polynomial
interpolation, splitting that algebra and producing a Q2-valued
rank-2 representation. In the globally reducible semisimple case,
the same element has distinct values on the two characters; for any
h the identity
  χ1(h)=(tr(gh)−χ2(g) tr(h))/(χ1(g)−χ2(g))
shows that both global characters have values in Q2. In either case
compactness supplies a stable Z2-lattice, so the mod-2 image is a
subgroup of GL2(F2)=S3. This verifies the coefficient-field
hypothesis for ordinary/Steinberg cases, rather than assuming it.

## Exact D959 character comparison

Every one of the 12 levels is supported at 2, so take S to be both
dyadic primes. The certified exact residual-ray census excludes a
nontrivial C3 or S3 residual image for each target before imposing
any elliptic-specific local filter. This conclusion applies to the
automorphic Galois representation, not merely a hypothetical
elliptic realization: these representations are unramified
outside S, rational over Q2 by the preceding argument, and the
finite sign and cubic-ray enumeration uses only finite Galois
group constraints and the given good odd Frobenius parities.
At dyadic ramified primes the cubic part is tame; in an S3 inertia
group the sign and cubic part cannot both ramify since S3 is not
a possible inertia group in residue characteristic 2. This
justifies the same exhaustive ray modulus as in the census.
The replay rules out all possible sign/quadratic fields and cubic
characters consistent with a C3/S3 image; it does not use the
ordinary/SS local filter to rule them out. Thus the target residual
image is trivial or C2 and its trace is everywhere even. The
candidate curves have rational 2-torsion, thus their residual
traces are likewise even.

The global squareclass group K(S,2) has dimension four (certified
class number 36, exact S-units and S-class 2-torsion). Fix the basis

  G=(-1,a−17,2,182032a+5957616).

All 15 nontrivial products are global nonsquares, and all valuations
outside S are even; the dimension check proves completeness.
Use bit mask m=Σ 2^(i−1) v_i for a character vector v∈F2^4 dual
to this basis. The evaluation matrix of the stored good odd prime
Frobenius vectors on the fourteen squarefree monomials of degrees
1,2,3 has rank 13. (Homogeneous cubics over F2 evaluate to these
monomials.) The one-dimensional kernel is spanned by the cubic
  x₂x₄(1+x₃).
It is nonzero at exactly masks 10,11. Thus the existing stored
Frobenius values do not by themselves give a noncubic set.

At a dyadic place P the image of its decomposition group is exactly
the annihilator in F2^4 of the kernel of the restriction
K(S,2)→K_P^*/K_P^{*2}. This is the perfect local multiquadratic
Kummer pairing: an element of the global squareclass basis becomes
a square exactly when the local decomposition group kills it.
The following exact results come from all16 GP local square tests
and separately from elementary Q2 squareclass arithmetic.

For a≡0 mod2 local valuations and odd units mod8 of G are
  (0,7), (0,7), (1,1), (4,7).
For a≡1 mod2 they are
  (0,7), (9,7), (1,1), (35,7).
These are obtained by Hensel lifting the corresponding root of
a²−a+240 modulo2^64; a root is a local square iff its valuation is
even and its odd unit is 1 mod8. The complete square kernels and
annihilators are therefore:

| place | square kernel masks | decomposition image masks |
|---|---|---|
| a=0 mod2 | 0,3,9,10 | 0,4,11,15 |
| a=1 mod2 | 0,7,10,13 | 0,5,11,14 |

In particular BOTH decomposition images contain mask 11. Every
one of the twelve labels has at one dyadic place either good
ordinary reduction (matching Hecke trace −1) or conductor exponent
one (matching multiplicative trace +1 or −1). The verified curve
has that exact conductor and local trace. Thus the local lemma
above gives equality of traces on this whole decomposition group.
Choose any element of it with image mask11. Adding this element to
the stored good Frobenius tests raises the computed evaluation rank
13→14. The resulting set is noncubic. Equal determinants and even
residual traces now yield globally equal characters by Livné.
This proves the asserted automorphic realization **using the cited
July 2026 preprint**. It is not merely a finite signed-trace match.

The method is useful beyond these examples: a local comparison
subgroup may supply missing vectors in a noncubic test, replacing
unavailable additional Hecke data. We make no claim that the
group-theoretic observation itself is new; Livné is already an
arbitrary-element comparison theorem. The contribution is its
explicit application using recent p-adic local-global compatibility
and exact Kummer images to these unresolved geometric labels.
It need not always fill a rank gap: D915 rank11 increased only to
12 with its good ordinary decomposition group, and adding its
multiplicative odd-prime local group did not increase it further.

## Constructing the actual curves

The rational-2 conditional branch of the residual census provides
the search invariant z=A²/B, η=z−4 for a model
y²=x³+A x²+B x. With S both dyadic primes, the certified S-unit
basis is generated by −1,2,a−17; val matrix of (a−17,2) at
a≡1, a≡0 is [9,1;0,1]. At good ordinary a≡1, the local
completed-square cubic root valuations force v_P(η)=−4 or8,
using the two possibilities for positioning the rational root
(as in the D915 proof). Thus

  η=±2^m ((a−17)/512)^n, m∈{−4,8}, n∈Z.

An exact bounded finite-field sieve on |n|≤100000, retaining
singular nonminimal cases and rejecting only a nonmatching squared
trace, yields precisely (m,sign,n)=(-4,+1,-2) and (8,+1,2).
The choices are related by a 2-isogeny (η↦16/η). Choose
η=(a+16)²/16, z=(33a+80)/16. The complete support of the
base curve y²=x³+z x²+z x is among primes above 2,5,13.
Expanding its twist support, the exact signed trace/conductor
search supplies d=370−18a, and twisting and then scaling by u=2
gives the base E displayed above. This discovery sieve is bounded;
the global proof of the resulting curves does not depend on
exhausting all unbounded S-unit parameters.

For each bit mask m, let δ_m=product G_i^{bit_(i−1)(m)} be the
quadratic twist class, and s=0 mean E, s=1 mean its conjugate.
Here is the exact all-label map:

| label | s | m |
|---|---:|---:|
| 16.1-c | 0 | 0 |
| 32.5-c | 0 | 1 |
| 64.1-c | 0 | 7 |
| 16.1-a | 0 | 10 |
| 32.5-d | 0 | 11 |
| 64.1-a | 0 | 13 |
| 16.5-c | 1 | 0 |
| 32.2-c | 1 | 1 |
| 64.7-a | 1 | 3 |
| 64.7-c | 1 | 9 |
| 16.5-a | 1 | 10 |
| 32.2-d | 1 | 11 |

Every model in this table is checked by exact PARI conductor and
25 stored signed trace comparisons. This does not include the
other four D959 genuine labels at levels 32.2-a/b,32.5-a/b whose
residual branch is S3.

## Reproduction

Source manifest pins all12 labels, exact source row indices and
trace hash digests. No bulk upstream trace arrays are distributed;
upstream license was not established. Run
  python3 restore-input.py --manifest d959-source-manifest.json
  gp -q -f d959-residual-replay.gp
  gp -q -f d959-replay.gp
  python3 d959-local-squareclasses.py
  gp -q -f -s 100M d959-rational2-sieve.gp

in this directory. The generated d959-data.gp is private local
source input. PARI/GP 2.17.2 tested. The residual and squareclass
replays use certified number fields. Source catalogue status −1
was "no curve has given traces," not a proved nonexistence
theorem. These exact geometric constructions resolve the
indicated entries under the stated preprint dependency. Priority
over all other possible literature is not asserted.


All twelve labels are in the pinned status −1 list, distinct from the D959 level-60/90 entries of the [prior 61+10 preprint series](../priority-audit-v36-v43/). Exact-label and j-numerator web searches located no prior equations; worldwide priority remains open. The independent residual log is byte-identical to the initial replay, and the Hensel/Q2 calculation independently checks both local squareclass images. The 12 targets were among the 180 pinned source rows independently checked in v46.
