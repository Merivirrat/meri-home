# v95 — Complete inert-13 Euler match, simultaneous inert-59 trace match, and a third-prime regular-orbit obstruction

29 December 2026. Ordinary Dot computations only; no additional GPT-6.3 Work allowance used. This continues v94's cyclic-twist modular K3 parameter surface. The new positive result is a single explicit multiplication multisection and F-rational parameters whose good reduction matches the **entire** target rank-four polynomial at 13 and the signed target trace at 59. At 5 we find regular points on the full parameter surface, but prove a finite obstruction to obtaining them via the entire tested multiplication construction (even after six base symmetries). This is not a solution of global geometric occurrence or an exact worldwide priority assertion.

## 1. Full Frobenius polynomial at 13

Let K,F,E=FR, z, x, A, C, and the v94 twisted cubic C_z and Jacobian J_z be as before. Recall the two rational-coordinate matching orbits at 13 from v94, representatives
```
z=2,  x=(12,8,6), A=(1,0,0), C=(12,8,6)
z=11, x=(12,8,6), A=(5,1,0), C=(7,10,5)
```
where triples are in the power basis of R modulo 13. The 4-dimensional quotient of H² by the 18 explicitly known algebraic classes is used throughout; exact characteristic-zero Picard number 18 is a separate question.

Both models descend to F13, with R the cubic field at 13. We independently count the double plane over F13 by norms of linear forms; its conic splitting signs are -1,-1 (obtained by the norm of the normalized splitting scalar). The sign-weighted plane sum S=-37 yields rank-four trace -11. Over F169 the v94 exact independent norm counts give trace 121. Over F13³ (where the six lines split) the unnormalized split-coordinate product has character sum -148, the two signs remain -1,-1 and the trace is 4246. At every extension the rank-four trace is S minus Q times the sum of the two conic signs: the basic 16 classes and exceptional-point correction cancel. This accounts for nonsplit nodes at 13 and split nodes at 13³ alike.

Using Newton identities,
```
t1 = -11, t2 = 121, t3 = 4246,
e1 = -11, e2 = 0, e3 = (4246 + 1331)/3 = 1859.
```
Poincare self-duality gives e3 = detsign * 13² * e1, thus detsign=-1. Consequently each model has exact polynomial over F13
```
f13(T)=T^4+11 T^3-1859 T-28561
      =(T^2+11 T+169)(T^2-169).
```
Squaring eigenvalues gives over F169
```
f169(T)=(T^2+217 T+28561)(T-169)^2.
```
This is **exactly** the target weight-two tensor polynomial at the inert place of K over 13: rank-two eigenvalues alpha,beta satisfy T²-11T+169, so alpha²+beta²=-217 and alpha beta=169. The trace match was not enough to determine the determinant sign; the cubic-extension count resolves that ambiguity. See rational13.cpp, rational13cube.cpp and their output, plus v94 for the independent F169 counts. We do not claim the two local models are globally isomorphic or already match the target elsewhere.

## 2. One new multiplication multisection succeeds simultaneously at 13 and 59

Use the v91 rational trace–norm seed P(q) on J_z over E(q), with z(q), A(q) as in v91. In the completed-square coordinates of v94 put
```
e0=-(z-1)^2, e1=-(z+1)^2, e2=-n/4, n=(z^2-1)^2.
T_i=(e_i,0).
```
For m=4 and shift T_1, set P_new=[4]P+T_1, then recover x_new via the inverse of the v94 transformation and set C_new=x_new/sigma(A). Since m≡1 mod3, this is descent-equivariant. It is defined over F as the twisted norm-plane construction. In v94's exact congruence table at 13, q=3 (and 6 or 8) gives z=2 and the matching rational orbit for m=4, shift=1. The local full polynomial in §1 applies after the Hilbert 90 norm-A equivalence.

At 59, using k=F59[w]/(w²+19) with integer encoding a+59b, enumerate the regular seeds of v91 and quotient by cyclic permutation and field conjugation. The quotient is valid for multiplication and rational 2-torsion translations: the cyclic action is translation by a 3-torsion point and [m] commutes with it when m≡1 mod3. For each m, scan the compatible shifts from the rational 13 matches (m odd shift2, m even shift0 or1). Cache by z and cyclic x triple. Use canonical A=((z−1)²,1,1) in the split algebra, permitted by Hilbert 90; compute all minors and signed tangency/conic checks. Hasse coefficient H of the product of last three lines to power29 at X^29Y^29Z^29 gives trace ≡N(H) mod59 (v93). Only residues ±20 can match ±256. Then make direct exact character sums as in v93 rather than rely on congruences.

