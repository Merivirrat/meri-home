# Independent replay (28 December 2026)

The supplied public source blob was fetched separately from JohnCremona/bianchi-data, verified against its Git SHA-1 and all four SHA-256 row digests, and used to regenerate the local GP input. The Mestre reconstruction, independent BigInt Igusa-invariant verification, model/trace computations, Livné matrices and probe plan were replayed. All five outputs matched the release logs exactly.

The original two modular-symbol computations exported the shifted matrices and pivot-normalized kernel bases. A separate execution of the exact Python rank/minor verifier certified both stage sequences 160 -> 80 -> 1, with nonzero minors at 1000003 and 1000033. The two resulting certificate JSON files also matched the combined certificate. The fifteen extra operator residues, known-factor labels, norms and HNF entries agreed between both primes and with the GP model/Livné inputs. This is an independent replay of exported matrix certificates, not a second independent implementation of the original Bianchi cell/Hecke computation.

All four labels give rank 63/63 for the noncubic Livné test, with the relative residual field x^6+88x^4+1936x^2+37040 and relative discriminant norm 16. The two source conjugation permutations (26/26) and all prescribed signed traces were included in the model replay. The full X38 equation, Lin–Yang component, and principal-Hecke twisting theorem were checked against the cited primary articles.

No bulk upstream source arrays or raw matrices are redistributed in this release.
