# v140 independent audit: QM6 full level-two inverse, genus-three twist, and height conditional

30 December 2026. This audit checks the substantive QM6 statements of the GPT-6.3 proposal. The new inverse is a finite **necessary moduli reduction**, not a proof a rational point exists or that it realizes the target Galois system. The general-Pel-equations account is not independently certified here. A corrected conditional height bound includes an archimedean constant.

## 1. Cover identification

Elkies, *Shimura curve computations*, arXiv:math/0005160, §3.1–3.2, gives the normalizer triangle group of type (2,4,6) and the arithmetic field of the marked curve:

    Q(X_6)=Q(t, sqrt(-t), sqrt(3(t-1))).

The arithmetic twist signs are explicitly checked by Elkies following equation (42); §3.3 identifies t=0,1,infinity with CM discriminants -24,-4,-3. [Lin–Yang, arXiv:1807.00466](https://arxiv.org/abs/1807.00466), equation (2), confirms Baba–Granath's normalized j takes values -16/27,0,infinity there. Thus t=1+27j/16 and the two squareclasses become j and -(27j+16). See [Elkies](https://arxiv.org/abs/math/0005160) and [Baba–Granath](https://doi.org/10.4153/CJM-2008-033-7), field-of-definition Theorem 3.17/Proposition 3.18.

For a maximal order O of discriminant 6, at 2 its radical P has P²=2O_2, residue F4, and (O/2O)^× = F4^+ ⋊ F4^× = A4. Justification: the unramified quadratic suborder splits the unit group quotient, and conjugation on P/P² by its residue units is nontrivial, hence all three nonzero translations are cycled. The reduced norm-one units locally surject on this quotient: the reduced norm of any lift is an odd 2-adic unit, adjust it by a unit in 1+2O_{unram} with prescribed inverse norm, possible by surjectivity of the unramified norm on principal units. Global strong approximation for SL1(B) split at infinity gives the same surjectivity from O^1. Therefore the index of the level-two kernel (modulo ±1) is 12. Its group is torsion free: finite-order reduced norm-one u with u≡1 mod 2 satisfies 4|Nrd(u-1)=2-Trd(u), and its trace in [-2,2] is integral; hence u=±1.

The positive normalizer preserves the mod-2 kernel, and conjugates A4. Its induced map to Aut(A4)=S4 has faithful restriction to the level quotient A4, since Z(A4)=1. The triangle generators of order 4 and 6 have squares in the norm-one group (quotient V4), and the square images have orders 2 and 3 by torsion freeness. The order-4 generator maps to a four-cycle (there is no other order-4 class in S4); the order-6 generator maps to a three-cycle (its square is order 3 and S4 has no order6). The order-2 generator is an odd involution, a transposition. The map is onto S4 since its image contains A4 and a four-cycle. The triples (2,4,3) of these exact conjugacy classes with product 1 are unique up to simultaneous conjugacy (a transposition participating with a fixed 4-cycle is adjacent in that cycle), hence define the same geometric cover as the Galois closure of

    j = x^4/(1-2x).

Indeed the derivative is 2x³(2-3x)/(1-2x)²; the branch cycle types at j=-16/27,0,infinity are respectively (2),(4),(3). The polynomial X⁴+2jX−j has discriminant -16j³(16+27j). Pull back to the marked X_6: the discriminant is square, so the arithmetic splitting-field cover over Q(X_6) has exact group A4 (geometric group already A4), constant deck group.

The true O-linear level-two cover of the marked polarized Shimura curve likewise has constant deck A4: all order-two marking changes preserve the mod-2 symplectic pairing since the reduced norm mod 2 is one; the central automorphism -1 acts trivially, and strong approximation gives the geometric group. A geometric cover isomorphism descends: its Galois conjugate differs by a deck transformation centralizing the constant A4; this deck center is trivial. This proves the isomorphism of the two covers over the marked base, independently of the finite point-count checks.

For an actual K-defined full maximal QM surface with fixed principal polarization and O-marking in the non-CM non-special locus, its level-two torsion field is therefore exactly the specialization splitting field of X⁴+2jX−j. This does NOT say that a point of the coarse moduli curve automatically gives an untwisted A/K. A central-aut ±1 twist is invisible mod 2; it must be considered when constructing the full surface. The same cover applies for all non-special objects with the corresponding marking. Since the moduli curve's function field is the marked one and the D6 quaternionic locus has the full Atkin–Lehner quotient in Lin–Yang (2), the j formula pertains to the chosen standard principal polarization; no extra arbitrary polarizations are being claimed parametrized.

## 2. Full 2-division field from target traces

For any compact Galois image in a division Schur algebra C_2 (geometric or intrinsic under v139), the reduction kernel mod 2O_2 is exactly identified by

    g ≡ 1 (mod 2O_2)  iff  v_2(Nrd(1-g))≥2  iff  1−a_v+Nv ≡0 mod4.

Here the first equivalence uses the division valuation normalized by the uniformizer P, and Nrd(1-g)=1-Trd(g)+Nrd(g). The modulo-2 maximal-order quotient depends only on the representation up to division conjugacy, since the maximal order is unique.

List every finite Galois extension of K of degree≤12 unramified outside target S and 2, with group embedding in A4, by bounded-degree/discriminant enumeration. At each candidate extension compute the complete-splitting indicator at Frobenius and compare to the mod4 trace test. Choose one unramified prime in each conjugacy class of their finite compositum. Distinct Galois subfields have distinct kernels and hence different splitting indicators on some class; at most one candidate survives. For an intrinsic division C_2 it really does exist, by compactness and unramifiedness, and the same indicator finds it. This result substantially avoids v31's much larger mod representations for the special case of 2-division, and the test identifies the full mod2 order quotient, including the radical V4 part.

When a target has C_2 division and e.g. Schur set {2,3}, the finite candidate field can be determined without finding a curve. The subgroup in A4 is uniquely embedded up to S4 conjugacy for {1,C2,C3,V4,A4}; the C2 case is the double transposition, not an ordinary transposition. Thus its natural four-point étale algebra R is determined.

## 3. Explicit genus-three parameter inverse

Set C_R to be the smooth weighted projective curve with equations

    Tr r=Tr r²=0,   v²=−Norm r,     (r,v)~(λr,λ²v).

Over a splitting field of R the first two equations cut a nonsingular conic in P²: restriction of sum of squares to sum-zero space nondegenerate in characteristic 0. The four coordinate hyperplanes give eight separate simple branch points for the double cover; two coordinates cannot vanish because sum zero and sum of squares zero would force the other two equal-and-opposite and zero. Each hyperplane meets the conic transversally, since restriction of sum of squares to the three remaining coordinates with sum zero is nondegenerate. Hence genus 3.

With characteristic polynomial X⁴+cX+d and d=−v², on the open locus c v ≠0 AND nonzero characteristic polynomial discriminant, scale by λ=c/(2v²). The resulting coefficients are 2j and −j for j=c⁴/(16v⁶), a square. The discriminant is a square since R's group is in A4, so -(27j+16) is a square. Conversely if a nonspecial full-marked j realizes R, its standard root r and v=√j yield a K-point. Nonzero discriminant ensures r generates R as an étale algebra. The excluded discriminant-zero points, including j=-16/27, must not be reported as genuine level-two geometric objects. Thus every genuine full-QM6 realization gives a K-rational point on this single curve, determined by the target. Such a K-point does not equate its Galois system to the Bianchi system: construct and twist the associated geometric candidate, then use exact v31/v139 trace comparison.

The finite local obstructions (no surviving field, no conic local point, no genus3 local point) are unconditional necessary tests. A global algorithm finding all K-points of the genus3 curve still needs additional arithmetic input. Faltings finiteness is not effective by itself.

## 4. Independent finite controls

Using the pinned raw Bianchi catalogue blob 7471bdf4e62a258a012d0d99c18905ea3de1d7f5 and the two v36 j-values, the script `check_level2.py` independently counts distinct roots of the quartic at every available good place from the first 100 traces per target, excluding 2,3,43 and the four entries where its reduced polynomial discriminant vanishes. At split p, HNF ordering is precisely b ascending with a=(1+w)/2≡−b mod p, as pinned bianchi-progs code/primes.cc lines 180–210. At inert p it works over F_(p²) with w²=−19. All 188 exact comparisons pass: 4 completely split, 58 double transposition (no roots), 126 three-cycle (1 root), 186 degree-one and 2 inert. In particular the full group is A4 for each known v36 target (both 2- and 3-order Frobenius classes), not only C3. These controls are independent of the cover argument, not an independent new Bianchi realization.

## 5. Conditional effective height of QM6 marked parameters

Assume an effective number-field abc inequality h(t)≤(13/12)rad_K(t)+C_K(11), absolute normalizations. The full O-marked j has √j and √(-(27j+16)) in K. For t=1+27j/16 and any good place v outside 2,3:

* v(t)>0 ⇒ v(t) is even, from the marked square.
* v(t−1)>0 ⇒ v(j)=v(t−1) is divisible by 4, because X⁴+2jX−j has four roots of valuation v(j)/4 (Newton polygon) and its splitting field is unramified there.
* v(t)<0 ⇒ v(j)<0; the Newton polygon has three roots of valuation v(j)/3 and one of valuation 0; unramifiedness gives divisibility by 3, and j square gives divisibility by 2.

Let S_0 contain bad target primes and 2,3. Then

    rad_K(t) ≤ (1/2 + 1/4 + 1/6) h(t) + s_K(S_0) + (log 2)/4,

where the correction follows from h(t−1)≤h(t)+log 2. Consequently

    h(t) ≤ 144 C_K(11) + 156 s_K(S_0) + 39 log 2.

The +39 log 2 term is a correction to the original proposal; it should not be suppressed absent a sharper height convention. This produces a finite effective search **conditional on** the specified effective inequality, even without knowing the level field first.

The actual Lean source at commit 6b1a33c1a32933e35fb9584b09ac00f74f4eea16, [AbcNumberField.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a329/src/Theorems/AbcNumberField.lean), declares a concrete absolute number-field abc bound. [Andrew Sutherland's verification report](https://math.mit.edu/~drew/abc-lean/index.html), updated 20 Dec 2026, explicitly reports all 287 statements verified using only the allowed Lean foundations, but also separates proof validity in the given definitions from whether the mathematical definitions have the intended classical meaning. The public checker report is substantial evidence, not our own recompile or independent semantic proof of its definitions. OpenAI's recent three-marks theorem is a separate potential effective input; not needed here and not independently fully checked. Keep the finite-height theorem conditional or explicitly tied to the externally verified formal statement. Classical effective enumeration of elliptic curves with good reduction outside S via 2-torsion extensions and S-unit equations is a different, unconditional route for the split elliptic branch; the relevant difficulty is the genuine QM branch.

No new curve or proof of generalized Eichler–Shimura is asserted. The explicit cover and reverse genus3 equation are new relative to this project; broader priority requires review. The original proposal's broader PEL parameter elimination section has not been included as fully certified.
