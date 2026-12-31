# D408: a third exact source-only QM10 inverse from 25 stored Hecke coefficients

Apply v290's three-quadratic mod-three inverse at K=Q(a), a²=−102, discriminant -408, to 2.0.408.1-81.1-a. Its four full QM10 label relatives a,b,d,e were strictly identified previously by v35/v38; this is a third independent **residual geometric reconstruction** of a known parameter, not a new labelled curve or a general existence result. The search starts from the pinned Hecke row alone and does not use those equations or their known Shimura parameter until the final comparison. The prior full Tate realization justifies that the integral mod-three representation exists with cyclotomic determinant and is unramified outside 3. More generally the same construction is a decision/success certificate for any such source known to furnish the stipulated representation.

## 1. Source and cubic resolvent

The pinned source is JohnCremona/bianchi-data, commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, newforms/newforms.102.1-100, Git blob 78b3dc62c3c7d65cca17cd990581f125bd557913. Five rational rows lie at level 81.1; the target row has 25 traces, of which 24 are away from 3. Raw rows are not redistributed. restore.py checks the hash, extracts rows, and check-cubic.py independently generates all prime norms and projective conjugacy conditions using the given integer traces and determinant. At both split primes over each p the projective condition agrees, eliminating any ambiguity of split-ideal order.

Projective image lies in S₄=PGL₂(F₃); the three pairings give S₃ with cyclotomic quadratic sign. Its cubic Kummer class is d∈K*/K*³ supported at 3 modulo cubes because the system is unramified elsewhere and K(ζ₃)/K is quadratic and unramified outside 3. The certified class group of K is C₂×C₂, imaginary units ±1, and 3 has one prime (ramified, val(3)=2). Thus, after adjusting a cube using Cl(K)[3]=0, the only cubic possibilities up to orientation are d=1 and d=3 (d=9 reverses the orientation). At norm 37 the trace is −5 and t²−4q=−123≡3 mod9, so the repeated-root projective mod-3 action cannot be scalar (a matrix scalar modulo 3 has discriminant zero modulo9). This is an actual order-three Frobenius, and its image in S₃ has order three. The trivial Kummer class is excluded; indeed 3^12=10 mod37. The three-pairing algebra is therefore C=K(θ), θ³=3.

## 2. Exhaustive V₄ inversion with no hidden class-group assumption

An absolute field of C is defined by
```
x⁶+306x⁴+6x³+31212x²−1836x+1061217.
```
PARI certifies Cl(C)=C₆×C₂×C₂×C₂. The single prime over3 has class coordinate (3,0,0,0), which is not in 2Cl(C). A squareclass unramified outside3 must have even valuations outside3; an odd valuation at that single 3-prime is impossible because its class is not twice another ideal class. Thus every allowed candidate is a virtual unit (all finite valuations even). The three unit squareclasses and four virtual-unit generators from the even class cyclic factors span exactly seven dimensions. The script computes each generator as a principal square ideal generator, proves all valuations even, and tests all 127 nonidentity products for nonsquareness, hence equality with the theoretical dimension and completeness. Exact norm-to-K computations retain 16 of these 128 classes.

For each good place, the local V₄ conditions from the four-point action are straightforward:
* if the pairing permutation is a transposition, its fixed pairing's difference-of-block-sums is fixed for a transposition of four points, but negated for a four-cycle; hence the corresponding squareclass is locally square for the former and nonsquare for the latter;
* if the pairing permutation is identity, the norm-one three bits have weight zero for identity and two for a double transposition;
* a 3-cycle in the pairing quotient determines a 3-cycle on four points. For identity-or-three-cycle uncertainty allow both possibilities, with all squareclasses trivial if the pairing splits.
At 2 the actual residual is unramified by the target conductor, hence square versus the nontrivial unramified quadratic class is tested by exact dyadic local squareness in the relative degree-one sheet. We do not infer Frobenius from a ramified quadratic class. At odd places the unit residue test is exact. The first filter (2) reduces 16→2, then norm 25 reduces 2→1, and all remaining 22 unramified coefficient conditions agree. Code verifies the residue degrees and groups primes by the two base-field embeddings, not by a guessed root label.

The unique surviving δ has integral-basis coordinates
```
(1756,15030,9577,1932,2378,720).
```
Field and basis embeddings are specified in invert.gp. The particular coordinates depend on the certified PARI integral basis; the squareclass is intrinsic.

## 3. Recovering the full QM10 parameter

Apply the v290 three-quadratic equation δZ²=−3θ²u²+2θu−3. Enumerate reduced rationals with |numerator|≤16, 1≤denominator≤16 using exact number-field square tests. The only hit in this box is
```
u=1, h=3, t=3/2, j_BG=3/16,
Z=(63,42,−5,−10,−3,3)^t
```
in the same integral basis. Its square identity is explicitly verified. Moreover F(3)=408, −408=(2a)², so A=a/2 and B=1 are exact marked coordinates. The v33 parameter j_BG=3/16 is recovered only after the independent source data inversion. The finite search establishes this found solution and only bounded-box uniqueness, not unrestricted genus-five rational-point completeness. It is a genuinely different source packet from D43 and D228.

**Independent quartic check.** At t=3/2 the actual Elkies Hecke cover of v290 is P_y=X⁴+30X²−1088X+3489. audit-isom.gp builds its compositum with K as a degree-eight field and computes exact relative prime decomposition: relative discriminant norm 6561=3^8, unramified everywhere outside 3 including at the ramified rational primes 2,17. At all 14 relevant rational primes (24 K-place conditions) the Frobenius permutation types match the data. This is independent of the finite-unit square-test method. The original source proof's unique norm-one class and the Kummer inverse, rather than this finite sample alone, identify the full mod-three projective representation. The proof neither identifies the mod-nine representation nor claims that the corresponding elliptic mod-nine twists fail; those are separate inverse problems.

Replay: download the pinned source through authorized access, `python restore.py path`, `python check-cubic.py`, `gp -s512M -q -f invert.gp` then `gp -s512M -q -f audit-isom.gp`. Check empty stderr. The finite-unit algebra and class certificates are exact; both direct tests are mathematically distinct. Standard Kummer theory and Elkies' explicit covering are attributed in v290. No absolute novelty statement.
