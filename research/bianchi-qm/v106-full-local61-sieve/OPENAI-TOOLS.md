# Relevance audit: arithmetic tool literature, 30 December 2026

We inspected the actual December 25 Synthetic Arithmetic Cohomology
III–IV manuscripts, the December 11 arithmetic tensor and period
monodromy manuscripts, and OpenAI's height argument in its September
24 Hilbert tenth preprint. The published classical comparison
literature is especially relevant to the present inverse task.
These OpenAI manuscripts are research preprints, not assumed
established; no new unconditional claim in v104–v106 relies on them.

- [Synthetic arithmetic cohomology IV](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026):
  the geometric and center results compare a given abelian variety's
  L-function leading term with period/regulator/Selmer/Tamagawa data.
  The hypotheses begin with an actual abelian variety A/K; this is
  not an inverse construction of one from a Bianchi eigensystem,
  and yields no bound for unknown six-line parameters.
  [Volume comparison III](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026)
  further assumes geometric isogeny, equal rank and given comparison
  maps. The required occurrence/isogeny is precisely missing for
  unknown Bianchi forms. The practical takeaway for known parameter
  elliptic curves was the finite-level Selmer plateau approach
  applied with classical descent in v100.

- [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)
  and the [monodromy and algebraic relations manuscript](https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026)
  concern adelic tensor measurement, compatible period presentations,
  and polynomial relations on monodromy orbits. In particular a
  lower bound on transcendence degree or a condition on the
  vanishing of relations does not supply an upper height bound
  for an unknown algebraic inverse period point. The potential
  motivic comparisons considered in v82/v84 remain reductions,
  not the construction itself.

- The useful **method** is in the [height section of the September
  24 Hilbert tenth preprint](https://github.com/openai/math/blob/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-September-24-2026/build/sections/04-height.tex),
  lemma labeled hei:base-height. A nonconstant theta-null map of a
  fixed curve family and the published [Pazuki comparison of theta
  and Faltings heights](https://www.numdam.org/articles/10.24033/bsmf.2623/)
  yield a bound for the base height when the associated polarized
  abelian variety's Faltings height is bounded. This does not
  require the preprint's claimed final undecidability argument.

**Candidate adaptation, not completed:** the six-line period domain
is of unitary type I(2,2), with [Matsumoto–Terasoma Thomae](https://arxiv.org/abs/1001.4865)
recovering balanced bracket products from theta constants.
On the rank-four quaternionic subdomain one expects the theta
fourfold's weight-one rational spin Hodge structure to split into
the two quaternionic weight-one structures of A and A^c.
A concrete integral Gaussian spin lattice and a bounded-index
isogeny to the known product A×A^c would bound its Faltings height.
The fixed theta-invariant relations, together with the height
comparison, could then bound ordered projective line parameters
and turn v104's terminating enumeration into a *bounded* one.

The missing work is substantial: identify the explicit rational
spin intertwiner with the Matsumoto–Terasoma normalized integral
marking, check its alternating polarization and denominators,
compute a uniform index, and make the inverse theta invariant
height bound effective (including both association choices).
An abstract isogeny, a period lower bound, or a field degree
bound alone is not enough. Do not claim a coefficient bound
until this is done.

The OpenAI [release history](https://github.com/openai/math/blob/main/history.md)
also records withdrawal of several earlier Kuga–Satake/Hodge
manuscripts in October; the v99/v102 argument instead uses the
independently published classical algebraicity results on the
specific rank-four locus. Check revisions before relying on a
new preprint, and keep conditional and unconditional results
separate.
