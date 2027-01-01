# Exact higher-depth orientation screening: 332 genuine Bianchi labels

The theorem in README.md reduces sufficiently deep ordinary good local
orientation to the squareclass of the Frobenius discriminant and the
prime factors of its quadratic-order conductor. A close primary
reference for the first torsion level and the isogeny converse is
Nuno Freitas and Diana Mocanu, *Local points on twists of X(p) with
applications*, arXiv:2509.04294, Theorem 5.3 and Proposition 5.6,
<https://arxiv.org/abs/2509.04294>. In particular their first-level
criterion over Q_l also involves the nontrivial mod-p Jordan condition
and appropriate Hasse and cusp exclusions. The present higher-depth
interpolation argument uses the stronger congruence to lift the
intertwiner modulo p to an actual finite-field isogeny, and explicitly
allows p dividing the Frobenius order conductor. We do not claim
priority for the underlying first-level orientation criteria, isogeny
converse, Tate theorem, or their arithmetic ingredients.

For p=7 the condition becomes D=t²−4q=−7 f² with each prime divisor
of f other than 7 a quadratic residue mod7. For such a good ordinary
prime, take the smallest integer n>v7(D) with 7^(2n)>16q. This is a
fully sufficient exact depth condition for anti orientation to be
impossible (not always the minimal possible depth, because more refined
trace or local tests can work at lower depths). We retain the smallest
certified n over all tested places. The direct finite-field checks use
the entire previous certified D31/D59 label scopes, including
conjugate and twist-related labels, not distinct unrelated constructions.

scan.gp considers every rational prime up to 1500 except 7 and all
its places above the relevant quadratic base, on all previously
unpruned labels. For each good place, compute t by exact ellap.
Reject nonordinary reduction (t divisible by the residue prime),
nonmatching squareclass, or a Frobenius conductor with a forbidden
prime divisor. For the previously certified 198 mod7-pruned labels
we retain the already proved witness without repeating the tests.
Under a deeper congruence the first-layer pruning remains valid.

Exact outcome, cumulative counts:

| Full level | D31 (232 labels) | D59 (100 labels) | total (332 labels) |
| --- | ---: | ---: | ---: |
| 7 | 172 | 26 | 198 |
| 49 | 184 | 72 | 256 |
| 343 | 190 | 86 | 276 |
| 2401 | 198 | 90 | 288 |
| 16807 | 198 | 90 | 288 |

The two groups have 20,994 and 25,532 eligible good-place trace
tests, respectively, ignoring the labels already eliminated at
depth one. Their positive observations are 46 and 190. These
are counts of places with witnesses, not unique labels or new
elliptic curves. The resulting smallest certified depth witnesses
for the 90 newly pruned labels are recorded in scan-data.gp;
independent verification enumerates finite-field x-coordinates in
a local integral good model, counts y-solutions by quadratic
symbols (or explicitly in char2), recomputes the trace, and verifies
each arithmetic and depth inequality exactly. All selected witness
norms are ≤1373. Twelve of the new witnesses have 7|f, an example
where the deeper n>v7(D) requirement matters. The 44 outstanding
labels are not proved to have antisymplectic local or global points;
no certificate from this bounded scan suffices for them.

For comparison, before broadening to primes ≤1500, a separate scan
over primes ≤113, using only f supported on square-residue primes
and prime-to-seven f, gave 250 cumulative pruned labels at level49,
and no further label at level343. The stronger depth screen above
improves this and makes no claim of exhaustive search over all primes.

The underlying occurrence of these source models was established
previously. Deleting a local orientation before attempting high-genus
point searches reduces an inverse search space; no new characteristic-
zero elliptic realization is inferred from finite congruence data.

Replay in common root:
  GP=/path/to/gp bash bianchi-local-orientation-deep/run.sh
using scope-models.gp and earlier positive records from v435/v436.
