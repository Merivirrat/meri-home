# v160 — QM10 ramified prime 5: the exact arithmetic cubic quotient

**Result.** Over k=Q(zeta_15), the norm-one coarse ramified-prime-5
residue quotient of the full maximal-order X10 curve is the explicit
genus-two curve

    Y²=25z⁶−58z³+25.

This is the actual arithmetic C3 quotient, not merely its geometric
isomorphism class. The full mod-5 coarse level curve has genus 26 and
is an unramified degree-25 cover of this genus-two quotient; this note
does not find full level-5 equations or solve their twists. The
displayed genus-two Jacobian splits into two explicitly computed
rank-zero elliptic curves over Q. All 19 good splitting controls on
the known D680 Hecke input pass. Independent review of the arithmetic
normalizer action and connected-component correction passed.

## 1. Residue group and branch exponents

For an indefinite division quaternion algebra at 5, O/P=F25,
P²=5O. Over a field containing zeta_5 the coarse norm-one full
mod-5 deck group is V ⋊ C3, V=(F25,+), with order75. The quotient
C3=(F25)^1/{±1} has order3. Conjugation by a norm-one residue
acts on V by the ratio a/a^5, a primitive cubic action; it is
irreducible over F5 since X²+X+1 has no root there. Thus the
actual translation image after a nontrivial cubic quotient is
either trivial or all V. Over the cubic-kernel field, the
Kummer space for the full level field is zero or an irreducible
two-dimensional F5 module in ker(tau²+tau+1), equivalently a
one-dimensional F25 subspace. This reduces the next finite-field
enumeration to F25-lines rather than arbitrary F5-planes.

The standard marked discriminant-10 curve has function field
Q(t,A,B), where

    A²=t−27, B²=4−2t, B²+2A²=−50.

