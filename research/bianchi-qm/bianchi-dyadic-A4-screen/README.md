# Broad local pruning of elliptic inverse orientations on 332 genuine Bianchi controls

The local normalizer theorem in bianchi-local-orientation-pruning gives
a simple arithmetic way to discard the antisymplectic branch of a modular
inverse problem. Here we apply it to the **entire** previously globally
certified scopes over K=Q(sqrt(-31)) and Q(sqrt(-59)): 232 and 100 Bianchi
labels respectively. These are 332 labelled K-isogeny-class representatives,
not 332 unrelated discoveries (some are conjugates, twists or related
curves). This is a local computation about their congruence moduli;
the geometric occurrence of these particular models was already certified.
It is neither a new global generalized Eichler--Shimura proof nor a
claim that the classical local symplecticity criterion is new.

## Exact certificate

Use E's monic 3-division x-polynomial f, of degree four, and the usual
pair-partition cubic resolvent R. At residue characteristic 2 the inertia
action on the four lines is in PSL2(F3)=A4. In a separable étale field
factor, its relative ramification index is precisely the inertia orbit
length of an embedding. A relative e=4 factor therefore means the
projective inertia is V4 or A4. The corresponding cubic has e=3 precisely
in the A4 case; for V4 the cubic quotient action is unramified. By the
local theorem, for p≥5, p≠2 and (2/p)=+1 an actual elliptic congruence
must have square multiplier. This includes p=7. Once the reference
elliptic curve itself is known, the antisymplectic X(p) branch has
no local points at this place, including cusps. For potential good
reduction the prime-to-2 finite inertia action is faithful modulo
each odd coefficient prime by torsion-freeness, and the kernel is
coefficient-independent by the good-reduction field. The general
proof and its classical links are in the companion orientation note.

The screen computes exact absolute field equations of each irreducible
relative factor, then exact maximum-order prime decompositions in GP/PARI,
retaining the embedding of the quadratic base. It independently checks
relative local degree partitions and divides absolute e,f by those of
the base. A second implementation using rnfidealprimedec on the actual
relative quartic gives identical e=4 sets at every place. A separate
polynomial identity R(t+b/3)=t³+Δ(E)/27 with b the quadratic coefficient
of the monic quartic proves the cubic tame ramification test via
v(Δ) modulo3. This identity and valuation criterion were independently
checked on every curve and reproduce every A4 result. The source inputs
are ordinary elliptic models, not approximate traces, and exact HNF
conductors, all 332 labels and the 40 manually transcribed earlier
j-invariants are checked in the replay. The earlier globally certified
Galois matches remain as prerequisites, not silently reproved here.

## Results at dyadic places

| Quadratic field | Scope | A4 labels / places | V4 labels / places | labels with either |
|---|---:|---:|---:|---:|
| D=31 |232|104 / 120|34 / 42|126|
| D=59 |100|2 / 2|12 / 12|14|
| Total |332|106 / 122|46 / 54|140|

Twelve D31 labels have different positive types at their two dyadic
places, so the union is 140, not 152. For these 140 labels (42.17% of
this particular certified scope) the antisymplectic branch is impossible
for every p satisfying the indicated Legendre symbol. No exclusion by
this detector is made for the remaining labels. The separately known
Gaussian control is a positive A4 check (relative e4 and e3 despite
absolute e2 base) reproducing the v434 local obstruction.

At residue characteristic 3 an analogous local binary-dihedral criterion
in the companion note applies for p≥5 with (3/p)=1. The projective
2-division cubic (separable, unramified determinant) has inertia S3 if
relative e=3 and odd valuation of its discriminant, because the 3-cycle
and the ramified quadratic sign account for the two required subgroups.
The projective kernel of reduction from the 2-adic finite group is
at most the scalar -1: 1+4M₂(Z₂) is torsion-free, and any finite
determinant-one element congruent to I mod2 has order dividing2.
Potentially multiplicative reduction is excluded by inertia size.
Our exact cubic scan yields no D31 positives and precisely D59 labels
1107.2-a and 1107.7-a at their respective conjugate places over3.
They are disjoint from the 140 dyadic positives. Thus for p with both
(2/p)=(3/p)=1 the two tests prune 142 of the 332 labels; for p=7 the
dyadic count alone is 140, not 142. Further local orientation criteria
may apply elsewhere, not assessed here. The full reproducible
orientation-sieve.tsv records base residue labels of each certified
place (use a≡0 or1 for the split base, 0 for the unique place).

## Reproduction and source provenance

Run `GP=/path/to/gp bash bianchi-dyadic-A4-screen/run.sh` at the common
research root. Source tables scope31.tsv and scope59.tsv, the original
models.gp lines in v213,v214,v216,v217,v219, and the two complete source
files v217-full.gp/v219-full.gp are copies from the previous public
research directories at commit aa3f80d4c78d2ccf728b9d67dc93b471b2087b6b
on bianchi-research. The exact path mapping is:

* v213-D31-complete-94-level5120-realizations/models.gp
* v214-D31-eighteen-further-realizations/models.gp
* v216-D31-fifty-norm5040-realizations/models.gp
* v217-D59-complete-100-genuine-and-S3-Shapiro/models.gp and complete-scope.tsv
* v219-D31-complete-232-genuine/models.gp and complete-scope.tsv

The remaining D59 models are explicitly transcribed from the README
tables of v209-D59-four-new-scope-elliptic-realizations,
v210-D59-complete-level1024-and-S3-span-test,
v211-D59-ten-rational2-realizations, v212-D59-ten-realizations-Steinberg-lift-Livne,
and v215-D59-eight-HCF-exterior-and-unit-strips. Their j values are
rechecked against the earlier tables and verify-models.log files.
No external or unpinned model input contributes to the scan.

The detector can also work when only a source projective residual
field is available: identify its inertia subgroup, then calibrate
the unique possible orientation by an actual local elliptic witness.
The test by itself proves neither existence of the local witness
nor global geometric realization. It is a useful exact reduction
in the inverse algorithm, especially before constructing high-genus
modular twists.
