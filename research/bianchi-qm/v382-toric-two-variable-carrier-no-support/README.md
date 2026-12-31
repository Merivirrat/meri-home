# Stable discriminant controls hidden multiplicative places in the split-RM branch

We finish the ordinary toric-rank<=2 variable-carrier occurrence criterion by controlling the remaining geometry of a real-multiplication surface. This removes the previously explicit fixed-support assumption on the extracted low-dimensional carrier in this branch. It does not address all variation in the minimum division-QM toric-rank-four branch, nor construct the assumed source geometry.

## 1. Setup and coefficient lattice

Let B/K be an absolutely simple abelian surface with K-defined real quadratic endomorphism field E and p>=7 split in E. Let the target rho be as in v359/v364 with rational integral weight-two Frobenius traces, cyclotomic determinant, and fixed primitive Steinberg inertia at v not over p. Suppose B is semistable of positive toric rank at v and has a sufficiently deep captured projective target level k. Let S contain the bad places of the target and primes above p.

Choose a K-isogenous model whose p-adic lattice is stable under O_E⊗Z_p, using the Galois-stable order lattice and bounded return isogenies of v376. The new model has stable height within (1/2)log b(B/K) of that of B; its full p-adic torsion field and rational monodromy do not change. We henceforth write B for that model and b=b(B/K). Its Tate lattice splits into the two rank-two components T_lambda,T_lambda'. The coefficient-factor argument v374 extracts projective equality with rho in one such two-dimensional component modulo p^m, where m>=ceil(k/4). Indeed the toric character group is rank one over E when nonzero, so each rank-one coefficient nilpotent supports the unpolarized rank-one criterion after the two-coordinate depth argument. No change to the lattice after extraction is silently made.

We consider varying B with log b=o(k); in particular m is proportional to k and log b=o(m). This is the growth supplied by v376. The following argument is effective in principle, despite the very large constants.

## 2. Exclude potential multiplicative reduction outside S

Take a place w outside S. Suppose B has nonzero toric rank after semistable reduction there. The E-action is faithful on the rational toric character space, therefore its dimension is a positive multiple of [E:Q]=2; since B is a surface it equals two. At a semistable local extension F_w/K_w, inertia has square-zero monodromy N after choosing an element of primitive tame p-character (p is different from the residue characteristic). This is the standard integral semistable Tate monodromy filtration: inertia acts via 1+t_p(tau)N, and t_p on tame pro-p inertia over the extended local field is surjective onto Z_p(1). Because E is defined over the ground field, its two split coefficient summands each have monodromy of rank one.

The projective congruence modulo p^m with the target, which is unramified at w, implies inertia on T_lambda is scalar mod p^m. On a semistable inertia element the linear action is unipotent with trace 2. Hence its scalar is 1 since p is odd. For the primitive inertia parameter this gives N_lambda divisible by p^m in the chosen order-stable lattice. The other rank-one block is integral. Every two-by-two minor of N either vanishes or contains one factor from each rank-one block. Consequently on the actual full B Tate lattice

    wedge² N is divisible by p^m.

The order-stable lattice choice in Section 1 is crucial here.

## 3. Pass to a principally polarized genus-two Jacobian

