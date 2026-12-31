# Exact rational plane quartics for both D14 comparison curves

We give explicit Q-isomorphisms from the smooth projective genus-three comparison curves C± to smooth plane quartics. The 15 ternary coefficients, in the precise monomial order below, are in graph-quartic-0.json and graph-quartic-1.json (+, −). This proof **does not** depend on probabilistic reconstruction or a bound on heights of unknown coefficients.

For each sign, set F(h,S)=R±(h,S) as in graph-equations.json. The map [V₁:V₂:V₃] has three polynomial coordinates of weight at most 56 (wt h=2, wt S=1). The file graph-map-rr-{0,1}.json, respectively, contains three consecutive lists of 841 coefficients as reduced rationals serialized as strings. Within each list the order is j=0,…,56, then i=0,…,floor((56−j)/2), for h^i S^j. The order for the quartic is the outer i=0,…,4, inner j=0,…,4−i, for X^iY^jZ^(4−i−j). Jet normalization at a known rational point and modular reconstruction were used for *discovery*, not as a proof.

**Proof.** Let G be the indicated ternary quartic and compute G(V) modulo the monic equation F in S. Reduction cannot increase weighted degree: each S^(60−n) coefficient of F has h-degree at most floor(n/2). Hence every h-coefficient in the S-power basis of its remainder has degree at most 112. The verifier checks all 113 specializations h=0,…,112, using exact rational arithmetic, without any separability requirement on these fibers. All remainders vanish. A homogeneous Jacobian test at 101 proves each target quartic geometrically smooth, thus geometrically irreducible. The V_i as degree-below-60 S-polynomials are linearly independent over Q (checked coefficient rank 3); there can be no constant rational map. The map extends on the smooth projective source and is nonconstant. Both genera are 3, so Riemann–Hurwitz gives degree 1, proving the claimed isomorphism.

**Explicit non-torsion on both Jacobians.** Let P+ be the rational point h=25/676,S=8660/13 and P− the point h=−9/28,S=2820. They map to [1:0:0]. Then D±=K_C−4P± each has infinite order. Indeed the certified orders 14,1696 at 3,11 give |J+(Q)_tors| dividing 2; the orders 60,1040,1568 at 3,11,13 give |J−(Q)_tors| dividing 4 (v327). In the positive case a torsion D would imply the existence of a conic section with divisor 8P. Expand the three differentials of GRAPH-CANONICAL.md at the smooth reduction of P at 101 using w=h−h(P) and a monic implicit Hensel expansion. The six quadratic products have six independent Taylor jets already in orders 0,…,5, hence no section vanishing to order 8. They form all sections of 2K. In the negative case 4D=0 would similarly require a section of 4K with divisor 16P. The 15 quartics in the canonical coordinates span exactly 14 dimensions (only the defining relation); their Taylor jets in orders 0,…,13 at P− already have rank 14. Thus none can vanish to order 16. Injectivity of these jet maps after reduction implies injectivity over Q; alternatively apply specialization of principal divisors. In particular **the positive Jacobian does not have rank zero**. The lower bounds of one alone are not point-completeness statements.

**One residual intersection yields a new-to-this-computation rational point of C−.** Its tangent at P−=[1:0:0] is Z=0, on which the quartic is −Y³(X+133Y/40). Therefore its residual point is Q=[133:−40:0], and Q−P−=D−. Its original plane coordinates are

    h=384045538114809/1487597150723161,   S=−80394701580/38569381.

They can be checked merely by substituting into F and V, with F_S nonzero. For reproducibility the extra-points script also finds h from the degree-(at most 4)/(at most 4) norm of Z/(X+2Y+3Z) under h; its numerator has the factor for P− three times and that for Q once. The parameter ν=h^(-1)−4=−48585001736075/384045538114809 is negative, so this is **not** another rational-x graph exception.

Replay from the common workspace root, setting GP if needed:

    python bianchi-genus-one-qm14/graph-map-verify.py 0
    python bianchi-genus-one-qm14/graph-map-verify.py 1
    python bianchi-genus-one-qm14/graph-rank-both.py
    python bianchi-genus-one-qm14/graph-extra-points.py 1

Inputs besides the JSON files are the companion graph-canonical.py (used by rank-both) and the v324 graph-equations.json. Logs: graph-map-fiber-{0,1}.log, graph-rank-both.log, graph-extra-points-1.log. For the extraction of exact equations one may optionally use graph-canonical-jets.py, graph-crt.py and graph-recover-map.py, but the verification needs neither large-prime samples nor CRT cache files.
