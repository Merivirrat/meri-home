# Independent technical audit of v12 / v13
Date: 2026-12-27. This is a fresh mathematical and computational audit by
the assisting research system, with separately written verification
routines. It is not external peer review or a proof of priority.

## Verified independently
- Recomputed all three normalized weighted Igusa–Clebsch invariant triples
  from the sextics using binary transvectants, with a separate resultant
  discriminant. All agree exactly with the published parametrizations.
- Verified rational marked Shimura points and coordinate conventions via
  Cremona–Dembélé–Pacetti–Schembri–Voight (D15), Baba–Granath and Schembri
  (D6), Lin–Yang Example 30 and Tables 6–7 (D14).
- Replaced reliance on the converse of the Mestre conic degeneracy test:
  in the reductions p=71,127,103 respectively, all six branch points are
  distinct and rational. Exhaustive enumeration of the 120 possible
  images of three ordered points shows only the identity preserves the
  branch set. Stable specialization proves no reduced geometric symmetry.
  This directly justifies descent of the marked QM action by centrality
  of the hyperelliptic involution.
- Recomputed all 188 distinct K-prime traces (16+100+72) with independent
  arithmetic. Verified the exceptional local charts at D1731 primes
  above 5 and D932 primes above 3, inert 5, above 11 and above 487.
  Compact-type cluster criterion follows DDMM Thm 10.3(5); proper
  triple clusters, unramified root lift, even ν. Discriminant norm
  factorizations confirm no further primes outside the selected S.
- Recomputed the Faltings–Serre quadratic characters and Livné cubic
  evaluation rows without importing prior arithmetic. Degree-three
  computations use exponentiation in the cubic finite field instead of
  rational norm. The ranks (12,4),231,175 agree exactly.
- Independently enumerated the 48 elements of the deviation group and
  the D8 detection character; checked all elements and the specific
  trace-deviation criterion.
- Simplified the norm-space upper bound: need just real positivity and
  simple cubic primes over 3 and 61 (D183), real positivity and the
  unramified quadratic norm condition at the unique prime over 2 (D1731),
  and real positivity alone (D932). These produce independent ranks
  3,2,1. Rechecked all 15 exact norm lift squareclass identities and ranks,
  and Minkowski/S-class generators. Thus degree-six squareclass dimensions
  12,11,10 are upper and lower bounds.
- D1731: full 4D Hecke-kernel rank independently checked and all 60 exact
  classical coefficients re-evaluated at a different cyclic Manin symbol
  using independent congruence enumeration.
- D183 original Hunter certificate uses the Bianchi newspace dimension-two
  computation and exact classical descent; D1731/D932 original Hunter
  certificates use independent classical parity traces. The cubic search
  completeness bounds were checked mathematically.

## Proof improvements
The argument now derives the full geometric quaternion algebra from
ordinary Frobenius fields and the moduli marking, independently of the
modular projector argument. Even in the 2-ramified QM cases,
the trivial Jac[2] action over the residual kernel field gives
multiplicity residual trace zero because its characteristic polynomial
squares to (X−1)^4. Livné is applied to common finite coefficient
extension, then Clifford and determinant yield descent. The full
L-function identity follows from the classical Galois compatible system
and is independent of the crossed-product projector normalization.

## Remaining stated inputs and exclusions
- Four exact Bianchi labels (two each -1731,-932) use Cremona's Jan7
  2026 rational-list completeness statement, awaiting review; the
  classical representations and numerical comparison do not depend on
  these label identifications. No independent large Bianchi cohomology
  computation is claimed.
- No worldwide priority claim. The 12 Dec 2026 isitsolved.com reports
  iis:2612.01337/01340 explicitly only exclude elliptic curves, while
  earlier examples use the same general Shimura methods on other fields.
  Earlier 61 elliptic examples were not our first discoveries.
- Archive is a research draft with reproducible certificates. It
  still awaits external expert review; do not describe as a published
  theorem or as proof of general Eichler–Shimura.
- D932 independent replay finished: exact full kernel of T3²+1 has
  dimension16, T17²+56 isolates dimension4 by exact full T17;
  all 47 classical coefficients independently re-evaluated at
  cyclic symbol 931 using the complementary congruence formula.
  The fresh Hunter and residual-field replays for all three fields
  produce exactly the same survivor fields and splitting certificates.
