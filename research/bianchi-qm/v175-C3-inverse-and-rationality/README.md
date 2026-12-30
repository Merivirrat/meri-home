# v175 — C3 (non-A4) extension of the inverse, D516 finite replay, and rationality obstruction

Scope: a third independently validated inverse replay on already-known non-CM maximal full QM6, label 2.0.516.1-64.1-b. It has C3 rather than A4 mod-2 image; this is a meaningful extension beyond the previous transitive-branch A4 algorithm. The new genus-one parameter and rationality obstruction are elementary deductions from the already established v140 D6 quartic cover. v147 already proves stronger global uniqueness for this particular D516 quartic using Chabauty/Mordell–Weil sieve; do not present that uniqueness as new. No new Bianchi realization or general ES proof.

## 1. Intrinsic mod-2 group exactly C3 from Hecke data
K=Q(w), w²=−129, discriminant −516; S={dyadic prime}, level (8). Pinned public upstream commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, newforms/newforms.129.1-100, blob 73c5e7253afca1e891ea70b96651ad872d254c2a, row 2.0.516.1 64.1 b, 25 Hecke entries, 24 good away from coefficient2. Work in division-at-2 QM6 trace algebra as in v171/v172; do not use known v61 j or equation.

Native PARI exact class group of K=[6,2]; ray modulus P2 has cyclic factors [6,2], unique cubic character (first log mod3), parity matches all24 good rows. Same ray basis, kernel diag(3,1), yields
  L absolute polynomial P(T)=T⁶−2T⁵+7T⁴+18T³+114T²+72T+144,
  w=(−T⁵+2T⁴−7T³−6T²−126T−36)/12,
  T³−T²+(3−w)T+12=0.
Field discriminant −516³, certified Cl(L)=C2², so relative L/K unramified. The polynomial discriminant of the relative displayed cubic is (33−3w)² (root independently verified); its index can cause repeated reduction at good primes, not actual field ramification.

S_L consists of three places above2 with e2,f1. Their ordinary class log columns all (1,0), hence S-class=C2. C3 acts trivially on this S-class, so the nontrivial C3 part of L(S_L,2) lies entirely in S-unit squareclasses (odd-degree character decomposition). The S-unit space has dimension6, anti-space dimension4. The native basis for the anti-space in bnfunits coordinates, written as rows of a 6×4 matrix, is
  [[1,1,0,0],[1,0,0,0],[0,1,0,0],[0,0,1,1],[0,0,1,0],[0,0,0,1]].
The five F4-line representatives are [110000],[101000],[011000],[000110],[110110]. All eight even-trace good rows have mod4 predicate 1−a_v+Nv≡0; the five candidate lines' mismatch counts are [5,5,7,8,7]. All are excluded. Since the prime-to-radical order-three quotient is nontrivial and subgroups of A4 containing order3 are C3 and A4, the full image is exactly C3, not A4. Thus branch field E=L. In particular it WOULD BE WRONG to apply v172's transitive-six-point A4 partition theorem here. Native replay used same ray basis and exact class/unit action; root field.js used elementary finite field root counts and confirmed the split patterns at all 22 good squarefree polynomial reductions, retaining two index-prime cases (3, and one above5), both checked by native field computation.

## 2. Extend the direct direction search to cyclic cubic branch field
In maximal B6 family, the canonical partition is defined by the generic BG factor identities of v173 (over K(h)), not by a general A4 uniqueness claim. Over actual branch field L all branch points are defined, so normalized ξ,η,ζ∈L. The order-three image has no fixed nonzero two-torsion, hence acts (3,3) on the six points and cyclically permutes the canonical three pairs. The canonical D6 identities Tr(ξ²)=3 and ξηζ=1 still hold. The construction in v173 therefore works with squareclass d=1, retaining only v a square in L, with coherent sign of u=√v chosen for norm1. This is not an assertion that an arbitrary C3-invariant pairing gives those identities.

Trace-zero basis e1=T−1/3,e2=T²+(5−2w)/3. Root independent JS sieve, all stored good split-K rows with −6 square and squarefree relative cubic: 11 (12 considered; one repeated reduction skipped). Use only Hecke values and this relative cubic, d=1. With numerator components ±30, denominator ±10, sign-reduced denominator, 818,620 raw pairs. After sorted eleven local filters counts 89389,9549,1464,215,43,12,5,3,3,2,2. The final two raw pairs are ((−14,0),(2,−1)) and ((−28,0),(4,−2)), one distinct ratio
  λ=−(4+2w)/19=−14/(2−w).
Native 6.2 independently started with smaller box 12/6 (no survivors), then 30/10, obtaining precisely this ratio from the stored rows alone (additional v61 independent actual traces also pass, not needed). The search is finite, not exhaustive beyond the box.

Exact arithmetic independent GP and JS:
  b=λ e1+e2, scalar Tr(b²)/(2N b)=(108+3w)/200,
  v=(632−63w)/200+(9−6w)T/100+(108+3w)T²/200;
  u=(741−19w)/300+(79−11w)T/300+(11+w)T²/75,
  v=u², Tr v=3, Norm v=Norm u=1, e2=921/64, j=256/729.
This matches independently certified prior v61 only after the search; not a new curve. Root scripts field.js, search.js, exact.js replay the distinct arithmetic.

## 3. C3-specific fixed genus-one parameter from the existing quartic cover
The v140 quartic X⁴+2jX−j over K has Galois group exactly C3 in this branch. Its natural faithful four-point action has one rational root r and irreducible cyclic cubic factor. For j≠0, r≠0 and 1−2r≠0, the root relation
  j=r⁴/(1−2r)
makes the j-square condition exactly 1−2r=t² (t∈K*, t≠±1). Scale the remaining cubic by r: it is
  Z³+Z²+Z+1/t²=0,
