# Consolidated exact audit: all 180 retained v46 labels

This release-wide audit matches prior construction manifests against the
**frozen post-exclusion v46 input**, not the entire LMFDB Bianchi census,
not every line of upstream missing_curves.txt, and not the general
Eichler–Shimura conjecture. It also does not independently re-prove
each mathematical comparison; their reproducible proofs remain in
the cited component releases.

The frozen 180 labels were selected from the 305 explicitly listed
status −1 catalogue records (pinned missing_curves.txt Git blob
a964907680bac2b277128d5a7b50dc37caf551cb) after the 125 stated
exclusions. The catalogue summary reports 305, but its machine-readable fake-curve
list contains 304 distinct labels. The one additional label
`2.0.43.1-961.3-a` occurs explicitly in its earlier D43 prose list;
v46 included it among the 125 exclusions. The retained 180 are unchanged. The separate 71 status 0
priority-audit labels are **not** included in these 180.
All 180 retained labels have explicit constructed geometric equations
with exact arithmetic verification of all stored good signed Hecke
traces and the conductor data in their respective replays, with the
precise global-identification status below.

| Frozen metadata branch | Labels | Strict exact comparison | AHTW preprint-dependent | Published full-dimension dependence | Candidate only |
|---|---:|---:|---:|---:|---:|
| bc=cm=0 (catalogue genuine) | 48 | 32 | 8 | 8 | 0 |
| abs(bc)=1, cm=0 (rational-source) | 78 | 74 | 0 | 0 | 4 |
| cm nonzero | 20 | 20 | 0 | 0 | 0 |
| abs(bc)>1, cm=0 (coefficient-field QM) | 34 | 34 | 0 | 0 | 0 |
| **Total** | **180** | **160** | **8** | **8** | **4** |

"Strict" means exact global comparison by ordinary Faltings–Serre,
Livné, independent integral principal-Hecke rank comparison or the
proved CM self-twist route, without relying on a published dimension
table or the July 2026 AHTW local-at-coefficient-prime preprint.
As usual it relies on the stated mathematical theorems and exact
computations in the cited component release, not merely a finite
trace match. The two D2159 controls from v03/v04 are included among
the 160; the strict comparison is independently documented in v54.
Thus only 158 strict labels are not these prior-project controls.
No claim of worldwide priority is inferred from this distinction.

In the 48 genuine metadata branch:

- v47 gives 8 D915 labels (83.1 and 83.2) with explicit modular
  elliptic models, exact conductor and signed traces, using published
  complete newspace dimension. These are not claimed as independently
  generated full-homology or conventional Faltings–Serre certificates.
- v48 initially used the AHTW arXiv:2607.11763v1 preprint on all 12
  rational-2 D959 labels; v60 removed this reliance for the four
  level16 labels by independent two-prime principal rank comparison.
  Eight level32/64 labels still use AHTW in the local augmentation.
- v49–v54, together with the earlier two D2159 controls and the
  v60 supplement, give all other 32 strict conventional
  comparisons. The field/level groups and exact methods are in
  outcomes.json, emitted by the audit.
- The 48 count concerns source metadata classification and our
  scoped proof set, not a theorem that every possible form in an
  unrelated database is genuine. The component proofs check the
  geometric non-base-change witnesses individually.

In the 78 rational-source metadata branch, v55 independently handles
4 high-conductor labels by residual cubic descent. v59 provides 74
additional exact rational-origin quadratic-twist models; among these
26 S3, 4 ordinary Livné and 40 independent principal comparisons
are strict. Four D952 level81 labels have exact modular elliptic models
and all stored signed rows but **global labelled comparison remains
incomplete**; these are the only candidate-only entries in this table.

The 20 CM labels of v57 are all strict, with the actual CM structure
proved rather than inferred from metadata. The 34 non-CM
coefficient-field labels of v60–v68 and v72 are all strictly realized
by explicit full-QM genus-two Jacobians, with discriminants
6,10,14,26,15,38 as appropriate. The metadata bc value is not itself
a proof of which quaternion algebra occurs; cf. v62, where metadata
−5 leads to actual QM discriminant10.

## Exact 125 exclusions from the frozen experiment

The original per-label exclusion reasons are reproduced in
frozen-exclusions.json and grouped in exclusion-scope.json:

| Recorded reason for exclusion from v46 | Count |
|---|---:|
| Catalogue Euclidean cases, previously studied | 40 |
| Catalogue states all 35 twisted base change (D43) | 35 |
| Earlier field/level handled in v34–v45 or non-genuine; consult the release label mapping | 48 |
| v36 genuine QM6 model (D19) | 2 |
| Total | 125 |

These reasons delimit the input only. In particular the catalogue
assertions about Euclidean / twisted-base-change cases and the broad
earlier-field/level exclusion wording are not substitutes for a
per-label independent mathematical certificate. We make no claim in
this audit that every one of those 125 records is solved. The two
D2159 controls were inadvertently retained rather than excluded and
are counted transparently.

## Reproduction

Run `python3 audit.py` in this directory.
The script compares every field of every component source manifest to
the corresponding frozen manifest row (including exact Git blob SHA,
source path and line, ideal metadata, Hecke-vector length and digest),
checks that the 21 component manifests form a disjoint union of
exactly the 180 retained labels, confirms the classification and status
counts, and writes outcomes.json and exclusion-scope.json.

The canonical sorted-label SHA256 of the retained set is
`1e756972daf115bae3b78b41d972155ca687f90c80f96cf809e5e44b1aad093d`.
The exclusion set hash is
`9adf919b47d684cae7825593c853f05800bb36e958e4011e08b1b9304ac97c86`.
The audit does not need raw Hecke arrays or bulk upstream data and
does not redistribute those arrays. Each component manifest points
to the original publicly retrievable SHA-pinned source rows, restored
by its own component code. The original v46 source restoration was independently verified previously.
For this consolidated audit, a separate retrieval of the pinned
missing_curves.txt blob verified its Git SHA-1, the 304+1 status −1
list discrepancy and the exact 71 status 0 set. All 24 prior published
source-manifest/status/exclusion files were independently read back
from the branch and matched the copied metadata. Manifest equality is a scope and
provenance check, not a mathematical proof of every comparison.

The audit proves no universal generalized Eichler–Shimura existence
result. It accounts for the full precisely frozen 180-label experiment,
with exactly 20 non-strict-dependency/candidate entries distinguished
rather than hidden; 176 labels have global comparisons at their stated
dependency level, of which 160 are strict as defined above.
