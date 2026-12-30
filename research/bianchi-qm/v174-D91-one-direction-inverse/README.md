# v174 — Independent D91 full A4 and one-K-direction inverse from Hecke data

Status: second distinct exact control of the v173 inverse algorithm, on Bianchi label 2.0.91.1-784.1-b. This succeeds in the first small fixed coefficient box, using Hecke data and the arithmetic residual field as inputs, before comparing to the known v60 model. It is not a new Bianchi realization or a proof that all possible Shimura parameters lie in the box. No assertion of non-base-change: the upstream flag is -6, and v60 supplies independent exact geometric comparison.

## 1. Source and intrinsic field extraction (without curves)
K=Q(w), w²=−91, a=(1+w)/2, a²−a+23=0. Level ideal (28), support S={the inert dyadic prime, unique ramified prime above7}. Pinned JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, path newforms/newforms.91.1-1000, blob 129388449d472d06098081d04ecf96175c00d78b; target row 2.0.91.1 784.1 b, exactly 100 Hecke traces. The following calculations use this source row and the intrinsic quaternion-division-at-2 hypothesis of the QM6 branch, not the v60 sextic or j.

Independent 6.2: cubic ray modulus (2)·P7 (tame exponents at residue 2 and7), ray group invariant factors [6,3]. The four order-three lines give parity mismatch counts [0,44,51,44] over the 98 good source rows; unique character kernel from [1,0] in this basis (diagonal subgroup [3,1]). This isolates the cyclic cubic L/K, absolute polynomial
  P(T)=T⁶−3T⁵+14T⁴−23T³+44T²−33T+9,
  a=(-2T⁵+5T⁴−26T³+34T²−80T+36)/3,
  T³+(a−2)T²−(a+5)T+3=0.
The relative cubic polynomial discriminant is exactly 4 (root independently verified), so field discriminant norm16 and L only ramifies over dyadic primes. GP bnfcertify=1, absolute discriminant −12057136=−91³·16, Cl(L)=C2. S_L has 1 prime over2 of (e,f)=(3,2), 3 primes over7 of (e,f)=(2,1); their ordinary class logs [0,1,1,1] kill the C2, so S-class contribution to squareclasses is zero. Ordinary unit rank 2 plus torsion dimension1 plus four S primes gives dim L(S_L,2)=7. The native computation gives invariant dimension3 and dim V^- =4, i.e. F4-dimension2 (also the K(S,2) dimension by odd-degree restriction/norm). Thus exactly five A4 Kummer lines are admissible before using the split predicate.

At 34 even-trace rows the five candidate lines have mod4 split-predicate mismatch counts [15,11,21,0,11]. The unique winner is represented by d in the sixth coordinate of the computed bnfunits/S-squareclass basis, mask [0,0,0,0,0,1,0], with explicit small relative expression
  d = 4T²+(2a−6)T−a = (−T⁴+2T³−6T²+2T)/3.
Its norm L/K is exactly1, hence d is an integral unit. The full A4 extension E=L(sqrt(d),sqrt(sigma d)) is unramified outside2, although the candidate search allowed 7. The two rows b and c have identical trace parity and mod4 split predicates on the good rows, so share this field. The actual source counts are 64 order3, 26 order2 and 8 identity, consistent with full A4.

Independent root replay (field.js, JS exact arithmetic over F_p and F_{p²}, using a²−a+23 and the relative cubic above): tested every 98 good row, not merely the split primes used for curve search. At each, count roots of the relative cubic (0 or3), and at split-L places evaluate the quadratic symbols of d at its three roots. Parity and mod4 splitting predicates match every row, with the same order counts 64/26/8. An irreducible reduction proves L cubic; a nonidentity even example proves d nonsquare, product-square norm and the nontrivial C3 action then yield A4. This verifies the explicit field without any data on the genus-two curve. The uniqueness among all ray and Kummer lines is the independent certified class/unit calculation above (the project uses classical Kummer theory, not a new number-field classification).

## 2. First-box inverse search (Hecke-only)
Use the exact D6 v173 relation with trace-zero basis
  e1=T−(2−a)/3, e2=T²+(9+a)/3,
since Tr(T)=2−a and Tr(T²)=−9−a. For a projective parameter [p:q] over K, b=p e1+q e2, v=1+(Tr b²/(2N b))b. Test the fixed Kummer class v/d square and base square e₂(v)−3, then j=4/(e₂(v)−3). The local sieve enumerates P¹ of each good residue field where −6 is square, computes in the residual cubic algebra, filters unit squareclasses at split-L rows and absolute Hecke traces by counting the two Baba–Granath h choices. Singular or unavailable models are inconclusive; simultaneous zero coordinate reductions retained. No reference j or sextic is supplied to the sieve.
 
Root JS run, search.js: numerator coefficients each −12..12 (625), denominator each −6..6 and sign-reduced nonzero (84), total 52,500 raw pairs. 48 split-K prime rows satisfying −6 square. First four sorted filters retain respectively 1184, 24, 5, 4 raw pairs; thereafter all filters retain exactly 4 raw pairs, all of ONE K ratio λ=(a−4)/2. Raw surviving (numerator,denominator) in basis (1,a):
  ((−4,1),(2,0)), ((−8,2),(4,0)), ((11,6),(6,−2)), ((−12,3),(6,0)).
The independent 6.2 Python implementation on 46 eligible degree-one rows, with its own finite cubic multiplication matrices and point counts, retains two primitive representatives and the same unique ratio on its initial 52,500-pair box. This is a genuine second independent control, not just running the D19 code on its own example.

Exact reconstruction (exact.js independent JS and native GP):
  b=(a−4)e1/2+e2,
  Tr(b²)/(2N b)=4,
  v=4T²+(2a−8)T+3−2a=d(2T+a−2)².
  u=2T+a−2, N(u)=N(d)=1, Tr(v)=3, N(v)=1, e₂(v)=19, j=1/4.
The marked Shimura conic point is (8:±3:±sqrt(−91)) because sqrt j=1/2 and sqrt(−16−27j)=±sqrt(−91)/2. Only now compare with known v60 geometry: it is exactly the same value j=1/4 and the same marked point up to signs. v60 already constructs the actual b/c sextics and gives complete global labelled Livné comparison. We do not claim a fresh global comparison or a new form here. This confirms the computational usefulness of the v173 single-K-direction inverse on two different full A4 targets, including D91 where the exact Kummer field had to be selected from five candidates. Next target should seek an unresolved actual moduli point, with explicit exact Hecke comparison after the search.

Replay with Node:
  node field.js       # all 98 exact residue-field checks
  node search.js      # 52,500-direction finite search
  node exact.js       # characteristic-zero trace/norm/squareclass and j
The raw trace data are from the pinned upstream public row. The finite search is not asserted to exhaust every possible j.
