# v228 — D59 1044.1-a resolved; exact Serre polynomials for the last undecided class

## Outcome

The second of the three exceptions of v224 is now resolved: **2.0.59.1-1044.1-a has minimum curve genus 3**, not 4. This is an exact Serre obstruction certificate using its K-defined degree-three isogenous neighbor and a rational 3-glued elliptic complement. It independently reproduces the positive-square result of the native computation using a separate MPFI/MPFR interval implementation. The genus-two impossibility was already proved in v223 for the entire Q-isogeny class.

The accumulated catalogue is now **191/192 exact** (65 at genus 2, 59 at genus 3, 67 at genus 4). Only D31 5050.10-c remains, known to be of minimum genus either 3 or 4. For this last class we now have two rigorously reconstructed degree-15 Serre modular-value polynomials (one for each 3-isogeny vertex), reducing this specific triple-3-gluing family to four genus-four rational-point questions. No valid rational point was found at naive height <= 10^6 for any of the four, which is not an impossibility proof and not exhaustive over all possible genus-three Jacobians.

## 1. D59 actual Jacobian existence

Let K=Q(a), a²-a+15=0. The original short curve is y²=x³+Ax+B with A=-825a+4650, B=10160a+119686. The rational cyclic 3-kernel root is r0=-5a+11. The exact Vélu quotient has coefficients
A'=-9A-30r0²=9975a-34230,
B'=-27B-42Ar0-70r0³=856880a-2139242.
On this isogenous E' the rational 3-line has x-coordinate r=15a-33 and y²=143360a-3006464=(-448a+64)². These equations and the division polynomials are checked in dual-kummer.gp.

Choose F/Q with Tate normal parameters u=-101/261, delta3=3/29, b=(u³-delta3)/27. With M=783 the integral Tate equation has coefficients [-303,0,-2869568,0,0]. As in v227, using the square twist of E' by its y² coordinate to put the rational point into Tate form, the norm of its Kummer parameter is 2^42 * 3^32 * 29. Multiplying by delta3 gives (2902376448)^3. Thus the same exact Kummer class cancellation and conjugation-compatible maximal isotropic H construction of v227 apply. E' is K-isogenous to the original curve, so its Res has the same designated strict spin motive. The elliptic factors are geometrically nonisogenous; the resulting quotient ppav is geometrically indecomposable.

The LRZ weight-18 criterion uses the scaled rational basis of v227, now D=59 and M=783. The integer a priori proof via de Jong Prop. 9.3, stable reduction, the Néron invariant lattices and pullback under the isogeny is identical. The independent MPFI/MPFR 900-bit computation in dual.py encloses the integer

24104474519844389508979597115556575951485679654052602573899849196809350759312408613495699778212697117384017648287744000000

with real error <9.49e-58 and imaginary interval containing zero. Its exact positive square root is

4909630792620193503605001540169044231980609518881485094912000.

Thus this is an actual Q-Jacobian rather than its Serre twist. The full proof is as in v227, not a numerical-only candidate. The genus minimum follows from the global v223 obstruction to genus two. We do not yet recover the plane-quartic equation in this version.

## 2. Exact one-parameter Serre functions, not numerical interpolation

For a fixed E/K with rational cyclic 3-line, let d0 be a rational squareclass with its line character over K the restriction of the quadratic character of d0. In the present three families d0>0. Let the rational Tate complement F0(u) have a1=u, a3=(u³-delta0)/27, where delta0 is a fixed nonzero rational parameter. Twist this F0 by d0 to give F(u); its Kummer extension class, after twisting the characters, cancels the norm of E's class by our exact GP cube check. The same H as in v227 defines a principally polarized quotient A(u) over Q(u).

For clarity, the Kummer class sign is independent of the chosen nonzero generator of the 3-line and its paired vector; simultaneously changing the signs multiplies both by -1 and defines an isomorphic quotient. The anti-real condition on the complementary Q3 (P3 real since d0>0) determines it modulo a shift by P3 uniquely. Changing Q1 by kP1 changes Q2 by -kP2 and the H generator by k(P1-P2), leaving the subgroup unchanged. Thus the analytic period basis selection at varying real rational u consistently computes the same Q(u)-family value in the fixed Hodge basis.

