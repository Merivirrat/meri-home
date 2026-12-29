# v101 — Unramified cyclic norm condition and smaller independent parameter lifts

30 December 2026. This is a strengthening of
[v100](../v100-selmer-plateau-rank2-fiber), using the actual
Selmer-certified rank-two rational fiber and the relative fields
of v90. The original additional norm equation for the double-pentagon
descent is automatic on the trace–norm surface over the specified F.
This is an exact simplification of the rational point problem,
not a proof of fixed-F Bianchi occurrence, and does not give a
height bound or a new target match.

## 1. General arithmetic lemma

Let E/F be an everywhere-unramified cyclic extension of number
fields of degree3, split at all primes above2. For z∈F with
z≠±1, and x∈E^× satisfying
    N_{E/F}(x)=(z²−1)²,
we claim z−1 ∈ N_{E/F}(E^×). In fact z+1 is a norm as well.

Proof: At a split place all elements are local norms. At a nonsplit
finite place the local extension is unramified of degree3, and
the local norm group is precisely the elements whose normalized
valuation is a multiple of3 (norm on local units surjective).
Since 2 is split, such a place has odd residue characteristic.
The given identity forces 3|2v(z²−1), hence 3|v(z²−1).
If v(z)<0, both v(z±1)=v(z), so 3|v(z) and both are local
norms. If v(z)≥0, both v(z±1)≥0 and they cannot both be positive
since their difference is 2, a unit. Their sum of valuations
is v(z²−1), so each is divisible by3. Archimedean places
introduce no obstruction for an odd-degree cyclic extension.
Thus z−1 is a local norm everywhere. The classical Hasse
norm theorem for cyclic extensions of number fields (e.g. [Milne, Class Field Theory,
local-global principle, Theorem 3.1](https://webusers.imj-prg.fr/~christophe.cornut/M2/Ref/Milne_CFT.pdf#page=236)) gives the
global norm assertion. No class number or effective height
assumption is needed.

## 2. The actual fields of v36/v90 satisfy the hypothesis

Retain K=Q(sqrt(-19)), residual cyclic character fields L,L^c,
E=LL^c, F=E^{ker(eta/eta^c)}. By v90, E=FR where R/Q is the
unique cyclic cubic conductor43 field, with a³+a²−14a+8=0.
Thus E/F is cyclic of degree3, unramified outside primes above43
by base change of R/Q. At 2 it is split because the cubic
cyclotomic character of conductor43 is trivial on 2
(2^14=1 mod43).

At either prime of K above43, the v36 two cyclic characters
ramify at distinct primes: the inertia image in Gal(E/K)
is one of the two coordinate C3 subgroups. In particular
eta/eta^c is nontrivial on that whole order3 inertia, so
its kernel has trivial intersection with it. Hence E/F
is unramified at the primes above43 as well.
All number fields here are totally imaginary except R.
This proves E/F everywhere unramified and split at2.

Consequently on the trace–norm surface of v90,
    Tr x=z²+3,   N x=(z²−1)²,
every F-rational regular point admits a global B with
N B=z−1, not only those constructed along the v91 seed or
special norm-preserving operations. Set A=B² and C=x/sigma(A).
Then N A=(z−1)² and N C=(z+1)², exactly the v90
norm conditions. The six-line norm-product model is defined over F.
The signed orthogonal-pentagon branch and all geometric regularity
conditions must still be checked, and no conclusion about
matching a target representation follows from merely finding a
point. A constructive norm solver for cyclic extensions or even
dovetailed algebraic element enumeration now has an unconditional
existence guarantee for this step.

This removes a separate arithmetic obstruction from the original
parameter-surface problem and means both elliptic-fibration group
laws may be used to search F-rational points without having to
transport a norm witness along each individual intermediate
step. In practice explicit witness transport in v96/v100 may
still be fastest and avoids large norm-equation searches.
It does not establish weak approximation on the parameter K3.

## 3. Direct small witnesses for two rational rank directions

For the single q=0 direction in v100, the first auxiliary field
is R/Q itself, which satisfies the same unramified argument except
at43; alternatively use its class number one certificate.
For R/Q the norm group consists exactly of rational nonzero
numbers with valuations divisible by3 at inert primes:
integral principal primes above split and ramified primes
have generators of absolute norm p; the rational prime itself
has norm p³; the sign is a norm of -1. Thus the previous valuation
argument at odd inert primes proves the assertion here too
without handling 43 by local class field theory.

On the certified rank2 fiber E:y²=x³−455x²−123904x+31719424
with P0=(0,5632), P1=(-168,5912), choose
P1 and P0+P1=(5632/9,-123904/27). They are independent.
Rather than using the much larger -3 multiples of v100, the
reconstructed parameters are
    z1=903/739, z2=129/22,
    h1=z1−1=164/739, h2=z2−1=107/22.
In R with omega=(a²+a)/2 the following elements have exact norms:
    3−a -> 2, 1−2a -> 11,
    3−2a−2omega -> 41, −1−4a -> 739,
    −3+2a+4omega ->107.
Thus
    B1=(3−a)²(3−2a−2omega)/(−1−4a),
    B2=(−3+2a+4omega)/((3−a)(1−2a))
supply immediate, small explicit norm witnesses. In the power basis
    B1=(-162 a²+987 a−1489)/739,
    B2=(-61 a²−240 a+162)/22.
The two trace–norm variables are
    x1=(-183960 a²−2759400 a+9855644)/6007331,
    x2=(-2457 a²−36855 a+23528)/968.
For each set A=B² and C=x/sigma(A). direct_lift.py
checks all trace and norm identities, all twenty line minors,
both signed conic tangency identities, and prints the coefficients.
These two independent rational directions are much smaller than
the triple-generated examples in v100. Because they descend to
Q rather than being nonrational F parameters, they remain controls
excluded for potential v36 realization as in v90.

For completeness the same fiber has rational torsion group Z/3:
(768,11008) is a point of order3, at good primes5 and13 its
group orders are9 and15. Prime-to-p torsion reduction yields
an upper bound 3 by combining the two primes, since no other
prime divisor can survive and 5,13 divide neither relevant
opposite good-reduction order. This together with v100 gives
E(Q) ≅ Z²⊕Z/3 abstractly (our two points specify only odd-index
generation of the free lattice, not full integral saturation).

## 4. Next research

Work on the F-trace–norm surface directly, seek nonrational
direction fibers with independent point certificates, rather than
require a priori B-solvability for each point.
The exact local full-Euler filters from v97 and the structural
exclusions in v98 still apply. The Hasse norm theorem is classical;
our contribution is its concrete use with the particular cyclic
fields and trace–norm identity of v90. No worldwide priority claim.
