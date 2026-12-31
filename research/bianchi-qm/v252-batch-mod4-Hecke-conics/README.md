# v252 — Hecke-only S4 mod-4 inversion across all 33 representatives

This extends the v250 source-transposition method to exactly the 33 representative D31 targets in the v251 blind cubic inverse. The scope is fixed in advance by v219's residual field determination. There are 33 **target labels**, not necessarily 33 pairwise nonisomorphic cubic fields. No elliptic model or prior twist is input to the squareclass computation.

## Exact result

- 33/33 absolute sextic cubic-over-K fields and embeddings are verified by PARI's class group/unit certification.
- All 1,476 good residual-transposition Hecke bits (40–50 per target) give consistent linear systems in S-squareclasses of their cubic fields. Dimensions range from 10 to 15; all 33 matrices have full column rank even *before* imposing the square norm.
- The unique solution in each field has square norm and is itself nonsquare, so the normal closure of the marked degree-six field over K has group S4, not S3.
- All 33 trace-form conics satisfy the exact global Hilbert norm criterion. All 36 bounded cubic-generator parameters recovered independently in v251 yield explicit K-points on their corresponding conic; this is checked by a square-root equality in the absolute sextic field and the actual rational projection, not inferred from a numerical local test.
- These are strict finite-level inverse/occurrence results. All underlying target labels were already strictly realized at characteristic zero in v219; no new catalogue label or universal Eichler–Shimura proof is claimed.

## Method

For each absolute sextic P, verify the prescribed embedding of K=Q(a), a²−a+8=0, and factor P over K. Select the unique cubic factor compatible with the designated embedding. This identifies the residual cubic T. Use source-only ray field uniqueness from v219. Let S contain all T-primes over 2 and every rational prime dividing the nominal target conductor norm. A certified odd S-class number means that the torsion generator, fundamental units and S-units span the unramified-outside-S squareclass group.

At a good degree-one K-place with residual cycle 2+1, use the unique degree-one T-place above it. From v250, the squareclass of the canonical mod-4 S4 edge field satisfies

    (D/w)=(-1)^(a_v/2).

Compute the F2 matrix of Legendre symbols of the certified spanning S-units. Solve with the derived trace parity, impose square norm, and check nonsquareness. The recovered D defines the even-flip degree-six extension, whose normal closure is the full S4 field. For the conic, use trace_T/K(D z²)=0 (equivalently the trace-zero quartic form of Holden, as proved in v250). Diagonalize exactly and apply the Hilbert symbol norm criterion. Cross-check every independently recovered parameter of v251 against [r²](A0 z²)=0 with A0=−D disc(f)/f′(r), using an exact square root in T. This is the exact equivalence from v250, now checked for every candidate.

The distinction between finite-level and full occurrence matters: for example, v250 independently reproduces Holden's classical anisotropic conic, so arbitrary cyclotomic mod-4 lifts need not be elliptic. The strong positive result here is specific to these actual Hecke inputs; it does not imply that Bianchi forms always pass this or any higher-level test.

## Reproduce

Use Python 3 and PARI/GP 2.17. Run

    GP=gp python fetch-source.py [optional path to full pinned input file]
    gp -fq batch.gp
    gp -fq cross.gp

The source script verifies the immutable Git blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e before extracting coefficients from JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, path newforms/newforms.31.1-5120. It recomputes the first 100 prime labels in norm/HNF order via GP; no full raw coefficient rows are copied into this release. Generated rows.gp is local and should not be redistributed. fields.gp contains only the pre-certified sextic field equations and K embeddings, stripped of old unit exponents, known model data, and old quartic equations. The parameters in sieve-parameters.gp are derived solely from v251's independent finite trace sieve. batch.log and cross.log are derived conic/field certificates.

The classical trace-form obstruction and S4 quotient are credited in v250 to Christopher Holden, [Mod 4 Galois representations and elliptic curves](https://doi.org/10.1090/S0002-9939-07-08899-5), and the elliptic (4,4)-split genus-two model to [Bruin–Doerksen](https://arxiv.org/abs/0902.3480). The present contribution is the reproducible direct Hecke-input computation and its tested coverage, not a claim of first discovery of those structures.
