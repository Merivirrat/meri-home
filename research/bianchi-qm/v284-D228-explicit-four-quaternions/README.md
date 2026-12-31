# D228 reverse: four explicit quaternion symbols, no Selmer assumptions

In the notation of v277/v279, let X be the everywhere locally soluble reverse
level-nine twist over K=Q(√−57). For the chosen cubic genus-one quotient and
its rational odd-degree isogeny, write P′: X_T→E, where
E:y²=x³+n², n=−10z³−24z²−26z−56, z⁴−3z²−12=0, and T=Q(z,i).
The covariant model for P′ is reproduced in pure2.gp and independently checked
on projective coordinates in audit-pure2.gp. Put L=T(ξ), ξ³=−n².
For the four explicitly given β_j ∈ L* in explicit-four-fast.gp take
the following global classes on X:

    A_j = Cor_(L(X)/K(X)) (β_j, x(P′)−ξ),  j=1,2,3,4.

The script gives the defining polynomial, integral-basis coordinates,
and the embeddings of T and ξ in L. Each β_j has square norm from L to T.
On E_L the divisor of x−ξ is twice (ξ,0) minus twice the origin; hence
the quaternion is everywhere unramified on E_L. Pullback and corestriction
extend the classes to Br(X)[2]. Equivalently the class on E_T is cup product
with its universal [2]-torsor. The norm-one three-coordinate module realizes
E[2]; its dot product is the Weil pairing since any two distinct nonzero
even-weight vectors pair to 1 and every vector pairs to zero with itself.
The normalized evaluation at the identity is zero: x has square leading
coefficient at the origin. This gives the Hilbert-symbol / residue-bit rule
without a Brauer constant. All results are for this family of twists and
do not resolve the general Bianchi Eichler–Shimura problem.

**Outside the two testing places.** Every prime divisor of the four fractional
principal ideals is above 2, above the inert prime 5 of K, or above the chosen
prime (29,√−57−1). In particular at the *other* prime over 29 every valuation
is zero. At all good odd places outside this support the local Kummer image
and the β_j classes are unramified, so all cups vanish (the unramified
residue Galois group has 2-cohomological dimension one). At each T-place
above 2 or 3 the certificate constructs a basis of the actual local Kummer
image: exact x-witnesses have x³+n² square locally, are separated by exact
square tests on every nonempty product of their local Kummer classes, and
attain the dimensions 2,2,4,0. The dimension formula is the local [2]
Euler characteristic, dim E(T_v)/2 = number of cubic factors − 1 plus
[T_v:Q₂] at dyadic places. Each β_j pairs trivially with every such basis
element. All archimedean places of K are complex.

**The two permitted nonzero places.** In odd residue characteristic with
good reduction, an unramified Kummer squareclass pairs with β_j by its
residue square-test bit times the valuation parity of β_j in that factor.
Sum over each prime orbit exactly once (not over all conjugate roots).
The verifier identifies H24 primes by the ordered residue embeddings of the
octic field and the cubic root, proving completeness by the absolute
residue degrees. The local-bit rows are (46,336), (27,0), (45,402), and
(51,384) on the two respective twelve-slot signatures. At the inert 5 the
12 projective points have three distinct four-bit evaluations encoded by
{1,2,3}. At the selected 29, all 30 points give {0,4,5,8,9,12,13}. The
sets are disjoint, so no adelic point annihilates all four A_j. Each
coordinate encodes 0 or 1/2; equality of the two bit vectors is exactly
vanishing of all four global sums. Both enumerations include infinity and
all possible cusp points. The good model and units are checked; enumeration
of the special fibers is sufficient by smooth reduction and locally
constant Kummer evaluation.

**Replay** from the reconstructed v277 source directory (with the v279
pure2.gp added), using PARI/GP 2.17.2 or compatible:

    gp -s200M -q -f explicit-four-fast.gp
    python3 pure2-separate.py

The first command reads sepdata.gp and its pure2.gp dependencies. The four
β's and eight local x-witnesses are hard-coded: no cached number fields,
S-unit search, class-group certification, GRH, ranks, or unverified Selmer
bounds are required to verify the four classes. The second exhausts all
512 normalized maps to three bits and proves that **four** is minimal for
this two-place linear test provided one imposes its global invariant line
(the previously certified Selmer input). It is not a lower bound for the
full Brauer group or other places/quotients. The general descent principles
are standard, cf. M. Stoll, *Finite descent obstructions and rational
points on curves*, https://arxiv.org/abs/math/0606465. No priority claim.