By [Gaudron–Rémond, Théorème 1.2, variant (3')](https://lmbp.uca.fr/~gaudron/art13.pdf), after an extension F/K of degree at most b² an absolutely simple abelian surface is isogenous in both directions, of degree <=b, to a principally polarized surface. Over an algebraic closure the latter is the Jacobian of a smooth genus-two curve since it is indecomposable. The curve can be taken over a bounded further extension independent of B (indeed the genus-two Torelli correspondence of indecomposable PPAV is a stack equivalence (see [the genus-two Torelli open immersion](https://doi.org/10.1007/s00209-023-03260-3)): the polarized automorphisms match those of the hyperelliptic curve, giving the descent; a bounded theta-level extension also suffices). Add level 3 and 4 torsion, of degree bounded in dimension two, to ensure semistable reduction at all residue characteristics. The genus-two curve itself then has stable reduction by the [Deligne–Mumford, Theorem 2.4, stable reduction criterion](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969c--IrredModCurves-Deligne-Numdam.pdf) via their Jacobians. One may use the regular semistable resolution of its stable model. Write this Jacobian J/F. Thus

    [F:K] <= C b²,    h_F(J) <= h_F(B)+(1/2)log b,

with absolute dimension-two C. The height is stable, so further finite base change has no cost except in the displayed field degree. These bounds require no discriminant bound on F.

At a place w' over w, identify the rational Tate spaces through the isogeny J->B. The actual lattice T_pJ lies between T_pB and p^a T_pB, where a=ceil(log_p b). The primitive monodromy element at w' still has divisible lambda-component, because it is an inertia element of the original field as well, and the semistable unipotent calculation applies at w'. Transporting the wedge² divisibility to T_pJ costs at most 2a:

    wedge² N_J is divisible by p^(m−2a).

Indeed the exterior square of the smaller lattice contains p^{2a} times the exterior square of the original, and is contained in the original. This inequality compares the two primitive Tate lattices directly and does not assume the RM action preserves the principally polarized model.

At w' the Jacobian has toric rank two and abelian reduction rank zero. The semistable Tate filtration has primitive toric sublattice and free rank-two quotient. In their integral bases the only nonzero block of N_J is the monodromy map, whose 2x2 determinant is the determinant of Grothendieck's monodromy pairing for the principal polarization. The identification with the integral length pairing on graph homology is [Baker–Rabinoff, Theorem 2.3](https://arxiv.org/abs/1308.3864) (classical Picard–Lefschetz description).

On the metric dual graph of the semistable curve, write delta_{w'} for the sum of edge lengths, in normalized integer valuation units. These are node thicknesses, equivalently numbers of nodes on the regular semistable resolution. Take a spanning-tree fundamental cycle basis of H1: every edge has coefficients 0,1,−1 in each cycle. Each diagonal of the positive definite pairing is at most delta_{w'}, and the determinant at most delta_{w'}². The wedge² equation gives divisibility of the determinant, since toric inclusion and quotient are primitive. Consequently

    delta_{w'} >= p^((m−2a)/2).

This is the needed bound even when the principal polarization or order lattice changes.

## 4. Height contradiction

For a semistable genus-two curve, the arithmetic Noether formula writes twelve times the normalized Faltings height of its Jacobian as the sum of the relative dualizing sheaf self-intersection, the normalized sum of local node lengths times log norm, and archimedean Faltings delta terms plus a genus-dependent normalization constant. The dualizing sheaf self-intersection is nonnegative; the archimedean delta invariant has a uniform explicit lower bound depending only on genus. See [Hindry's arithmetic Noether discussion](https://webusers.imj-prg.fr/~marc.hindry/MW-size.pdf) and [Wilms, New explicit formulas for Faltings' delta-invariant](https://arxiv.org/abs/1605.00847). Thus for an effective absolute genus-two constant C2 in the original Faltings normalization,

    sum_{w'} delta_{w'} log Nw'
       <= [F:Q] (12 h_F(J)+C2).

The absolute value of the right side is at most exp(o(m)): log [F:Q]<=2 log b+O(1), h_F(J)<=h_F(B)+0.5log b, and log max{2,h_F(B)}=o(m). Meanwhile the contribution from the specific place is at least p^((m−2a)/2) log 2, exponential with positive exponent linear in m since a=o(m). This contradiction holds uniformly for every w outside S, for sufficiently large k.

Thus B has potentially good reduction outside S, regardless of its original support. At such places the inertia of its adjoint coefficient representation W_lambda=Ad^0 V_{p,lambda} B is finite and trivial mod p^m by target congruence, hence trivial in the torsion-free principal congruence subgroup. So W_lambda is unramified outside **the original fixed S**.

## 5. Finish occurrence over K

The three-dimensional W_lambda is a G_K-stable subrepresentation of End(V_p B), since E is K-defined and split at p. It is congruent to the target W=Ad^0 rho modulo p^m. Use the uniform potentially-good Frobenius comparison in v381: both rank-three representations are unramified outside S, a uniform order-rank-18 test set detects equality; algebraic integrality and a uniform degree/norm bound at those primes apply even if B only has potentially good reduction (adjoin bounded-level 3 and 4 torsion for good local Frobenius powers). For sufficiently deep m this gives W_lambda=W. The occurrence theorem v359 then gives a geometric abelian realization of the target over K. Its full division-QM alternative cannot have the target's nontrivial primitive Steinberg inertia, so it is an elliptic realization.

In particular if B was absolutely simple of dimension two, the same occurrence into B implies an elliptic potential factor by the ordinary Frobenius argument of v359, impossible for an absolutely simple surface. Thus such RM surfaces cannot supply an unbounded sequence of the required deep, height-controlled captures. The argument can equally be phrased as a uniform eventual exclusion of the RM branch.

## Combined theorem for varying ordinary toric rank at most two

Let A_i/K be a sequence of arbitrary-dimensional abelian varieties, each semistable at a fixed target Steinberg place v with toric rank <=2, and with full projective captured depths k_i tending to infinity (partial intersections may be converted to full shorter depths by v368). Assume

    g_i^5 log(2g_i) + g_i^3 log max{2,h_F(A_i)} = o(k_i).

Then the rational weight-two Steinberg Bianchi target is realized by an elliptic curve over K. There is **no requirement that the A_i, their heights, or their other primes of bad reduction are fixed**, beyond the stated growth condition.

Indeed v376 gives actual K-simple factors retaining depth proportional to k_i, of dimension <=2 and logarithmically controlled isogeny bound. Dimension one uses v364. Dimension two and geometrically nonsimple uses graph/centralizer descent v381; dimension two and absolutely simple first invokes v380 to eliminate the rank-four tensor branches, leaving the K-defined split real-multiplication case just analyzed. These exhaust the geometric surface classification at positive toric rank.

This is a rigorously sufficient geometric criterion with the previously missing unrelated-bad-support step removed for the ordinary toric<=2 case. The theorem does not claim such carriers exist for every Bianchi form. In particular we have not derived the needed series of geometric overlaps from HLTT, Scholze, or general Langlands. It does not automatically extend from toric rank two to minimum division-QM toric rank four: the extracted dimension-four factor's support and higher-dimensional geometry require additional work. Key local lattice, graph-length and height estimates were independently audited. No worldwide priority claim is made.
