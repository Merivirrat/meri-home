# v191 — Exact conductor of the explicit QM22 seed

This is a geometric conductor certificate for the seed from v190 over K=Q(i), not a new catalogue match or a proof of reverse Eichler–Shimura.

A compact equation is y²=f(x), with coefficients in ascending order:
```
334626614168 -156577647424i
64087346532 +268540302624i
-72559566156 +4286269878i
-5807166310 -4765151699i
-794782329 -2214243735i
128778771 -138891225i
10640560 -21953894i
```
It is obtained by dividing the prior sextic by its Gaussian coefficient content, up to a unit (so at worst a quadratic twist). This preserves full K-defined quaternion multiplication B22 and potential good reduction. The discriminant norm is 2^26 * 3^84 * 5^48 * 11^60 * 109^4 * 397^4 * 461^12. At inert 11, substitute x=11X,y=11^3Y, yielding integral coefficients and discriminant valuation zero (the original valuation 30 falls by 30). Thus the seed has good reduction at 11.

Use the division algebra B22 at the coefficient prime 11. A maximal order can be arranged on the Tate lattice by a K-isogeny; the centralizer representation on the rational Tate space has values in the opposite quaternion algebra, with reduced norm cyclotomic. The image of a compact subgroup fixes a lattice in the unique valuation ring of the local division algebra. Reduction modulo its maximal ideal yields a character theta into F_121^*. At primes away from 11, inertia is finite by potential good reduction; its reduction into F_121^* is injective: the kernel is pro-11 and a quaternion division algebra over Q_11 cannot contain an element of order 11, whose minimal polynomial has degree 10. The inertia image hence has order dividing 12, by the determinant/norm-one condition. Every nonidentity inertia element acts without fixed vectors on the two-dimensional split representation (g-1 is invertible in the division algebra). At each ramification-group step its codimension of invariants is twice that of theta. Consequently the rank-two Artin conductor exponent is 2 a(theta), away from 11. At 11 the geometric good-reduction calculation provides the exponent, not the residual character's conductor.

The character is unramified outside the discriminant primes and the coefficient prime. At 2, the fourth-power map on U_3 gives U_7 by the 2-adic logarithm; at inert 3, U_1 cubed is U_2 by the 3-adic logarithm. At the other primes away from 11 it is tame, and at 11 its residual character is tame. Thus a ray modulus bound is P2^7 (9)(5)(11)(109)(397)(461). The certified Gaussian class group is used in the attached PARI script. Frobenius trace/norm at 182 split good primes (counting the sextic directly) restrict theta to the two Galois-conjugate characters in the log. Greedy HNF indices prove the selected prime classes generate the ray group modulo 120; all 2048 permitted assignments are exhausted, 64 are consistent characters and only two remain. This is an exact ray-class argument, not an inference from approximate equality of L-functions.

Both characters have conductor P2^7 (3)(5)(11) P109 P397 P461, where the last three have i=-33,-63,-48 respectively in their residue fields. The rank-two geometric conductor is therefore
```
P2^14 (3)^2 (5)^2 P109^2 P397^2 P461^2
N = 330081235120786728960000
```
The Jacobian has twice the rank-two conductor exponents. Identification of the automorphic conductor uses the local compatibility hypotheses discussed in v189; it is not needed for the geometric calculation here. Source for the moduli family and its full endomorphism marking is v190 (Lin–Yang, Genao and the explicit Mestre isometry); prior ray verification was v189. The compact equation was independently point-counted, and the finite character calculation independently replayed. No external peer review or first-priority assertion.
