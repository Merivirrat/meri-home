# v214 — Eighteen additional D31 rational-2 realizations at 5022,5026,5050,5054

## Result

For the following **18 labels** in K=Q(a), a²−a+8=0, source-only inversion of the X0(2) parameter and signed-twist comparison gives exact elliptic models. The conductor norm is indicated by the level, and the exact HNF, coefficients A,B of y²=x³+A x²+B x, and one selected model per label are provided in models.tsv and models.gp.

- 5022.1-b
- 5022.2-b
- 5026.1-a
- 5026.8-a
- 5050.3-b
- 5050.4-b
- 5050.4-c
- 5050.4-d
- 5050.9-b
- 5050.9-c
- 5050.9-d
- 5050.10-d
- 5054.2-a
- 5054.3-b
- 5054.4-a
- 5054.9-a
- 5054.10-b
- 5054.11-a

The complete exact label list is in targets.txt and models.tsv; labels at conjugate ideals and twist-related cases are not claimed as wholly distinct geometric constructions. These are the 18 rational2-even targets selected outside the norm5040/5120 blocks of the pinned D31 5001–5120 range. We do not claim all forms at these levels or absolute first priority. The upstream 232 missing-data scope and pinned elliptic catalogue cutoff5000 were audited in v213, and no models were read from an existing curve database for these targets.

Each has exact conductor HNF, exact 100 source trace entries and a multiplicative dyadic place whose conjugate has good reduction. The latter independently forces non-CM and not geometrically conjugate-isogenous: potential multiplicative versus good reduction is preserved by geometric isogeny, and CM curves have integral j. Final model replay verifies this local j pole and all signed traces for all18 (PASS 18).

## Source-only inverse and twist enumeration

Following v213, use the X0(2) rational function j=(h+16)^3/h on a rational line, the distinguished rational 2-point model A=h+64, B=16(h+64). Compute the S-unit generators and exact valuation lattice from the target level's bad primes and both dyadic primes (levels.gp/log). Here exactly one dyadic prime has conductor exponent one, the other exponent zero; hence by Fricke swap h↔4096/h one can take valuation at the multiplicative dyadic prime negative and valuation at the good dyadic prime between 0 and12. Practical finite box: at that bad dyadic prime take −20…−1, at the good prime 0…12, and at odd support primes −12…12, excluding zero when conductor exponent one, allowing zero at higher exponent. Enumerate the exponent vectors using the exact valuation matrix (class group order3). For each level, build masks for absolute point-count traces at each eligible split good prime, with wildcards at special reductions j=0,1728 or degenerate trial equation, and order the local probes by elimination fraction. The data used here are the original target Hecke coefficients only.

The batch inverse yields 30 h vectors covering all18 labels. At these levels some raw boxes contain up to 2,396,160 vectors; most are eliminated by the first few finite-field trace tests. Construct rational2 models, remove outside-support additive conductor-exponent2 primes by a principal-cube ideal twist as in v213, enumerate the finite S-squareclasses, check conductor HNF and all signed 100 coefficients. The exact twist run gives 30 model hits, 18 distinct labels, no unmatched. De-duplicate deterministically to one representative per label, and then independently re-evaluate all the selected equations in verify-models.gp: PASS 18. This is a finite prioritized source-only calculation, not an exhaustive global S-unit bound.

## Residual certification despite higher conductor exponents

At odd bad exponent1 places, local Steinberg and published local-global compatibility away from 2 (Varma) imply the residual cubic inertia is trivial. At good places it is unramified. At higher exponent odd bad places allow cubic ramification, rather than assuming trivial inertia. In particular at 5022 the degree-two residue place above3 has exponent2: allow wild cubic conductor at all primes above rational3. At 5054.3/.4/.9/.10 the exponent2 prime above19 may allow tame cubic ramification, so the radical over19 is included. At any tame cubic place the character conductor exponent≤1; at residue characteristic3 the cyclic cubic different bound d≤2+3 e(base) gives conductor exponent≤1+e+floor(e/2). These are safe upper bounds, not exact local conductor assertions.

K has certified odd class3. For each level support, enumerate the 31 or63 nonzero S-squareclasses (5 or6 dimensional), obtaining every possible S3 sign quadratic field. If the residual trace were not globally even, image C3 or S3 would require a nonzero cyclic cubic character over K or such a quadratic sign field. The indicated finite ray modulus (radical dyadic and allowed higher-exponent odd ramification) contains all possibilities. For every case take complete rational good primes with stored coefficients and test Frobenius coordinates in the ray 3-quotient over the base or sign field. Exact rank computation in residual.gp certifies all **626 quadratic sign-field cases**, and all14 base cyclic cases, full rank. The selected probe rational primes used for each group are printed in verify-residual.log; verify-residual.py checks all corresponding target Hecke traces even at every prime over them. As in v211–v213, an even-trace residual Frobenius is identity or involution in S3, so its lift to the sign field has trivial cyclic3 component. Full rank excludes all cyclic cubic characters. Thus the residual target traces are identically even, not merely even at the given finite primes.

## Global comparison

Compute S-squareclass evaluations at all good stored primes for each of the 14 base level ideals. All full Livné ranks already suffice on good primes (no local-lift augmentation needed here): each of the dimension5 spaces has rank25/25, each dimension6 space rank41/41 (95 or96 good rows). The degree≤3 Boolean matrices are independently row reduced in rank.py, exact counts in rank.log. Extra LOCAL lines in livne.log are optional Steinberg local Artin-vector computations from the general augmentation routine; the equality proof in this version uses only the ROW lines. The good trace equality, identical cyclotomic determinants and globally even residual traces meet Livné's hypotheses, giving isomorphic semisimplifications. This proves the desired global compatible-system realization at all18 labels.

## Sources and replay

- [Pinned Bianchi Hecke data](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.31.1-5120), [pinned elliptic data](https://github.com/JohnCremona/ecnf-data/blob/10b28418e80392032b106ea00e6c5aa109d28e7b/IQF/curves.2.0.31.1). Source block and absent data as in v213.
- [Dieulefait–Guerberoff–Pacetti](https://arxiv.org/abs/0804.2302), [Varma](https://arxiv.org/abs/1411.2520), [Koutsianas](https://arxiv.org/abs/1511.05108).
- In GP/PARI 2.17.2 / Python: levels.gp→levels.log, batch.py→batch.log, make-data.py, twists.gp→twists.log, select-models.py, verify-models.gp→verify-models.log, residual.gp→residual.log, verify-residual.py, livne.gp→livne.log, rank.py. All exact final checks and global comparison ranks are reproduced; not external peer review. No universal generalized Eichler–Shimura proof or worldwide priority claim is made.
