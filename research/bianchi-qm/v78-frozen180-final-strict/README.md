# Final strict-proof coverage of the exact frozen 180-label experiment

The v73 snapshot matched all 21 component construction manifests exactly
to the retained v46 input (every metadata field, including source Git blob
SHA, row index and trace-vector digest). It distinguished 160 strict
comparisons, 4 candidate-only labels, 8 comparisons relying on a
published complete dimension computation, and 8 relying on the
July 2026 AHTW p-adic-place compatibility preprint.

The three subsequent exact independent raw-edge/projected Hecke
certificates remove every one of those 20 limitations:

| Supplement | Frozen labels | Prior status | New status |
|---|---:|---|---|
| v74 D952 level81 | 4 | candidate only | strict exact global comparison |
| v76 D915 level83 | 8 | published complete newspace dimension | strict exact global comparison |
| v77 D959 levels32,64 | 8 | AHTW-dependent local augmentation | strict exact global comparison |

These are proof upgrades of existing explicit equations, not additional
labels or new geometric models. The method isolates the actual
characteristic-zero principal eigenspace by an upper bound from its
saturated integral dual-generator lattice and exact modular raw/outer
ranks. The actual candidates are modular and match each labelled target
in full after the verified nonzero genus-span test (the class-character
twist ambiguity). See the separate supplements for actual arithmetic,
source restoration, signed Hecke correspondences and rank verifiers.
Finite stored trace equality by itself is never used as a global proof.

The final exact proof-status accounting is:

| Frozen source metadata branch | Strict global comparisons | Geometry |
|---|---:|---|
| bc=cm=0 (genuine branch) | 48 | elliptic curves |
| abs(bc)=1, cm=0 | 78 | rational-origin elliptic curves, actual quadratic twists |
| cm nonzero | 20 | CM elliptic curves |
| abs(bc)>1, cm=0 | 34 | explicit full non-CM QM Jacobians |
| **Total** | **180** | **146 elliptic, 34 QM** |

All 180 have strict comparison at the stated level of mathematical
proof and reproducible computational certificates. "Strict" specifically
excludes the v73 candidate-only status, reliance on the published
complete Bianchi dimension table and dependence on the July 2026 AHTW
local augmentation. It does not mean every external theorem has been
reproved here, and it does not claim peer-reviewed publication of the
project. Two of the 180 are earlier project controls
(2.0.2159.1-4.2-b,c, already present in v03/v04); the stricter independent
comparisons were added later. Thus 178 other labels are within this
project's frozen construction scope, not a claim of worldwide priority.

## Exact scope, not the full conjecture

The retained label set is unchanged from v46/v73, with canonical
SHA256

    1e756972daf115bae3b78b41d972155ca687f90c80f96cf809e5e44b1aad093d

The upstream pinned catalogue lists 305 explicitly identified
status−1 records (304 in its machine-readable list plus the
separately listed D43 961.3-a in prose, matching the 305 summary
count); 125 were excluded in the frozen experiment. Their original
per-label exclusion reasons remain in frozen-exclusions.json:
40 catalogue Euclidean, 35 D43 listed as twisted base change,
48 earlier-field/level or non-genuine scope exclusions, and
2 D19 v36. The 71 different status0 entries of the separate
priority audit remain outside this 180-label set. This audit
does not certify every excluded or separate-status case and
does not infer worldwide-first priority. In particular it is
not a universal solution of generalized Eichler–Shimura.

## Reproduction of the final ledger

Run python3 audit-final.py. It checks every baseline metadata
field against the frozen manifest, checks the v73 baseline
status counts, verifies the three disjoint supplement manifests
are exactly the previously non-strict labels, upgrades those
labels and no others, verifies the final branch totals and two
earlier controls, and writes final-outcomes.json. The exact
scope/exclusion accounting is unchanged. No upstream bulk
trace arrays are distributed or needed for this scope audit.
Each of the mathematical component releases includes its own
pinned source restoration and computational replay.

## Independent ledger check

The v73 outcome ledger, frozen source manifest and exclusion file, and
v74/v76 upgrade manifests were separately retrieved from the published
branch and matched the local metadata exactly. The final D959 source
manifest was checked against the independently restored source and the
final component release. The ledger was re-executed and its regenerated
final-outcomes.json matched the original SHA256. The final counts are by
label/actual eigensystem, not by potential geometric isomorphism classes.
