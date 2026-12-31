# v251 — Multi-label source-only inversion of residual cubic fields

## Result

The single-target inversion of v249 is now independently repeated on all 33 representative labels of the residual-S3 cohort in v219 (not 33 distinct fields, and not the entire Bianchi catalogue). **All 33 representative targets were reconstructed**, yielding 36 elliptic models: 29 targets in the initial integer projective box of radius 256, the four remaining targets in the box of radius 2048. There were no additional matches at radius 512 for those four. Three targets produced two models. Every one of the 36 models has the exact target conductor ideal and all 100 stored coefficients. Explicit algebraic isogeny identities (or isomorphisms) to the independently certified v219 models prove strict global correspondence. There are 30 degree-one, two degree-three, three degree-five and one degree-seven comparison maps. No newly certified catalogue label is claimed; this is a new independent route and scalability test.

The only inputs in the inverse phase are a monic embedded cubic from the previously established source-only residual-field certificate, the label, and pinned Hecke coefficients. In particular no elliptic equation, j-invariant, old unit exponent, or known curve was used for selection. The known models are opened only in the final global comparison.

## Algorithm

For each cubic f of the residual three-division-point field, use the family

    E_t : Y² = Norm_(T/K)(X−(α−t)²),  t=(u+v a)/w, a²−a+8=0,

and the point at infinity Y²=f(X). This is the complete residual-field family up to twist, by completion of the square of an arbitrary cubic generator (proof in v249).

For each of 48 split degree-one good source places per target, form the exact allowed projective t residues by comparing squared local traces. Reject an integral t with singular specialized polynomial whenever the original cubic is étale: the collision forces potentially multiplicative reduction and cannot become good by a twist. If the projective numerator and denominator both vanish locally the filter is skipped, not used to reject a candidate. Nonintegral t reduces to the infinity chart. Two split rational primes (both embeddings) with the sparsest allowed tables are joined by CRT, then remaining filters are applied by increasing density. All candidate triples are primitive and w>0; check infinity separately. This is a finite bounded search, not an assertion that all possible t were found.

For each surviving t, translate the monic cubic to short Weierstrass form. Let S contain all primes above 2,31, primes in the candidate discriminant numerator/denominator and the target norm. The class group of Q(a) is certified C3. Consequently the squareclasses of S-units, with torsion -1, span all quadratic twists unramified outside S. At nonzero trace primes outside S the ratio of candidate to target traces gives one exact F2 linear equation for the twist class. Solve the affine system, enumerate its kernel, and retain only curves matching the target conductor norm and all 100 source local coefficients. The exact conductor ideal is subsequently compared to the previous certified model.

Finally use PARI's isogeny routine on the recovered model. For every successful map (F(X)/H(X)², Y G(X)/H(X)³) verify as a polynomial identity over K

    (X³+A X+B) G² = F³ + A' F H⁴ + B' H⁶.

Degree checks ensure a nonconstant map sending infinity to infinity. An exact K-scaling compares the target short Weierstrass equation to the previously proved curve. This proves the global correspondence independently of finite trace agreement.

## Reproduction and source provenance

The source is JohnCremona/bianchi-data pinned commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, newforms.31.1-5120, Git blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e. Obtain the file from its immutable upstream source. Complete source coefficient rows are not copied here. The 33 embedded residual cubics in field-data.json are the cubic factors of the certified absolute sextics from v219 selected by their stored K embedding.

Use PARI/GP 2.17, NumPy, Python 3 and a C++17 compiler. Place the independently certified v219 models file as known-models.gp in this directory (the final check requires its labels, models and conductor ideals). Then run:

    GP=gp bash run-search.sh /path/to/newforms.31.1-5120
    python audit-allowed.py

The replay first generates local trace tables from the pinned input; no known curve enters that step. The independent Newton-sum implementation audited all 1,584 residue tables, including their infinity class and all omitted singular residues. search-results.tsv records the tested CRT survivors and exact parameters. twist-inverse.log and recovered.gp list derived models (not transcribed upstream coefficient rows). verify-maps.log contains 36 verified exact polynomial maps and coordinate scalings. The source hash, complete-scope strict counts, and prior global comparison for these labels are recorded in the preceding v219/v212–v216 scope artifacts. Intermediate candidates.gp and allowed tables are generated locally and are not distributed as copied datasets.

The work does not establish the general Eichler–Shimura conjecture or guarantee a solution for untested residual fields or arbitrary conductors. It gives an independently reproducible positive result for every representative in this fixed scope.
