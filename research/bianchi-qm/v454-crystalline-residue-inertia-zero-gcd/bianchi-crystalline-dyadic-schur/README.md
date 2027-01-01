# A crystalline local residual-inertia obstruction to division Schur descent

Here is a local complement to the recent Hodge--Newton contact
criterion. It needs crystalline Hodge--Tate weights {0,1} at
an **unramified** coefficient place, but not an identification
of the crystalline Frobenius polynomial with its automorphic
Satake polynomial. In particular at p=2 it yields an additional
exact condition on the ray-character candidate for a division
Schur algebra. It relies on classical p-divisible group and
order-p-group theorems, not on a conjecture of global realization.

## Theorem

Let L/Q_p be a finite unramified extension. Suppose a rational-
character rank-two source representation of a number field has
local Schur algebra the degree-two quaternion division algebra
D over Q_p. Its rational regular module W has dimension four
over Q_p, carries a commuting right D action, and becomes the
direct sum of two copies of the rank-two source after scalar
extension. Suppose W restricted to G_L is crystalline with
parallel Hodge--Tate weights 0,0,1,1, in the effective Tate
module normalization (make the common dual convention change
if needed).

Choose a Galois-invariant right O_D lattice T of rank one and
let eta:G_L->F_(p²)^* be the residue character as in the
intrinsic Schur theorem. Then

    eta(I_L) is not contained in F_p^*.

In particular for p=2 the character must have nontrivial
cubic inertia. If the finite ray-class test forces the
possible residue character to be unramified at such a place,
then D is impossible. At odd p, if the determinant is exactly
cyclotomic, this particular scalar-residue exclusion already
also follows from the finite-field norm and the surjectivity
of residual cyclotomic on inertia over an unramified field;
the p=2 case supplies the new useful constraint.

### Proof: neither étale nor multiplicative reduction

The crystalline category and D_cris functor are stable under
finite direct sums, base scalar extension/descent, and the D
action. In the crystalline filtered isocrystal of W, the
canonical slope-zero summand (if nonzero) is phi-stable and
preserved by the commuting D action. With its inherited
filtration its Hodge number is nonnegative, since the
normalized weights are all 0 or 1. Weak admissibility bounds
it above by its Newton number, which is zero. Thus it is a
weakly admissible subobject (every inherited subobject
inequality also holds), hence corresponds to a crystalline
subrepresentation by the Colmez--Fontaine equivalence.
The corresponding Q_p space inherits a unital right D action,
so its positive dimension is divisible by four. But the
entire W has dimension four and positive total Hodge number
two; thus the slope-zero part is proper, a contradiction.
Applying the same argument to the cyclotomic dual W^vee(1)
excludes slope one, with the opposite division-algebra action.

