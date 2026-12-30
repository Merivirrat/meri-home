# v173 — Scalar square filter and D6 one-K-parameter inverse: bounded Hecke-only replay

Status and comparative scope. Exact general A4 reconstruction identities and exact specialization on the marked non-CM maximal QM6 family, plus an actual finite source-only inverse search for the already-known v36 D19 target. Does NOT find a new eigensystem, prove full generalized ES, or certify global completeness of the coefficient box. Project v140–v141 already established intrinsic mod4 splitting and the D6 quartic/genus-three inverse; see v171 PRIORITY-NOTE. The new advances here are an equivalent explicit one-K-projective-coordinate filter, proof of D6-specific Rosenhain identities, and a direct independently replayed finite search in that coordinate. No world priority is asserted.

## 1. General base-field square test
Use v172 notations x,x1=cx,x2=c^-1 x; except x=−1, set
  ξ=(x−1)/(x+1)=u√d, η=cξ, ζ=c²ξ.
Their squares belong to L and the product s=ξηζ belongs to K (the V4 sign flips change two signs, and c cycles them). Set e2=ξ²η²+η²ζ²+ζ²ξ²∈K. All ξ,η,ζ are nonzero and different from ±1 for a genuine normalized configuration. Multiply the quadratic for y of v172 by (1−ξ)(1−η)(1−ζ)/2; it becomes
  η(1+ζ)(1−ξ)y²+2(ξζ−η)y+η(1+ξ)(1−ζ)=0.
The discriminant is 4[(ξζ−η)²−η²(1−ξ²)(1−ζ²)]=4(e2−s²−2s). Thus over the A4 field E this quadratic has a root iff
  r²=e2−s²−2s
is square in K, since E has no quadratic subfield over K. If it is, obtain
  y=(ξζ−η±r)/[(ξ−1)η(ζ+1)], z=x2 y.
The root audit verifies this discriminant directly and the independent symbolic Galois identities using (ξζ−η)²−r²=η²(1−ξ²)(1−ζ²); c cyclic, involutions flip two signs. Still check all action identities and six distinct points, and perform split-conic descent and twists as in v172. Exceptional x=−1 gives x1=x2=−1 and 2y²+2=0, y=±i, z=∓i; possible in E only if i∈K, handle separately. This base-square filter does not assume QM6. Equivalently using v=d u²∈L and a coherent z_d=√N(d)∈K, s=N(u) z_d and e2=Tr(v sigma(v)). Thus all scalar square testing is inexpensive in K.

For D19 v36, the independently exact computation with v172 coordinates yields s=1, e2=(-1273−672w)/625 and r²=e2−3=((24−14w)/25)². Independently reduce p199,w141 and p947,w270; (ξ,η,ζ)=(139,55,12) and (684,779,169), r²=114 mod199 and 885 mod947, matching discriminants and reconstruction.

## 2. Proof of universal D6-specific identities
Let h²=−6j, t=9h²−32, n=3h−4. Baba–Granath, Genus 2 Curves with Quaternionic Multiplication, DOI https://doi.org/10.4153/CJM-2008-033-7 Thm3.14 gives the marked-family sextic
  F_BG=n X⁶+6t X⁵+3t(28+9h) X⁴−4t² X³+3t²(28−9h) X²+6t³ X−t³(4+3h).
For roots β of β³−6β−3h=0 define
  B(β)=−12hβ²+32β+18h²+48h−64,
  C(β)=t(4β²−8β−3h−4),
  q_β=n X²+B(β)X+C(β).
Let D_b=B(b)²−4nC(b) and R_bc=(B(b)−B(c))²−D_b−D_c; write d0=−b−c for the third cubic root (distinct from Kummer d). Direct polynomial identities:
  q_b q_c q_d0 = n² F_BG;
  4h D_b D_c = (h+2d0) R_bc²;
  R_bc R_cd0 R_d0b = −8 D_b D_c D_d0.
All three independently verified by exact quotient reduction in Z[b,c,h,X] with c²=6−b²−bc, b³=6b+3h; symbolic.js supplies the root replay. Independent 6.2 used polynomial resultant/Groebner checking. This is a generic polynomial proof, not just D19 numerics.

