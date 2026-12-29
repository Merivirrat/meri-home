# v91 — A rational parameter curve of norm-form models over F, and a target-specific local sieve

29 December 2026. Fourth GPT-6.3 Astra Ultra theoretical batch. The parameterization and a non-rational rank-18 control were derived there; exact number-field/ray data, reductions, independent point counts, and the target-specific 59-adic sieve were checked separately in the root task. This does not solve the generalized conjecture or realize v36; no world-first claim.

## 1. An explicit rational parameterization solving the trace–norm equations

Use E/F, R and its generator alpha, conjugates beta,gamma and cyclic sigma as in [v90](../v90-norm-form-QM6-descent/). Recall: in v90, E=LL^c, F=E^{ker(eta/eta^c)}, R/Q cyclic cubic conductor 43, E=FR. The needed equations are

    Tr(x)=xi²+3,   N(x)=(xi²−1)²,
    N(A)=(xi−1)²,  C=x/(sigma A).

They are solved explicitly by a one-parameter family. Put

    v0=(21alpha+3beta+8)/43
       =(-14+45alpha+3alpha²)/86.
    v(q)=((1−3q²)v0+2q(sigma v0−sigma² v0))/(1+3q²), q in F.
    n=N(v), t=n/3.
    xi=18/n,
    x=4+[(12−3t²)/t³](t+v),
    A=((3−v)/v)²,
    C=x/(sigma A).                                               (1)

Norm and trace are for E/F. Exclude zeros of denominators and the locus of degenerate configurations.

Proof: Newton sums of alpha's polynomial give Tr(alpha^i), i=0..4, as 3,-1,29,-67,481. Thus Tr(v0)=0, Tr(v0²)=6, or S2(v0)=-3. On the trace-zero plane, sigma v0−sigma²v0 is orthogonal to v0 for Tr(uv), and its squared trace norm is three times that of v0. The identity (1−3q²)^2+3(2q)^2=(1+3q²)^2 gives Tr(v)=0,S2(v)=-3 for every q. Its characteristic polynomial in the cubic algebra is T³−3T−n.

With y=t+v, Tr(y)=3t, S2(y)=3t²−3, N(y)=t³−3t+n=t³. For an arbitrary scalar l,

    N(4+ly)−(Tr(4+ly)−4)²
      = l²[4S2(y)−Tr(y)²+l N(y)].

This follows by expanding the norm as a degree-three symmetric polynomial. The choice l=(12−3t²)/t³ annihilates the bracket, and gives Tr(x)=12+3tl=3+36/t²=xi²+3. Meanwhile N(3−v)=18−n, so N(A)=(xi−1)² and N(C)=(xi+1)² by construction. Consequently these are exact characteristic-zero solutions of the v90 sufficient double-tangency equations.

The normalized signed identity in v88 holds generically on the relevant rational parameter curve. Indeed the squared equations imply (k−C0−A0 lambda−2hz)(k−C0−A0 lambda+2hz)=0 in R(q), and at the valid reduction q=7 below the latter factor is zero and hz≠0; hence it is that factor which vanishes identically. The nonempty open of v88 nondegenerate orthogonal double pentagons is met, so the family has geometric rank at least 18. An exact specialization below certifies rank 18 and hence generic rank 18 on this parameter curve.

This is genuinely a nonconstant marked geometric family: v(q) parametrizes the nondegenerate trace-zero conic, while fixing n would make its coordinates roots of a fixed cubic, so n and xi vary. The normalized coefficient products of v90 satisfy p:q0:r=(xi−1)²:1:(xi+1)². These are invariant ratios under the residual diagonal coordinate and branch-line scalings in the specified marking; they vary. Forgetting a marking is a finite operation on the polarized configurations, so this is not merely a quadratic twist or a re-labeling of a fixed marked configuration. We do not claim an explicit half-spin X6×X6 modular map.

## 2. Identify the specified degree-six Galois field F

Let K=Q(w), w²=-19, and let

    theta³−theta²−57theta+551=0,   F=K(theta).

The polynomial discriminant is −19·86²·7². It is irreducible (e.g. no root mod11). At p=2,43 shifted by 1,29 respectively it is Eisenstein, with constant terms 494 and 22446. At 7 the polynomial has a simple root 4 and double root 2. The simple root lifts, so the local splitting field has at most quadratic Galois group; the discriminant square class has even valuation at 7, so this quadratic field is unramified there. Thus 7 contributes only index. At 19 the discriminant valuation is 1, so the inertia of the normal closure is the ramified quadratic transposition. The field discriminant of Q(theta) is −19·86², and its normal closure F/K is cyclic cubic, tamely ramified at (2), and both primes over 43, unramified otherwise.