See Elkies, *Shimura curve computations* §4 (arXiv:math/0005160)
and Hill–Lawson, *Automorphic forms and cohomology theories on
Shimura curves of small discriminant*, §5, pp27–29
(https://people.math.rochester.edu/faculty/doug/otherpapers/shimc.pdf).
The three Atkin–Lehner involutions w2,w5,w10 are the inertia
at t=infinity,2,27 on the full-to-normalizer map, respectively.
Thus w2 negates both A and B, w5 negates B only, w10 negates A only.
Above t=0 there are four elliptic points of order3:
(A,B)=(±3 sqrt(-3),±2). The order3 inertia survives modulo P
because primitive cube roots of unity remain nontrivial in
characteristic5.

On the residue C3 quotient, w2 preserves inertia exponent
whereas w5 and w10 invert it. This follows from the local
division order: a uniformizer at5 acts on F25 by Frobenius,
which inverts its norm-one subgroup modulo ±; a unit acts
trivially on its commutative residue. The four branch exponents
therefore agree for simultaneous sign changes and invert for
a single change. Put c=2/(3 sqrt(-3)); the function

    f=(B−cA)/(B+cA)

has simple zeros at the same-sign elliptic pair, simple poles
at the opposite-sign pair, and no other zeros or poles (the
base is a smooth conic). Choosing a cubic deck generator fixes
the orientation. The geometric quotient is z³=f, and over
k the only possible ambiguity is z³=κf with κ∈k*/k*³, since
the genus-zero base has trivial geometric Pic[3].

## 2. Arithmetic constant is determined, not assumed

Use the canonical adelic Shimura action, not a supposition about
a polarized moduli marking. For the full level compact open U,
U_5=1+5O_5 and U_p=O_p^× otherwise. Choose the local division
uniformizer at5 with reduced norm5 (a unit in the unramified
quadratic subfield corrects its norm if necessary), and identity
elsewhere. It normalizes U and its canonical right-translation
action is defined over Q, projecting to w5. On connected components
the reduced-norm idele is (5 at5,1 elsewhere); multiplying by
the positive rational 1/5 gives norm1 at5 and local units elsewhere.
Hence it fixes the component over Q(zeta_5), and restricts to the
C3 residue quotient over k. At2 the analogous w2 action can shift
the components; composing with an O_5 unit of norm2 modulo5 fixes
the component and leaves the residue C3 conjugation unchanged.
Thus the asserted branch exponent relation holds even on the
fixed arithmetic component, not only geometrically.

The w5 lift inverts f and inverts the C3 action. If z³=κf,
its rational lift r satisfies (z·r(z))³=κ². This product
is a constant in k because the covering curve is geometrically
connected. Therefore κ², and hence κ, is a cube in k. We may
normalize z³=f. Solving for the marked coordinates gives

    B=cA(1+z³)/(1−z³),
    A²=−675(1−z³)²/(25z⁶−58z³+25).

Since −675=(15 sqrt(-3))², take
Y=15 sqrt(-3)(1−z³)/A. This produces the displayed arithmetic
genus-two equation, with the base map given by these formulas
and t=A²+27. The polynomial is separable because the quadratic
in z³ has nonzero distinct roots. Riemann–Hurwitz agrees:
a degree-three cover of a genus-zero curve ramified with
index3 at four points has genus2.

The kernel V of the full level cover has order25, with
no remaining inertia above these four elliptic points, so the
degree25 cover over this genus-two curve is unramified, genus26.
The six line quotients of V give degree5 unramified covers of
genus6 after choosing a line; C3 permutes them in two orbits of
three. We have not yet computed their equations.

## 3. Two explicit elliptic factors and exact control

The genus-two curve has the inversion involution z→1/z,
Y→Y/z³. With U=z+1/z, the invariant V=Y(z+1)/z² gives
the elliptic quartic V²=(U+2)(25(U³−3U)−58). For the
hyperelliptic-inversion quotient use W=Y(z−1)/z², yielding
W²=(U−2)(25(U³−3U)−58). Their Jacobians are isogenous
factors of the genus-two Jacobian by the two involution
correspondences. Binary quartic invariants, then PARI ellrank,
certify the minimal models (a1,a2,a3,a4,a6)

    [1,0,1,−1,−2],        conductor 50,  rank 0, tors C3,
    [1,−1,1,−1130,14897], conductor 450, rank 0, tors C3.

These ranks are over Q for the untwisted displayed model; they
are not ranks of all relevant number-field twists.

For D680 take known marked parameter t=2197/36:
A=35/6,B=5 sqrt(-170)/6. Then f=(3 sqrt(510)−14)/(3 sqrt(510)+14).
The residue C3 splits at a prime of norm N≡1 mod5 exactly when
the rank-two trace is ±2 modulo5; the other norm-one residue
classes have traces ±1. Use higher Frobenius powers as needed
when passing to K(zeta_15). test.gp applies the cube criterion
to the explicit f and compares all 19 eligible stored good
entries, including one split and eighteen nonsplit cases,
with no failures. The proof of the arithmetic quotient is
independent of these controls. The source input is restored
locally from pinned blob 11aa30de574d5e41e5096e67032809283487a335.
No upstream bulk data are redistributed.

## Next step and limits

The explicit genus-two curve gives the first semisimple cubic
level-5 inverse; then use unramified quintic covers over the
cubic-kernel field to recover full level. At present no new
QM10 target is constructed with this method. Exact Hecke
field extraction and low-genus quotient equations belong to
the existing inverse framework, not a general occurrence proof.
No worldwide priority claim. The theoretical arithmetic lift
was independently audited.

## 4. Complete rational points of the untwisted quotient over Q

A small exact consequence of the rank-zero factorization is a full
point determination over Q, not a determination over k or its twists.
The two factors both have rank zero, so J(Q) is finite. At the good
primes 7 and 11, rational_points.gp gives #J(F7)=36, #J(F11)=135,
and #C(F7)=4. In particular J(Q) has no 7-primary torsion, because
such torsion injects at the distinct good prime 11 and 7 does not
divide 135. Reduction therefore injects J(Q) into J(F7).
Use the rational point (0,5) for the Abel–Jacobi map; the
resulting injection on Q-points and reduction bounds their number
by #C(F7)=4. There are already four visible distinct rational
points, (0,±5) and the two points at infinity (leading coefficient
25 is a nonzero square). Thus these are exactly all rational
points of the displayed untwisted genus-two model over Q.
No statement of completeness over k=Q(zeta_15), or on any
twisted inverse curve over a number field, follows from this.
