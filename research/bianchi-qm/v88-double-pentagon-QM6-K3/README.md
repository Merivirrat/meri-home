# v88 — An explicit two-parameter division-QM6 rank-18 K3 family

29 December 2026. Derived in the GPT-6.3 Astra Ultra research turn and checked separately by the root task (including exact finite-field enumeration in two different field models). This is a concrete advance over the potential-occurrence criterion in [v87](../v87-rank18-qm-asai-projectors/): a family with the required non-split rational transcendental quadratic space, and a rational member whose geometric Picard number is certified exactly 18. It is NOT an identification of any previously missing Bianchi eigensystem, nor a solution of general Eichler–Shimura. We do not claim global priority.

## 1. Double pentagon construction

The input is Nori's six-line double-plane construction, explained in Boxer–Calegari–Gee–Pilloni, [*Potential modularity of abelian surfaces*, §9.4.4](https://arxiv.org/pdf/1812.09269#page=263). A five-line pentagon has a smooth conic through its consecutive vertices; a sixth line tangent to it supplies a new divisor difference of square -6, perpendicular to the sixteen usual classes. Their family is three-dimensional with generic Picard number 17. We use two explicitly chosen pentagons on the same lines and arrange orthogonality of the two new classes.

In affine coordinates (homogenize with Z), let

    L1=y, L2=y-1, L3=x+y-s, L4=x, L5=x-b.
    a=-s/(s-b),  c=-b/(s-b),  d=bs/(s-b),
    A=-b/(s-1),  C=-bs/(s-1), D=bs/(s-1).
    Q1=xy+ax+cy+d,  Q2=xy+Ax+Cy+D.
    u=ac-d=bs(b+1-s)/(s-b)^2, h=(s-b)/(s-1).

The two pentagons are 12345 and 12453. The conics contain their consecutive vertices, sharing exactly the two vertices 12 and 45 at infinity. Direct substitution into each affine conic gives the corresponding equations above; they are smooth when u and h are nonzero. AC-D=h^2 u.

Choose z on the finite quadratic parameter cover

    ((a-A)/u) z^2+2(1+h)z+c-C=0.
    lambda=z^2/u, k=c+a lambda+2z.

The six-line double plane is

    w^2=x y (y-1)(x-b)(x+y-s)(x+lambda y+k).                 (1)

We work on the nonempty open where the denominators and the required leading coefficients are nonzero, the six lines have no triple intersection, the two conics are smooth, and the incidences below are transverse except the prescribed tangencies. Resolution of the fifteen ordinary nodes yields a projective K3.

**Tangencies and square identities.** On Q1, y=u/(x+c)-a and on Q2, y=h^2u/(x+C)-A. The equation for z gives k=C+A lambda-2hz. Thus L6=x+lambda y+k restricts to (x+c+z)^2/(x+c) on Q1 and (x+C-hz)^2/(x+C) on Q2. This is a tangency to each conic. On Q1 one has

    y=-a(x-b)/(x+c), y-1=-(a+1)(x-s+1)/(x+c),
    x+y-s=x(x-s+1)/(x+c).

On Q2,

    y=-A(x-s)/(x+C), y-1=-(A+1)x/(x+C),
    x+y-s=(x-s)(x-b)/(x+C).

Multiplication gives, with f the branch product on the right side of (1),

    f|Q1 = a(a+1)[x(x-b)(x-s+1)(x+c+z)/(x+c)^2]^2,
    f|Q2 = A(A+1)[x(x-b)(x-s)(x+C-hz)/(x+C)^2]^2.

These identities are in the rational function fields of the conics and establish the splitting fields of their two lifts. Let A_i,B_i denote the strict transforms of the two lifted rational curves and E_i=A_i-B_i. Their self-intersections equal -2 by adjunction on a K3. At each of the five transverse ordinary-node incidences each branch meets the exceptional class once; at the residual tangency the two distinct local branches meet once. They have no other common point. Thus E_i^2=-6. Pullback hyperplane H has equal intersection with the two branches, and all fifteen exceptional curves do as well; E_i is orthogonal to these sixteen basic classes.

## 2. Orthogonality of the two differences

At [1:0:0], the two tangent lines of the conics are Y+aZ=0 and Y+AZ=0. At [0:1:0], they are X+cZ=0 and X+CZ=0. Distinct tangents ensure the lifts of the two conics separate after resolving the nodes: locally the exceptional conic parametrizes tangent directions on the singular double cover, and their images on the base exceptional P^1 are distinct. The other two conic intersections R,T are generically affine and transverse.

Verify the nonempty open and compute the intersection at b=2,s=5. Here the quadratic is 63z^2+420z+220=0, and the two real choices give

    lambda=(-59±4 sqrt(210))/7, k=-lambda-12/7.

