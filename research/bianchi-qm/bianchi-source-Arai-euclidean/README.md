# Unified rational-prime QM screening on the five Euclidean imaginary quadratic catalogues

Apply v442's rational-prime canonical-character gcd to all rational non-CM weight-two rows of the five pinned class-number-one Euclidean fields of John Cremona's bianchi-data, commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. This is an application of the source-only exact gcd certificate; no GRH, ERH, field-class-number bound, or geometric candidate search is used. No new geometric occurrence is asserted.

The five full source files have a total of 185,581 rational rows (the same scopes as Cremona–Dembélé–Pacetti–Schembri–Voight, *On rational Bianchi newforms and abelian surfaces*, Table 2.1 and §2, [authors' manuscript](https://www.famaf.unc.edu.ar/~apacetti/papers/BianchiExample.pdf)). We exclude the 221 rows whose source CM code is nonzero; this leaves 185,360 rows. The exact source files were downloaded from the pinned public commit, and their complete byte counts and Git blob hashes verified. The script records all five hashes; no raw input is republished.

| fundamental d_K | genuine rational non-CM | other rational non-CM | full-QM excluded | survives |
|---:|---:|---:|---:|---:|
| −4 |38,832|1,168|39,996|4|
| −8 |35,486|1,282|36,762|6|
| −3 |40,954|1,366|42,304|16|
| −7 |34,718|1,064|35,780|2|
| −11 |29,286|1,204|30,490|0|
| total |179,276|6,084|185,332|28|

Of the exclusions, 185,316 follow directly from the rational-prime gcd plus local Frobenius split-square test, and 16 non-genuine zero-gcd rows from the actual-level conductor test. The remaining 28 have exactly one possible division quaternion discriminant each. All are precisely the **non-CM-coded** members of the 40 previously documented non-elliptic cases from the authors' paper §2; the other 12 all have nonzero source CM codes. The 16 genuine exceptions over Q(i) and Q(√−3) are exactly Schembri's four proved families and their quadratic twists/conjugates (arXiv:1804.07225, Theorem 1); the two D7 are the previously known CDPSV cases. Other surviving labels are also listed in the literature as non-elliptic, with the corresponding QM types. In particular the source-only candidate discriminant for all 28 is unique. This is a rederivation of the QM-vs-elliptic candidate separation from Hecke data, not a first discovery of these curves.

Together with v442, the cumulative scope is now **19 imaginary quadratic fields, 205,405 rational non-CM rows**:
- 205,340 rigorously excluded from full division-QM realization by the unconditional source-only and level certificates.
- 65 remaining unique quaternion-discriminant candidates, all previously recognized QM/non-elliptic labels (37 matched earlier explicit v36/v81 results and 28 above).
- 197,010 genuine rows, of which 196,992 are QM-excluded and 18 remain the previously recognized QM group.
- No undefined division-discriminant branch within this finite catalogue. The generalized Eichler–Shimura conjecture is not thereby proved: exclusion of QM does not imply actual elliptic occurrence unless the conjectured alternative is independently established.

## Independent audit

The optimized Python script computes all source good trace bounds, the exact integer GCD, its certified prime factorization, and the local-square certificates. It checks actual conductor ideal generators on arithmetic survivors. The independent GP audit uses prime ideal decomposition, exact quadratic-algebra powers (not Lucas recurrences), finite-field square tests, and HNF factorization on arithmetic survivors. Both methods independently produce identical field counts, maxima and survivor labels with exact candidate sets. Input ordering of the two primes over a rational split q is immaterial because their trace difference is taken up to sign, and local-square tests do not depend on their tie-breaker.

Run with all five pinned input files in bianchi-source-Arai-euclidean/private:

    python bianchi-source-Arai-euclidean/sieve.py
    python bianchi-source-Arai-euclidean/generate-gp.py
    gp -q -f -s 1500M bianchi-source-Arai-euclidean/audit.gp

This uses the v442 unified theorem, and the earlier v440 level criterion where needed; it is not a claim of firstness for the classical results.
