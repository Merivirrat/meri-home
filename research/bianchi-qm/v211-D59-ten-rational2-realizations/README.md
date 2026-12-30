# v211 — Ten more D=59 elliptic realizations by rational-2 line inversion

## Result and scope

All of these labels are outside the pinned ecnf-data conductor range (max norm972 for D59) and beyond the original frozen 180. They are genuinely new targets for this project, not known-model recovery controls. Public scope evidence is given in v209; a comprehensive priority review is not complete. Ten labels are five conjugate pairs. Their rational-2 models are explicit. In the table a²−a+15=0 and E: y²=x³+A x²+B x.

| Bianchi label prefix 2.0.59.1- | A | B | conductor HNF |
|---|---|---|---|
| 1020.1-b | 1043a/4+11733/16 | (2973805a+1388145)/8 | [510,240;0,2] |
| 1020.1-c | (−19325137a−21615618)/40000 | (−2442209156a−7900989909)/8000 | [510,240;0,2] |
| 1140.2-a | 3917071a/16+5560801/8 | (−4177002131a−105502433215)/8 | [570,480;0,2] |
| 1200.2-a | (73912a−259657)/625 | (1593933a+3206487)/625 | [60,0;0,20] |
| 1200.2-b | 655a+323 | 281586a−757875 | [60,0;0,20] |

Conjugation a→1−a gives respectively 1020.8-b/c, 1140.7-a, 1200.5-a/b, conductor HNF [510,268;0,2], [570,88;0,2], [60,40;0,20]. Independently computed exact conductors and 100/100 source entries (including the bad-prime Hecke entries) agree for all ten. The following global argument certifies equality of compatible systems, rather than using a finite match heuristically.

The conductor exponent at each odd bad place is 1. Exactly one prime over 3 is bad; its j has a pole (multiplicative reduction) whereas the conjugate prime is good. Thus these curves are non-CM and cannot be geometrically isogenous to their conjugates. This supplies an independent genuine/non-CM witness.

## 1. Target-only rational-2 inverse

The given Hecke data have all even traces at good odd primes. The residual proof in §2 confirms this globally. For a rational 2-torsion point, use the X0(2) parameter h∈K, j=(h+16)^3/h. No nontrivial residual line field is needed here. For y²=x³+A x²+B x, the formula h=16(A²−4B)/B holds. Conversely a convenient nonsingular model for h (away special j or cusps) is A=h+64, B=16(h+64).

The support S of h is contained in the conductor primes together with 2. The matrices of valuations of the explicit S-generators, and the HNF conductor ideals, are in gens.gp and gens.log. For the three base conductor supports the generators are
- 1020.1: [2,−a−3,−a,a+1,−1]
- 1140.2: [2,−a−3,−a,−a−12,−1]
- 1200.2: [2,−a−3,a−6,−a,−1].

Search bounds deliberately small: dyadic valuation −10…22 (exclude 0…12 when the dyadic conductor exponent is 1, because j has a pole), nonzero odd valuations between −12 and 12, and all possible torsion. Solve the integral exponent system from the exact valuation matrix. At split good rational primes, compute the squared Frobenius trace of the model for the reduced h, ignoring cases with j=0,1728 or degenerate model mod p so as not to reject valid twists. Compare squared traces directly to the raw Hecke coefficients. This makes no use of a known elliptic j. The independent root run enumerated 184320,184320,304128 exponents for the three conductor groups, and for each of the five forms exactly two h parameters survive the full eligible split-prime sieve. The pairs differ by the classical Atkin–Lehner h↔4096/h (the two isogenous curves).

One representative exponent vector for each base form in order of the table:
 [−1,1,−1,3,0];
 [−2,5,−5,3,1];
 [−1,−2,−1,5,0];
 [4,−5,9,−4,0];
 [4,−2,3,−1,0].
Quadratic twisting of those h models, screening exact conductor and signed traces, gives the models listed above. Exact j and h of the final models are independently checked. The inversion box is a practical prioritized calculation, not a proof of exhaustive enumeration. It is important that this time the target rows, not prior models, were the sole input for the sieve; the final models were separately found by the native audit and recounted by root.

