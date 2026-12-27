# v29 — Newton slope and Steinberg restrictions on rational Bianchi Schur algebras

2026-12-28 (UTC+8). New relative to our v14–v28 notes: a p-adic isocrystal restriction and an all-primes Steinberg splitting criterion on the automorphic/Galois side, not assuming any abelian realization. The results use standard Dieudonné–Manin and p-adic Hodge theory, and for the automorphic application at the residue characteristic use the July 2026 A'Campo–Hevesi–Thorne–Whitmore preprint. Developed with GPT-6.2 Astra Ultra, independently checked in root. No global priority claim, and no proof of existence for the reverse Eichler–Shimura conjecture.

## 1. Newton slopes before existence of a variety

Let ρ_p be an absolutely irreducible two-dimensional Qbar_p-representation of G_K with traces in Q_p, in cohomological convention (Hodge–Tate weights 0,1). Write C_p=Q_p-span ρ_p(G_K), a degree-two central simple algebra as in v15. Assume de Rhamness at v|p and these two weights at each labelled embedding. Then:

**Proposition. If C_p is division, the two normalized potentially semistable Newton slopes at v are both 1/2.** This holds for every place above p, not only those split or unramified over Q_p, and does not assume a geometric realization.

**Proof.** Let W=C_p be the four-dimensional regular Q_p-representation with G_K acting on the left. After coefficient extension W is two copies of ρ_p. Hence it is de Rham and has weights 0,0,1,1. By the p-adic monodromy theorem, choose a finite local extension L/K_v making W semistable. Its D_st,L carries a commuting unital right action of C_p^op that commutes with Frobenius and monodromy. In what follows use slopes normalized by v_p(eigenvalue of φ^{f_L})/f_L where f_L is the residue degree, and extend the residue field to an algebraic closure to use the Dieudonné–Manin classification. Potential slopes are unchanged by further finite extension; coefficient extension exhibits each slope multiplicity as twice that in the rank-two representation.

The four slopes are in [0,1]. Indeed the smallest-slope subisocrystal is stable under N, which lowers slope by one, and weak admissibility gives t_N≥t_H≥0 on it, because all induced filtration weights are nonnegative. Apply the same fact to the dual Tate-twisted representation with weights again 0,0,1,1 to bound the largest slope by one. The determinant/Hodge total is two, so their sum is two. The decomposition by slopes is defined over the finite residue field before passing to its algebraic closure.

If there are two distinct slopes, each occurs with multiplicity two. Dieudonné–Manin implies their reduced denominators divide two. Since both are in [0,1] and their sum is one, the only distinct pair is (0,1). On either two-dimensional integer-slope isocrystal over the algebraically closed residue field, the algebra of Frobenius-commuting endomorphisms is M₂(Q_p). The commuting right quaternion action restricts unitally to the slope subobject, producing an injective map C_p^op→M₂(Q_p) by simplicity. Both sides have dimension four; this is impossible if C_p is division. Therefore the slopes are all 1/2. QED.

This also supplies another local proof that **ordinary potential Newton slopes force C_p split** even when K_v is quadratic over Q_p, supplementing the HT-field-splitting restriction in v15.

## 2. Automorphic application via current local-global compatibility

Let π/K be a rational non-dihedral weight-two Bianchi cusp form, trivial central character. Assume its rank-two compatible systems are absolutely irreducible at the relevant primes (for the statement at every prime, impose this for every prime). We use the convention with arithmetic-Frobenius polynomial X²−a_v X+Nv on Tate modules, and dualize to the cohomological convention for D_st. The July 2026 A'Campo–Hevesi–Thorne–Whitmore preprint, Theorem 1.2.1, asserts de Rhamness, expected Hodge–Tate weights and semisimplified local-global compatibility at p for regular algebraic cuspidal GL_n over CM fields. At l≠p, the published Varma theorem provides semisimplified local-global compatibility. We require only those semisimplified conclusions, not the conjecturally stronger monodromy equality.

At a good/unramified place v over p, the rank-two potential slopes are the p-adic valuations of the roots of the characteristic polynomial X²−a_v X+p^{f_v}, divided by f_v (with the corresponding geometric-Frobenius cohomological convention). After passing to a semistable extension, Frobenius eigenvalues are powered by its residue degree and normalized slopes unchanged. Thus an unramified π_v with p∤a_v has slopes 0,1, forcing C_p split. If the algebra is division, the slopes instead both equal 1/2, implying v_p(a_v)≥f_v/2. For K imaginary quadratic and rational integral a_v, this has the concrete consequences:

