# An unconditional dyadic obstruction for the genuine Gaussian antisymplectic twist

Let K=Q(i), and take the reference elliptic curve

    E0: y²=x³+(-2−i)x−1−i.

The preceding source-only level-seven projective inverse (v425 and the exact
HK/PSS transformations of v430) gives the antisymplectic modular twist by the
plane quartic Fa in `bianchi-klein-gaussian-points/models.gp`. Concretely it is

    (-3−4i)x⁴ +(2+6i)x³y +(12+12i)x³z +(12−6i)x²y²
    +(-12−6i)x²z² +(2−14i)xy³ +(-12−36i)xy²z
    +(-18−18i)xyz² +(17−4i)y⁴ +(16+4i)y³z
    +(18+24i)y²z² +(16+8i)yz³ +3z⁴ = 0.

At the unique dyadic completion K_v=Q₂(i), the ring of integers has
uniformizer π=1+i. Any K_v-rational projective point has primitive integral
coordinates after a common scaling; exactly one of the following charts
covers it after scaling a unit coordinate to 1:

* x=1, y,z arbitrary integral;
* y=1, x∈πO_v, z arbitrary integral;
* z=1, x,y∈πO_v.

Since π⁴=−4, reduction modulo π⁴ is precisely Gaussian integers modulo 4.
`anti-local.py` checks all normalized triples in the finite ring
(Z/4Z)[i] with i²=−1, using multiplication of pairs of integers modulo 4.
The chart counts are 256,128,64, and **none** is a zero of Fa. Independently
`anti-local.gp` constructs residues digit-by-digit in the actual number
field, with surviving residue counts at depths n=1,2,3,4:

    x=1: [2,8,16,0]
    y=1, x∈πO: [1,4,0]
    z=1, x,y∈πO: [0].

Consequently Fa(K_v)=empty, hence Fa(K)=empty. This is an exact local
nonexistence theorem, unconditional and independent of the proposed Jacobian
rank bounds or GRH. No antisymplectic elliptic partner to E0 exists over K
with matched full mod-seven Galois representation, by the modular meaning
of X_E0^−(7). The statement concerns this orientation for this reference;
it does not exclude direct partners or resolve generalized Eichler–Shimura.

Replay from workspace root:

    gp -fq bianchi-klein-gaussian-octic/anti-local.gp
    python bianchi-klein-gaussian-octic/anti-local.py

The existing model-file and transformation certificates define the modular
identification. The finite-ring proof itself uses no numerical arithmetic.

## Relation to the classical local symplectic criterion

The obstruction agrees with the mechanism in N. Freitas,
*The generalized Fermat equation x³+y³=z^p*, Comment. Math. Helv. 91
(2016), Theorem 4(1) and Lemma 2(a),
https://ems.press/content/serial-article-files/43415.
We do not claim priority for the following local criterion.

Over any finite extension F of Q₂, suppose the full projective
inertia of an elliptic mod-7 representation is A₄. Its determinant
on inertia is trivial, because the prime-to-2 cyclotomic character
is unramified. The image in SL₂(F₇) is necessarily the binary
tetrahedral subgroup SL₂(F₃) of order 24: an involution of the
projective group cannot lift to an involution distinct from -I
in SL₂(F₇), so the central extension is not split.
Any elliptic realization is potentially good, as potentially
multiplicative inertia is projectively cyclic of order dividing 7.
After passing to the common good-reduction field
over the maximal unramified local field, inertia embeds into the
automorphism group of the special fiber via action on prime-to-2
torsion. Order 24 forces the special elliptic curve to have j=0;
thus the two geometric special fibers are isomorphic.
Their identification and the two reduction maps preserve the
Weil pairing, reducing the comparison to a conjugating matrix
in the normalizer of SL₂(F₃). Freitas's Lemma 2(a), a statement
about GL₂(F₇), makes its determinant a square since (2/7)=1.
The determinant class of an arbitrary intertwiner is then the
same (the centralizer is scalar). This is the argument of
Freitas's theorem with F in place of Q₂, and excludes every
antisymplectic elliptic realization. In addition, for the
level-seven modular curves no rational cusp can be fixed by
the order-12 projective inertia: the standard cusp stabilizer
in PSL₂(F₇) has order 7. Thus the orientation can be discarded
locally before trying a rational point search in this situation.

For this particular Gaussian control, v433 independently identifies
the projective dyadic inertia as A₄; the two finite-ring calculations
above provide a separate direct check requiring no class-group
assumption or such symplecticity theorem.
