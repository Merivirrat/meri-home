# Full pinned Bianchi source snapshot: intrinsic Schur obstruction sieve

This applies the intrinsic source theorem of v444 to every non-CM-coded rational weight-two row in all 763 newform files of the public John Cremona bianchi-data snapshot at commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. The total snapshot contains 233,674 stored rational rows (matching its cited missing_curves summary); 1,191 are CM-coded and omitted. The remaining **232,483** are evaluated. No claim beyond this specifically pinned finite snapshot is made.

The earlier v444 evaluated 205,405 rows over 19 fields. This extension covers 27,078 additional rows over 482 fields, using **all available stored coefficients** (25, 26, 100, 101, or 200 entries in these files). We verify the Git blob SHA of every input against the full pinned manifest; the manifest is public file metadata, not the raw input. The source was obtained with a sparse checkout of the pinned public repository. The source-only intrinsic Schur criterion, not the conjectural geometric alternative, is the test applied.

## Results of the additional scope

| | genuine | other non-CM | total |
|---|---:|---:|---:|
| added rows |18,156|8,922|27,078|
| empty candidate set from nonzero rational gcd + local-square test |18,032|7,538|25,570|
| additional empty after exact exponent-one Steinberg test |110|1,118|1,228|
| additional empty after exact finite ray-character test |8|116|124|
| total newly certified all-p rational descent |18,150|8,772|26,922|
| remaining |6|150|156|

The 280 initially remaining after Steinberg consist of 176 singleton candidates, 36 two-prime candidates, 68 zero-gcd cases whose finite stored data give no such bound. For each of 212 finite-list labels (248 possible local Schur primes) the separate exact ray-character package implements v444 Theorem item 5. It eliminates all remaining candidates for 124 singleton labels, with no enumeration caps. The remaining new-scope labels consist of 52 singleton, 36 pairs and 68 zero-gcd cases. A surviving local candidate is NOT a proof that the algebra is division; a zero-gcd finite sample is not a counterexample.

Combined with the earlier v444, **232,262 out of 232,483 non-CM rational forms** have now been unconditionally certified to have local rank-two rational coefficient models over Q_p at every prime p, using the published hypotheses in v444. The 221 not ruled out include 65 previously recognized full-QM controls, 36 further two-prime lists, 52 one-prime lists, and 68 insufficient finite-data cases with zero gcd. The latter three categories are only upper bounds or unresolved, not new division-quaternion discoveries. This exact partial catalogue is distinct from generalized Eichler–Shimura occurrence.

## Independent checks

The main Python script computes exact trace recurrences, the unified gcd and prime-divisor tests, actual source Hasse bounds and late Steinberg checks from ideal factors. The independent PARI/GP implementation uses direct quadratic algebra powers for the trace, independently generated norm-ordered prime ideal list, square tests and HNF level factorizations. All 482 field-level counts, total reproducible histograms and exact 280 label/candidate sets agree. The small script compare.py checks their equality explicitly; its log says EXACT LABELS AND CANDIDATES True. The ray-class follow-up is independently replayed and all 124 exclusions are exact.

For reproduction, obtain the public pinned checkout in /tmp/bianchi-source-pinned-v445 (commit 73d00de01edf963b8ed144f0ac8a9f9460155a96); only the newforms directory is needed. Then run:
    python bianchi-source-all-catalogue/sieve.py
    python bianchi-source-all-catalogue/generate-gp.py
    gp -q -f -s 1000M bianchi-source-all-catalogue/audit.gp
    python bianchi-source-all-catalogue/compare.py
    python bianchi-intrinsic-schur-all-ray/generate.py
    gp -q -f -s 1200M bianchi-intrinsic-schur-all-ray/ray.gp

Source arrays are not republished; the finite candidate and exact arithmetic output logs are. See v444 for the intrinsic Schur theorem, v442 for the rational-prime gcd proof, and the companion finite ray-character package for the explicitly bounded character enumeration. No GRH/ERH or geometric occurrence hypothesis is used.
