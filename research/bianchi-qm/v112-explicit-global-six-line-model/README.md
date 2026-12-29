# v112 — A global explicit six-line QM6 candidate, with full Euler-factor matches

30 December 2026. Root calculations and independent GPT-6.2
Astra Ultra checks. **A concrete characteristic-zero sextic
equation over the fixed cubic subfield F0 has now been obtained.**
Its twist by -43, restricted to F=K F0, has the expected
ordered field, exact geometric Picard rank 18, and matches the
known v36 independent QM6 target in the complete local Euler
factor at 18 tested degree-one places (12 rational primes).
There are also 99 exact first-trace matches over 33 primes
below 1000. This is strong evidence for the global occurrence
of that known target in this explicit model. A rigorous
global isomorphism of compatible systems/cycle certificate
is **still outstanding**. We do not claim a new Bianchi
eigensystem realization or proof of generalized Eichler–Shimura.

## 1. Exact normalized branch equations, no numerical unknowns

Put
    b³+172b−516=0, F0=Q(b), h=(181+3b+b²)/9,
    Z(T)=T⁴−(4h+2)T²+(40h/3)T+1−4h.
Let a,b1,c,d be its four roots (b1 is not the base b).
Its irreducibility over F0 and square discriminant are
verified exactly by zfield.py. The cubic resolvent splits
over E0=F0(alpha), alpha³+alpha²−14alpha+8=0, and its
three roots have explicit b^i alpha^j coordinates in
resolvent_E0.json. The resolvent field has degree3:
the quartic's A4 splitting group has a C3 quotient;
the three resolvent roots are not in F0 (verified by
the alpha coefficients). Thus the splitting group is
A4 and the splitting field has degree12 over F0.

The exact candidate in v111 simplifies to
    u=1−a b1,   l=u/(a+1)²,
    v=l(1−a c), s=l(1−a d).
Use normalized lines
    X, Y, Z, X+Y+Z, X+uY+vZ, X+sY+lZ.
These are algebraic formulas over the splitting field.
Indeed if w is any other root of Z, the identity
    U=1−a w
satisfies the cubic
    U³−(a²+3)U²+(a⁴−4h a²+3)U−(a²−1)²=0
by reduction modulo the two quartic relations. The three
values have this elementary symmetric polynomial
(the product identity also follows from
a⁴ Z(1/a)−(1−a²)^3=a² Z(a)=0).
Consequently
    u=l(a+1)²,  sv=l(a−1)²,
    s+v=l(a²+3−u).
In the v90 notation P=sv, Q=l, R=u, T=s+v+lu,
these imply both tangent equations and
2T=P+R+4Q, the signed orthogonal branch, exactly.
The independently reconstructed squared bracket orbit
polynomials of v111 are satisfied identically as
checked by both Groebner calculations.

The actual splitting field over K F0 is exactly the
v105 shift0 graph field, not just a field that has the
same degrees. In E0 the squared pair sums of the quartic
roots are the three resolvent roots plus 4h+2. Embed E0
into the earlier E=LL^c by the exact v105 t,u variables:
the anti-diagonal invariant t*u+g(t)g⁻¹(u)+g²(t)g⁻²(u)
has polynomial x³−x²−57x+121 and generates the cubic
R=Q(alpha). The file E0_embedding.json gives that
change of basis. compare_graph_field.py proves in
E0 that the three pair-sum squares differ, by explicit
nonzero squares, from the three matched products
d_i(t)d_i(u) of v103/v105 shift0. The pairing order
is 0→1,1→0,2→2, and the exact square roots are in
graph_comparison.json. Thus the graph field is the
desired normalized joint mod2 quotient, not either
of the other two fields.

## 2. Split plane descent with a short norm equation

Write (X1,Y1,Z1) for the normalized coordinates just used.
The three opposite nodes of the branch-line permutation are
(0,-v,u), (1,0,-1), (-s,1,0).
Use them as coordinate columns, so
    (X1,Y1,Z1)=(Y-sZ, -vX+Z, uX-Y).
The six branch lines are in three pairs, with slopes
    Y/Z: s, (s-u)/(1-v);
    Z/X: v, (v-u)/(1-s);
    X/Y: 1/u, (1-l)/(sv-lu).
Let a_i be the pair means, and
r_i=((slope1-slope2)/(slope1+slope2))².
All these quantities are nonzero in the regular locus.
Direct algebraic computation gives
    a1 a2 a3 = 5/8,
    r_i roots of
       r³−(27−6b)r²/25+(b²−12b+27)r/25−(b−3)²/25=0.
Both identities were proved independently by arithmetic
in the splitting field. axis_squares.py now checks them
directly along with the exact conic signs and line action.
The r_i are fixed by the normal V4 and permuted cyclically
by C3, hence belong to E0.

