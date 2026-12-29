# v89 — Mod-2 obstruction to arithmetic inversion; the explicit QM6 triple cover

29 December 2026. Continuation of [v88](../v88-double-pentagon-QM6-K3/). The underlying ideas were proposed in a second GPT-6.3 Astra Ultra research turn and checked separately (including exact enumeration and the rational re-labeling). The root audit adds the integral saturation check, a conic self-map giving the cubic cover, and a qualification on projective and quadratic-twist descent. No external priority or general Eichler–Shimura claim is made.

## 1. Main result

Let K=Q(sqrt(-19)), and let rho be the genuine rational-trace QM6 Bianchi compatible system in [v36](../v36-genuine-D19-QM6-inverse/), label 2.0.19.1-1849.1-a, and rho^c its conjugate. Its two cyclic cubic residual fields at 2 are L and L^c. They are distinct (each ramifies at only one of the two conjugate primes over 43), so Gal(LL^c/K)=C3 x C3.

Suppose X/F is a geometric member of the rank-18 double-pentagon six-line double planes of v88, and the entire normalized transcendental Galois representation is potentially isomorphic at 2 to R=(rho tensor rho^c) chi_cyc^{-1} on G_{FK}. Then:

* If the six branch lines are individually defined over F, necessarily LL^c ⊂ FK. In particular 9 divides [FK:K].
* Even if the given double-plane polarization and branch divisor descend only as an unordered six-line configuration over F, necessarily [LL^c ∩ FK:K] is divisible by 3, hence 3 divides [FK:K].

In particular no such marked or unmarked model over Q or K can realize this target, even potentially. This blocks searching those fields in this specific geometric family. It does **not** exclude other K3 polarizations or families, an abstract K3 model over a smaller field, or a QM realization (the known v36 genus-two curve already gives the latter). It does not say an allowed extension is sufficient.

## 2. Lattice-theoretic proof of marked obstruction

Let H be the degree-two plane polarization and E_{ij} the fifteen exceptional classes at the pairwise intersections of six lines. The saturation N of their span in integral K3 cohomology has the same primitive embedding type as the generic six-line double plane: smooth deformation through the connected open of ordered configurations gives that same lattice by parallel transport. Its orthogonal complement M is the integral lattice

    M = U(2)^2 ⊕ <-2,-2>,

