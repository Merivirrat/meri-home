# v172 — Ray-class/Kummer recovery of full A4 and one cubic-field coordinate for genus-two inversion

Status: exact intrinsic residual field algorithm in the division-at-2/A4 branch; exact algebraic parametrization of its six-branch configurations; conditional finite search only through the height input of v169/v171. A known v36 model is an exact control, not a newly constructed curve. Classical A4 Kummer correspondence and Rosenhain coordinates are not new; the combination with Hecke mod4 extraction, one-coordinate cross-ratio identities, and D19 field uniqueness is the project advance. No world-first claim.

## 1. Intrinsic field from cubic ray characters and a finite F4 vector space
Use the rational Hecke compatible system with trivial central character and local trace algebra at 2 a division quaternion algebra (v165/v166). Its actual rank-two representation has image in that trace algebra after choosing the trace-algebra realization. Compactness forces reduced norms to be units, hence the image lies in the unique maximal order's units. Reducing modulo 2 gives the intrinsic residual field E of v171, even before assuming geometric occurrence. Suppose good Hecke witnesses of orders 2 and 3 identify the full A4 image by v171's mod4 test. Let L=E^{V4}, so L/K is cyclic cubic. Enlarge S to include the dyadic primes and all ramification allowed by the compatible system. The quotient L is determined by the parity pattern: at good places v outside S, v splits in L iff a_v is even. Enumerate cubic ray characters of bounded local conductor (or cyclic cubic fields of bounded discriminant unramified outside S), and use Chebotarev separating primes and the parity pattern to select the unique field; this is independent of a geometric model.

Define the finite F2 space
  V = L(S_L,2) = {d in L* : all valuations outside S_L even}/L*².
This is computed exactly from S-units and the 2-torsion of the S-class group (there is no assumption of odd class group in general). Dyadic primes are included, so precisely this support condition corresponds to quadratic extensions unramified outside S_L. For sigma generating Gal(L/K)=C3, the semisimple C3-module decomposition is
  V = V^+ ⊕ V^−,  V^+ = V^{C3}, V^− = ker(1+sigma+sigma²) ≅ F4^b.
Restriction and norm, because the degree is odd, identify V^+ with K(S,2): a fixed squareclass equals the restriction of its norm. An A4 lift is exactly one F4-line U⊂V^−; the corresponding field E=L(sqrt(U)) is V4 over L and stable under C3. The extension of C3 by V4 splits by coprimality, with nontrivial order-three action by construction. Conversely the A4 normal V4 Kummer space has this irreducible C3 action. Therefore instead of enumerating degree12 fields, there are precisely (4^b−1)/3 candidates from a finite linear algebra calculation.

For each good v splitting L, select one w above v; evaluate a class d in V^− by the three quadratic residues at w of d,sigma d,sigma²d. Their F2 sum is 0, so the triples form the 2-dimensional irreducible C3 module. With a chosen orientation this is an F4-linear map phi_w:V^−→F4. The identity split test 1−a_v+Nv≡0 (mod4) imposes U⊂ker(phi_w), while a nonidentity even-trace result excludes lines contained there. This test is independent of the chosen prime w since another w rotates the symbols. Under actual intrinsic A4 image, phi_w for the completely split v span U^perp: form the multiquadratic extension corresponding to all V^−; Chebotarev supplies every functional on V^− annihilating U (as an F2 functional, the three conjugates together give the corresponding F4 functional). Thus linear constraints from true split primes reduce the surviving ambient space to precisely dimension one over F4. Alternatively use a finite precomputed pairwise separating set in the finite candidate fields (no indefinite search if inconsistent). The above is a constructive reorganization of Kummer theory with exact trace input. See Cohen–Thorne, https://arxiv.org/abs/1302.5728 §2 and the earlier Cohen–Diaz y Diaz–Olivier quartic tables, DOI 10.1090/S0025-5718-02-01452-7, for classical square-norm/cubic-resolvent correspondence.

## 2. Exact D19 field uniqueness from Hecke-derived L and class groups only
Reuse v36 K=Q(w), w²=−19, a=(1+w)/2, p43=(a−29), S={prime over2,p43}. Its cyclic cubic L was recovered from parity by the ray test in v36; absolute polynomial
  P(T)=T⁶+2T⁵+T⁴−188T³−169T²+190T+9311