Here is the explicit global model. Let
    alpha³+alpha²−14alpha+8=0,
    sigma(alpha)=4−3alpha/2−alpha²/2,
    r = (2alpha² b²−21alpha² b+10alpha b²−57alpha b
                       −16b²+12b+774)/2150,
    gamma=−3+4alpha+alpha²,
    beta= (5/4)(1−r)/gamma.
The chosen r belongs to E0 and satisfies the stated cubic.
The norm of 1−r is 16/25, and the norm of gamma is 2
(by the cubic resultant), hence N_E0/F0(beta)=5/8.
In base coordinates U,V,W, define
    X=U+alpha V+alpha² W,   Y=sigma(X),   Z=sigma²(X).
Then the descended sextic is
    f(U,V,W)=N_{E0/F0}((Y−beta Z)²−r beta² Z²),
and the candidate with the comparison twist is
    **y² = -43 f(U,V,W).**
The norm is an ordinary homogeneous ternary sextic
over F0. Expanded coefficients are in global_models.json
entry model_minus, and 40000 f is an integral polynomial
over Z[b]. Since 40000=200², one may use
y²=-43*(40000 f) over F0 instead. The formula above is
much shorter than the 84 coefficient terms of its expansion.

To justify the orientation, choose the real embedding
b≈2.86349 and alpha≈2.88824. The ratio triple associated
to the selected normalized chart is
(.0361630557, .0725685950, .2840303599). The other two
alpha roots and inverse cyclic generator give exactly
this order; the opposite cyclic order is accounted for
by exchanging the pair order/orientation. This can be
checked with isolating intervals of the two cubics;
no equality of approximate real numbers is assumed
in the algebraic identity. Both association orderings
are also accommodated by interchanging the two other
roots c,d in the compact chart.
A diagonal coordinate scaling takes the three means
a_i to the three conjugates beta_i of beta, since
the product of each triple is 5/8. Explicitly the
required three cyclic ratios of scalars multiply to 1.
The squared relative differences remain fixed, so
the resulting line pairs are exactly the norm sextic
above. This provides a split F0 plane, not just
existence after unspecified extension. It does not
yet identify any target local system.

## 3. Exact Galois action and the two divisor axes

Every even permutation of a,b1,c,d induces a line
permutation in the pointwise-pentagon A4. The code
axis_squares.py performs the 12 exact normalizations
by Cramer's determinants in the nested multiquadratic
splitting field. The group H0 is identified by
fixing the two star-code pentagon classes, as in v89.
For every even root permutation there is a unique
matching H0 normalization, recorded in
exact_line_permutations.json.

No assumption about signs of the conic lifts is needed.
The original branch product becomes
    C0 times a square times the descended norm sextic,
    C0=(1-v)(1-s)u(lu-sv).
This follows by multiplying the three line pairs in
triangle coordinates and applying the diagonal scaling
(the coordinate scale product enters squared).
In the v88 conic normal form the actual twist scalar is
the original normalization scalar divided by C0.
Straight substitution yields the two split-conic square
constants
    C1= l v² (u-v)² /
         [u³(s-1)(u-1)²(-lu+sv)]
    C2= l (u-v)(v-1) /
         [u v(s-1)(u-1)²(-lu+sv)].
We computed square roots of both exactly in the
splitting field, constructed as E0(sqrt(m1),sqrt(m2))
from the resolvent pair sums. The nested quadratic
square-root algorithm uses the norm of p+q sqrt(m)
and a square root in the preceding field; every
returned root is verified by squaring. Explicit
square roots in the 36-dimensional tower basis are
in axis_square_witnesses.json. Both association
orientations pass the exact check.

Thus the two axis characters are trivial on the
splitting field and are quadratic characters of A4
over F0. The group A4 has no nontrivial quadratic
character. **Both axes are Galois-fixed over F0.**
This is why all first traces below are exact rank-four
traces (not just necessary sign options). Together
with the line/exceptional classes and signed orthogonal
difference axes, the geometric lattice already has
rank at least18.

## 4. Regularity and exact geometric Picard rank

For the three cyclic slope pairs beta_i(1±sqrt(r_i)),
r_i=0,1 and vanishing coefficients are excluded at
all finite places away from {2,3,5,19,43}: the norms
of r and 1−r are respectively (b−3)²/25,16/25 in
F0 and N_Q(b−3)=−27; the beta norm is 5/8.
The only other triple concurrence is a product of
one slope from each pair equal to 1. Its exact
degeneracy product over the eight signs is
    product (5*product_i(1±sqrt(r_i))−8)
       = -65536*(226b²−732b+243).