- p inert, f_v=2: p|a_v. The proven Ramanujan bound |a_v|≤2p (Boxer et al.) confines the trace to {−2p,−p,0,p,2p}.
- p ramified, f_v=1: p|a_v, so for p≥5 the bound |a_v|≤2√p forces a_v=0.
- p split: v15 already excludes division by the local de Rham filtration over Q_p.

These statements are necessary, not sufficient: supersingular slopes do not imply a division algebra.

## 3. A single Steinberg component excludes every division Schur algebra

Suppose π_v is Steinberg twisted by a character χ. Trivial central character gives χ²=1. In Tate normalization its semisimplified Weil–Deligne Frobenius eigenvalues are χ(ϖ_v) and Nv·χ(ϖ_v), up to the simultaneous convention of inverse Frobenius/dual. They are distinct rational numbers, including for a ramified quadratic twist. For each l≠p, Varma's local-global theorem gives these eigenvalues of a lift of Frobenius in the Galois representation: the unipotent monodromy correction does not affect them, as it is triangular with diagonal entries one in the special-representation basis (more generally the monodromy is zero or of Steinberg type by the cited monodromy bound). This creates a nonzero square-discriminant witness as in v15 and forces C_l split.

At l=p, apply the latest semisimplified compatibility theorem. After a finite extension killing the quadratic inertial character and making the representation semistable, the normalized slopes are 0,1, so the proposition forces C_p split as well. Hence **one Steinberg local component forces C_l split for every l**, under the stated absolute irreducibility and local compatibility hypotheses. If an abelian realization exists, the Faltings/Schur analysis in v15 forces the elliptic alternative; no division-QM surface can realize it. In particular a prime of exponent exactly one in the conductor of a trivial-central-character newform is such a Steinberg witness. Existing results rule out this situation for geometric division-QM surfaces via potential good reduction; the point of this formulation is that the automorphic-side Brauer obstruction is shown to vanish *before constructing a surface*.

Without the new l=p input, a Steinberg component already eliminates all l≠p. Two Steinberg places over distinct rational primes eliminate all l by the published prime-to-l theorem alone, and a single Steinberg place over p split in K lets the v15 de Rham restriction eliminate the remaining prime.

## 4. Why finite samples cannot universally settle splitness

For good-prime rational integral traces, any nonzero quadratic discriminant Δ_v=a_v²−4Nv is negative by Ramanujan. Given any finite list of such nonzero discriminants, include the imaginary quadratic fields Q(sqrt(Δ_v)) and K in their compositum. Complex conjugation acts nontrivially on every field. Chebotarev yields a positive-density set of rational primes inert in every one (exclude finite bad primes); all sampled discriminants are then nonsquares in Q_l, and l is nonsplit in K. Thus no finite list of individual good-prime trace-discriminant witnesses can certify splitness simultaneously at all primes via those tests alone. The Steinberg and ordinary-slope tests address information the bounded v15 sieve cannot supply. For a fixed split C_l, the converse search under strong absolute irreducibility is in v28.

## References and scope

- Kedlaya, *Notes on isocrystals*, §3.1, arXiv:1606.01321, https://doi.org/10.1016/j.jnt.2021.12.004 (Dieudonné–Manin classification and endomorphism algebras).
- Varma, *Local-global compatibility ... when l≠p*, Theorem 1, https://arxiv.org/abs/1411.2520 (published).
- A'Campo–Hevesi–Thorne–Whitmore, https://arxiv.org/abs/2607.11763v1, Theorem 1.2.1, July 2026 preprint (not asserted to be independently accepted).
- Boxer–Calegari–Gee–Newton–Thorne, https://arxiv.org/abs/2309.15880v3 (Ramanujan and Sato–Tate, accepted version with subsequent minor correction).
- Florit, https://arxiv.org/abs/2608.03934v2, residual Cartan criterion; Cremona–Dembélé–Pacetti–Schembri–Voight, https://arxiv.org/abs/1907.12103, geometric division-QM and squarefull conductor. We found related known geometric restrictions but have not located the precise pre-geometric Schur/ordinary-slope formulation in the reviewed sources. External priority requires more systematic checking.
- Earlier project [v14](../v14-structure/), [v15](../v15-schur/), [v17](../v17-k3/) and [v28](../v28-potential-realization-descent/) cover descent, Hodge splitting, K3 equivalence, and related tests. This note is an extension of their local obstruction analysis, not another restatement of the occurrence criterion.
