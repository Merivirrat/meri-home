# v15 — Local Schur obstructions

This is a research note, not a proof of the general reverse Eichler–Shimura conjecture. It proves a local splitting restriction from de Rham regularity, explains exact local Hilbert-symbol tests, and provides a finite control computation on the existing v13 models. Related prior work is cited in the paper. No claim of first discovery is made.

- `schur.pdf`, `schur.tex`: proof note and source.
- `screen.py`: run with Python 3 and SymPy. It regenerates `certificate.json`.
- `certificate.json.gz`: deterministic gzip of the exact computation. Every excluded prime has either a splitting-in-K reason or a Frobenius trace witness.
- `SHA256SUMS`: file integrity.

The tested bound is 100,000 for candidate quaternion ramification primes and 2,000 for good degree-one Frobenius primes. The surviving pairs match the previously known discriminants; this is not evidence that the test excludes all primes beyond that bound. It does not settle the outstanding four v13 label identifications.

Cross-check: all 182 overlapping Frobenius entries (16, 97, 69 respectively) agree exactly with the v13 independent audit. For each field, 9,590 primes are excluded and two survive among all 9,592 primes up to 100,000.
