# v137–v138 — Six-layer Asai certificates and an effective QM discriminant sieve

30 December 2026. This is a mathematical research note, not a proof of generalized Eichler–Shimura. The independent mathematical audit (`independent-audit.md`) checks the high-reasoning proposal and supplies stronger variants. Both principal unconditional conclusions are under the hypotheses explicitly stated there.

## v137: much shorter certificate for regular marked K3 double planes

* For the v136 rank-eight basic representation M and strongly irreducible, normalized Asai rank-four target W, a primitive extra algebraic lattice on a marked model has finite action trivial modulo 2. Such an action is elementary quadratic, so the first maximal S-unramified elementary quadratic extension kills it.
* Potential occurrence is equivalent over L2 to M = W + 1^4. Only the first point count is needed, rather than the cubic trace identity involving three extensions.
* The integral trace algebra has rank at most 81. An intrinsic Cayley–Hamilton and graded-nilpotence argument reduces the finite test from 15 elementary quadratic layers in v136 to six, without assuming lattice saturation. Exact occurrence over the original marked field also admits a six-layer test after enumerating the four algebraic quadratic characters (rank at most 84).
* This is a finite certificate for **a proposed model**, not a bound on the search for models.

## v138: effective obstruction to division quaternionic realization

For a hypothetical full-QM realization with rational compatible system over an imaginary quadratic K and indefinite division quaternion algebra B of discriminant D, define U_m(a,q) = alpha^m + beta^m, where alpha+beta=a and alpha beta=q. The modulo-ell canonical isogeny character at every ramified ell in B has norm the cyclotomic character; the classical Jordan/Arai twelfth-power reciprocity lemma yields

* split good p: ell divides p[U_12(a_v,p)-U_12(a_vbar,p)];
* inert good p: ell divides p[U_12(a_v,p²)-2p^12];
* ramified good p: ell divides p[U_24(a_v,p)-2p^12].

Thus D divides the radical of the gcd of these integers when it is nonzero. Exclude candidate ell using the norm-one exponent gcd(12,ell+1) and if any good v not above ell has nonzero discriminant a_v²-4Nv square in Q_ell. A division quaternion cannot contain the product of two scalar linear factors of its reduced characteristic polynomial in this case; nonzero square discriminant would give nontrivial zero divisors. The audit proves the inert scan terminates for non-CM projective PGL2 systems even in the projectively dependent conjugate case. This is an effective candidate set, not existence of any of the survivors.

### Exact catalogue test: Q(sqrt(-19)), conductor norm up to 15,000

Pinned John Cremona Bianchi data (public): [newforms.19.1-15000](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.19.1-15000), Git blob 7471bdf4e62a258a012d0d99c18905ea3de1d7f5. The prime ordering is the norm-merged ordering from [bianchi-progs code/primes.cc](https://github.com/JohnCremona/bianchi-progs/blob/db34999c07ab3c380130c4c80e117ebd5a3159c7/code/primes.cc); the split pair order is immaterial. Note: bc is base or twist base-change status, not a quaternion discriminant; see [code/newforms.cc](https://github.com/JohnCremona/bianchi-progs/blob/db34999c07ab3c380130c4c80e117ebd5a3159c7/code/newforms.cc).

Use the first 100 Hecke coefficients of each rational row (all integer trace entries). Conservatively omit both primes above p if p divides the norm of the level; also omit ell itself from candidate-specific tests. Hasse checks at all used good primes pass.

* 3,983 rational rows; 3,975 have nonzero extended gcd, 8 have zero gcd (base-change or twist-base-change rows; no finite candidate set asserted).
* 3,640 rows have bc=0, cm=0. All have nonzero gcd. Split-only excludes 2,916 from full division QM. The stronger combined tests exclude 3,638.
* The only two remaining in the genuine non-CM subcatalogue are 2.0.19.1-1849.1-a and 2.0.19.1-1849.3-a, already known v36 QM discriminant 6. Both have gcd 864 and candidates {2,3}.
* This numerical result **does not** show that each excluded row is geometrically realized by an elliptic curve; it only rules out a full-QM division-algebra realization. No global novelty or first discovery is claimed.

Reproduce:
```sh
curl -L https://raw.githubusercontent.com/JohnCremona/bianchi-data/73d00de01edf963b8ed144f0ac8a9f9460155a96/newforms/newforms.19.1-15000 -o newforms.19.1-15000
python scan_D19.py newforms.19.1-15000 > split.csv
python scan_D19_extended.py newforms.19.1-15000 > combined.csv
cmp split.csv catalog-D19-results.csv
cmp combined.csv catalog-D19-extended.csv
```
Scripts validate the exact upstream Git blob hash. Additional 460-row cross-field spot controls include known discriminant-15 and discriminant-6 examples; these are **not** new realizations.

## External effective results and limits

A maximal-order realization exists up to isogeny if the full-QM realization exists; principal polarizability follows from Rotger, and the full 4-level field degree is at most 192. Hermite–Minkowski then provides an effective finite list of possible auxiliary fields. If an independently accepted effective number-field Mordell theorem is available, a PEL Shimura-curve enumeration would potentially yield a finite decision for the QM branch. The audited argument explains precisely which effective equations, marking and polarization types are needed. Recent AI/Lean proofs of effective abc or Vojta-type statements are **not assumed established here**. This conditional route requires external verification; none of the two unconditional results above requires it.

References, including Arai/Jordan and Rotger, are in the independent audit. The six-layer proof and catalogue reduction are new relative to earlier notes in this project; external priority remains unverified.