The exact line determinant test is implemented for both roots in verify.js: for the sixth homogeneous line (7,-59±4sqrt210,47∓4sqrt210), every triple determinant involving it is r±s sqrt210 with (r,s) nonzero, so none vanishes. The first five lines have no triple intersection. The conic coefficients are (a,c,d)=(-5/3,-2/3,10/3) and (A,C,D)=(-1/2,-5/2,5/2). Subtracting them gives a line; substitution yields x^2-4x+40/7=0 for R,T, two nonreal conjugate points. Since the branch incidences of each conic are the five real vertices and a real residual tangency, R,T are off the branch. On this real configuration a(a+1)=10/9>0 but A(A+1)=-1/4<0. Complex conjugation fixes each of the first conic's lifts and swaps the second pair. At R and T the signed intersection contributions to (A1-B1).(A2-B2) are opposite; more explicitly each base intersection lifts to two geometric points, giving either +2 or -2 to the signed product, and conjugation negates this contribution. Shared vertices contribute zero after resolution. Hence E1.E2=0.

This works for both roots of the quadratic at b=2,s=5. Remove the degeneracy divisors and the quadratic discriminant to get a finite étale parameter cover over a nonempty open of the (b,s) plane. Every geometric component is dominant and meets the fiber of this point. On a connected component, after finite cover for choosing lift signs, intersection numbers are locally constant by the smooth proper family and flat divisor cycle classes. The value zero does not depend on the signs. Thus E1.E2=0 throughout the resulting open family. The rational control below also gives an independent sign argument.

## 3. Picard rank and rational Clifford algebra

The ordinary six-line double plane has base divisor subspace generated by H and the 15 exceptional classes, with nonsingular Gram diag(2,-2,...,-2). The cup product orthogonal complement over Q is U^2 ⊕ <-2,-2>, as in BCGP §9.4.4 (equivalently the rank-six generic transcendental quadratic space). With the two perpendicular differences, the rank-18 algebraic subspace has independent Gram block <-6,-6>. By Witt cancellation and U_Q ≅ <6,-6>, its rank-four complement is isometric over Q to

    T_Q ≅ <6,6,-2,-2> ~ <2,2,-6,-6>.

Thus it has signature (2,2), square determinant, and its two even Clifford components are both (-1,3), the indefinite quaternion algebra ramified at 2 and 3 (the norm form <1,1,-3,-3> up to scale).

The geometric generic Picard number is exactly 18. Indeed the first five ordered lines have two independent moduli b,s. A projective map preserving the two marked vertices at infinity and the first four indicated axes must have x -> alpha x, y -> y after the y=0,1 normalization; the slope of the fifth line L3 forces alpha=1 in the normalized configurations. Hence b and s are recovered from the ordered projective configuration, with finitely many orderings after forgetting the labels. The degree-two quasi-polarization H of the K3 recovers the double-plane map via its complete linear system and the branch configuration, up to projective change. Consequently our family has a two-dimensional image in quasi-polarized K3 moduli. By the local period map and the dimension of the lattice-polarized locus (20-r), a two-dimensional family with 18 fixed independent divisor classes cannot be generically of rank >=19. This use is about geometric generic rank, not all individual members. An exact rational specialization below also realizes rank 18.

In the rational quadratic space of signature (2,2) and square determinant just found, the adjoint connected group is PGL_1(B) x PGL_1(B) and its real period domain a product of two half-planes. Therefore, at the level of complex connected orthogonal moduli, this two-dimensional image dominates a component whose arithmetic quotients are commensurable with a product of the discriminant-six Shimura curves (with suitable level, finite maps and finite quotients). This clarifies the correct dimension of the sought moduli correspondence. It is not an explicit map on arithmetic moduli or a proof of descent to Q for arbitrary pairs of Shimura points.

## 4. A completely rational member with rigorous rank 18

Set b=6,s=-2,z=-19/4. Then

    a=-1/4, c=3/4, d=3/2, A=2,C=-4,D=4,
    u=-27/16, h=8/3, lambda=-361/27, k=-146/27.

The equation for z, the L6 formula and both tangencies are exact. The two affine conic intersections satisfy y=(9x+10)/19 and 3x^2+4x+12=0; they are nonreal conjugates. The two tangent points on L6 are (4,-2/19) and (-26/3,-20/19); neither is on another branch line. The two conic lifts are defined over the quadratic fields determined by -3 and 6, since a(a+1)=-3/16, A(A+1)=6. The same signed conjugation argument gives orthogonality here. The rational equation is

    27 w^2=x y (y-1)(x-6)(x+y+2)(27x-361y-146).             (2)

The twenty determinants of the six integral line triples are all nonzero and prime to 67; their exact list appears in verify.js. Thus the line configuration and its resolution have good reduction at 67: blow up the fifteen distinct relative crossing sections and take the normalized double cover branched along the disjoint strict transforms of the six lines. At odd residue characteristic this is smooth, and is the resolution used above. The p=67 reduction is not merely a point count on a singular model.

