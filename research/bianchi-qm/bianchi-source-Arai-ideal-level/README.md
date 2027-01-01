# Stronger unconditional QM exclusion using the actual level ideal

This revisits the same 12,936 pinned genuine rational parallel-weight-two Bianchi rows in the earlier `bianchi-source-Arai` certificate. It uses the actual ideal generators, rather than just the rational norm of the level. No new elliptic realization is asserted.

For a surface with full division quaternion multiplication defined over K, the monodromy at every finite place is potentially good. Indeed if any toric part were nonzero after semistable reduction, its rational character lattice would admit a faithful unital action of the four-dimensional division algebra B (or its opposite). Such a module has rational dimension a positive multiple of four, impossible for toric rank <=2. Thus the surface achieves good reduction after finite extension. Pick an auxiliary prime p away from the residue characteristic at which B splits, so its Tate module consists of two copies of the cyclotomic-determinant rank-two Morita constituent. Inertia on that constituent has finite image and determinant one. A nontrivial finite image cannot fix a one-dimensional subspace: a finite group representation in characteristic zero is semisimple, and determinant one would make the other one-dimensional constituent trivial too. Therefore any bad prime ideal has conductor exponent >=2 in the rank-two system. This is the already-used necessary criterion in `bianchi-source-Arai/README.md`, here applied to the actual ideal factorization.

In fact for residue characteristic l>=5 the exponent is exactly 2 at a bad place. Over a finite Galois good-reduction extension, inertia acts through actual automorphisms of the special fiber commuting with the specialized full quaternion endomorphisms; its prime-to-residue Tate action is faithful. The characteristic polynomial of each finite-order automorphism is an integer monic polynomial of degree 4, independent of auxiliary prime, and it is a square by the split-Morita decomposition. Thus its monic square root is an integer polynomial of degree 2 (each irreducible factor occurs to even multiplicity). A nontrivial l-power order would contain an element of order l, having cyclotomic minimal polynomial of degree l-1>2. This is impossible, so wild inertia is trivial at l>=5, and the nontrivial rank-two tame conductor is precisely 2. This additional test excludes no further labels in this small-conductor scope.

The crucial improvement is that a level of rational norm divisible by p^2 need not have exponent >=2 at any prime above p: an inert prime ideal can occur just once, or both conjugate split prime ideals can each occur once. Exact factoring finds these missed labels.

| fundamental d_K | rows | old norm-only excluded | actual ideal excluded | extra |
|---:|---:|---:|---:|---:|
| -15 | 560 | 516 | 532 | 16 |
| -20 | 496 | 460 | 484 | 24 |
| -23 | 3540 | 2682 | 3302 | 620 |
| -24 | 376 | 364 | 368 | 4 |
| -31 | 5136 | 4308 | 4962 | 654 |
| -35 | 288 | 272 | 284 | 12 |
| -39 | 944 | 764 | 908 | 144 |
| -40 | 192 | 164 | 176 | 12 |
| -47 | 1188 | 862 | 1138 | 276 |
| -51 | 216 | 196 | 212 | 16 |
| total | 12936 | 10588 | 12366 | 1778 |

Combining the actual-level test with the six previously *unconditional* Arai+Frobenius field cuts yields **12,462 unconditional exclusions**, up from 10,888. The remaining **474** labels (12 over -20, 238 over -23, 174 over -31, 50 over -47) remain excluded by the earlier *ERH-conditional* Arai cuts. The additional 1,574 unconditional conclusions are not new curve constructions. For this finite catalogue, 96.34% now have fully unconditional division-QM exclusion, and the complementary 3.66% still have the same conditional exclusion. No claim of unconditional exclusion for them is made here.

The ten source file Git blob SHAs are pinned in the script. We parse the actual source generator pairs in the specified integral quadratic basis a, where a²−a+(1−d_K)/4=0 for odd d_K and a²−d_K/4=0 otherwise. For each rational prime dividing the norm we calculate the ideal exponents by splitting type and explicit Hensel-lifted roots at split primes, verifying product norms. Independently PARI/GP calculates the HNF of each ideal by summing its generated principal ideals; verifies the exact labelled norm in all 12,936 rows, then factors the ideal. Both methods give the counts above exactly. The schema filters weight 2, rational Hecke field x, base-change/CM codes zero. Source rows and raw AP tables are not republished.

Reproduction from the root with exact pinned inputs in `bianchi-source-Arai/private`:

    python bianchi-source-Arai-ideal-level/scan2.py
    python bianchi-source-Arai-ideal-level/generate-gp.py
    gp -q -f bianchi-source-Arai-ideal-level/audit.gp

The prior Arai cut invokes Arai, arXiv:1411.1162, and the earlier conditional ERH use is unchanged. No new priority for the basic finite-inertia conductor arguments is claimed; the concrete additional unconditional exclusions are the result of this audit.