This identifies the appropriate anticyclotomic ray-character line when combined with one Frobenius. For K's ray modulus (2) p43 p43^c, class number one and units ±1 give the cubic quotient C3³. In the coordinates from v36 (local generator a mod2 with a=(1+w)/2, and 3 mod each 43), conjugation inverts the first factor and exchanges the last two. The anticyclotomic lines ramifying at all these factors are represented by (2,1,−1) and (2,−1,1) modulo3 (orientation of each line up to simultaneous sign). The first is eta/eta^c given eta=(1,1,0). At the prime over11 with a=3, the generator a−3 of norm11 has cubic coordinates (2,2,1): mod2 it is a²; at the two 43 primes a=29 and15, it is 26=3^17 and12=3^13 mod43. The first line gives 2 (nontrivial) and the other 0. The theta cubic has no root mod11, so its Frobenius is of order3 and selects the first line. Consequently F=E^{ker(eta/eta^c)} as in v90, not merely an arbitrary field of the same discriminant. These elementary polynomial and ray-coordinates checks are in verify.js. This uses the independently certified v36 ray group and residual field, not an inference from one arbitrary trace.

## 3. A concrete non-rational model

In F choose

    q*=3theta²−20theta−6+w(−21theta²−11theta+22).

Use (1) to get A,C, and put X=U+alpha V+alpha²W, Y=sigma X, Z=sigma² X. Then

    r²=N_{E/F}(X) N_{E/F}(A X+Y+C Z).                         (2)

This specifies a K3 equation without expanding large norm coefficients. The projective plane is split and double-cover descent explicit, as in v90. All six lines split over E and occur in two three-element orbits under Gal(E/F) with permutation (123)(465).

At 59, R splits with (alpha,beta,gamma)=(8,31,19), K is inert, and over F59² with w²=-19 the theta roots are 14,23+4w,23−4w. Substituting yields q* congruent to 7,3,2 at the three F primes over59. These calculations are exact in F59². The normalized affine parameters at these residues and six-line coefficients in the split coordinates are:

| q mod59 | v (three conjugates) | xi | A | C | (b,s,lambda,k,z,delta) |
|---|---|---:|---|---|---|
|7|(15,10,34)|37|(3,53,46)|(28,10,6)|(13,57,34,43,43,36)|
|2|(13,20,26)|4|(17,5,48)|(4,55,39)|(25,2,26,38,34,19)|
|3|(6,22,31)|43|(15,35,1)|(39,22,31)|(16,50,32,55,53,44)|

All twenty determinants at each point are nonzero. Both signed tangent identities z²=u lambda, k−C0−A0 lambda=−2hz were checked, after retaining the actual delta of v90. All denominators and discriminant checks needed at q=7 are nonzero. No three lines meet. This gives simultaneous good reduction over the specified F primes of residue degree two; the three reduction plane equations themselves are defined over F59.

## 4. Rank 18 and nontrivial conjugate geometry

Independent character counts of unnormalized split-line models were performed over F59 and F59[sqrt(-1)] (the delegated task used sqrt(2) normalized and sqrt(6) unnormalized). Infinity Z=0 is a branch line, hence contributes zero for these unnormalized models. The exact counts agree.

| q | character sum S59 | S59² | rank-four trace t1 | t2 | e2 |
|--:|--:|--:|--:|--:|--:|
|7|22|5558|140|−1404|10502|
|2|−32|14358|86|7396|0|
|3|−50|9462|−50|2500|0|

All line-node classes counted in rank16 are fixed at the split reductions. The two new differences have characters determined by delta times the conic splitting constants; both are negative for q=7 and q=2; for q=3 one is positive and the other negative. At residue degree two both are positive. Thus the displayed traces refer to the actual unnormalized norm model, not a silently retwisted one.

For q=7 the exact weight-two characteristic polynomial is determined by e2≠0 and reciprocity as

    T^4−140 T^3+10502 T²−487340 T+12117361.

If T/59 were a root of unity, (T+59²/T)/59 would be an algebraic integer. But the two possible v=T+59²/T satisfy v²−140v+3540=0, i.e. v=70±4sqrt(85). The quadratic field trace of v/59 is 140/59, not integral. This rules out normalized roots of unity, so specialization and the cycle-class injection give the exact geometric Picard rank 18. It suffices that the actual F-prime Frobenius is the square of the described one: absence of roots of unity persists on squaring. Thus the rational rank-four Clifford type is B6×B6.

There is a stronger conjugate distinction than comparison of polarized double planes. At each of the three reductions the rank-four polynomial modulo59 is T³(T−t1) (reciprocity gives remaining coefficients divisible by 59). It has one and only one unit root, with residues 22,27,9, respectively. Their pairwise ratios are not ±1 in F59; a unit-root ratio that is a root of unity would have order divisible by 29, hence absolute algebraic degree at least 28, while the ratio of roots of two rational quartics has degree at most 16. Impossible. Even any powers of common Frobenius (after extending residue field) cannot coincide: the two unique unit roots would then have root-of-unity ratio. The other 18 divisor classes have positive valuations and cannot contribute a unit root. If two characteristic-zero conjugate K3s were geometrically isomorphic, their H² representations would agree after finite extension, so this comparison at a common good prime would contradict the unit roots. Gal(F/Q)=S3 acts faithfully on the three primes at 59 (the decomposition subgroup has order2); every nonidentity element moves one of them. Consequently the six conjugates of (2) are pairwise geometrically nonisomorphic and its field of moduli is exactly F. This argument applies to the abstract surfaces, not just their chosen polarization.