Away from special points, choose sign of h to ensure n≠0, h≠0, t≠0. Smoothness implies quadratic discriminants are nonzero; the cubic roots distinct since discriminant=−27t. The second identity ensures R_bc≠0 and h+2d0≠0. In the notation from norm quadratics the Cayley parameter for the associated paired cross-ratio is −2 sqrt(D_b D_c)/R_bc. Therefore ξ_bc²=1+2d0/h; the third identity gives ξ_bc ξ_cd0 ξ_d0b=1 (coherent square-root choices). We obtain
  ξηζ=1, Tr_{L/K}(ξ²)=3, Norm(ξ²)=1, e2=3+4/j.
Uniqueness of this pairing in the full A4 branch follows because the V4-orbits are the unique invariant system of three pairs. The generic BG reduced automorphism group is trivial (Prop3.12; exclude its extra-aut CM points), so the branch-set isomorphism descends over K(h). The quadratic extension K(h)/K cannot shrink A4 (no C2 quotient), so the Galois-stable q_β partition is the canonical one. Rotger, Shimura curves embedded in Igusa's threefold, https://web.mat.upc.edu/victor.rotger/docs/ShimuraEmbeddedIgusa.pdf p14 states uniqueness of the principal-polarization isomorphism class for maximal rational B6 or B10 multiplication; hence this covers the full non-CM maximal-B6 PP branch from v170 compatible with the marked family. No analogous arbitrary-D statement is assumed.

The canonical D6 pair system is a symmetric sqrt(2) self-Richelot kernel, but the trace/norm identities are stronger than just Humbert discriminant8. Counter-control: Bending arXiv:math/9911273 Thm4.1 with parameters P=1,Q=0,A=1 gives roots α of α³+α²+5α+4=0 and quadratics G_α=X²−αX+α²+4. Their product X⁶+X⁵+8X⁴+5X³+17X²+8X+4 is smooth (disc −324576256). The Richelot dual brackets are proportional to X²G_remaining(2/X), giving the symmetric sqrt(2) example. The exact Dnum product and Rnum product are −64 and −3872, so s=−16/121 and sum ξ²=89/121, not the D6 values. Independently root quotient reduction verified these values (c²=−b²−bc−b−c−5, b³=−b²−5b−4). No claim that all self-Richelot identifications preserve markings.

## 3. Relation to existing v140 quartic inverse; K-coordinate parameter
Set v=ξ²∈L. Outside the exceptional case v=1, define j=4/(Tr(v sigma v)−3). This is nonzero because the denominator cannot vanish unless the cubic of conjugates is (T−1)^3. Put z_i=j(1−v_i), where v_i are the three conjugates of v. Then
  z_i³+4j z_i−4j²=0,   v_i=z_i³/(4j²).
Hence sqrt(z_i)=−2j ξ_i/z_i coherently, with product −2j; the four values (±sqrt(z1)±sqrt(z2)±sqrt(z3))/2 using even minus count are roots of X⁴+2jX−j. They generate E, since the three z_i are distinct and their square roots yield all ξ_i and vice versa. Base-square filter r²=e2−3=4/j implies j∈K*². The A4 quartic discriminant −16j³(16+27j) is square, hence −(16+27j) square as well. These are exactly the two conic-square requirements of BG j=16B²/(9A²), A²+3B²+C²=0. Conversely the existing v140 inverse quartic, scaled from T⁴+cT−v0² by c/(2v0²), yields j=c⁴/(16v0⁶) and ξ_i=−sqrt(z_i)^3/(2j), reproducing the trace/norm identities. This is an equivalent coordinate description of the already developed genus-three norm curve, not a distinct new D6 occurrence theorem or a better global rational-point bound. The marked BG family gives actual candidates when K splits the rational B6 (as is necessary for full K-defined QM acting on the tangent space); then reconstruct and compare local/global traces. Exclude singular j and handle CM separately.

For an efficient sieve write α=v−1, Tr α=0, Norm α=Tr(α²)/2 from Norm(1+α)=1. For every nonzero direction b in the trace-zero plane of L/K,
  α=(Tr(b²)/(2 Norm(b))) b,  v=1+α.