with a=(-1591+395T−74T²+16T³−3T⁴+T⁵)/388. The independently rerun PARI bnf certification returns class group C3. At 2 the unique place has (e,f)=(3,2); at 43 there are primes (3,1) above the bad p43 and (1,3) above its conjugate (v(a−29)=3 and 0 respectively). S_L consists of just two places. The complex degree-six L has ordinary unit rank2 and roots-of-unity squareclass dimension1, giving S-unit squareclass dimension5; class group of odd order contributes no further 2-torsion. On K class number1, unit squareclass dimension1 and two S places give dimension3. Hence dim_F2 V^−=5−3=2, b=1, so there exists EXACTLY ONE A4 extension of this type over the known L, without computing roots of the genus-two sextic. The order2/order3 witnesses of v171 certify the intrinsic full A4 case, so the unique line gives its full branch field. This is not merely determination of its C3 quotient.

Independent PARI factorization of the known sextic over L has three quadratic factors; writing them (X−m_i)^2−D_i, their nonsquare D_i have square product and are cyclically permuted by sigma. Each has even valuations outside S_L; indeed one can turn each into an S-unit representative by cubing it and dividing by a square principal generator of the cube of the outside-S half-divisor (class exponent3). In the bnfunits S-basis the three squareclasses were [0,0,1,0,0], [0,0,0,1,0], [0,0,1,1,0]. They are precisely the three nonzero elements of V^−. Thus the abstract Hecke-only lift agrees exactly with the explicit splitting field from v103. No new Bianchi model is inferred from its field alone.

## 3. A4 action on six branch points and direct sextic norm form
For any actual maximal full-QM surface in this A4 branch, an order-three unit acts fixed-point-free on J[2] because its difference from identity is a unit (nontrivial F4 residue). On six Weierstrass points the cycle type must therefore be (3,3), not (3,1,1,1) which fixes nonzero pair differences. All A4 permutations are even (no nontrivial map A4→C2), so its involutions have type double transposition with two fixed points. Burnside gives (6+3·2+8·0)/12=1 orbit. Thus the action is the transitive degree6 action on cosets of an order-two subgroup J. Let H=E^J, quadratic over L, H=L(sqrt(d)) with d fixed squareclass. Away from infinity the branch roots are conjugates of a primitive element alpha=s+t sqrt(d) of H over K. Consequently the sextic is
  Norm_{L/K}((X−s)^2−d t²), s,t∈L.
Conversely any alpha of degree6 over K gives that branch field E (the core of J in A4 is trivial). This describes the branch scheme, not the QM/Hecke condition. We now avoid enumerating s and t by normalized cross-ratios.

## 4. One-coordinate inversion (exact, not numeric)
Label the six points A+,A−,B+,B−,C+,C− as the three V4-orbits of two. Let c be an order-three element cycling A→B→C→A preserving signs (choose labels accordingly), and i,j,k be the three involutions fixing A, B, C, respectively and exchanging signs in the other two pairs. For a genuine configuration, normalize by unique projective fractional transformation A+=0,A−=infinity,B+=1 and write B−=x,C+=y,C−=z. All are distinct outside 0,1,∞. Then the field action, with renormalization of the three anchors, is exactly
  i:(x,y,z)→(1/x,z/x,y/x),
  j:(x,y,z)→(1/x,1/z,1/y),
  k:(x,y,z)→(x,x/y,x/z).
In particular x is in H'=E^{<k>} (one of the conjugate degree6 fields), its norm to L is 1. Fix d with H'=L(sqrt(d)). The order-three anchor transformation is
  F(r)=(r−1)/(r−x) · (y−x)/(y−1).
Thus c(x)=F(z), c(y)=F(0)=(y−x)/(x(y−1)), c(z)=F(infinity)=x c(y). Let x1=c(x), x2=c^-1(x). Then z=x2 y, and substituting into c(x)=F(z) gives the quadratic
  x2(x1−1)y² + (−x1(x2+x)+x x2+1)y + x(x1−1)=0.
