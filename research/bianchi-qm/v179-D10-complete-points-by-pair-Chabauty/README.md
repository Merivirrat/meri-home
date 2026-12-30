# v179 — Complete rational-point classification of the D10 Schembri C2 inverse curve

Status: **exact complete enumeration for this one genus-five restricted inverse curve**, not just a height box or an isolated rational point. The input is the intrinsic A4 field extracted from the actual Bianchi Hecke row in v176. The resulting unique marked j is the known genuine Schembri (v20) surface over Q(sqrt(-3)), not a new Bianchi realization. The rational-point proof is classical 2-descent, Cassels pairing and rank-one Chabauty on a quotient, independent of the recent formal height/weight-one assertions. This does not prove uniform occurrence or classify other target fields. No world-first claim.

## 1. The curve and quotient decomposition
Use v176 notation: K=Q(sqrt(-3)), a²−a+1=0, ω=a−1, L/K cyclic cubic T³−T²+(2a−11)T−7−2a=0,
  e=(5−7a)+(4−2a)T+(a−1)T², e³=c=172+144a,
  d=(−5+16a)/3+(−2+4a)T+(2−4a)T²/3, N(d)=1.
The Hecke-only A4 extraction fixed this squareclass before recovering moduli. Put Q(z)=z²+4z+1. The smooth compact normalization of the restricted conic
  y²=Q(u e)/d, y∈L, u∈K
is C5/K, genus5 (over L, fiber product of three quadratic covers with disjoint simple branch pairs). A known pair of K-points from v176 is
  u0=(−3−2a)/38,
  y0=±[(−13−15a)+(2+14a)T+(−3+17a)T²]/38.
We prove these are ALL points of C5(K), including points at infinity or singular-parameter fibers. This is about the exact curve with this field orientation.

Over L, label e_i=ω^i e, d_i=σ^i d. Character idempotents of the (C2)^3 covering give three genus-one pair quotients (each y_i y_j) and a genus-two triple product quotient; the single factors have genus0. The dimensions sum to5, so by the character decomposition of tangent spaces the product of these quotient pullbacks is an isogeny. The Galois action permutes pairs cyclically and fixes the triple, hence over K
  Jac(C5) ~ Jac(Norm curve W²=c²u⁶+52c u³+1) × Res_{L/K} E_pair^dt,
where dt=σ²d has the same squareclass as d·σd because N(d)=1. The genus-one pair over L has quartic Y²=Q(z)Q(ωz)/(dσd) with z=u e. Its binary quartic invariants are I=189ω²dt²,J=−4374 dt³. Thus it is the dt-twist of E_pair:y²=x(x−3)(x+12), with the isomorphism of short equations x_short'=ω(x+3dt), y unchanged (ω³=1), not merely equal j. Its j invariant is 148176/25. We will use ONLY this factor's rank-one arithmetic for the point proof.