This follows by expanding the norm of 1+tb; every nonzero α is recovered from its projective line, with directions of zero quadratic trace giving only excluded α=0. The trace-zero plane has dimension2 over K, so now enumerate ONE projective K parameter [p:q], b=p e1+q e2 for a fixed trace-zero basis. Test v/d square in L, choose sign of u to give s=1, check e₂−3 nonzero square in K, then obtain j and the BG model. This trades the previous enumeration of degree3 u for an explicit direction and square filters. The conditional bound on h([p:q]) follows directly from trace dual basis e_i*: with projective trace height estimate,
  h([p:q]) ≤ 3h(α)+3h([1:e1*:e2*])+log3.
Proof: at each completion use one factor max(1,|σα|) per sigma and max(1,|σe1*|,|σe2*|) per sigma, with factor 3 only archimedean; sum local logs. In turn h(α)≤2h(ξ)+log2≤2h(x)+3log2; use any valid cross-ratio bound from v172. This yields a concrete finite space under v169 height input, not a practical bound for all conductors.

## 4. Actual finite inverse replay from Hecke data (known D19, not blind discovery)
Use ONLY the recovered cubic L of v172, K=Q(w), a=(1+w)/2 and T³+T²+(1−2a)T−89−10a=0, with e1=T+1/3, e2=T²−(−1+4a)/3. Use the unique Kummer space from v172; a fixed nonzero representative can be computed by S-unit arithmetic alone:
  d_red=[(−5890−175a)+(−1370−122a)T+(−259−4a)T²]/1451.
Independent GP uses bnfunits(B,S) generators 3 and 4 product, integral basis coordinates [-5,1,0,-2,0,-1] as returned by its field basis. This is one of the three nonzero conjugate classes (choosing it fixes the orientation).

For each split-K good row with −6 square, enumerate P¹(F_p), compute b, its trace/norm in the residual cubic algebra, v, e₂−3, j, d_red square test at split-L rows, both BG h signs and smooth curve point counts (absolute trace, because quadratic twist unspecified). When Norm(b), trace square, e₂−3 or a smooth model fail, retain genuinely inconclusive directions; if d_red is nonunit at a split row, skip that local square test. The primary search uses local Hecke values copied from the v36 stored source row (the Hecke data are inputs, not independently inferred from its sextic). The fixed finite coefficient box was selected after knowing the control target, not a blind prediction: numerator coordinates in basis 1,a each −90..90, denominator each −12..12, sign-reduced denominators. Retain common-zero local reductions. This is a bounded algorithm control, not a claim that the box covers every target.

Root JS run (search.js): 30 good row places p<400, 32,761 numerators ×312 denominators =10,221,432 pairs. With ray/Kummer class test, after first four sorted local filters counts 162875, 4731,154,3; after fifth 2, and all 30 retain those 2 raw representations. Exactly one distinct K parameter:
  p/q=(914−104a)/115=(84−2a)/(10+a)=(862−52w)/115.
No known j or actual genus-two sextic used in the sieve. Without fixing the Kummer orientation, exactly 3 distinct ratios survive: (-508−212a)/121, (914−104a)/115, (−268+430a)/157. Root exact rational arithmetic check (exact.js) shows all have Tr v=3,Nv=1 and give j=(−955+336a)/1849=(−787+168w)/1849. Independent 6.2 exact PARI checks all three squareclass tests pass in respective conjugate H fields. For fixed d_red, the surviving direction has u with GP integral-basis coordinates [-1/5,-1/5,2/5,0,0,1/5]; its two conjugates use similarly small denominator5 (not a universal bound).

Independent 6.2 separately ran Python local sieve on 46 source-row places, with d_red square tests at 18 split-L places, independent cubic multiplication, polynomial squarefree and point counting. Same 10,221,432 raw input pairs reduced to 2 representations of exactly the same distinct ratio. Thus independently verified finite inverse from Hecke row + cubic/Kummer input to the known j, no fitting to known sextic. The complete v36 Galois comparison already proves the known target; this replay does not discover a new model. Next test on other D6 targets or enlarge/sharpen parameter region. No formal height reliance for this finite control.

References: Baba–Granath Thm3.14, 3.10, Prop3.6/3.12; Rotger pp polarization; Bending math/9911273; earlier v140–v141 exact quartic/genus3 inverse; v169–172 height/field/coordinate proofs. Classical genus2 S-unit reconstruction Smart 1997 DOI https://doi.org/10.1112/S002461159700035X assumes good curve reduction; the Jacobian-good distinction (van Bommel et al. DOI10.1007/s40993-026-00822-2 §5.1) explains not applying that theorem to arbitrary QM input.