Write X(u) for the unscaled LRZ scalar -chi18 in basis omega1+omega2, theta(omega1-omega2), omegaF(u). It is a rational function over Q because the modular form, quotient and generic differential basis are defined over Q(u).

**Degree bound.** At each finite place of Qbar(u), the short equation for F(u) has coefficients regular in u. Over a finite extension one may acquire stable reduction of its geometric genus-three Jacobian and semistable elliptic factors. The determinant integrality argument of v227 (now for a DVR of the function field, same de Jong Prop. 9.3) shows X has no pole there. In characteristic zero the fixed theta combination is a unit in this function-field valuation. At u=infinity put v=1/u; scaling F coordinates by v² and v³ makes the Tate coefficients a1'=1 and a3'=(1-delta0 v³)/27 integral (likewise the twisted short coefficients scale by v⁴ and v⁶). Its invariant differential becomes omegaF/v, so the weight-18 scalar in the scaled basis is v^18 X. The same no-pole argument at v=0 proves deg X<=18. This establishes a priori that X is a polynomial of degree at most 18. The geometric nonhyperelliptic condition needed by de Jong holds generically because a certified sampled value is nonzero.

For 19 distinct rational u, the same differential-scaling argument over number fields gives an a priori integer after multiplication by (2D M)^18 where M is explicitly chosen so the scaled F equation is integral. For the twisted F short equations the script checks M^4 A_F,M^6 B_F integral. Each number is enclosed by MPFI/MPFR to error <1/2, therefore integer-recovered exactly. Dividing by the known scale gives X(u) exactly. Nineteen such values, not approximate correlations, prove the exact polynomial via interpolation. All three independently reconstructed families happen to have degree 15 and factor as a nonzero rational constant times a square of a cubic times an irreducible degree-nine polynomial.

## 3. Last unresolved label: two exact polynomials and searches

For D31 5050.10-c the original short curve has A=81648a-2083104, B=-70462224a+1134930960, line r=1116. GP proves its line character comes from d0=93 and that delta0=1/10 gives exact norm cancellation. The dual K-defined 3-isogeny vertex is A=-734832a-18615744, B=-1924525008a-30298907952, r=-3348, with a rational 3-point (d0=1) and delta0=1/505. Both exact cube and square class checks are included. The scripts batch.py and batch-dual31.py, plus the preliminary saved first eleven rigorously enclosed samples of the original family, reconstruct 19 exact values for each case. All these inputs are in the JSON files and replay logs.

The unscaled X factors and the exact integer polynomials representing its squareclass are in interpolate.log and the two D31 squareclass.txt files. Each remaining degree-nine factor gives a genus-four hyperelliptic curve. A rational u away from singular F parameters giving X a nonzero square yields an actual Q-genus-three curve. If X has squareclass -31, the K/Q quadratic twist of A is an actual Q-Jacobian by LRZ; the induced B=Res E is Q-isomorphic to its twist by the character of K (over K the sign change on the second factor makes the descent isomorphism). Thus both squareclasses suffice. Neither the irreducible degree-nine factors nor the cubic square factor currently gives a valid rational root.

PARI hyperellratpoints tests both squareclasses for both vertices to naive x-height 10^6, returning no affine point. This is a finite check only. It does not rule out points of greater height, different gluing families, or prime-power gluing degrees. The label therefore remains rigorously in the range 3 or 4.

For completeness the original D59 vertex with line character d0=177, delta0=2 is also exactly interpolated. The actual genus-three resolution above uses its separate dual vertex, not a guessed root from the original polynomial.

## References

- Lachaud–Ritzenthaler–Zykin, Theorem 4.2.1, https://arxiv.org/abs/0802.4017.
- de Jong, §8 and Proposition 9.3, https://arxiv.org/abs/1711.02990.
- Cremona–Thongjunthug, Theorem 19/Algorithm 20, https://arxiv.org/abs/1011.0914.
- Exact full proof of Galois gluing, integral scalar, and interval summation also in v227. The classical methods are explicitly attributed; the exact specializations and arithmetic polynomial reductions are project results pending external review.
