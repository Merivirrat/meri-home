# v213 — Complete 94-label D=31 level-norm 5120 genuine rational block via batch residual-line inversion

## Result and priority scope

Let K=Q(a), a²−a+8=0, discriminant −31. The pinned Bianchi data contain exactly 94 rational weight-two genuine non-CM labels with level norm 5120, across the ten indicated ideals. **For every one of these 94 labels**, we construct an explicit rational-2 elliptic model y²=x³+A x²+B x with exact corresponding conductor and global compatible-system equality.

The project has previously dealt with D59 norm1024 and other levels; this moves to a second field beyond the original frozen scope. The upstream missing-curves file explicitly reports 232 D31 forms at level norms 5001–5120 not in LMFDB. The pinned ecnf-data D31 file has 10611 rows with maximum conductor norm 5000; none of the norm5120 labels are present there. The 94 records here constitute the entire norm5120 block in the pinned source, not all232 records in the interval. Exact-label literature/web search located the earlier computations of Lingham up to norm200 and no specific record of this block; this is a scope audit, **not proof of world-first priority**. Conjugation, twists and isogeny partners occur, so the number 94 refers to actual labels rather than 94 mutually unrelated discoveries.

## Explicit deliverables

- models.tsv: one selected exact model for each of 94 labels, named A and B in terms of a (written y in GP), with exact conductor Hermite normal form (HNF). This is the convenient machine-readable table.
- models.gp: same data as directly evaluable GP definitions. The chosen model minimizes a simple coefficient-string-size measure among the matching models; not asserted integral or minimal. All models nonsingular and defined over K.
- twists.log: all 157 successful model/twist hits, allowing isogeny partners and duplicates, with exact h and exponents.
- verify-models.log: an independent full re-evaluation of each selected model's conductor and 100 stored trace entries, plus asymmetric local multiplicative reduction witness. Ends PASS 94.

For example at 5120.10-c the selected model is y²=x³+(8−a)x²+(16a−128)x. Its conductor HNF is [320,128;0,16]. This is an illustrative member of the table, not the sole result.

## 1. Full block and source-only inverse

Pinned Hecke source JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, file newforms/newforms.31.1-5120 with blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e. The 94 raw lines at 5120 are copied to targets.txt. They have rational coefficients and genuine/non-CM flags. The 100 prime ideals are ordered by norm then HNF upper-right entry, as used in the source; primes.gp and primes.txt give the exact index and residue root used. The ten conductor HNFs and p2/p5 factor exponents are independently checked in levels.gp/log:

| level suffix | labels | HNF |
|---|---:|---|
| 5120.7 | 2 | [640,448;0,8] |
| 5120.8 | 2 | [640,64;0,8] |
| 5120.9 | 21 | [320,256;0,16] |
| 5120.10 | 18 | [320,128;0,16] |
| 5120.11 | 4 | [160,32;0,32] |
| 5120.12 | 4 | [160,96;0,32] |
| 5120.13 | 18 | [320,176;0,16] |
| 5120.14 | 21 | [320,48;0,16] |
| 5120.15 | 2 | [640,568;0,8] |
| 5120.16 | 2 | [640,184;0,8] |

2 and 5 split in K; each conductor has both dyadic primes and exactly one prime over 5 to exponent one. Thus there are only two distinct S supports. Class number is three (certified). Explicit S-unit generators (computed without curve data) for the two supports:
- include HNF-upper-right 3 above 5: [1−a, 2, −a−3, −1], valuation matrix rows [3,1,2,0], [0,1,0,0], [0,0,1,0];
- include HNF-upper-right 1 above 5: [1−a, 2, −a−1, −1], valuation matrix rows [3,1,1,0], [0,1,0,0], [0,0,1,0].
Dyadic row order is HNF-upper-right 1,0. These are exact S-unit bases, with the class-group index captured by the 3 in the valuation lattice.

Use X0(2) j(h)=(h+16)^3/h, h∈K; a convenient rational-2 model for given h is A=h+64, B=16(h+64). (The inverse is h=16(A²−4B)/B.) The S-unit box deliberately finite, practical and chosen **without prior j values**: dyadic valuations v1∈[−30,6], v2∈[−30,42], v5∈[−12,12] excluding zero (multiplicative at 5). The v1≤6 convention removes one of the Fricke symmetric choices h↔4096/h in this bounded region. Solve the exact integer exponent relation via the displayed matrices, including both signs. Gives 43,216 candidate exponent vectors per support. The box is not asserted exhaustive for all elliptic curves with this support.

**Batch local fingerprint sieve.** Unlike a separate search per target newform, precompute for each split good prime and each nonzero h residue modulo p the absolute trace of the corresponding finite-field elliptic model. Where the reduced j is 0 or1728 or the model is degenerate, use a wildcard rather than exclude a twist incorrectly. Store for each p and h residue a 47-bit mask identifying all target forms compatible with that observed absolute trace. For each exponent vector compute h residue via precomputed generator powers and intersect masks, stopping at zero. This is batch.py. No exact Hecke sign, curve model or elliptic database j is used in this stage, only the absolute target traces. Exactly 50 surviving exponent vectors on each support collectively match all 94 labels. Among 43,216 vectors the first support's cumulative counts reach 5,372,570,87,50 within a few primes; the second gives matching 50 fully sifted candidates as well. The complete counts and candidate labels are in batch.log.