Now use the exact theorem that every stable Z_p lattice in
such a crystalline representation arises from a p-divisible
group over O_L. One precise source covering **all p**, including
p=2 and arbitrary stable lattices, is Scholze--Weinstein,
*Moduli of p-divisible groups*, Cambridge J. Math. 1 (2013),
145--237,
[Corollary 6.2.3](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cjm/2013/0001/0002/CJM-2013-0001-0002-a001.pdf)
(printed p.216), whose hypothesis is a discretely valued
complete extension of Q_p with perfect residue field and
crystalline Hodge--Tate weights contained in {0,1} in its
normalization. The earlier integral theory is Breuil--Kisin;
for the complete 2-adic classification see W. Kim,
*The classification of p-divisible groups over 2-adic discrete
valuation rings*, Math. Res. Lett. 19(1) (2012), 121--141,
[arXiv:1007.1904](https://arxiv.org/abs/1007.1904),
Theorem 4.1. Here O_L certainly has perfect finite residue field.

Thus attach a p-divisible group G/O_L to T. Its special
isocrystal has neither slope zero nor slope one (use the
consistent Dieudonné convention or its dual); equivalently
both the special group and its Cartier dual have p-rank zero.
In particular neither G[p] in the special fiber nor its dual
has a nontrivial geometric étale part.

### Proof: the residual line is incompatible with the special fiber

Suppose eta(I_L) is contained in F_p^*. The quotient eta modulo
F_p^* is then unramified and finite, so one finite **unramified**
extension L'/L kills it. Over L', eta has image in F_p^*.
The Schur lattice is free rank one over right O_D, with
the action given by left multiplication by units.
For a uniformizer Pi of O_D, the two-sided maximal ideal
is Pi*O_D=O_D*Pi and Pi²*O_D=p*O_D. Therefore

    T*Pi / p*T

is a two-dimensional F_p vector space, identified additively
with F_(p²), on which the Galois action is multiplication by
the residue character (up to its Frobenius conjugate
depending on the choice of basis). Since this character
now has values in F_p^*, the residual group has a stable
F_p-line inside T/p*T.

The Tate lattice identifies this line with a generic-fiber
Galois-stable subgroup of order p of G[p] over L'.
Its schematic closure in G[p] over O_L' is finite flat
of order p. For justification, if A is the finite free
coordinate Hopf algebra and J_K is the generic Hopf ideal,
then J=A intersect J_K is saturated; A/J is finite
torsion-free over the DVR, hence free. The Hopf-ideal
identities descend because the resulting tensor product
is also torsion-free. Thus the closure is a finite-flat
closed subgroup and remains so on the special fiber.

By Tate--Oort, *Group schemes of prime order*, Ann. Sci.
ENS (4) 3 (1970), 1--21,
[Theorem 2 and characteristic-p remark 3](https://www.numdam.org/item/ASENS_1970_4_3_1_1_0.pdf),
over this complete DVR an order-p finite flat group is
classified by parameters a,b with ab equal to p times
a unit (the p=2 case is also given directly in the
introduction). Since L'/Q_p is still unramified, the
valuations sum to one; exactly one of a,b is a unit.
The characteristic-p description gives that its special
fiber or its Cartier dual is finite étale (over the
algebraic closure the two possibilities are Z/p or mu_p).
The alpha_p-type case would require both parameters to
have positive valuation, impossible here.

A finite nonzero étale subgroup of the special G[p] is
impossible by its p-rank zero. A multiplicative subgroup is
also impossible: Cartier duality would give an étale
nonzero quotient of the special G[p]^D, which is connected
because the dual p-divisible group has p-rank zero. This
contradicts the closure just constructed, completing the
proof.

Do not apply this argument at a **ramified** coefficient
place: even with potential crystalline/BT data, over a
ramified DVR both Tate--Oort parameters may have positive
valuation, and the last contradiction does not follow.
Likewise merely knowing correct Hodge--Tate weights, without
crystalline property, does not suffice.

## Actual source control over discriminant -643

The earlier native extra-Hecke proof already closed the four
D643 labels, so this is an independent local check rather
than additional new catalogue coverage.

At p=2 the quadratic field K of discriminant -643 is inert
and unramified. At the two levels 1.1 and 81.1=(9), all four
labels have a_v=1 at the norm-four coefficient place, so
their spherical Satake parameters are distinct (discriminant
1-16=-15). Mok,
*Galois representations attached to automorphic forms on
GL2 over CM fields*, [arXiv:1109.5392](https://arxiv.org/abs/1109.5392),
Theorem 1.2 (and the Hodge--Tate statement 5.17)
gives actual crystalline property at this good inert place
for the parallel-weight-two trivial-central-character source.
This use requires only the crystalline assertion of Mok,
not an equality for the crystalline Frobenius polynomial.

The exact intrinsic division-ray modulus from the previous
ray theorem is (2) for level 1 and (6) for level (9):
3 is inert, so (9) has exponent two at its 3-adic place.
The included PARI script certifies class group C3 and ray
groups C9 and C36. The image of local inertia at 2 in each
such ray class group is a quotient of the unit residue
group F4^* of order 3 (the modulus is squarefree at 2,
and all deeper units are killed). Every character from
C9 or C36 to F4^* kills every element of order dividing 3,
as these cyclic groups have orders divisible by 9.
Thus any possible division residual eta is unramified at 2,
contradicting the theorem. This supplies an independent
source local split proof from older crystalline theory and
the exact ray group, without requiring the newer full
coefficient-place local-global compatibility theorem.
No new geometric occurrence follows.
