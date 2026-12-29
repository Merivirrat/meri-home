# v98 — Explicit extra-pentagon locus and p=59 search obstruction

30 December 2026. This continues v96/v97, aiming at the *full* p=59
factor for the known genuine QM6 target, not only the trace. Neither
search in this batch produces a new candidate full match. The new
algebraic geometric result is a simple description of all additional
five-line smooth conics tangent to the sixth line in the canonical
double-pentagon chart.

## 1. Continue the v96 two-fibration orbit with full testing

We use the exact v96 first-fibration multiplication following its
word 4887838. Multipliers m=1 mod 60 preserve the two local factors
of the original word by the known local point orders. The prior
search stopped at the first ±256 trace hit. We continued through
m=6001 without stopping, tested 101 multipliers, deduplicated by
the original v96 cyclic/conjugation key, and counted 27,648 regular
states. 840 pass the Hasse trace congruence; 24 pass exact ±256
rank-four trace. For all 24 we independently used the v97 precision-3
Cartier formula (S2=t2 mod 59³, because the two known conic
contributions at the squared Frobenius are 2·59⁴). Results:
20 give 89903; 4 give 190852; none gives the target 197814.
This excludes the complete specified bounded word/multiplier
search, and also the four earlier v95 p59 trace controls (all 89903).
The result does NOT exclude other words, larger multipliers,
other multisections, or the full parameter surface. No finite
number of local successes would itself establish global matching.

## 2. A new scalable geometric filter: all extra tangent pentagons

In the canonical norm chart normalize A=((u-1)²,1,1), possible
over the split field. Use x,y,z for the three components of the
trace-norm variable, and set a=(u-1)². The six rows are

    (1,0,0), (0,1,0), (0,0,1),
    (a,1,x), (1,z/a,1), (y,1,1).

Assume all triple minors are nonzero and
    x+y+z = u²+3,  xyz = (u²-1)².
A pentagon on five of the lines is a cyclic ordering up to reversal;
its vertices are intersections of consecutive lines. There are
12 cyclic orderings per omitted line, hence 72 total. We test the
existence of a smooth conic passing through those five vertices and
tangent to the omitted line. When its discriminant vanishes this
is a *necessary* test; smoothness must still be checked to construct
a divisor, and extra tangencies need NOT supply independent classes.

Here is an exact polynomial computation. For vertices P0,...,P4,
let Q1 be the product of the lines P0P1 and P2P3, and Q2 the product
of P0P2 and P1P3. Then
    Q = Q2(P4) Q1 - Q1(P4) Q2
is the desired conic if it is smooth. Restrict Q to the omitted
line, and take the discriminant of the binary quadratic.
If a smooth conic exists its five points are distinct and no three
collinear, the two pencil members are independent and the fifth
point does not lie in their common base locus. Hence restriction
is nonzero and normalization by common polynomial factors cannot
lose any such smooth conic. In the regular chart all discarded
factors of the resulting discriminants are nonzero triple minors
(or powers of a). The one residual exceptional factor
a²-a(x+y+z)+a+xyz equals -a*det(D), with D the three noncoordinate
rows, so is also nonzero. The scripts record these factors.

The cyclic norm symmetry permutes the three coordinate lines
and permutes the three noncoordinate lines. For the two omitted-line
representatives (6 and 3), the twelve discriminants reduce to
the same five types of additional condition and two identities;
the identities are the forced tangent pentagons already on this
double-pentagon locus. Thus there are twelve forced tangencies in
the 72-cycle list. Any additional smooth tangent pentagon requires
at least one of the following:

    u = ±2;
    P=(u⁴+12u²+12)/4;               P=xy+xz+yz;
    P=u⁴+3;
    some x_i=1±2u;
    some x_i is a root of
       X³-(4u²+6)X²+(4u⁴+12u²+9)X-4(u²-1)².

Here u=0 is already excluded by a triple minor, and u=±1 by
nonzero trace-norm components. Algebraic calculations are in
pentagon_symbolic.py & pentagon_reduce.py (omitted 6) and
pentagon_coordinate.py & pentagon_coordinate_reduce.py (omitted 3).
Their full outputs are included. An independent finite-field
implementation does not use those factored symbolic formulas for
the discriminants: it directly constructs the two conic pencil
members, restricts, and tests each of all 72 cycles. On 466 random
and extra-locus examples over F_(59²) all tests agree with the
union condition; 230 examples have exactly 12 vanishing
discriminants and 236 have 18.

## 3. A finite-field exclusion of the entire extra-pentagon locus in this chart

The target at q=59² has two normalized roots of unity 1,1, so
a Picard jump is a useful geometric guide. We now tested the above
additional-tangency locus directly instead of blind parameter
search. For P fixed, solve X³-(u²+3)X²+PX-(u²-1)²=0 over
the finite field and retain all choices of x. For distinguished x,
solve the two remaining coordinates by their sum and product.
For u=±2 try all x. These are exhaustive for the five types, using
finite-field quadratic root tables. Cyclic/conjugate equivalence
of the full model up to the known square Hilbert-90 coordinate
change justifies the canonical A and orbit reduction.
Check all twenty triple minors, signed tangency branch and
conic splitting nonzero before the exact trace filter.
No assumption that every candidate extra pentagon produces
an independent divisor is made.

For u away from 0,±1,±3 and distinct x components, 7,720
regular cyclic/conjugation orbits (all five types) were found;
96 passed ±256 mod59 Hasse filter and zero passed actual trace.
A separate supplementary enumeration allows repeated x or u=±3:
24 regular orbits, none passed even the Hasse filter.
Consequently the full target cannot occur on this extra-pentagon
locus of the regular finite chart, even up to quadratic twist
(since trace tested both signs).
This does NOT exclude arbitrary Picard jumps, or all configurations
in the chart: extra classes need not be pentagon-type classes.
The practical next step must use a different Picard-jump locus,
a moduli map or general finite-field search rather than repeating
extra tangent pentagons.

## Replay

The field arithmetic and v96 orbit code are carried forward as
base59.cpp and extend59_full.cpp. These files are project-derived
code; no data from third-party papers are redistributed.

    g++ -O3 -std=c++17 extend59_full.cpp -o /tmp/extend59-v98
    /tmp/extend59-v98 4887838 > candidates.csv 2> search.log
    g++ -O3 -std=c++17 cartier_args.cpp -o /tmp/cartier-args-v98
    # From parent directory, screen.py reads bianchi-v98/candidates.csv
    python bianchi-v98/screen.py
    python pentagon_symbolic.py > pentagon_symbolic.log
    python pentagon_reduce.py > pentagon_reduce.log
    python pentagon_coordinate.py > pentagon_coordinate.log
    python pentagon_coordinate_reduce.py > pentagon_coordinate_reduce.log
    python verify_pentagon.py
    g++ -O3 -std=c++17 extra_conics.cpp -o /tmp/extra-conics-v98
    /tmp/extra-conics-v98 > pentagon_hits.csv 2> pentagon_search.log
    g++ -O3 -std=c++17 extra_conics_boundary.cpp -o /tmp/extra-conics-boundary-v98
    /tmp/extra-conics-boundary-v98 > pentagon_boundary_hits.csv 2> pentagon_boundary_search.log

There is no new global target match or priority claim. See
[v97](../v97-cartier-full-Euler-and-algebraic-halfspin/) for the exact
target polynomial, fast Cartier formula, and geometric Picard rank proof.
