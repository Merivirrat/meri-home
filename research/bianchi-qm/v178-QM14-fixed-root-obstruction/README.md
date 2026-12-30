# v178 — The fixed-root geometric obstruction also for standard marked QM14

Scope: the nonspecial non-CM full maximal-order **standard marked** discriminant-14 family of the earlier v146 level-2 cover. Under that marked-cover hypothesis a K-rational root forces the parameter j14 rational over every imaginary quadratic K. Thus geometrically nonconjugate-isogenous examples in this marked family cannot have trivial/C3 full mod2 image. In conjunction with v177 this gives fixed-root exclusions for three quaternion discriminants, 6,10,14. We do not assert that every principal-polarization component of every maximal QM14 surface has the v146 marked parameter without separate checking, nor that geometric conjugacy implies automorphic quadratic twist-base-change. No world-first claim.

## 1. Reduce to one genus-one quartic
In the notation of v146, the marked full-level quartic is
  X⁴+2X³+2X²−j14², t=−j14²,
with marked squares −t and −(16t²+13t+8), as proved there. Suppose r∈K is a root. Outside singular parameters and r=0,
  j14²=r²(r²+2r+2),
so U=j14/r satisfies U²=r²+2r+2. Exact polynomial factorization gives
  16j14⁴−13j14²+8 = (2r²+3r+2)² f(r),
  f(r)=4r⁴+4r³+3r²−6r+2.
Hence the second marked square, away from the exceptional factor, is V²=−f(r). The fiber product of these two square equations over the r-line is genus3 (the quartic and quadratic have disjoint simple branch sets). However it is enough to work with the genus-one factor
  D: V²=−f(r).
Indeed f(r)=(2r²+r−1)²+6(r−1/3)²+1/3 is strictly positive over R. These elementary identities were exactly verified. The exceptional zero of 2r²+3r+2 cannot occur for a nonspecial marked point (it makes the quartic discriminant vanish). If r=0, j14=0 is special; no additional nonspecial conclusion is inferred.

## 2. Exact arithmetic of the genus-one factor
The binary quartic −f has I=177,J=3726; the standard binary-quartic Jacobian y²=x³−27Ix−27J, scaled by x=9X,y=27Y and shifted by X→x−6, becomes
  E: y²=x(x²−18x+49).
We prove E(Q)=C2 without a rank conjecture. Classical rational 2-isogeny descent: E(Q) squareclass image α is in {1,7} because x≥0 (negative x gives negative RHS) and squareclasses supported by b=49. The class7 would require the homogeneous quartic n²=7m⁴−18m²e²+7e⁴ with coprime m,e. If both are units at 7, residue −18m²e²≡3m²e² is nonsquare mod7. If either divisible by7 (but not both), RHS has valuation1. Both impossible. Thus α(E) trivial. The dual E':y²=x(x+4)(x+32) has four classes ±1,±2 from its rational 2-torsion, exhausting squareclasses supported by 2. Usual 2-isogeny rank formula 2^rank=|α(E)|·|α(E')|/4 gives rank0. Good-reduction orders at 3,5 both 4 (at 11,13 they are 16,12), so torsion at most 4; E has only rational two-torsion T=(0,0). T is not a double because x([2]P)=0 requires x=±7, neither gives a positive square RHS (x=7 gives −196). Thus E(Q)=C2 exactly. The native PARI check ellrank[0,0], elltors[2] is corroboration, not needed for this elementary proof.

The curve D has a rational degree-two divisor at infinity (two geometric points, since leading coefficient −4). Consequently Pic²(D)(Q) has precisely two classes, a torsor over E(Q).

## 3. Exact two-reflection argument over every imaginary quadratic field
The following two distinct Q-involutions on the smooth compactification of D are genus-one reflections:
  f0:(r,V)→(r,−V);
  f1:(r,V)→((r−2)/(4r−1),−7V/(4r−1)²).
The exact identity f((r−2)/(4r−1))(4r−1)^4=49 f(r) verifies the latter. The Möbius square is scalar (matrix square=−7I), and the multiplier on V composes to1. It has four fixed geometric points: r solves 4r²−2r+2=0, denominator²=−7 so the V multiplier becomes1, and at these r the value f(r)=−7r≠0. The first reflection has its usual four fixed branch points. Thus both quotient maps have genus0 by Riemann–Hurwitz. Their fibers give two distinct rational degree-two Picard classes, exhausting Pic²(D)(Q). This uses geometric fiber classes; a quotient conic need not have a rational point for its class to be Galois invariant.

For P=(r,V)∈D(K), P+P^c is a rational divisor of degree two. The corresponding Picard class matches one of the two reflections. Subtracting P and using degree-one Picard injectivity, we obtain P^c=f0(P) or P^c=f1(P). If r is at infinity its coordinate is rational already. Otherwise the first case gives r∈Q. In the second case, a zero denominator would require the finite conjugate of a finite point to be infinity, impossible. Thus
  r^c=(r−2)/(4r−1),
  4 Norm(r)−Tr(r)+2=0.
For an imaginary quadratic K, (Tr r)^2≤4 Norm r (write r=x+y√Δ with Δ<0). The equation implies (Tr r)^2≤Tr r−2, i.e. (Tr r)^2−Tr r+2≤0; impossible over R. So the second reflection cannot occur. Therefore EVERY K-point on D has rational r, for every imaginary quadratic K.

Since U²=(r+1)²+1>0 is rational and U∈K imaginary quadratic, U∈Q. Hence j14=rU∈Q. By the standard marked-family moduli parameter (v146), geometrically conjugate surfaces have the same j14 here, excluding the geometrically genuine branch in this fixed-root case. It does not prove general automorphic base-change or exclude transitive V4/A4. No computation of the genus-seven inverse's Prym ranks or recent height/weight-one theorem is needed.

## 4. Explicit eligible-field parametrizations and existing control
The D14 fixed-root solutions of the marked square equations themselves are parametrized by q∈Q*:
  r=(q²−2q−1)/(2q), U=(q²+1)/(2q), j14=rU,
  K=Q(sqrt(−f(r))),
with special/branch degeneracy exclusion and actual cubic splitting type (C3 or trivial) to check. Because f>0 the indicated quadratic field is imaginary. The equations determine the K required for each rational parameter; they are not a proof that every such point admits a full K-model of a specified conductor. This is a necessary marked-field restriction, with converse for the explicit square equations, not a universal geometric construction theorem.

For r=−1/4,U=5/4, j14=−5/16 and f(r)=233/64, so K=Q(sqrt(-233)) (absolute discriminant 932), matching the already known D932 QM14 parameter 5/16 up to its sign. This is a known control, not new model.

Analogous eligible-field forms in previous fixed-root theorems:
- QM6: t∈Q, j=(1−t²)^4/(16t²), K=Q(sqrt(−3t⁴+14t²−27)) after nonspecial exclusions, cf. v175/v177.
- QM10: l,U∈Q with U²=2l²−1, r=(l−1)/(7l−5), τ=−32r³/[(r−1)²(r²−6r+1)], j=τ/8, K=Q(sqrt(2−5l²)), cf. v177.
This is a family-level geometric obstruction, not a general solution of Eichler–Shimura. Classical inputs: Elkies and González–Rotger via v146, elementary 2-isogeny descent, elliptic Picard torsors and binary-quartic Jacobians. Targeted literature comparison of the prior full mod2/marked cover has been made; no world priority is asserted.
