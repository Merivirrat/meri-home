# QM6: a rational pencil with finitely many exceptional parameters across all quadratic fields

**Theorem.** Put F(t)=-2(2t²-t+2) and K_t=Q(√F(t)), for rational finite t. Consider the two points of the maximal-order marked Shimura curve X_6 over K_t defined by

    X = u+t, Y = u, Z = u+1,
    u = (-(t+1) ± √F(t))/5.

Outside one fixed finite subset of P¹(Q), the two conjugate projective mod-5 Morita systems have joint image A5×A5 over K_t(ζ5). Whenever neither 2 nor 3 splits in K_t, they give actual full-QM6 surfaces and genuine rational parallel-weight-two Bianchi newforms over K_t, not twists of classical base change and not elliptic realizations. The quaternion splitting condition is satisfied by a fraction exactly 11/12 of integer t and 8/9 of rational t in the usual P¹ height ordering. Both assertions allow the entire range of imaginary quadratic fields, **with only globally finitely many exceptions rather than separately finite sets for each field**. No enumeration of the finite exception is asserted.

## 1. A pencil that separates the elliptic branches

Use the model X_6: X²+3Y²+Z²=0. The model, with two elliptic points of each order 2 and 3, is explicitly described in [Ogg volume, Hecke operators, §2.4](https://celebratio.org/Ogg_AP/article/1233/). The order-2 points are [1:0:±i], the order-3 points [0:1:±√−3]; X_6 has no real points. For this coordinate convention also compare the differently permuted coordinates of [Voight, Shimura curve computations, §4.6](https://jvoight.github.io/articles/shimura-clay-proceedings-071707.pdf).

Project from O=[1:1:1] to the pencil (X−Y:Z−Y). For t=(X−Y)/(Z−Y), write Z−Y=1. The quadratic 5u²+2(t+1)u+t²+1=0 follows, hence the formulas. The map X_6→P¹ has degree two; its two geometric branch values are roots of F, which are distinct. At t=∞ the two points lie over Q(i) (the line Z=Y). Its deck involution w over Q exchanges the ordered pair of generic conjugates.

The four elliptic points project to ±i and (1±√−3)/4 respectively. These values are distinct, and none is a branch value of the projection (substitute in F, or check that O is not on the corresponding tangent lines). Consequently the branch set B of the mod-5 line cover on X_6 and w(B) are disjoint. More directly, a line through O cannot contain two of the four elliptic points: the same-field pairs lie on X=0 or Y=0; a mixed pair would require rational coordinates satisfying Z=±iX±√−3Y. And O lies on none of the four tangent lines.

## 2. A fixed wreath cover

Over k=Q(ζ5), the Galois closure of the six-line level-5 cover on X_6 is a regular H=A5 cover. This is the strong-approximation and cyclotomic determinant argument for the marked moduli locus (as in v308 and v313). Its inertia at B has order 2,2,3,3; at each point the elliptic stabilizer map modulo 5 retains its order since its nontrivial lifts have non-scalar traces (order four trace zero, order three or six trace ±1). The pulled-back closure by w has disjoint branch locus w(B); the closures are geometrically linearly disjoint by simplicity of A5. Their product cover has regular group H² over k(X_6).

The compositum is Galois over k(t), with kernel H² and quotient C2. At either ramification point of the projection the product cover is unramified (these points do not belong to B or w(B)). Hence inertia there gives an actual involutive lift of w, interchanging the two H factors; after identifying the factors using it, the group is the wreath product W=H≀C2. Every involutive swap lift is conjugate to the pure swap (h1,h2)↦(h2,h1). The complete inertia signature on P¹ is therefore two swaps, two single-factor involutions, and two single-factor order-three elements. This is a fixed regular cover over k, not a separate construction over each K_t.

For rational t, K_t is imaginary, hence kK_t/k is quadratic (k has only a real quadratic subfield). The specialization group in W surjects onto C2. If it is deficient, the same elementary Goursat lemma as v313 forces containment in one of five types: M≀C2 with M=A4,D5,S3, or the normalizer of an inner or outer automorphism graph of H. Briefly if the kernel U has proper projections, the swap conjugates them; conjugate a swap coset representative to (a,1)s, so its square (a,a) is in U. It follows both projections are equal and a belongs to them, giving containment in M≀C2. If both are full, Goursat makes U an automorphism graph unless U=H², and the normalizer consists of that graph and a swap, after choosing an involutive representative of the inner or outer automorphism class. A deficient specialization gives a k-point on at least one corresponding proper quotient.

In the three product quotients the coset degrees are m² for m=5,6,10; the fixed counts on a single factor for order 2 are f2=1,2,2, for order 3 f3=2,0,1. The total Riemann–Hurwitz formula is

    2g−2 = −2m² +(m²−m)+(m²−mf2)+(4/3)(m²−mf3),

giving genera 6,16,46. For graph-normalizer quotients, degree 60, swaps fix respectively 16 or 10, and one-sided elements act by left multiplication without fixed points. Thus

    2g−2=−120+(60−f_swap)+60+80,

giving genera 33 and 36. These computations are independently reproducible by enumerating permutations (check.py). All five genera exceed one. Faltings over the single fixed field k bounds the total exceptional rational parameters by a finite set. This establishes the A5² result simultaneously over all K_t, irrespective of descent eligibility.

## 3. Geometry-to-automorphy

When both ramified primes of B_6 are nonsplit in K_t, B_6 splits over K_t. The full marked objects away from the finite stabilizer locus then have models over K_t by Jordan's field-of-definition theorem. CM is excluded by the full A5 projective image. The argument in v308, using Caraiani–Newton's mod-5 auxiliary modular seed and representation-theoretic lifting, applies: a full-QM Tate module has a rank-two symplectic Morita summand, potentially good everywhere and potentially crystalline of elliptic type at 5. The image over K_t(ζ5) is absolutely irreducible and the residual projective field cannot contain ζ5 (no C4 quotient of A5 or S5; K_t∩Q(ζ5)=Q). Their automorphy lifting and solvable descent give the parallel-weight-two rational Bianchi representation. Joint product image excludes projective conjugacy, hence twisted base change; Faltings and division quaternion endomorphisms exclude elliptic occurrence. This uses the same hypotheses and proof as v308 and does not invoke a claimed new lifting theorem.

## 4. Exact local densities

Write t=a/b in coprime integers. The squareclass defining the quadratic field is represented by -2(2a²-ab+2b²), negative (the quadratic form is positive definite). It is never a square in Q_3: if a,b are not both units congruent modulo 3, its residue is 2; if a=b+3k with b a unit, the inner form is 3(b²+3bk+6k²) and the valuation is one. Therefore 3 never splits.

At 2, the squareclass is invariant under t↦1/t. An odd 2-adic integer t has v2(F(t))=1. For t even, h(t)=2t²−t+2 maps 2Z_2 bijectively onto 2Z_2: h(t)−h(s)=(t−s)(2(t+s)−1), an isometry, and it is bijective modulo every power of 2. Thus F(t)/4=−h(t)/2 is Haar-uniform in Z_2 conditional on t even. The probability that a uniform 2-adic integer is a nonzero square in Q_2 is

    ∑_(j≥0) 2^(−2j−1) · 1/4 = 1/6,

by the valuation and unit modulo 8 criterion. For integers the split fraction is (1/2)(1/6)=1/12. These Haar proportions give natural densities by congruences and the vanishing measure of disks at the zeros of F. For rational t represented by primitive homogeneous pairs, the three parity classes occur equally often by Möbius inversion; one gives t odd, the other two give t or 1/t even. Conditional on the latter t or 1/t is Haar-uniform in 2Z_2, by congruence equidistribution of primitive pairs. Thus the split fraction is (2/3)(1/6)=1/9. Removing the finite group-exception set does not change the exact densities.

The quadratic cover F(t) has two simple roots and is not split over any fixed constant extension of Q. Consequently rational parameters in the open local eligibility locus give infinitely many distinct imaginary quadratic fields, by Hilbert irreducibility with weak approximation; equivalently an integral arithmetic progression in the odd branch gives infinitely many disjoint fields from any specified finite normal extension. This is a construction of parameters, not an asymptotic of distinct packets by conductor. No frozen catalogue labels are added. The classical moduli, strong approximation, modularity and Faltings theorems are imported; no firstness claim for the specialization argument is made.