## 2. Exact pair rank-one certificate
Let E over L be y²=x(x−ε)(x+4ε), ε=3dt. GP number field uses absolute polynomial T⁶−2T⁵−19T⁴+4T³+119T²+154T+67, a orientation as in v176, sigma selected by sigma(e)=ωe. Reproducible scripts with independent root random witness-search seeds (all witnesses certified afterward):
- isogeny.gp: bnf certification 1, class order3, S primes over2,3,5, S-class1. Ordered 8 S-squareclass basis includes d,dt computed exactly. Two-isogeny Selmer masks pair [0..7] and [0,6,128,134], dimensions3 and2, rank≤3.
- full2.gp: full E[2] rational. Build local squareclass signatures by valuation parity and unit logarithm modulo p^(2v_p(2)+1); Hensel ensures completeness. The local Kummer images have known F2 dimensions 8 at the single dyadic degree6 prime and 2 at each of three degree-one ramified primes over3 and the degree6 prime5. Witnesses are actual local squares by exact signature check. Rational 2-torsion classes give initial rank; random search is only a way to find verified additional vectors, stopping when the known dimension is attained. For an odd good prime outside S, unramified classes suffice and the local image is precisely the unramified subgroup. Odd S-class means the S-unit basis is complete; enumerate 256² global pairs by memberships in every complete local image. The result is exactly the 32 pairs {0,...,7}×{0,6,128,134}, full Selmer F2 dimension5.
- cassels.gp: for the two Selmer elements (2,0) and (4,0) (representatives beta=(b,1,b), beta'=(b',1,b') with b=gens[2], b'=gens[3]), use ordinary Cassels pairing for y²=(x−e1)(x−e2)(x−e3) (Shukla–Stoll, https://arxiv.org/abs/2302.01640 §3.2 eq3.10). The conics H1:U2²−b U3²+5ε T0²=0 and H3:b U1²−U2²−ε T0²=0 have explicit rational points P2,P3,1 and Q1,Q2,1 supplied in the code, checked by equality. Their tangent forms F1=P2 U2−bP3 U3+5ε T0, F3=bQ1 U1−Q2 U2−ε T0 enter the product with b'. At each S-prime use T0=1, U1²=x/b, U2²=x−ε, U3²=(x+4ε)/b with specified exact local x witnesses; square roots modulo the indicated precision16 are checked by valuation of square error. Error bounds exceed tangent valuations+2v(2), so Hilbert symbols stable. Independently replayed values:

| prime | v(F1),v(F3) | error lower bounds | Hilbert pair |
|---|---|---|---|
|2|−1,−2|12,11|+1,−1|
|3 first|2,2|18,19|+1,+1|
|3 second|−1,−1|15,15|−1,−1|
|3 third|2,6|19,18|+1,+1|
|5|0,0|16,16|+1,+1|

Different valid local square root choices can change individual values, but the product is −1 (native also −1). Outside S all conic coefficients and T coefficients are units (the tangent point coordinates integral there, checked ideal valuations); at an odd prime each quadratic conic is smooth and evaluating a tangent at a primitive integral point has even valuation since tangent intersects as twice a section. Common scaling makes both projections primitive: if x integral T0=1 works; otherwise every U has valuation v(x)/2. Scaling both tangent forms changes product by a square; b' unit. Hence omitted Hilbert products +1; complex places also trivial. Cassels–Tate nonzero pairing on these two classes gives alternating rank at least2, while E(L)/2E(L) belongs to the radical. Therefore rank(E(L))≤5−2−2=1, independent of finiteness of Sha.

- points.gp: starting from the recovered u0,y0, take the pair quartic point z0=u0 e, q0=y0 σ(y0). Translate the variable by z0 so F(x)=A x⁴+B x³+C x²+D x+q0². With origin (0,q0), standard birational transform to elliptic equation
  X=(2q0(Yquartic+q0)+D x)/x²,
  Yell²=X³+C X²+(BD−4q0² A)X+q0² B²+AD²−4q0² A C.
The mate (0,−q0) maps to X0=D²/(4q0²)−C, Y0=−(D X0+2q0² B)/(2q0). The program verifies the point on this equation, and the exact c4=16·189ω²dt², c6=32·(−4374)dt³ ensuring this is the very same twist. At all six primes over61 discriminant valuation0, point x valuations [0,0,0,−2,−2,0]; reduction O at a good prime forces any torsion point to be 61-primary. At degree-one good prime13, group order16 excludes this, so the point is non-torsion. Rank is therefore EXACTLY ONE. Both independent implementations prove the same rank without relying on Selmer upper bound alone.

## 3. Ordinary rank-one Chabauty via the pair factor: all residues covered
Let P∈C5(K). Its pair quotient with chosen origin produces a rational elliptic point over L, and the three local embeddings L→Q_p above one fixed embedding K→Q_p give three pair logs. Because the global pair group has rank ONE and the known elliptic mate is non-torsion, exact p-adic log triples are collinear over Q_p with the known mate's nonzero log vector. No index or saturation assumption on the generated subgroup is needed for this linear constraint. This uses only the pair quotient, not the full Jacobian rank. We computed the vector and restrictions at p103; p193 independently provides a second entire check.

Good model: for both rational primes L completely splits, e_i,d_i are units and reductions of the three quadratics are disjoint simple branch sets (product discriminant mod103=102 and mod193=179; explicit gcd check in script). Their smooth combined cover has affine charts U=u, y_i²=Q(e_i U)/d_i; at infinity t=1/u, (y_i/u)²=(e_i²+4e_i t+t²)/d_i. Branch chart may use y_j as parameter, solving U by square root with the required residual sign. The p103 model has no F103-rational point on branch or infinity charts, but both kinds are counted and none is silently omitted. At p193 eight branch discs are included, zero infinity.

Each local pair map uses its exact shifted quartic and good integral elliptic model as above. This is the Abel–Jacobi map of a smooth genus-one quartic with a section, so extends over good reduction even where explicit rational expression has poles. All sampled lifts are explicitly checked away from excessive denominator valuation; no disc discarded on that ground. The group orders M_i are prime to p. For rational local point R on pair E, M_i R is formal and log(R) modulo p² equals (−x/y)(M_i R)/M_i (p odd); log normalized by p is integral and computed from a p-adic precision40 or80 lift. For every disc use two different offsets k=0,1 in the local parameter t=t0+p k+offset·p², and evaluate cross-product with normalized generator (mod p). 

Why finite affine scan proves exact uniqueness, not just congruences: Abel–Jacobi map on the good models pulls back invariant differential to an integral differential. Its primitive on a residue disc, normalized by p, has expansion A+B k+p H(k), with H restricted power series integral, because n−v_p(n)≥2 for n≥2 and p odd. Exact linear annihilator functions (take cross with the exact log generator/p) have the same property, and mod p their slopes and constants are the two-sample computations. A nonzero slope mod p in any one of these equations makes it injective on Z_p: the difference of values is (k−k') times a unit. Hence if the affine reduction has no root the entire disc is excluded, and if root and transverse slope, at most one exact root in entire disc. Existence of the already-known ± global points resolves the surviving discs. The two tests account for every residue point of the smooth proper curve at the chosen prime. No assumption of convergence of a numerical predictor or uniqueness outside a height box.

Independent root exact GP output (chabauty.gp) reproduced native computation, and alternative precision/offset run:

|p|a mod p|u0 mod p|normalized mate log triple|M_i|all discs (branch/infinity)|surviving signs and lift k|cross slope|
|---:|---:|---:|---|---|---|---|---|
|103|57|43|(43,21,37)|(108,108,100)|80 (0/0)| (36,48,62), (67,55,41); k=42 |(0,6,94)|
|193|109|111|(35,10,52)|(180,208,180)|128 (8/0)| (12,15,67), (181,178,126); k=121 |(0,115,78)|

Both survivor sets contain precisely the reduction of previously known u0 with the two global signs (u0 mod p²=4369 and23464 respectively). Each is transverse. Thus
   **C5(K) = { (u0,y0), (u0,−y0) }.**
This is a complete point statement for the fixed oriented inverse field, not a list of low-height points. Its unique nonspecial j is (3+14a)/3=(10+7sqrt(-3))/3, the known v176/v20 control. Orienting by a conjugate d merely relabels equivalent marked parameters. Exact matching of the known surface is prior Schembri modularity; no new Bianchi label. The method may be applied to other Hecke fields if the pair rank similarly small.

## 4. Optional entire Jacobian rank and QC inequality
The norm genus-two curve over L is Y²=z⁶+52z³+1; two elliptic quotients x=z+1/z, y±=(z±1)Y/z² give y±²=(x±2)(x³−3x+52). Weierstrass forms E+:y²=x³+9x²−300x+2500 (shifted x(x²−66x+1125)) and E−:y²=x³+9x²+324x+2916. PARI ellisomat and exact coefficients verify 3-isogeny to the (−3)-twist, hence isogenous over K; both base Q and −3 twist ranks0 by exact 2-descent rank bounds. The cubic coordinate twist acts by order3 with no invariant on the untwisted multiplicity space (rotation quotient genus0), so its Jacobian is the augmentation factor of Res E+(L/K); rank equals rank E+(L), even. Independent isogeny.gp gives both Selmer dimensions3, rank≤4. Independent points.gp verifies a non-torsion norm point (good prime97 x valuation−2, degree-one good p13 #12). Thus rank of norm factor is 2 or4. Pair factor exact1 yields total rank3 or5. Neither need determine which for the achieved ordinary factor-Chabauty proof.

Geometric factors E+ and E_pair are non-CM (nonintegral j) and nonisogenous: at ordinary good p7 Frobenius traces 2 vs −4 yield fields Q(sqrt(-6)) and Q(sqrt(-3)); geometric endomorphisms inject at good reduction. Their multiplicity representations for the K-defined decomposition are the irreducible C3 augmentation of dimension2 and the irreducible three-dimensional representation induced from a nontrivial V4 character of A4, respectively. Thus End^0_K(Jac C5)=Q(zeta3)×Q; positive Rosati fixes Q in the first factor and Q in the second, so K-rational NS rank2. Balakrishnan–Dogra arXiv:1601.00388v2 Lemma3.2 (Q or imaginary quadratic, split good p and K-point) would also give finite level-two Chabauty–Kim locus since rank≤5<g+rho−1=6. We have not computed quadratic heights; they were unnecessary here thanks to the rank-one pair projection. 

## Reproduction
GP/PARI 2.17.2, run from the directory containing the scripts:
  gp -q -f -s 500000000 isogeny.gp
  gp -q -f -s 500000000 full2.gp
  gp -q -f -s 500000000 cassels.gp
  gp -q -f -s 500000000 points.gp
  gp -q -f -s 500000000 chabauty.gp
REPLAY.log contains a successful root run with independent local witness seeds, and alternative p103 precision80/offset432. Cassels and Chabauty are useful unconditional tools in this setting. No global target search completeness beyond this fixed Hecke-derived field, no universal ES proof, and no first priority assertion.