by Lombardo–Peters–Schütt [Theorem 3.4](https://arxiv.org/pdf/1209.5997#page=23). For Tate-twisted cohomology the primitive orthogonal lattice gluing gives opposite discriminant forms N^vee/N≅M^vee/M, equivariantly under Galois; over Q_2 this holds for the unimodular cup product lattice. Since M is twice a unimodular lattice, M^vee=(1/2)M and M^vee/M=M/2M.

If each branch line is F-defined, all nodes and exceptional divisor classes and H are individually G_F-fixed. Hence N is pointwise fixed (saturation in the rational span cannot introduce a nontrivial action). The above discriminant gluing forces G_F to act trivially on M/2M. The actual rank-four transcendental lattice T_X=NS(X)^perp is a primitive sublattice of M (orthogonality to any set of classes is a saturated condition), so T_X/2T_X injects into M/2M. Its residual representation is therefore trivial on G_F, irrespective of the splitting fields of the two conics.

By v36's certified cubic residual comparison, the rank-two semisimplified residual representation of rho is a direct sum eta⊕eta^{-1}, where eta cuts out L and has order 3; similarly eta^c cuts out L^c. Consequently the semisimplified residual tensor on G_K consists of the four characters eta^{±1}(eta^c)^{±1}. It is trivial on a subgroup precisely when both order-three characters are trivial there. The normalized Tate twist does not matter modulo 2.

A potential representation isomorphism suffices for this argument. Indeed choose a finite normal extension on which an isomorphism exists. The target tensor is strongly absolutely irreducible on every finite restriction (the independent projective PGL2 factors in v36/v87). Therefore any two intertwiners differ by a scalar, and the two full representations differ by a scalar character of the finite quotient. Comparison of their invariant nondegenerate symmetric forms forces its square to be 1. At 2 its reduction is trivial. Tensor residual semisimplifications are independent of the chosen integral lattices after coefficient enlargement (Brauer–Nesbitt). We thus obtain LL^c⊂FK, and the marked assertion.

## 3. Unordered six-line configurations: exact finite stabilizer

Let M0=ZH⊕sum Z E_ij with form diag(2,-2,...,-2). Its discriminant group is F2^16 with coordinates H/2 and E_ij/2. The lifted branch line R_i has 2R_i=H-Σ_{j≠i}E_ij; in the discriminant group it gives the vector (1,star(i)) where star(i) is the five edges incident to vertex i of K6. The six vectors span an isotropic code C of dimension 5: their only nontrivial binary relation is their total sum. Its overlattice has determinant 2^16/(2^5)^2=2^6, exactly the determinant of N from LPS, hence it is N. Its discriminant group is C^perp/C.

For either pentagon, if A,B are the strict transforms of the two branches, E=A-B and A+B=2H−Σ E_node, then

    E/2 = A−H+(1/2) Σ E_node.

Thus the discriminant class of E/2 in M^vee/M corresponds, up to the gluing sign (irrelevant in this exponent-two group), to (0, edge set of the pentagon) in C^perp/C. Here the nodes are exactly the corresponding consecutive vertex pairs. Two such classes are those of cycles 12345 and 12453 in v88.

**Integral saturation check.** The rank-two lattice generated by E1,E2 has Gram <-6,-6>. It is already saturated in the integral orthogonal algebraic sublattice: any proper even integral overlattice would require a nontrivial isotropic class (a E1+b E2)/6 with a,b modulo 6 and a²+b²≡0 mod 12. The only such pair is (0,0), as is also checked by verify.js. Since the geometric Picard number is exactly 18, the entire algebraic intersection of M with NS has precisely this rank-two lattice. Its isometry group consists of signed permutations (the only vectors of norm -6 are ±E1,±E2). This integral argument is important; the rational orthogonal group alone would also contain reflections with other axes.

Hence every Galois permutation of the six branch lines must preserve the **unordered pair** of pentagon discriminant classes. Enumerating S6 on the code quotient gives exactly 24 such permutations, with 1 identity, 9 elements of order 2, 8 of order 3 and 6 of order 4; the pointwise class stabilizer has size 12. This is a completely finite exact check. The modulo-2 Galois action on M factors through this line permutation group, because fixing all lines fixes N, and therefore M/2M as in §2. The same holds on T_X/2T_X. Thus the 3-part of its image has order at most 3. But the target image on G_{FK} has order [LL^c:LL^c∩FK], a power of 3. Its semisimplification must be a quotient of the residual action on T_X/2T_X, even for potential matching (the scalar character reduces trivially). Therefore [LL^c:LL^c∩FK]≤3, as claimed.

For a degree-three extension of K, the only allowed unmarked base fields inside Kbar are the four cubic subfields of LL^c, corresponding to the four index-three subgroups of C3². If F/Q has degree 3 instead, its compositum with K must be one of the two subfields stable under exchanging L and L^c: the diagonal and anti-diagonal subgroup cases. Indeed the Galois group of LL^c/Q is C3²⋊C2 with involution exchanging factors (complex conjugation, choose inverse conventions consistently). The subgroup fixing F has order 6 and its order-three subgroup is invariant under this interchange. These restrictions are necessary, not existence statements.

## 4. The explicit Shimura level-three cover

Baba–Granath [Theorem 3.10](https://doi.org/10.4153/CJM-2008-033-7) identify the fully marked discriminant-six Shimura curve with the Q-conic

    X6: A²+3B²+C²=0,      j=16B²/(9A²).

Its two orbifold points of order 3 are [0:1:±sqrt(-3)], its order-2 points [1:0:±i]. Let tau=sqrt(-3) and

    r=(C+tau B)/(C-tau B).

It has a double zero and pole at the opposite order-three points and no other zeros or poles. The geometric cyclic cubic extension u³=r is connected, branched exactly there. Since r+r^{-1}=2+(27/4)j, V=u+u^{-1} satisfies

    V³−3V−2−27j/4=0,

with discriminant (36BC/A²)². Over the function field it is a cyclic Galois degree-three extension, with both branch points as above.

The **explicit conic self-map** giving this extension is worth recording. For a source point [alpha:beta:gamma] on alpha²+3beta²+gamma²=0, define

    [A:B:C]=[alpha³, (3alpha²+12beta²)beta, (alpha²+12beta²)gamma].     (*)

It has no base point; either alpha≠0 or both beta,gamma≠0. The output lies on the same conic, as is seen by expanding the defining quadratic using gamma²=−alpha²−3beta². More directly,

    (gamma+tau beta)³ = −(C+tau B),
    (gamma−tau beta)³ = −(C−tau B).

Thus (*) cubes the ratio r on this conic, proving its degree and identifying the cubic above. Conversely on the generic open, a root V of the cubic gives a source point

    [alpha:beta:gamma]=[A, B/(V+1), C/(V−1)].

Indeed B²/A²=(V−2)(V+1)²/12 and C²/A²=−(V+2)(V−1)²/4. So the new coordinates satisfy the conic and invert (*). At the excluded coordinates use the regular projective map.

Why this is the canonical level at 2: for the discriminant-six maximal order O at the ramified prime 2, its unique two-sided prime ideal P2 has residue field O/P2≅F4. On the full O-marked abelian surface, the canonical group A[P2] is rank one over F4 (the Tate module locally is free rank one over O_2). Its three nonzero generators define a degree-three coarse covering of the orbifold, on the generic open where automorphisms commuting with the marking are ±1, which act trivially on this group. Choosing the O/P2 identification gives the constant deck group F4^*. The two order-3 stabilizers act nontrivially in the residue field: a unit of order 3 cannot reduce to 1 in the pro-2 kernel of O_2^*→F4^*. An order-two stabilizer acts trivially on this order-three group. Thus the covering is geometrically connected with exactly the two order-three branch points. This uses the local division-algebra argument at 2 itself, not an unverified extension of a result restricted to odd primes. The canonical torsion module and its action are described by Rotger–de Vera-Piquero [§2.3](https://personal.unizar.es/devera/research/papers/RdVP-Galoisrep.pdf#page=10).

The two cyclic coverings have the same geometric branch locus and are geometrically isomorphic after choosing orientation (Kummer divisors on P1, no other branch). Their possible difference over Q is a constant C3-character, since the deck group is constant and the geometric monodromy agrees. The next calculation calibrates this difference to be trivial for the chosen canonical Q-conic model. The canonical torsion character of the v36 full-QM surface is precisely one of eta,eta^{-1}: locally regular quaternionic multiplication gives the two F4 characters on the successive P2 quotients of A[2], with conjugate values; the four-dimensional Tate module splits into twice the rank-two constituent after coefficient extension. Hence its cyclic image field agrees with the residual field of the rank-two constituent.

## 5. Explicit arithmetic calibration at the genuine D19 point

In K=Q(w), w²=−19, a=(1+w)/2, the v36 point is

    (A,B,C)=(-4-12w,27-3w,39+5w)
            =(-8(3a−1),6(5−a),34+10a),
    j=(-787+168w)/1849.

The cubic is

    V³−3V+(6457−4536w)/7396=0.                                 (**)

The exact coefficient/discriminant computation is replayed in verify.js.

An independent ray class calculation identifies its splitting field. Put M=K(tau). The two factors C±tau B have product −A². At the prime p43=(3a−1), of norm43, a reduces to29 and the two roots of tau²=−3 are ±13. B,C are units, precisely one of C±tau B vanishes, and the product has valuation 2. Thus r has valuations +2 and -2 at the two corresponding places of M, and none at the conjugate p43. Outside 2,3,p43 the ratio is a unit; at odd residue primes not dividing 3 its Kummer cubic is unramified. At 3, B is divisible by 3 and C is a unit (a is a root of the irreducible quadratic mod3), so r=1 mod tau³ in each completion of M. Substitute u=1+tau T in u³=r, divide by tau³: the integral equation is T³−tau T²−T=(r−1)/tau³ and its reduced derivative is -1. It is therefore unramified after adjoining its root. Descent to K also has no ramification at 3 (odd index). At the prime of K above 5 with a=0 mod5, r=1 over its unramified quadratic extension containing tau, so the Kummer cubic splits there; the cyclic cubic also splits over that prime of K. Over 2 a cubic extension is tame, with exponent at most 1.

The cubic is nontrivial by its valuation at p43. The ray group calculation already independently certified in v36 §4 gives cubic characters supported at 2,p43 as F4^* × the cubic quotient of F43^*, of dimension 2 over F3. The splitting condition at a=0 mod5 (coordinates (1,2) in that basis) fixes the unique nontrivial character line. Therefore (**) cuts out exactly the cyclic cubic

    L=K[T]/(T³+T²+(1−2a)T−89−10a).

The conjugate point cuts out L^c. This proof uses local ramification and certified ray class information, not an inference from finitely many matching Frobenius traces.

Finally the canonical modular cover is geometrically the cover (*). Choose the deck orientation to compare. At P their characters over K have the same kernel L, hence they agree or are inverse. If inverse, their difference is a nontrivial cubic character ramified at p43 but not the conjugate p43. Such a character cannot be the restriction of a constant Q-character, since 43 splits in K and a restriction would have equal ramification at both conjugate primes. Hence they agree. Their constant difference restricts trivially to G_K and, being cubic, cannot factor nontrivially through the quadratic group Gal(K/Q). Therefore it vanishes. This gives an actual cubic natural-moduli map in the chosen model, not just an invariant polynomial fitted to a target. It does not supply the missing two-variable map from the K3 parameters to the two full-QM points.

## 6. Explicit three-cycle descent equations, with a caveat

The order-three permutation sigma=(123)(465) from the stabilizer corresponds to re-labeling as old lines (2,3,1,6,4,5). For parameters b,s,lambda,k of v88, write

    v=(1-s)lambda/(k+lambda),       h=(v-1)lambda/[k(lambda-v)],
    Z'=x+vy+(1-s-v)Z,
    Y'=(v−1)(y−Z),
    X'=h(x+lambda y+kZ).

On the nonzero-denominator open, normalizing the re-labeled lines gives

    s'=h, b'=h lambda/v,
    k'=−h(k+lambda+b)/(1−s+b),
    lambda'=−[h lambda+v k']/(v−1).                             (***)

This follows by substituting the three linear forms into each new standard branch equation. The six proportionality constants are respectively

    v−1, −1, (v−1)(1+lambda/k), h, h(1−lambda/v), h+k'.

The exact order-three test on the rational v88 control and all six linear identities per iteration are replayed by verify.js. As the normalization of a marked projective configuration is unique, the composition returns the original parameters generally.

For a cyclic marked splitting extension E/F with generator g compatible with this order-three permutation, the descent equations are g(b,s,lambda,k)=(b',s',lambda',k'), together with the original tangency equations

    (k-c-a lambda)^2=4u lambda,
    k-C-A lambda+h0(k-c-a lambda)=0, h0=(s-b)/(s-1).

These are useful exact algebraic constraints for the next search in E=LL^c, where F is a candidate cubic subfield over K. However they are **configuration descent equations, not a sufficient criterion for a split-plane equation over F**. The projective matrices can descend to a Brauer–Severi plane rather than P²; the PGL3 cocycle must be checked. Also the product of the six proportionality constants changes the double-cover equation by a scalar, so one must account for its square class and the double-cover descent. In a cyclic cubic projective descent, if the matrices compose semilinearly to scalar mu in F*, the split-plane condition is triviality of its Brauer class, equivalently mu in N_{E/F}(E*) up to the usual inverse convention for the generator. This is separate from matching the residue representation or the full l-adic system.

The missing step remains an arithmetic map from the double-pentagon family to X6×X6 (with needed levels), or another geometric construction with the correct full compatible system. We have now eliminated the Q/K split-plane search for this family and given explicit admissible, smaller search fields, an exact self-map of X6 at residue level, and explicit descent equations. No K3 equation realizing v36 was produced in this batch.

## References/status

- Lombardo–Peters–Schütt [arXiv:1209.5997](https://arxiv.org/abs/1209.5997), Theorem 3.4 and lattice enhancement §3.5.
- Baba–Granath [DOI 10.4153/CJM-2008-033-7](https://doi.org/10.4153/CJM-2008-033-7), Theorem 3.10, canonical model and coordinates of orbifold points; Rotger–de Vera-Piquero [canonical torsion](https://personal.unizar.es/devera/research/papers/RdVP-Galoisrep.pdf) §2.3.
- [v36 global/finite class field certificates](../v36-genuine-D19-QM6-inverse/), [v87](../v87-rank18-qm-asai-projectors/), [v88](../v88-double-pentagon-QM6-K3/).

Classical underlying inputs are lattice discriminant gluing, arithmetic orbifold level structure, and class field theory. No priority search establishes a worldwide first; the specific target obstruction and formulas are new in this project.
