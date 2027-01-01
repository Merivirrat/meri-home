# Exact projective conjugation-mismatch audit of the entire pinned source catalogue

The finite effective descent criterion in the companion note turns
a single good split rational prime q with unequal squared Hecke
traces at the two places into a rigorous obstruction to twisted
base change. Indeed, a finite character twist of cyclic base
change with trivial central character has equal squared traces
at all such pairs. Under the strong irreducibility and dense
projective hypotheses in the companion note, the same mismatch
also excludes potential scalar-twisted rank-two descent from any
totally real field, even after arbitrary finite extension.

We evaluated all the 232,483 rational non-CM-coded rows in the
763 pinned bianchi-data files (pinned commit
73d00de01edf963b8ed144f0ac8a9f9460155a96). Every Git blob is
verified, every stored good split pair examined. Results:

| original base-change code | strict unequal squared trace pair | no stored mismatch |
|---|---:|---:|
| bc=0 (nominal genuine) | 215166 | 0 |
| bc!=0 | 0 | 17317 |

Every one of the 215,166 original genuine-coded rows has an
exact strict negative witness; all first witnesses begin by
stored coefficient position 26 (one-based), ending by 27.
The 17,317 other rows have no such witness in the stored data;
this is **not** a proof of their twisted-base-change occurrence
from the finite traces. This is independent revalidation of
the catalogue's genuine classification, not new genuine forms
or a discovery of additional labels. CM-coded rows are omitted;
the strong monodromy condition for the potential descent
obstruction is a separate theoretical assumption as stated.

The main Python scan orders prime norms using Kronecker symbols
and exact comparisons of integer squares. Independent arithmetic
enumerates prime ideals over each field in GP (with actual HNF
tie order) and reads the original catalogue with a separately
implemented Python paired-prime loop. Both exactly agree on
all counts, all first-witness index distributions and the full
digest of (label, rational prime, signed traces, position)
for every one of the 215,166 strict witnesses. The digest and
distribution are recorded without republishing the raw source
Hecke arrays.

Replay from the common parent workspace with the pinned public
checkout at /tmp/bianchi-source-pinned-v445 and the v447 data
directories. Use this directory name bianchi-projective-squared-catalogue.

    python bianchi-projective-squared-catalogue/scan.py
    python bianchi-projective-squared-catalogue/prepare.py
    gp -q -s 200M bianchi-projective-squared-catalogue/order.gp > /tmp/v452-squared-order.log
    python bianchi-projective-squared-catalogue/audit.py

All 519 fields in the complete file manifest are considered
(including fields with only CM-coded rows); we count the 501
fields having non-CM rational data in the comparison.
