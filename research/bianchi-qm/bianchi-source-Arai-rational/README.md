# A single rational-prime gcd test on 20,045 rational non-CM Bianchi source rows

This is the computational certificate accompanying `bianchi-source-qm-rational-prime-gcd/README.md`. It replaces the field-dependent multi-case Arai bound by a uniform source-specific bound using only actual Hecke traces and the rational principal ideal relation of the canonical isogeny character. No class-number computation, local exponent classification or ERH is needed for this test.

For a hypothetical full division-QM realization, let p be any ramified coefficient prime of its quaternion algebra. For every rational q unequal to p, Arai's principal ideal identity gives ρ_p^12((q))=q^12 mod p (in degree two). The reduced trace congruence and cyclotomic norm then imply:
- q split, both good: p divides T_12(a_v,q)−T_12(a_vbar,q); p cannot equal q since D splits K.
- q inert, good: p divides q·(T_12(a_v,q²)−2q^12).
- q ramified, good: p divides q·(T_24(a_v,q)−2q^12).

Multiplication by q in the last two cases safely leaves p=q as a possibility. The unified gcd g of these exact integers therefore contains every possible quaternion ramification prime, whenever g≠0. For every prime divisor r of g, keep it only if nonsplit in K, and exclude it when a good place of residue characteristic not r has a nonzero square trace discriminant in Q_r. If fewer than two primes remain, the division-QM branch is impossible. This is an application of Arai, arXiv:1409.3317, Prop. 2.1, Cor. 2.3, Prop. 2.4 and §3, not a priority claim for the character identities. The companion note proves the arithmetic congruences and a termination criterion under full non-dihedral projective monodromy.

## Results

The scope is the pinned John Cremona bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, fourteen specific row files. We retain weight 2, rational eigenfield x, CM code 0; both genuine and non-genuine rows are allowed, and the source's base-change code is preserved. Four class-number-one fields are added to the original ten-field scope. The files and Git blob hashes are in the prior ideal-level script and in `bianchi-source-Arai-class1/sieve.py`.

| d_K | genuine rows | other non-CM rational rows | full-QM excluded | survives |
|---:|---:|---:|---:|---:|
| -15 | 560 |124|684|0|
| -20 |496|150|646|0|
| -23 |3540|195|3735|0|
| -24 |376|128|504|0|
| -31 |5136|250|5386|0|
| -35 |288|138|426|0|
| -39 |944|230|1174|0|
| -40 |192|132|324|0|
| -47 |1188|97|1285|0|
| -51 |216|84|300|0|
| -19 |3640|332|3970|2|
| -43 |810|247|1022|35|
| -67 |304|142|446|0|
| -163 |44|62|106|0|
| total |17,734|2,311|20,008|37|

Exactly **19,988** of the 20,045 rows are excluded by the rational-prime gcd plus local-square tests alone, including all 17,732 genuine exclusions; the remaining 20 excluded rows have g=0 in the finite stored data, but fail the independent unconditional ideal-level conductor test from v440. The other 37 rows have exactly one allowed division-quaternion discriminant. All match earlier explicit strict global comparison certificates:

- D19: exactly labels `1849.1-a`, `1849.3-a`; g=864, remaining ramified primes {2,3}, hence D=6. Both were constructed with full division QM6 and strict Livné comparison in [v36](../v36-genuine-D19-QM6-inverse/README.md).
- D43: 35 non-genuine rows, 27 with remaining {2,3}, g=60480, and 8 with {2,5}, g=6720. They agree label by label and discriminant by discriminant with the 35 explicit globally certified models in [v81](../v81-D43-35-equivariant-QM/README.md) and its twists.json. Their source missing-curves catalogue labels are unchanged.

Thus all 37 candidates have strict geometric division-QM certificates (the 35 D43 automorphic forms are non-genuine, whereas the two D19 forms are genuine; this wording distinguishes the division endomorphism algebra from the base-change flag). No new curves are claimed here. The other 20,008 are rigorously excluded from the full division-QM branch, **not** all proved to have elliptic realizations. Under the generalized Eichler–Shimura alternative they must lie on the elliptic branch. The universal conjecture remains unproved. The scope is not the whole Bianchi database.

The companion `bianchi-source-Arai-pair` is an even shorter independent route for genuine rows using only split rational q. It excludes 17,732 of 17,734 genuine rows with no zero gcd, and the same two already-realized QM6 controls survive. The companion `bianchi-source-Arai-class1` implements the prior three-exponent source-specific method on four class-number-one fields; both methods independently give the same 4,796 genuine exclusions and two D19 surfaces.

## Reproduce

The Python verifier uses exact Lucas recurrences and the prior integral quadratic ideal generator parser. The independent GP verifier checks all input ideal norms from exact HNF, factors the level independently, builds the norm ordered prime list from ideal prime decomposition, computes T_i using exact quadratic algebra powers rather than the Lucas recurrence, and uses finite-field square testing. All fourteen field counts, gcd maxima and residual labels/discriminants agree. For known v81 models, the 35 exact labelled discriminants were also checked against the stored twists.json. Raw upstream source files are not republished.

    python bianchi-source-Arai-rational/sieve.py
    python bianchi-source-Arai-rational/generate-gp.py
    gp -q -f -s 700M bianchi-source-Arai-rational/audit.gp

The input files are read from bianchi-source-Arai/private and bianchi-source-Arai-class1/private. There is no external search bound on the quaternion primes when a nonzero integer certificate was obtained, nor any use of a conditional GRH/ERH theorem.