The scan had 582 seed representatives, m=1 tested 578 new regular points, 16 Hasse survivors, zero trace hits. At m=4 there were 1142 new regular points, 32 Hasse survivors, **four trace hits**, all +256:
```
m,shift,q,z,x0,x1,x2,H,t
4,1,186,1455,1650,3065,1441,2979,256
4,0,285,1436,2090,1945,528,560,256
4,1,526,1455,1441,3065,1650,2979,256
4,0,1289,2085,1441,3065,1650,2979,256
```
The computation stops at the first successful m; counts are distinct cached representatives, not all ordered pairs. The cache is across different m and shifts, so the absence of extra listed hits is not a complete classification of all successful multipliers. The source replay59.cpp repeats all four exact counts in the *actual original A* from v91 and also in the canonical A normalization; the results are identical. Target trace a_v²=16²=256. The complete polynomial at 59 has not been computed, so this is strictly a signed trace match there.

The Chinese remainder theorem gives a concrete parameter over F satisfying both local conditions. With w²=-19 and theta³−theta²−57theta+551=0, choose
```
q* = 68 - 351 w + 767 theta.
```
Then q*≡3 modulo 13 and q*≡9+3w modulo 59 (186 in the finite-field encoding), because 767=13·59. This holds at every corresponding place of F. Construct A,z from v91 at q*, use [4]P+T_1 and C_new above. Good local reductions and the signed tests already verified modulo 13 and 59 show the global expressions have nonvanishing denominators and regular branch configuration. This is a compact explicit equation by norms over F, not only two unrelated local points. The same proof works for the entire coset q*=68−351w+767theta+767 O_F. It is not a proof that these surfaces have rank exactly18, nor that their compatible systems are the target, nor that their geometries fail to descend to K. In §3 we check this specific q* at 5 as well; it fails the target trace at both places, so q* is an explicit **two-prime control**, not a plausible global match.

## 3. The split prime 5: the regular chart admits trace matches, but the multiplication orbit does not reach them

For the v36 target at the two primes of K over 5, traces are 1 and 2, respectively (v36 §3 gives the actual good-Jacobian reductions). F/K has residue degree 3 at both: theta³−theta²+3theta+1 is irreducible modulo 5. The same is true over Q of alpha³+alpha²+alpha+3, so R splits in the F residue field k=F125. The product-trace target is
```
(1^3 - 3*5*1)(2^3 - 3*5*2)=(-14)(-22)=308.
```
We use k=F5[theta] above, a+b theta+c theta² encoded a+5b+25c. The three roots of the alpha polynomial are 17,53,89 with chosen cyclic alpha,beta,gamma; v0=(-14+45alpha+3alpha²)/86 gives (58,61,36) in cyclic order. Finite field operations and point counts are independent Python tables, directly summing the norm six-line product and checking the signed conic identities. (All denominators, line minors and nonzero splitting scalars are checked.) The full regular open of the parameter chart outside z=0, ±1, ±3, infinity was enumerated: for each z, choose x0 !=0 and solve for x1,x2 by their sum and product. Quotient by simultaneous cyclic permutation of x and conjugation F125/F5. All A choices are equivalent by Hilbert 90. There are 14,760 pairs, 1,640 orbits, of which 1,520 regular and 120 failed the regularity tests. Eight orbits (72 actual points) meet the target ±308, all +308. The four representative z values and two possible orientations for each appear in full5.log. This is a genuine positive local feasibility result for the full two-dimensional chart.

For the concrete q* of §2, at the two places over 5 the residue of q* is 2+2theta (encoding 12, w=+1) and 4+2theta (encoding 14, w=−1). Direct evaluation of local5.get(q,1) gives regular traces **36 and −16**, respectively, neither ±308. Thus the explicit q* fails global potential comparison. It remains a useful control satisfying the 13 and 59 requirements.

