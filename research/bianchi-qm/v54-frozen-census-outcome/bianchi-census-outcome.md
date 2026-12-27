# Consolidated outcome of the frozen v46 genuine catalogue census

This table closes the exact frozen 48-label scope of v46. It does NOT
claim a solution of all generalized Eichler–Shimura cases, all 305
status −1 records, or 48 mathematically unconditional new results.
The scope was extracted from John Cremona's pinned public
missing_curves catalogue (blob a964907680bac2b277128d5a7b50dc37caf551cb).
Of 180 post-exclusion rows, 48 have source metadata bc=cm=0 and were
the genuine target set. The other132 have non-genuine/CM metadata
and are outside this result table. Two D2159 labels were already
constructed in the earlier v03/v04 project and inadvertently retained
in the frozen input as controls; they are counted transparently.

| Frozen target group | Exact labels in group | Project release | Identification method / dependency |
|---|---|---|---|
| D2159 4.2 | b,c (2) | earlier v03/v04; independent control replay | PRIOR PROJECT controls, same j as v03, now strict ordinary Livné rank14; no AHTW or dimension table |
| D915 83.1,83.2 | a,b,c,d at each (8) | v47 | modularity + published **full** GL2 newspace dimension4 at each level + exact distinct 26 signed Hecke rows; not independent homology/dimension recomputation; stored Livné rank11, local augmentation rank12 only |
| D959 levels16,32,64 rational2 | 16.1-a/c,16.5-a/c,32.2-c/d,32.5-c/d,64.1-a/c,64.7-a/c (12) | v48 | strict local-augmented Livné rank14, **depends on AHTW arXiv:2607.11763v1 July2026 p-adic-place LGC preprint**; no Bianchi dimension table |
| D183 61.1 second orbit | d,g (2) | v49 | strict S3 Faltings–Serre norm-kernel rank5; no AHTW or dimension table |
| D183 27.1 | a,b,c,d (4) | v50 | strict S3 Faltings–Serre rank4 both embeddings; no AHTW or dimension table |
| D111 27.1 | a,b,c,d (4) | v51 | strict S3 Faltings–Serre rank3 both embeddings; no AHTW or dimension table |
| D903 21.1 | a,b,c,d,i,j,k,l (8) | v52 | strict S3 Faltings–Serre rank6 both embeddings using all26 stored entries; no AHTW or dimension table |
| D111 507.1 | a,b,e,f (4) | v53 | strict S3 Faltings–Serre rank5 both embeddings; no AHTW or dimension table |
| D959 level32 S3 | 32.2-a/b,32.5-a/b (4) | v54 | strict S3 Faltings–Serre rank4 both embeddings, nontrivial S-class lift; no AHTW or dimension table |

**Counts.** Exactly 48/48 frozen labels now have explicit elliptic
models with exact conductors and all signed source Hecke rows.
Two are prior-project controls. The other46 are new constructions/
identifications *within this project relative to the frozen scope*:
26 have strict conventional Galois comparison without AHTW or Bianchi
dimension computation; 12 use the recent AHTW preprint; 8 depend
on the correctness of the published complete Bianchi newspace dimension
and recorded Hecke eigensystems. The 2 earlier controls also have strict
new independent comparison certificates. Thus 28 strict conventional
certificates including controls, 12 preprint-dependent, 8
published-full-dimension-dependent. The latter is a dependence on
external computation, not a claim that finite trace matching alone
proves equality. "No AHTW or dimension" does not mean a proof
independent of all established mathematical theorems; those cases
use published prime-to-ℓ local-global compatibility, arithmetic
class field and Faltings–Serre machinery.

The exact union audit in bianchi-census-outcome.py verifies the nine
source manifests reproduce the frozen set without duplicates, missing
or extra labels; 48/48 agree. Its canonical sorted label-set SHA256 is
a227270a840e2afe0009fb02f3de55cc87e106179e39efaf25e6f0a79303df6a.
All 48 are disjoint from the 71 status 0 labels in the earlier
priority-audit source list. That is a precise catalogue-scope
disjointness assertion, not proof of worldwide priority; the two
v03 controls show why that distinction matters. Publishable
bianchi-census-outcome.json contains per-label metadata and
comparison dependency, not source trace arrays.

## What changed in the constructive algorithm

The result is more than a list of equations. The exact target
arithmetic successively reduced the searches:

1. **Residual classification.** Certified class-group and ray class
   character enumeration splits the frozen set into unique S3
   residual field or rational-2-torsion necessary branch.
2. **Rational-2 branch.** S-unit invariant η=z−4 and explicit
   dyadic root valuations reduce two-variable searches to one
   valuation parameter at good ordinary dyadic places.
3. **Relative index form branch.** For S3 fields, γ lies in
   the relative two-dimensional linear span of 1,α. Good ordinary,
   supersingular, multiplicative, additive odd-prime constraints
   and nonmaximal index corrections at good primes radically
   simplify the unit exponent search lattice. Complete-split
   ordinary placement alternatives are all enumerated.
4. **Global CRT integral chart normalization.** Exact local
   minimal transformations patched by ideal CRT produce small
   equations even when no global minimal model exists.
5. **Strict comparison.** Exact norm-square kernel and degree-two
   Frobenius tests certify the S3 cases; the nontrivial S-class
   C4 lift in D959 is explicitly handled, not discarded. For
   rational-2 D959, AHTW local behavior yields trace equality on
   an entire dyadic decomposition group, and its exact Kummer
   image supplies the missing noncubic vector in Livné comparison.

Discovery scans were bounded modular searches, not proofs of
exhaustive enumeration of all elliptic curves. The resulting
particular models and strict comparison certificates, with the
stated external dependencies, are exact. The remaining reverse
generalized Eichler–Shimura problem is far broader; this table
closes a selected finite genuine target census, not a universal
existence theorem.


To replay the coverage audit from a checkout of this branch, run `python3 bianchi-census-outcome.py` in this directory. It reads the pinned metadata manifests in sibling release folders; no upstream raw trace arrays are needed.