## 2. Global residual even-trace certification

It is not enough to observe that the available good odd traces are even. Let r be the residual semisimplification over F2 of the two-dimensional rational compatible system; determinant is mod-2 cyclotomic, and standard finite-field descent applies. If its trace were not identically even, its image would contain a 3-cycle, hence be C3 or S3. If S3, its sign quadratic extension M/K is unramified outside S, and K has certified odd class number 3. Exactly 31 nonzero classes of the five-dimensional K(S,2) space give all possible sign fields.

All **odd** bad primes have conductor exponent one with trivial central character; local type is an unramified twist of Steinberg. Local-global compatibility of the semisimplified Weil–Deligne representation (Varma), or directly the unipotent local form for the elliptic curve, implies that inertia acts unipotently and its residual image has no element of order three. Therefore the cyclic cubic layer, over K in the C3 case or M in the S3 case, is unramified away from the dyadic primes. Since cyclic order three is tame there, its conductor divides the radical product of dyadic prime ideals. All possibilities lie in the indicated ray class groups. For S3, any Frobenius of even trace has order 1 or2; when lifted to the quadratic sign field as a Frobenius on residue-degree one or two, its cyclic3 component is trivial. For C3 even trace also forces identity.

Choose complete good rational primes for each conductor support:
- 1020.1: 7,19,29;
- 1140.2: 7,17,29;
- 1200.2: 7,17,19.

All K-primes over each selected rational prime have stored even trace, verified independently for all ten labels. For each of the 93 possible quadratic fields (31 per support) and each base K, certify BNF and compute the 3-primary character rank of the ray class group modulo the prime product over 2. Evaluate Frobenius class coordinates of **all** ideals above these rational primes modulo3. The exact matrix fills the full ray 3-rank in every case (rank 1 or2; see residual.log). Thus there is no nonzero cyclic cubic character compatible with the even trace data. This proves the residual trace identically zero mod2 on the global group. For conjugate conductor supports, transport the exact fields by the K involution; all chosen rational primes also have verified even traces for the conjugate target labels. This is a complete finite exclusion, not an assumption that the target is realized by an elliptic curve.

## 3. Global Livné proof

For each base conductor support, the five S-squareclass generators above form a basis of the maximum elementary abelian quadratic extension unramified outside S (Cl(K) has odd order). The root script livne-rational2.gp evaluates them at the good odd stored primes (96 vectors per support); rank-rational2.py evaluates all 5+10+10=25 nonconstant degree≤3 Boolean monomials and gives rank25/25 in each of the three supports. The target and elliptic traces agree on this noncubic set; their determinants are equal cyclotomic and residual traces identically zero by §2 and rational 2-torsion. Apply classical Livné to obtain equality up to semisimplification. Their elliptic realizations are non-CM by the conductor/potential reduction witness. Conjugate supports receive the conjugate rank set. This proves global Galois comparison for every one of the ten labels. At bad primes the local standard factors follow from the local types, or local compatibility at an auxiliary residue characteristic different from that place.

## Sources and reproduction

Pinned source file [JohnCremona/bianchi-data](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.59.1-1200); labels outside the pinned elliptic catalogue as explained in v209. [Dieulefait–Guerberoff–Pacetti](https://arxiv.org/abs/0804.2302), general Faltings–Serre–Livné algorithm, and [Varma, local-global compatibility away from the coefficient prime](https://arxiv.org/abs/1411.2520); related classical effective curve search [Koutsianas](https://arxiv.org/abs/1511.05108). The method of rank-based global comparison and S-unit enumeration is classical; the target-sensitive X0(2) inverse, explicit new-scope examples and concrete arithmetic witnesses are the contents of this step.

Scripts: `gp -fq rational2-inverse.gp` (uses data.gp), `gp -fq verify-models.gp > verify-models.log`, `python verify.py`, `gp -fq residual.gp > residual.log`, `gp -fq livne-rational2.gp > livne-rational2.log`, `python rank-rational2.py`. All source/model matches, certified ray-class ranks and noncubic ranks independently replayed. These are project additions and not claims of global first priority or a universal solution.