Form the exact h and rational-2 models. Remove extra additive bad primes of a trial model by twisting by a principal generator of the cube of their product, rejecting any with conductor exponent other than two outside S. Then enumerate sixteen S-squareclasses (class number odd; three S-generators and torsion −1), twist, check exact conductor norm and signed 100 traces; all successful HNF conductors also match the target level (select-models.py verifies). This yields 157 matching models for all94, from which select one each. The independent verify-models.gp script then reads only that final list and independently recomputes conductor and all traces for every one with the original Hecke rows. No model was known to the inverse sieve.

## 2. Rigorous global even-residual certificate (not a numerical parity assumption)

The observed traces of all target forms are even at all recorded good primes (verify-parity.py checks all 94). For a rational 2-dimensional compatible system with cyclotomic determinant, residual semisimplification descends to F2 by the standard finite-field character descent. A non-even global residual trace would give a C3 or S3 image. With common S as above, any S3 sign quadratic extension is one of the 15 nonzero S-squareclasses per support (odd certified class number three). At the odd bad prime over5, conductor exponent one and trivial central character imply an unramified twist of Steinberg. Inertia is unipotent by [Varma's local-global compatibility](https://arxiv.org/abs/1411.2520) (semisimplified Weil–Deligne), so the residual cubic layer over K or the sign quadratic field cannot ramify there. Thus the cyclic cubic layer is unramified away from the dyadic places and tame at those, conductor dividing the product of dyadic prime ideals. Every potential cubic character is captured by that finite ray class group.

For each of the thirty candidate sign fields and the two base-support cases, independently certify the class group and compute the ray group's order-three character coordinates. The script residual.gp uses the Frobenius classes above complete rational good primes in sequence. All ray groups have 3-rank one and for every case the Frobenius columns already achieve full rank by rational primes **3 and 7**. All available K primes over 3 and 7 have even target trace, verified in the data. Over a sign field such a Frobenius has trivial cubic component: order1 if sign positive, or its square is order1 if sign negative. The complete rank therefore rules out every possible nontrivial cubic character. Hence residual target traces are globally identically zero mod2. Elliptic models have rational 2-torsion, so also residual even.

## 3. Livné proof using 14/14 exact evaluations

For each of the two supports S, the basis of four S-squareclasses describes the full elementary abelian 2-extension unramified outside S since class number is odd. Evaluate all four characters at all available good stored primes; each support has 97 rows. The nonconstant Boolean monomials of total degrees1,2,3 number 4+6+4=14. Exact Gaussian elimination gives rank14/14 (rank.py and rank.log); thus noncubic. This is independent of the specific target label within each support. The source and actual ell-adic elliptic traces agree at every one of those primes; determinants globally cyclotomic and residual even by §2. Apply classical [Livné in Dieulefait–Guerberoff–Pacetti, §4](https://arxiv.org/abs/0804.2302) to get isomorphic semisimplifications. The compatible-system equality gives the global elliptic realizations. Local-global at auxiliary primes away from each local characteristic also identifies the local factors; at the odd conductor-one prime they are the stated multiplicative factors.

The selected model of every label has exact conductor exponent1 and negative j valuation at its specified single prime over5, and good reduction at the other prime. This simultaneously shows non-CM (pole of j) and that the model cannot be geometrically isogenous to its conjugate (potential good vs potential multiplicative). Thus all realizations are genuine, not just base changes. 

## 4. Reproducibility and provenance

- [Pinned Hecke file](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.31.1-5120), [missing-curves scope](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt).
- [Pinned elliptic data](https://github.com/JohnCremona/ecnf-data/blob/10b28418e80392032b106ea00e6c5aa109d28e7b/IQF/curves.2.0.31.1).
- Related prior effective curve enumeration [Koutsianas](https://arxiv.org/abs/1511.05108); this batch inversion is a targeted S-unit/Hecke sieve, not a new general decidability theorem.
- With GP/PARI 2.17.2 and Python from this directory: `gp -fq gen.gp`, `gp -fq levels.gp > levels.log`, `gp -fq primes.gp > primes.txt`, `python batch.py > batch.log`, `python make-data.py`, `gp -fq twists.gp > twists.log`, `python select-models.py`, `gp -fq verify-models.gp > verify-models.log`, `python verify-parity.py`, `gp -fq residual.gp > residual.log`, `gp -fq livne.gp > livne.log`, `python rank.py`.
- In addition to the root exact GP replay, an independent native audit directly character-summed 9027 nonsingular odd residue-field trace rows across all94 models (including F_p², skipping 373 dyadic/singular-equation rows only); all matched. It independently rechecked all exact conductors, and used alternative S-square bases [1−a,a,4a−3,−1] / [1−a,a,4a−1,−1] to reproduce 14/14 ranks and all thirty ray residual-field exclusions. The root exact GP replay covers all stored trace entries including the rows skipped by that character-sum implementation. Internal independent review, not outside peer review. No absolute novelty or generalized Eichler–Shimura universal proof is claimed.
