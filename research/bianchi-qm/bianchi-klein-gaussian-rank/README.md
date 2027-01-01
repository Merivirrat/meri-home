# Genuine Gaussian Bianchi control: two independent rational divisor classes

Consider K=Q(i), the genuine non-CM, non-base-change benchmark elliptic
curve E0:y²=x³+(-2-i)x-1-i, conductor norm20992, from v425/v427.
Let C be its direct level-seven Klein quartic (exact source identification
in v430). We prove the Mordell--Weil rank of J=Jac(C) is at least two
over K; this is not an upper bound or complete point classification.

Two known curve points are P0=[0:1:0], P1=[-1:1:1] (the latter
corresponds to the 2-isogenous neighbor, v430).
The exact Hessian intersection has no point at infinity and gives an
irreducible relative degree24 polynomial for the x-coordinates of its
24 ordinary flexes. The y-coordinate is recovered from a linear gcd.
Following Poonen--Schaefer--Stoll, Prop.11.1, the fourth intersection
with the flex tangent gives a cyclic triangle. The unique cubic with
intersection multiplicity exactly two at each of its three ordinary
flexes and exactly three at P0 has as residual a noncollinear
degree-three K-divisor R. The exact resultant and gcd calculation
gives a particularly simple formula:

    R: 5x³+(2+i)x+4(1+i)=0, y=x², z=1.

The divisor relationship is 2T+3P0+R∼3H and 4T∼3H, whence
G0=[R−3P0]=[2T−6P0]. Its Kummer class lies in the kernel of the
fake map associated with the triangles and is not zero: its true
cohomology cocycle is the triangle cocycle [σT−T], and transitivity
of the eight triangles precludes the trivial true class while the
fake class vanishes (PSS Prop.11.3–11.4, whose finite Galois-set
argument applies over K in characteristic zero). The transitivity
holds since the full relative 24-flex polynomial is irreducible.

For G1=[P1−P0], move the divisor by div(x/(y−z)); the lines meet
the two specified points transversely. Evaluate the triangle cubic
on the two residual degree-three divisors by exact resultants.
The resulting field element representing the fake descent class
is nonzero. To see that it is not a scalar times a square, reduce
at the Gaussian degree-one prime (433,i−179), where the relative
flex polynomial and the evaluation expression have unit
denominators and separable reduction. The six degree-one flex
roots are 193,202,221,229,257,315, with quadratic residue
symbols −1,−1,+1,+1,+1,−1. A scalar from K would have the
same sign in each degree-one residue field after dividing out
squares (and cannot have odd valuation since all evaluations
are units). This disproves a scalar squareclass. Consequently
G0,G1 are independent modulo 2.

The model has smooth reduction at both places above 5 and 13,
as checked by exact Groebner tests. Exact extension point counts
give #J at the two places above 5 equal to 156 and 216 (gcd12); their reductions exclude all
prime-to-5 torsion except possible 2- and 3-primary groups.
At the place (13,i−5), #J=2198, prime to3 and5. Thus only
2-primary torsion could remain, which is excluded because
the full PGL2(F7) action on the eight triangles gives
J[2](K)=0 (v428 finite-module calculation). Consequently
J(K) has no torsion and the two classes give rank ≥2.
No Mordell--Weil finite-index basis is claimed until an upper
bound is proved. For future application of the v431 joint sieve,
p=13 is a convenient small prime: both local groups (orders
2198 and2744) are prime to13. The prime p=5 also satisfies the prime-to-p group-order
condition (156 and216), but its x^4 coefficient vanishes
at one of the two places and the jet chart requires care.

All number-field and finite-field arithmetic above is exact,
not numerical rank estimation. This is a control step supporting
the inverse algorithm, not a new elliptic isogeny class.

The four counts at the primes above 5 and 13 were independently
recomputed by verify-count.cpp, exhaustively enumerating all affine
and infinite projective points in explicitly constructed finite
fields of degrees 1,2,3. In particular at (5,i−3) the point
[1:0:0] at infinity must be counted in every extension, even though
its value before reduction is a nonzero multiple of5. The corrected
counts [6,56,126] and #J=216 match the independent direct enumeration.