Its absolute norm has prime support {2,3,7,19}.
regularity.py computes this polynomial and norm
by symmetric polynomial reduction. Including the
defining field discriminants, coefficients and
Vandermonde determinant, the explicit model has
regular six-line reduction, smooth simultaneous
resolution and unramified l-adic cohomology for
all other rational residue characteristics.
This is a sufficient bad set, not necessarily minimal.

At p61 and each b root in F0, the full reciprocal
rank-four polynomial below has e2=6832, trace ±45
and normalized pair quadratic discriminant 4465,
nonsquare. A normalized reciprocal pair trace would
be an algebraic integer if an eigenvalue divided by
61 were a root of unity; its degree-two field trace
is ±45/61, not integral. Thus no additional geometric
divisor can appear in the finite-field complement.
The model has geometric Picard number exactly18
at these reductions and over characteristic zero by
specialization (no Tate conjecture needed).

## 5. Exact same-global-model point counts and quadratic twist

All counts below are on the **same explicit norm model**,
not separately selected local configurations. For
q=p or p² let S_q be the projective quadratic-character
sum of the untwisted sextic. The base rank16 action
cancels the known point-count contributions and the
two axis classes are fixed by §3. Hence
    t1 = S_p - 2p,  t2 = S_p² - 2p².
The subscript p² here denotes the character sum
over F_(p²), not the square of S_p.
The target rank-four tensor factors at degree-one
primes split in K are
    target t1 = a_p a'_p,
    target e2 = p(a_p² + a'_p²) - 2p²,
    target t2 = target t1² -2 target e2,
where a_p,a'_p are half-traces from the known v36
QM genus-two sextic. A scalar twist multiplies t1
by its quadratic character and preserves t2 and e2.

For E0/F0 split at the place, use triangle coordinates
and three quadratic factors. The affine sum away
from the axes is a multiplicative convolution of
three cyclic character lists indexed by F_q^×.
Compute it via a number-theoretic transform with
modulus 998244353, primitive root3; zero-padding and
cyclic wrap recover each coefficient exactly, since
each convolution coefficient is bounded by q−1
and the modulus exceeds 2(q−1) for all tested q.
The axis/infinity corrections are explicit. For
q=p we independently checked direct brute character
summation in the triangle model. For inert E0 at p61
use the expanded ternary sextic and exact Horner
arithmetic over F61². Independently re-counted p61
and p137 full factors on the global sextic.

Representative full factors (first b place, also
all three b places for the first three primes):
| p | b | S_p | S_p² | target t1 | target e2 |
|---:|---:|---:|---:|---:|---:|
|61|6|167|-4197|-45|6832|
|137|84|530|37862|-256|32606|
|199|55|438|193038|-40|-56118|
|389|105|938|656558|-160|-164158|
|457|108|834|879270|80|-227586|
|643|257|1398|2158878|112|-659718|
|653|297|1226|470030|80|194594|
|727|392|1458|3159558|-4|-1051242|
|809|232|1298|2967878|-320|-778258|
|881|55|3170|1423910|1408|1055438|
|919|210|866|57030|-972|1288438|
|947|360|2054|4732190|160|-1456486|

All listed e2 are nonzero; reciprocity therefore forces
positive determinant and uniquely gives the entire
degree-four factor from t1,t2. The quadratic character
of -43 changes the model first trace to the target
in all 18 tested degree-one places. An independent
direct prime-field enumeration at **all 99** degree-one
places over the 33 split-K primes below 1000 outside
the sufficient bad set likewise gives exact first-trace
equality after this twist, because §3 proves the axes
fixed. The possible alternative squareclass 817 is
the same over K. No fitting is asserted as proof
of global equality.

The comparison to date is consequently far stronger
than the separate local realizations of v106/v107.
However a finite list of good Frobenius matches does
not prove equality of two compatible systems without
a proved covering/test theorem. A finite Faltings–Serre
criterion or actual algebraic half-spin/cycle comparison
is needed next. In particular, this construction is
for a known QM pair, not for missing Bianchi geometry.

## Reproduction and files

compact_candidate.py, zfield.py, embed_R.py,
compare_graph_field.py and verify_u_map.py give exact
field arithmetic; axis_squares.py gives exact conic
square roots, slope identities and projective line
permutations. triangle_descend.py expands the sextic
(its model_minus is selected as explained).
regularity.py checks the discriminant product.
count_inert61.cpp uses inert61_coeffs.txt.
split_local_counts_exact.py and split_more.py carry out
the remaining complete-factor tests, exact NTT.
twist43_primes.py gives the finite degree-one trace
tests. Run the scripts with Python 3/SymPy/NumPy
and compile the C++ count with -O3. Some scripts
read v103, v105 and v111 data; corresponding earlier
public folders are listed in their READMEs.

Independent internal proof checks and counts do not
substitute for external peer review or a comprehensive
priority search. No new OpenAI preprint is used as
an established theorem in this explicit arithmetic.
