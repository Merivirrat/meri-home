# v257 — Norm-one exponent lattice, exact source parity, and full large-box certificates

## Main result and limits

Use the one-cusp norm-one S-unit reduction from v256, for the same fixed D31 label 5050.10-c. This gives a classically effective unbounded problem, but the computations here are **complete bounded exponent boxes**, not a solution of the unbounded S-unit equation. Exponent bounds are fundamentally different from affine-height bounds; even in a small exponent box, rational parameter heights are not uniformly small.

The independently certified rank-ten norm-one unit basis (plus torsion −1) is logarithmically LLL-reduced by a unimodular integer change of basis, constructed without using target parameters. This places all ten known positive cusp parameters in radius2 of the exponent lattice, and both independently strict target curves in radius1, even though the unreduced basis had coefficient sizes up to10. Exact S-unit coordinate reconstruction verifies those statements.

### Complete exponent-box search

At a split K-prime where the three residual roots and all three cusp pairs split, reduce every exponent vector into the three components (finite field nonzero residues). Its parameter must descend: the three projective values

    h=e_i+s_i(1+z_i)/(1−z_i)

must agree, including infinity. In each component forbid 1−c_i z_i⁴=0, since the prime is outside S. These are only necessary conditions, so their use cannot discard an actual solution. Good split prime data 293,1489,2281,2521 are independently recomputed from the certified field and unit embeddings. The program enumerates the entire allowed exponent box by splitting 10 exponents into two blocks of five, storing collision chains with exact modular-product keys at the first prime, joining only to the complete table of consistent projective descent triples, then applying all remaining prime filters. Every possible pair of blocks (and both signs in the unrestricted search) is covered. There are no estimates or probabilistic filters.

- Radius4: 6,973,568,802 vectors; after the first prime 80,678 survive; after the second 11, after all four 11.
- Radius6: 275,716,983,698 vectors; counts 3,190,553,12,11,11.
- Radius8: 4,031,987,800,898 vectors; counts 46,641,553,28,11,11.

The final 11 vectors are exactly the ten finite parameters and infinity already known in v256. Their exact K descent and S-unit property have been verified in GP, not assumed from the four finite primes. The independent root replay of the radius8 program matched every vector and count byte for byte.

## Exact parity restriction for the mod8 source

In the one-cusp coordinate H=T(s), s²=3e²+A in the short chart and z=(k−e−s)/(k−e+s), the radicand in v253 satisfies

    Q(t,e) = ((k−e)^2−s²)/9 = [2s/(3(1−z))]^2 z,   k=3t.

The squareclass D in T comes from the source relative mod8 lift (four possibilities across the two bases in v253/v255; the normalized coordinates on the second base give the same Q up to square scaling). A genus-five point requires D·Q to be square in T, so D·z must be square in H. This restricts the ten free relative-unit exponents and the torsion sign to an affine parity set.

In general the kernel of the map U^−/(U^−)^2→H*/H² has dimension at most one: if z=w² then w is an S-unit whose relative norm is ±1. Two roots of norm−1 differ by a norm-one S-unit, and if no norm−1 element exists there is no extra kernel. For this actual field, −1 is **not a field norm** from H to T. The Hilbert symbols are −1 at two dyadic T-places and the global norm test is negative. Thus the injection is intrinsic, not just contingent on the current finite S. An independent 214-degree-one-prime matrix has rank11/11 and explicitly confirms the injection for the certified S-basis.

All four recovered D classes are in the relative field norm group, by independent exact Hilbert symbol tests in T. Consequently the H-square condition suffices here, once z has norm one and k descends to K. Proof: let w²=Dz. The element 2s w/(3(1−z)) squares to DQ; its involution ratio under τ is N(w)/D=±1. Since D is a norm but −1 is not, N(w) must equal +D. Thus the square root is fixed by τ and lies in T. At infinity the homogeneous radicand is D and the same norm argument applies to its square root. This is a source-specific exact equivalence, not a claim that H-square suffices without the two norm hypotheses in arbitrary fields.

The four unique source masks on the LLL basis (bits0–9 free exponent parities, bit10 sign) are 1215,1323,191,299. All four are verified by exact H-square tests. Local obstructions already exclude the second and third moduli components (v253/v255). Each of the two potentially soluble components now requires only one of 2048 possible parity/sign patterns.

### Target-oriented larger boxes

The source parity constraints, with no affine-height bound, allow the meet-in-middle program to cover much larger regions:

| radius | mask | exact vector count in that parity box | after four split primes |
|---|---:|---:|---:|
|12|1215|78,722,482,176|1|
|12|299|92,389,579,776|1|
|18|1215|4,199,217,199,488|1|
|18|299|4,678,757,435,232|1|

The only two survivors are the respective genuine source points, with exact LLL exponent vectors (−1,−1,−1,−1,1,1,0,1,0,0; sign1) and (1,1,0,−1,0,1,0,0,−1,0; sign0). Independent root replays of both radius18 runs match the saved counts and vectors. These observations substantially strengthen the bounded search but are not an unbounded nonexistence proof for additional points.

There is an additional exact support reduction if one restricts to the target's *ideal* conductor, rather than all primes above its rational norm. The good conjugate place above 101 with a↦64 can be removed. It contributes two H-places over one T-place; the corresponding valuations on the original norm-one generators are opposite and only the tenth exponent is involved. Thus the norm-one free rank falls to9. This is a saturated exact lattice constraint verified by idealval (exact-support.gp), not a numerical relation. We have not yet used this smaller lattice to claim an unbounded result.

## Additional affine-chart control

The long-cubic chart h=3t+(103a+133)/48, with the minimal set of rational primes S={2,5,101}, has a cleared integral sextic with leading coefficient 2²⁴ (long-smooth.cpp). Independently enumerating the entire primitive radius512 chart gives 447,539,601 finite triples and exactly ten S-smooth finite parameters, plus infinity. The exact affine map converts these ten to precisely the original t-box parameters from v256. This checks the removal of the artificial prime3 and examines a different affine chart, not a substitute for the exponent enumeration.

## Reproduce

Use GP 2.17, Python 3, C++17. The files torus.gp, cusp-field.gp, cert-H.gp, cusp.gp derive the one-cusp field and genuine S-unit basis from the source-derived reference. Run parity.gp from a clean directory (remove old generated torus-primes.txt and parity-mask.txt first): it recomputes the LLL map, exact prime tables, mask classes and known-parameter coordinates. Run norm-minus.gp and exact-support.gp for the norm and ideal-support tests. Compile torus-search.cpp and torus-parity.cpp; the arguments are the regenerated torus-primes.txt, exponent bound, and parity mask for the latter. For example torus-search torus-primes.txt 8 and torus-parity torus-primes.txt 18 1215. The bounded long chart uses g++ -O3 -std=c++17 long-smooth.cpp -lgmp -o long-scan, then ./long-scan 512 512. No raw upstream Hecke data are distributed; the D classes in parity.gp are outputs of the certified relative lift of v253/v255.

Credit for the modular curves belongs to Chen and the classical congruence literature; the rank-ten norm-one S-unit algorithm is the explicit specialization and arithmetic certificate for this target. No priority is asserted for general LLL, S-unit or meet-in-middle methods. No universal Eichler–Shimura proof or new strict catalogue label is claimed here.