Its leading coefficient is nonzero since x1≠1 and x2≠0. This determines y among at most two roots in E, and determines z thereafter. All exact Galois identities for the generators must still be tested; the quadratic alone is necessary, not sufficient. Every genuine configuration yields such a solution for the fixed equivariant labeling choice.

There is one more field-degree reduction: for x≠−1, define
  u=(x−1)/((x+1)sqrt(d)) ∈ L.
The norm-one equation is exactly what makes u fixed under the involution. Recover x=(1+u sqrt(d))/(1−u sqrt(d)); handle x=−1 separately. Thus one element of the *cyclic cubic* L, not one degree-six or three degree-twelve elements, determines at most two marked configurations. By v171, any cross-ratio x of four branch points has a Rosenhain/theta monomial ratio presentation for a corresponding marking and height h(x)≤J_R (or use the conservative larger bound 8J_R+4log2 by writing all differences in the original bounded Rosenhain triple). The elementary fractional-linear height inequality gives
  h(u) ≤ h(x)+log 2+(1/2)h(d).
Enumerate just this one bounded scalar in L of absolute degree 3[K:Q]. No need to enumerate all theta coordinates or all sextic coefficients. The Ackermann part of the bound still makes the generic algorithm impractical; choosing a small squareclass representative d and a sharper height theorem matters.

For any candidate satisfying exact identities and distinctness, the anchor renormalizations F_g define semilinear P¹ descent: theta_g(r)=F_g^-1(g(r)) respecting the labeled permutation. The cocycle identity follows by comparing the three distinct anchors (or verify every relation explicitly). Descend through the anticanonical degree-two embedding to a K-conic and solve its split test by standard effective conic algorithms. Actual genus-two canonical quotient is P¹_K, so a nonsplit conic is discarded. For a split conic select K-coordinate, transport the stable six-point divisor to binary sextic over K, enumerate K-quadratic twists unramified away S plus an overestimate of reference Jacobian bad support and dyadic primes. This avoids descending curve twists over E one by one. Even with nontrivial geometric automorphisms, a fixed chosen rational branch divisor's double covers differ only by K-squareclasses. Verify actual good Jacobian reduction and Hecke traces (v165), not good curve reduction. Positive match proves an actual occurrence independent of the height bound.

## 5. Exact check on the known D19 v36 curve
Using the three L-quadratics from §2 and a cyclic ordering, take A,B the first two factors, with roots m_1±sqrt(D1), m_2±sqrt(D2). Direct normalized cross-ratio formula is
  R=(m_2−m_1)^2−D1−D2,
  x=(R−2 sqrt(D1D2))/(R+2 sqrt(D1D2)).
Thus in H'=L(sqrt(D1D2)) the actual Cayley parameter is u=−2/R. Independent exact PARI arithmetic in L and its biquadratic algebra (basis 1,sqrt(D1),sqrt(D2),sqrt(D1D2), using the product-square relation for sqrt(D3)) gave
  u=36521611/21112050 + 5756386/31668075 T + 596327/12667230 T² − 67139/2533446 T³ − 117059/31668075 T⁴ − 6443/7037350 T⁵.
All V4 and order-three Galois identities, z=x2 y, quadratic and Cayley equalities passed exactly. This is the actual coordinate obtained from a known curve, not Hecke-to-coordinate discovery; the Hecke-only field step preceded parameter search.

Independently the root JS replay of v103's exact L-factor coefficients, reduced at two fully split controls, verifies:

|p|w|T| (x,y,z) | (x1,x2) |(R,d,sqrt(d),u)|
|--:|--:|--:|--|--|--|
|199|141|6|(123,148,6)|(139,35)|(97,53,124,160)|
|947|270|15|(781,566,487)|(296,123)|(585,560,694,293)|

For every row the original v36 sextic roots were verified, the quadratic and z relation vanish, and (x−1)/(x+1)=u sqrt(d). See verify.js for independent finite reduction. GP reconstruction script accompanies the independently checked identities. Prior root v103 factor data used for this replay; a targeted literature search found the well-known A4 Kummer and genus2 theta normal forms but no identical one-coordinate Hecke-based recipe in the inspected sources. Priority not established.
