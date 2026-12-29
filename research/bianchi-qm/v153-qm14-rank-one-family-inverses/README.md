# v153 — A rational-seed QM14 family scan and two complete genus-seven inverses

30 December 2026. The v151 descent applies to the full-S4 rational seeds of the v146 discriminant-14 cover, not only the two known Bianchi controls. We test a specified finite family, obtain exact full-two Selmer rank bounds for 62 seeds, and completely solve the two new rank-one controls j=2/3 and j=2/5. **These are mathematical control curves, not new Bianchi eigensystem realizations.** We do not claim that any new target form has been identified, nor that the small seed range exhausts any catalogue.

## 1. Uniform arithmetic scan of 68 seeds

Take j=a/b>0 in lowest terms, t=-j². The quartic seed and scaled cubic resolvent are

    X⁴+2b X³+2b²X²-a²b²,
    z³+b²z²+(4a²-b²)b²z-b⁶=0,  d=z/b².

The first polynomial has roots b times those of X⁴+2X³+2X²+t; the second has roots b² times those of the v146 cubic. Set

    Delta = squarefreepart(-(16a⁴-13a²b²+8b⁴)),  K=Q(sqrt(Delta)).
    q = Delta z.

When the quartic has S4 group, F=Q(z) is the cubic resolvent field, its normal closure L=FK, and the rational seed hypotheses of v151 hold. The A character elliptic quotient of the rational inverse curve is the quadratic twist by Delta*d over F, isomorphic by square scaling to

    E: y²=x(x²−3q x+4q²),
    E':y²=x(x-q)(x+7q).

The latter 2-isogenous elliptic curve has full rational 2-torsion, so one can calculate exact full-two Selmer groups rather than the possibly weaker separate 2-isogeny bounds. Use the finite S above 2,7,b,Delta. The root differences are supported on S, checked explicitly. When the certified S-class group has odd order, the S-units modulo squares are the complete global input. At each place the algorithm finds actual local Kummer witnesses and checks their span attains the known local index |E'(Fv)/2E'(Fv)|=4·2^[Fv:Q2] at dyadic places and 4 elsewhere. The idealstar unit logs, valuations and odd residue characters implement exact squareclass operations, with no heuristic local image cutoff: failure to attain the exact dimension would be reported as an error, not as a rank bound. The real embedding of F has q<0<-7q, so the second coordinate x-q must be positive, including at exceptional torsion values.

We pack the two global Kummer coordinates into binary variables. For each completion the map to the quotient of local squareclasses by the certified Kummer image is linear over F2; form its constraint matrix by reducing the basis vectors and stack all local constraints and the real sign constraint. Its nullity is the exact Selmer dimension. The rational seed provides an explicit point on E:

    s0=2j/(d+1), W²=-q(1+s0²)(4s0⁴+11s0²+8),
    Q=(-4q(1+s0²),4qW).

Both the field square-root and point identities are checked, and torsion testing verifies these seed points are nontorsion. The bound on rank is Selmer dimension minus two, not an exact rank assertion unless that upper bound is attained by independent points.

The range is integers j=4,...,20 and all reduced a/b with 1<=a<=12, 2<=b<=8. The deterministic seeded scan checked 68 seeds: 62 certified full Selmer dimensions, four skipped due to even S-class, two skipped because the quartic is not full S4. No unreported failures. The distribution of rank upper bounds is

| upper bound | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| count | 2 | 24 | 4 | 18 | 6 | 7 | 1 |

The two rank-one bounds, j=2/3 and 2/5, are exact because Q is nontorsion. All bounds are computed in rank_scan.gp/log and rank_scan_rat.gp/log. Fixed-witness independent verifications for the two selected seeds use a different local squareclass implementation. The exploratory scan merely suggests tractable inputs; the full rational-point proofs do not depend on this discovery stage or a database.

## 2. j=2/3, K=Q(sqrt(-109)): complete proof

Here t=-4/9, F=Q(z), z³+9z²+63z−729=0, Delta=-109, q=-109z. The scaled seed quartic X⁴+6X³+18X²−36 has S4 group. By v151 all K points on the nonspecial inverse already descend to Q.

The class number of F is 1 (certified), the S-class is trivial, the ten S-squareclass generators give 1024 possibilities in each Kummer coordinate. independent_rank_2over3.gp uses the fixed witnesses of the full rank scan, instead testing dyadic squares by nfislocalpower and odd-place normalized residues by nfmodpr. The eight local Kummer dimensions are exact. Direct enumeration of 1024² global pairs, with the real condition, leaves exactly

    (0,0), (0,259), (193,35), (193,288),
    (289,8), (289,267), (480,43), (480,296).