The initial new m=4 with shifts0,1 at 5 each tests all affine q: 90 regular and 35 bad, zero trace matches. More generally v91 seed P(q) reduces to a point on J_z(k) in the split-coordinate model. We can enumerate its exact order o by addition. For any multiplier m≡1 mod3, only its residue r mod o matters for the first component, and admissibility is r≡1 mod gcd(o,3). The remaining components are recovered by the inverse cubic map and the cyclic equivariance. Include all shifts 0 and the three 2-torsion points (3-torsion shifts only rotate x, already included in each orbit). This exhausts the regular reductions of the v94 multiplication orbit.

We also test the six modular base symmetries generated by z↦−z and
```
z'=(z−3)/(z+1),  x_i'=4 x_i/(z+1)^2.
```
These preserve the trace and norm constraints in their new fibers: s'=4s/(z+1)^2, n'=64n/(z+1)^6. They commute with cyclic descent. The second map has order three on the base and permutes the two triples of singular fibers; together the maps form S3. They lift the norm-A constraint: for the sign change choose A'=C; for the order-three map choose A'=D/C where D=−4−alpha has rational cubic norm16, so N(A')=16/(z+1)^2=(z'−1)^2. Recover C'=x'/sigma(A') for each transformed x. These are actual different constructions in general (the trace can change), not simply different labels for the same double plane.

Compare every transformed x,z to the full set of 72 matching local points. Including q=infinity (v=−v0), 108 seeds with smooth z and defined original point; the algorithm checks 42,336 transformed triples, with **zero** entering the eight matching trace orbits. The code mobius5.py expands each exact-match orbit to all cyclic and arithmetic-conjugate elements; enumerates all possible residues of m by the finite group order; includes all four shifts and all six symmetries. For any parameter q whose z-reduction is smooth, this covers its regular reductions: at residue 5, denominator 1+3q² has no zeros in F125, and if N(v)=0 the z chart goes to its boundary. If z smooth the original seed has norm n nonzero, hence has finite nonzero split x components. Base symmetries preserve the excluded z-boundary. We therefore exclude a regular trace match at 5 for this entire multiplication-with-symmetries mechanism, not the whole parameter surface, nor a potential match through degeneration at 5. This does not rule out a global solution if a singular residue can have compatible stable reduction.

**Next step:** Do not blindly enlarge multiplier ranges: the full regular 5 computation proves the limitation. Need an independent direction on the parameter K3, such as a second rational multisection not in this multiplication orbit, a rank jump on J_z(F) producing a genuinely new F-rational point for translation, a different elliptic fibration compatible with the cyclic twist (52 geometric fibrations in Bertin et al.), or analysis of degenerate reductions at 5. The 13 and 59 tests show that local constraints there are compatible; the full 5 chart shows where the existing geometric construction remains too restrictive.

## Reproduce

From this directory (C++17; Python with SymPy for auxiliary congruences):
```sh
g++ -O3 -std=c++17 rational13.cpp -o /tmp/v95r13
/tmp/v95r13 >rational13.csv
g++ -O3 -std=c++17 rational13cube.cpp -o /tmp/v95r13c
/tmp/v95r13c >rational13cube.csv
g++ -O3 -std=c++17 joint59.cpp -o /tmp/v95joint
/tmp/v95joint 100 >joint59.csv 2>joint59.log
g++ -O3 -std=c++17 replay59.cpp -o /tmp/v95replay
/tmp/v95replay >replay59.csv
g++ -O3 -std=c++17 order59.cpp -o /tmp/v95ord
/tmp/v95ord >order59.csv
python3 local5.py >local5.log
python3 full5.py >full5.log
python3 mobius5.py >mobius5.csv 2>mobius5.log
```
The auxiliary extend5*.py scripts give direct restricted multiplier tests, superseded by the complete transformed-orbit enumeration; their logs omit q=infinity, which is included in the final mobius5 run. base13.cpp and matches13.csv are prior v94 helper and output. base59.cpp adapts v94 fixed-xi arithmetic; all new point counts are reproduced by the commands above. The unused renamed helper main warnings are harmless. The two prime-13 exact counts in this batch use different split/non-split descriptions of the plane. This is internal mathematical and computational checking, no external peer review.