The normalized transcendental compatible system cannot even **potentially** realize v36: the target R=rho tensor rho^c normalized extends to Q (either Asai sign on Q gives the same restriction to K). Hence all conjugate copies of a potential realization over F would have potentially isomorphic normalized transcendental representations; the same unit-root ratio obstruction excludes this. This does not say distinct geometric conjugates in general imply nontrivial transcendental motives; it uses the actual computed ordinary unit roots. For all nondegenerate regular parameters reducing to q* at all three 59 places the same local tests hold, giving many non-rational rank-18 controls, but not actual v36 realizations.

On G_F, the residual representation is nevertheless the right one as in v90: the two residual cubic characters coincide there, and the line permutation has fixed dimension 2 on the four-dimensional lattice mod2 (in the basic rank-six discr group fixed dimension4, subtract the two nondegenerate conic difference classes with Gram/2 diag(-3,-3)). Thus the ss representation is 1⊕1⊕omega⊕omega^{-1} with omega cutting out E/F. This is only restricted residual equality.

## 5. Root audit: target-directed 59-adic sieve for every F59 parameter residue

An additional exact computational exclusion is stronger than just rejecting q*. In v36 the genus-two curve is y²=2F(x), with coefficients of F (ascending ordered pairs for 1,w) as in the v36 README. Since 59 is inert in K and outside its bad primes, directly count this curve over F59² using w²=-19 (norm character, both points at infinity counted):
    
    #C(F59²)=3450,   trace on H¹=32,   rank-two QM trace a_v=16.

The two rank-two conjugate factors have the same Frobenius polynomial at this inert prime, determinant 59², and ordinary trace 16. On the tensor at the F-prime (relative residue degree one over K), the weight-two polynomial (unnormalized) has roots alpha²,59²,59²,beta² with alpha+beta=16 and alpha beta=59², exactly one p-adic unit root and trace 256. A potential match over F is a scalar quadratic twist by the independent strong irreducibility and pairing argument of v89, so at good F-primes the trace must be ±256 and the residue eigenvalues have exactly one unit. For any q in F whose reduction at such a prime belongs to F59 and gives a nondegenerate specialization of (1), the reduction equation is F59-defined. Its rank-four Frobenius at the F-prime is the square of F59-Frobenius. Under potential matching there is exactly one unit root (all other integral eigenvalues nonunits) and so its trace t1 over F59 would satisfy

    t1² ≡ ±256 (mod 59).

This is already a necessary condition using only F59 counts, without full F59² point counting for every q. Exact enumeration of all 59 rational residues q, using the parametric formulas, all twenty line determinants, the normalized signed tangency identities, the two splitting characters, and direct F59 character sums, gave 36 values with all checks defined and nondegenerate and **zero** satisfying this congruence. The other 23 are outside the tested regular chart (zero denominators or triple incidence); we make no claim about models with different normalization or reduction at these values. The arbitrary 3481 residues in F59² are not covered by this test. It excludes the entire good rational-residue portion of this parameter curve for the chosen target, not the whole family. In particular it is independent of the q* conjugacy distinction and establishes why restricting to rational residues is a poor search direction.

This finite-prime exclusion is rigorous because a necessary local equality fails on each tested residue; the converse is not true, and satisfying a necessary congruence would not establish any global representation equality.

## Sources, limitations and next steps

References: [v36](../v36-genuine-D19-QM6-inverse/) for field and QM curve, [v88](../v88-double-pentagon-QM6-K3/) for the orthogonal double pentagons, [v89](../v89-QM6-level2-descent/) for residual rigidity and scalar descent, [v90](../v90-norm-form-QM6-descent/) for the norm-form equations. The original LPS six-line lattice and Nori construction are cited there. Exact field and finite-field checks replay via verify.js, including independent three q-reductions and v36's count. The parametric algebra is fully symbolic as above; no Hodge conjecture, Tate conjecture or assumption of numerical-global matching is used for these conclusions.

The real gap remains the half-spin moduli map to X6×X6 and the special points with conjugate compatible transcendental motives. Next theoretical direction: analyze the period/monodromy of this explicit one-variable norm-form family or a higher-dimensional analogue to extract the two Shimura coordinates, rather than assuming arbitrary points of the family solve the representation problem. Next computational direction: extend the F59 screen to general F59² residues using a Hasse coefficient or other exact finite-field method, then at surviving residues use full Euler comparison at several primes; neither replaces global proof.