Thus dim Sel2(E')=3 and rank E≤1. The exact seed Q from §1 has x=3924, and nonzero local log below, so rank1.

Take p=167, splitting in F and K, z embeddings [49,117,159]. As p=7 mod8 and -7 is nonsquare, nonintegral t is excluded by the marked square -(16t²+13t+8)/t²; t=0 and the other branch values are excluded by the two marked square conditions. All allowed finite t have distinct residual cubic roots. For each fully split residue of t, check each permutation assigning Z roots to the three embeddings of d and the local square requirements U=(1-Z)/Z, d(1+U), -(4U²+11U+8), then all eight Y-signs. Multiplying d by the unit square 9 makes no difference to the test. In total the script checks 208 analytic charts.

The three E group orders are [152,184,184] and normalized logarithms of Q are [92,151,25] modulo167. As rank is one, the two orthogonal log forms reduce to [151,-92,0] and [25,0,-92]. In a chart t=t0+167k, simple roots of U(U+2)²+4t(U+1)²=0 and nonzero Y ensure analytic lifts; integral invariant differentials give all nonlinear coefficients divisible by p in the scaled logs, because the integrated factors are p^(n−1)/n for n≥2. Evaluating exact formal parameters at k=2,3 suffices to obtain their affine reductions. A unit slope makes at most one zero in that entire chart, not merely in a finite truncation.

Only four affine charts survive:

| t0 | U residues | x residues | Y residues | k mod167 | slopes |
|---|---|---|---|---:|---|
|60|127,147,150|134,40,30|166,107,71|145|7,31|
|60|127,147,150|134,40,30|1,60,96|145|160,136|
|148|6,89,144|83,83,83|90,35,42|129|3,138|
|148|6,89,144|83,83,83|77,132,125|129|164,29|

To exclude the two extra charts, apply the 2-primary Mordell–Weil sieve simultaneously in all three embeddings. The model E has only one rational nonzero 2-torsion point T=(0,0) since -7 is not a square in F. The two reduction orders bound its 2-primary torsion by 8. There is no order-four point: a half of T would need x=±2q by the translation formula, which would require q or −7q square, both excluded by exact field square tests. Thus the 2-primary torsion is C2. The x-squareclass of Q (3924) is nonsquare, while that of T (4q²) is square; Q is not divisible by2 modulo torsion. Together Q,T generate a subgroup of odd index modulo any odd torsion, so all their simultaneous projected reductions must have the same coefficients modulo8 and modulo2 respectively.

Projection by the odd parts of the group orders yields no compatible pair of coefficients for either t0=60 chart. The two t0=148 charts have compatible coefficients [(3,1),(7,0)] and [(1,0),(5,1)]. The known seed Q and -Q lie exactly in these last two charts at t=-4/9, which has residue148 and offset129. Transversality means they are the only zeros. Thus the unique possible level parameter is t=-4/9.

The generator r at this t is unique by Aut_K(R)=1 (the point stabilizer C3 is self-normalizing in A4). The marked choices are h=±2/3. All omitted marked fibers are impossible over K, since neither sqrt(-8), i, nor sqrt(-7) belongs to Q(sqrt(-109)). There are **exactly two K-points** on the complete genus-seven inverse curve. This is an independent mathematical control, not a new Bianchi realization.

## 3. j=2/5, K=Q(sqrt(-989)): complete proof

The separate deterministic certificate in [j2over5/README.md](j2over5/README.md) proves rank1 by full2 Selmer dimension3 (23 exact independent constraints on 26 squareclass bits), and cubic-field elliptic Chabauty at p479 checks 496 charts, leaving exactly the two known opposing signs, with no additional finite sieve required. The unique t=-4/25 corresponds to h=±2/5 and the unique quartic generator, and all boundary fibers are excluded. This is a second complete control outside the original two Bianchi-specific QM14 cases.

## 4. Further genus-four quotient

There is also a uniform rank-deficient quotient even when the A twist has rank above one. On the rational inverse of v151 let tau be the involution h→−h, fixing r and t. In the residual D_Q model s→−s and the scaled difference of the other roots y→−y. This involution of the even quartic model y²=−4s⁴−11s²−8 has no fixed points (at zero the sign reverses a nonzero y, and at infinity likewise on y/s²), so it is translation by a nonzero 2-torsion point and acts trivially on the residual Jacobian. The chosen pair-sum ratio R_i is unchanged, while W=R_i y changes sign. On the two elliptic Pryms the action is -1 on E_A (coordinates s² and W), and +1 on E_B (coordinates 1/s² and W/s³). Therefore the invariant part gives

    Jac(C_Q/tau) ~_Q E0^Delta × Res_{F/Q}(E_B^(Delta d)),   genus=4.

All maps and the involution are defined over Q; this is the degree-two quotient forgetting h (the h-square condition must still be tested when lifting back). In particular the D1187 quotient rank is ≤1+2=3<4, sharpening the v151 genus-seven rank bound and leaving just the B cubic twist Prym to handle in a further arithmetic computation. No complete D1187 point count is asserted.

## Reproduction

Independent rank and Chabauty logs for j=2/3 and j=2/5 replay in fresh directories using PARI/GP 2.17.2. The rank scan logs replay with the seeded exact local witness search and known-dimension checks. v146 (level geometry and Prym formulas) and v151 (rational-seed descent) are prerequisites. The local arithmetic certificates have been separately checked; no BSD, finiteness of Sha, or new Vojta/synthetic-cohomology claims are used for these point results. Worldwide priority of the two arithmetic controls is not asserted.