For q=p^n, all branch lines and nodes are rational over F_q. Write S_q=sum chi_q(27 times the product of the six integral linear forms) over P^2(F_q), since dividing by 27 has the same square class as multiplying. The singular plane cover has q^2+q+1+S_q points, and resolving the fifteen rational nodes replaces a point by a smooth genus-zero conic over F_q (q+1 points). Hence #X(F_q)=q^2+16q+1+S_q. The basic rank16 classes have trace 16q. The two differences have trace q(chi_q(-3)+chi_q(6)), from the exact splitting fields. Their rank-four orthogonal complement therefore has trace S_q-q(chi_q(-3)+chi_q(6)).

| q | affine sum | infinity sum | #X(F_q) | rank-four trace |
|---|---:|---:|---:|---:|
| 67 | 8 | -2 | 5,568 | -128 |
| 67^2 | 440 | -2 | 20,223,384 | -8540 |

Both quadratic characters are +1 at p=67. The counts were independently replayed: first a square-table calculation in F_67[u]/(u^2-2), and then a norm character calculation in F_67[v]/(v^2-3) using separately written code. They agree in both affine and infinity totals.

The second elementary symmetric coefficient is e2=((-128)^2-(-8540))/2=12462. Poincaré duality gives a weight-two reciprocal pairing. In rank four the determinant is ±p^4; the negative case would imply e2=0, so it is positive. Consequently the exact characteristic polynomial of the orthogonal complement is

    P(X)=X^4+128 X^3+12462 X^2+574592 X+20151121.

The normalized polynomial P(67Y) has no cyclotomic factor. verify.js divides exactly by Phi_n for each n with phi(n)<=4, namely n=1,2,3,4,5,6,8,10,12, and verifies all remainders nonzero. Hence no eigenvalue on the complement becomes 1 after Tate normalization and finite residue extension. Any further geometric divisor would contribute such an eigenvalue by the cycle class map; none can. Thus the geometric Picard rank of the reduction is 18, and specialization injectivity gives the same exact rank for the rational characteristic-zero surface, since we already constructed eighteen independent classes. No Tate conjecture or point-count-to-global-representation shortcut is required for this upper bound.

This certifies an actual non-split rank-18 rational K3, not only a complex period construction. It is a controlled validation of the family and the Clifford type.

## 5. What the control does NOT realize

The explicit rational K3 is not itself a full rational-trace Bianchi Asai realization over Q (for either sign), despite its division-QM6 lattice type. At good rational p=37,47 finite-field counts give the rank-four traces -48,48 and e2=814,94 respectively, nonzero; therefore determinant +p^4 at both. For an Asai representation of a rank-two rational-trace system over an imaginary quadratic field K, the normalized determinant is the quadratic character of K/Q (both Asai signs); thus a candidate comparison forces these primes to split in K. Write U=(e2+2p^2)/p and t=trace. At both primes U=96 and U±2t are 0 and 192. But a genuine rational-trace Asai split Euler factor requires U±2t=(A±B)^2 for the rational traces A,B at the two primes of K (v86). 192 is not a rational square. This is a proven exclusion for exact Q-realization in the prescribed rational setting, not an obstruction to realizing some system after further field or coefficient extension. At p=67 the same square test happens to pass (U=320, t=-128, giving 64,576), which illustrates why one successful local factor would not constitute a global match.

For future inversion, construct the arithmetic finite correspondence between this lattice-polarized period family and X_6 x X_6, or search rational b,s and z with exact signed Asai Euler filters, including the characters of the two conic differences. None of the point counts above verifies the v36 Bianchi target 2.0.19.1-1849.1-a. In fact the explicit rank-18 control is useful precisely as a negative arithmetic control: correct geometric Clifford type alone does not guarantee the rational trace property. A genuine realization still requires a different parameter and a global comparison theorem.

## Sources and status

- BCGP, [arXiv:1812.09269, §9.4.4–9.4.5](https://arxiv.org/pdf/1812.09269#page=263) (Nori rank-17 precursor and basic quadratic space).
- [v17](../v17-k3/), [v86](../v86-regular-polarized-asai/), [v87](../v87-rank18-qm-asai-projectors/).
- Related literature includes van Geemen–Sarti double-six-line constructions and Lombardo–Peters–Schütt, *Abelian fourfolds of Weil type and certain K3 double planes*, cited by BCGP for the X6 locus. We have not established whether this particular orthogonal double-pentagon family appears elsewhere; do not assert a global first construction.

The family formulas originated in the 6.3 research turn. The proof of orthogonality, precise rational specialization and 67-adic point-count certificate were separately audited (the rank certificate was added after the delegated turn). Exact checks are reproduced in verify.js. No proof of unrestricted geometric occurrence, rational arithmetic inversion, or external peer review is claimed.
