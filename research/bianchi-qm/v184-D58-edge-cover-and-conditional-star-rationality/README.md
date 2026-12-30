# v184 — D58 arithmetic edge inverse, elliptic Prym, and a quadratic marked-point rationality criterion

This extends the level-two inverse to a case where the four-point quotient itself has genus two, so a rational quartic polynomial ansatz is inadequate. It also gives a uniform elementary Picard-class criterion for rationality of star parameters of imaginary quadratic points. No new Bianchi realization in discriminant58, no proof of general ES, no worldwide priority claim. The structural deductions use known classical Shimura models and explicit rank computations.

## 1. D58: recover the arithmetic S4 cover through the partition and edge actions

Guo–Yang [arXiv:1510.06193](https://arxiv.org/abs/1510.06193), Tables2/16, gives X58: y²=−2j⁶−78j⁴−862j²−1682, w2:(j,y)→(−j,−y), w29:(j,y)→(j,−y). Star variable s=−j²/19, F(s)=2(6859s³−14079s²+8189s−841). Its branch values: CM−8 at ∞ (w2); CM−232 at0 (w58); three roots of F (w29); CM−3 at27/19 (elliptic order3). Normalizer conjugation S4 as v145 and v181. At infinity and0 odd division valuation at2 gives transpositions. At roots of F the norm29 involutions map to double transpositions: trace-zero unit squares to −29≡3 mod4, hence not scalar mod2; at CM−3 norm-one elliptic maps to 3-cycle since no order3 in projective principal congruence. The four-point quotient has genus2 from ramification contributions 1+1+3*2+2=10. The S4→S3 partition quotient of degree3 instead has two simple branch values ∞,0 and a triple branch at s=27/19; its genus is0. Normalize t=s/(s−27/19)=j²/(j²+27). The unique triple pole and critical preimages of 0,1 are rational, giving precisely t=3z²−2z³. The normalized cubic discriminant squareclass is 3t(1−t)=−19s modulo squares, the marked j field as required.

For the fixed cyclic cubic residual field L/K this gives a direct Cardano/Kummer inverse. With r=2z−1, r³−3r=2(27−j²)/(27+j²). Over K'=K(zeta3), write r=alpha+alpha^-1, alpha³=(3sqrt(−3)+j)/(3sqrt(−3)−j) or its inverse. If L K' has chosen Kummer generator with cube c in K', solve for j as
 j=3sqrt(−3)(c u³−1)/(c u³+1), u∈K',
including the inverse Kummer character choice. If K'≠K, retain the norm descent condition on u to have j in K. This is a one-parameter cyclic inverse, not yet a solution of the full V4 constraint.

To recover that constraint, use the S4 action on the six unordered pairs of four letters. Its stabilizer of one edge lies in the stabilizer of its partition, so this gives a quadratic cover of the z-line. Relative to the partition quotient, transpositions and 3-cycles cause no additional ramification; at each double transposition, exactly two of the three partitions have their two sides exchanged. Substitute s=(27/19)t/(t−1) with t=3z²−2z³. Direct factorization gives
 F(s(z))=2 G3(z) H6(z)/[(z−1)^6(2z+1)^3],
 G3=32z³−48z²+18z−29,
 H6=512z⁶−1536z⁵+864z⁴−64z³+906z²+18z+29.
Both polynomials are irreducible over Q and coprime. At each F branch the unique unflipped partition is fixed by the inertia centralizer, giving exactly the degree3 factor G3; the other six preimages are the relative quadratic branch. Therefore the arithmetic edge cover is W²=c0 H6(z) for a constant rational squareclass. To fix it, compute over the cubic partition field
 Norm H6=(2048t³+7680t²+9114t+841)²/2=P(t)²/2.
The norm of an edge Kummer class must be square: orient the three partitions by selecting the side containing letter1. Every permutation changes either zero or two of the three signs. Hence Norm(c0 H6)=c0³ P²/2 square, so c0=2 modulo squares, without using a known geometric specialization. The true arithmetic edge cover is W²=2H6.

Let z_i be the three partition roots, d_i=2H6(z_i), W_i²=d_i, choose product W1W2W3=2P(t). The four sums with an even number of minus signs transform under the original S4 action, generating the same splitting field. Their symmetric coefficients are exact:
 S1=sum d_i=3(16t+11)(16t+29),
 S2=sum_{i<j} d_i d_j=24(4t+5)P(t).
Thus a full arithmetic four-point polynomial is
 **U⁴−2S1 U²−16P U+S1²−4S2**,
 with constant −3(65536t⁴+327680t³+676608t²+340928t−170723), discriminant −2^18·3^15 t(t−1)P², sign squareclass3t(1−t). All formulas checked by independent symbolic resultants. Reduction mod the cubic gives 2H6(z)=256t²+496t+324z²+(288t+36)z+58, simplifying the inverse. For nonspecial full marked surfaces the splitting field specializes as in prior constant level-two arguments; not an existence theorem. Full level-two genus29: X58 genus2 with four order3 elliptic points; residual cyclic cover genus8, full V4 cover unramified thereafter.

## 2. A fixed elliptic Prym for D58 and why it avoids the norm-only trap

Prescribe cyclic cubic field L/K and an anti Kummer class d in L with square norm, representing the nontrivial residual V4 orbit. Over L the inverse conditions include
 3z²−2z³=t, W²=2H6(z)/d, y²=F(s(z)), j²=−19s.
Set Y=y (z−1)^3(2z+1)²/W. Then
 Y²=d (2z+1)G3(z)
   =d(64z⁴−64z³−12z²−40z−29).
This fixed genus-one quartic has Jacobian the twist E232^d of the elliptic curve with minimal model [0,−1,0,8,−4], conductor232, j=48668/29, rank1 and trivial torsion over Q. The binary quartic invariants I=−29808,J=1772928 identify its Jacobian exactly. The three conjugate twisted elliptic factors are non-CM and nonisogenous over L (distinct nontrivial squareclasses). More strongly, the maps from the full inverse over L pull back nonzero differentials in three distinct nontrivial character spaces of V4: the appropriate deck sign flips W_i, hence Y_i, while base y,z_i remain fixed. The three pullbacks are linearly independent; they do not have an identical norm relation as in the D26 cubic resolvent. Even if the genus-one torsor has no rational point, use the degree-two divisor from its z-map and P→[2P−D2] into its Jacobian, with nonzero differential. Thus if rank E232^d(L)<3, ordinary factor Chabauty on its restriction of scalars provides a genuinely nonzero annihilator on the full inverse. Local explicit computation and rank proof for an actual field remain necessary. We have no new D58 Bianchi target here, and do not assert rank always small.

## 3. General Pic² criterion restricting imaginary quadratic marked points

Let Y/Q be a smooth genus-one curve with a Q-defined degree-two map s:Y→P1, hyperelliptic involution i. Let J=Jac(Y). Suppose J(Q) finite and exponent dividing2. Pick the rational degree-two divisor class of s, D0. Rational Pic² classes form its translate by J(Q). For a quadratic point P over K, the rational divisor P+P^c belongs to some class D0+T (T∈J(Q)); its associated reflection is i_T=translation(T) composed with i, because in geometric group coordinates the reflection of degree-two class D sends P to D−P. Thus P^c=i_T(P). For 2-torsion T, the two involutions commute; i_T induces a rational Möbius involution M_T on the s-line. If T=0, s(P) is rational. For T≠0 the induced M_T is nonidentity: a nontrivial translation cannot be the deck involution.

Two useful sufficient exclusions:
 * If Y/<i_T> has no Q-points, a rational conjugate-pair divisor cannot lie in this reflection's fibers. In particular a genus-zero quotient with no real point suffices.
 * If K is imaginary and M_T=(a s+b)/(c s−a) has positive determinant −a²−bc, a nonreal s cannot satisfy s^c=M_T(s). Otherwise c Norm(s)−a Tr(s)−b=0; multiply by c and use Norm≥Tr²/4. The resulting quadratic in trace has negative discriminant (−c² det M_T) and positive leading coefficient. c cannot be0 in the positive determinant case. Points at poles/infinity already have rational s.

If every nontrivial T is excluded in either way, all imaginary quadratic points have rational s. This is a finite explicit criterion, not universal for arbitrary genus-one quotients. More generally with finite J(Q) but odd torsion, the finite Pic² reflection classification still holds; the reflections need not descend as Möbius maps of this particular s-line. If J has positive rank there are infinitely many classes and this argument alone does not suffice. And on a genus-zero marked Shimura curve with a K-point (D6,10,22) broad star rationality is impossible: on Res_{K/Q}P1 the functions s(P),s(P^c) depend independently on the two factors after base change, so their equality is a proper algebraic locus, not all K-points. Only more restricted residual branches can be obstructed there.

## 4. Applications on actual classical Shimura quotients

For D58 the analogue is simpler. In the stated model w58=w2 w29 acts by (−j,y), while w2 acts by (−j,−y); these give the two elliptic quotients Y1 and Y2. With s0=j², E2:y²=x³−862x²+131196x−5658248, x=−1682/s0,Y=−1682 j y/s0². GP rank0 and torsion trivial, so E2 image trace zero implies s0 rational, as for D26,D38. The other elliptic quotient has rank1, so this alone cannot restrict j itself to rational outside one exceptional K. Still the star parameter s is rational and marked conjugates geometrically Atkin–Lehner-related.

Other level-one models of Guo–Yang, with full hyperelliptic variable j and s=j², have the genus-one quotient y²=f(s):
 * D62: f=−64s⁴−99s³−90s²−43s−8, Jac conductor62 rank0 C2. Nontrivial reflection M(s)=(8s+5)/(−19s−8), determinant31, y→−31 y/(−19s−8)². Exact f(M)den⁴=31² f and fixed roots. Exclude by positive determinant.
 * D69 (odd discriminant; no dyadic A4 statement here): f=−243s⁴+1268s³−666s²−2268s−2187, Jac conductor69 rank0 C2. M=(27s−81)/(5s−27), determinant−324, y→+324 y/den². For P^c=i_T(P) set U=s+s^c, W=y/(5s−27), both rational. Exact invariant equation W²=−(243U²−1268U+1692)/25 has negative discriminant and strictly negative right hand side for real U. Exclude by no real quotient points.
 * D94: f=−8s⁴+69s³−234s²+381s−256, Jac conductor94 rank0 C2. M=(8s−21)/(3s−8), det−1, y→+ y/den². Invariants U=s+s^c, W=y/(3s−8) give W²=−(8U²−69U+162)/9, strictly negative for real U; exclude.
 * D51 (odd D): f=−(s+3)(243s³+235s²−31s+1), Jac conductor51 rank0 trivial torsion. Only one reflection class.
In each application all imaginary quadratic full marked points have rational star s, so their conjugates are geometrically related by Atkin–Lehner isogenies. This is a geometric restriction for the given full marked moduli problem; transport from every possible geometric polarization and automorphic twist/base change would require separate arguments. No claim all rational s points are automorphically base change. Examples D39/D55 have rank0 C2² but some induced quotients do have real points, and D35 rank0 C3, so this criterion alone does not settle them.

All rank and torsion results independently verified with exact GP. The Möbius and conic identities as well as D58 norm/quartic and Prym invariant identities verified symbolically. Sources Guo–Yang above, Rotger classical bielliptic Shimura theory, v145/v181/v183. Run `python d58.py`, `python pic2.py`, `gp -q ranks.gp`.