while j=(1−t²)^4/(16t²). Its discriminant equals (−3t⁴+14t²−27)/t⁴. Thus C3 (irreducibility and square nonzero discriminant), with the full marked conic condition in v173, is equivalent on the nonspecial open to
  y² = −3t⁴+14t²−27,
and the prescribed cyclic cubic splitting field must be verified. Indeed
  256 t²+27(1−t²)^4=(3t²+1)²(3t⁴−14t²+27),
so sqrt(−16−27j)=(3t²+1)y/(4t), as required for the BG conic. If 3t²+1=0 the cubic has root1 and cannot be the actual irreducible C3 case. Exclude singular and special CM family points. Conversely any candidate satisfying these equations and the fixed field check gives the marked BG parameter; actual QM model and full Hecke comparison remain necessary. The quartic in t has distinct roots, a genus-one curve (call it a torsor before a rational point is known). It maps to the fixed rational elliptic curve
  E': Y²=X(X²+14X+81),   X=−3t², Y=−3ty.
This is a direct algebraic relation to the earlier D6 quartic, not a replacement proof of v147 complete rational points. For D516 the recovered r=4/9, t=±1/3, y=±4w/9; take matching sign, X=−1/3, Y=−4w/9. Native PARI ellrank(E')=[0,0], twist by −129 rank [1,1], with point [43,7396] in integral twist model; no global generator saturation asserted. The D516 genus-one quotient has rank1, but this alone does not certify finite parameter completeness.

## 4. Unconditional rationality and geometric-genuineness obstruction for every imaginary quadratic K
**Proposition (all imaginary quadratic fields):** let K be any imaginary quadratic field. In the non-CM maximal full QM6 branch with full nontrivial mod-2 image C3, the parameter t of §3 is necessarily rational, hence j∈Q. Therefore a resulting surface and its quadratic conjugate are geometrically isogenous (BG j classifies the geometric principally polarized family, which v170 represents up to K-isogeny). In particular the strongly geometrically genuine property A_bar not isogenous to A^c_bar is impossible in this case. This does not assert unqualified automorphic quadratic-twist base change.

Proof of needed E'(Q)=C2 without reliance on a computational rank guess. Standard rational 2-isogeny descent: positive x squareclasses on E' lie in {1,3}, since b=81 and x²+14x+81 is positive for real x. Class3 would require N²=3M⁴+14M²e²+27e⁴ for coprime M,e. If both 3-adic units, residue2 is impossible. If 3|e, valuation1; if v3(M)=1, divide by9 and residue2; if v3(M)≥2, valuation3. Thus the image is trivial. The 2-isogenous E'':Y²=X(X−32)(X+4) has squareclasses {1,2,−1,−2} from rational 2-torsion; these exhaust the classes supported at2. The usual isogeny index formula 2^rank=|α(E')|·|α(E'')|/4 gives rank0. Good reductions at 5,7,11 each have order8 (direct counts). T=(0,0) is the only rational nontrivial 2-torsion and is not twice a rational point: duplication x([2]P)=(x²−81)²/[4x(x²+14x+81)] forces x=±9, negative impossible and x=9 gives Y²=2592 not square. Thus rational torsion exactly C2.

Now let P=(−3t²,−3ty)∈E'(K); P not O or T. Trace P+P^c∈E'(Q) is O or T. If T, P^c=T−P, and the addition formula gives x(P^c)=81/x(P). Therefore Norm(x)=81 and Norm(t)=3 (positive imaginary quadratic norm), so t^c=3/t. The translation formula is y(T+P)=−81Y/x², hence for P^c=T−P we get Y^c=+81Y/x². Substitute Y=−3ty to obtain y^c=3y/t². In particular k=y/t∈Q and u=t+t^c∈Q. Dividing the genus-one quartic by t² gives k²=14−3(t²+9/t²)=32−3u², or k²+3u²=32. This is impossible over Q: 2 is inert in Q(sqrt(−3)), so a nonzero norm has even 2-adic valuation, whereas 32 has valuation 5. Alternately, for primitive integral numerator pair, one odd and one even makes valuation0, and both odd makes valuation2 (mod8); removing joint even factors always leaves even valuation. This contradiction works for **every** imaginary quadratic K, not just fields in which 3 fails to be a local norm. Hence P^c=−P, so x∈Q and Y is anti-invariant. This gives t²∈Q, t rational or purely imaginary (wQ). The quartic RHS −3(t²)²+14t²−27 is strictly negative for all real t² because its discriminant is −128. Thus y is nonzero purely imaginary, and if t too were purely imaginary then Y would be rational nonzero, contradicting anti-invariance. Therefore t∈Q.

This gives an unconditional structural exclusion of geometrically genuine non-CM maximal full QM6 surfaces with nontrivial C3 residual image over *all* imaginary quadratic K. It applies, in particular, to D516, but does not give full parameter uniqueness already proved in v147. The proposition does not concern A4, trivial/V4, or other quaternion discriminants. A targeted literature search found the standard Shimura parametrization and rational torsion theory, but no identical cyclic-image obstruction in the inspected sources; priority is unestablished.

## 5. References and bounded scope
v140–v141 quartic inverse and v147 stronger exact D516 six-point result; v172–174 Kummer, one-direction, and A4 controls; v61 exact known D516 geometry; Baba–Granath DOI10.4153/CJM-2008-033-7. All exact structural statements above are classical deductions, not reliance on recent formal weight-one realization/height. Only global termination of arbitrary bounded-height search is conditional on height as in v169. Actual three-target finite inverse experiments now include distinct D19/A4, D91/A4 and D516/C3. This is computational validation, not proof of general occurrence. No world-first claim.
