# v124 — A genuine obstruction to generalizing the six-line QM6 construction, and a two-Poncelet-triangle control

30 December 2026. This is a geometric extension attempt, independent
of the candidate global comparison v121. It establishes a restriction
on the six-line rank-18 K3 family, gives an exact two-dimensional
split-norm family as a control, and identifies what is needed for a
D14-type variant. It does not claim a new explicit QM10 model.

## 1. A necessary restriction on the quaternion algebra

For a resolution of a double plane branched on six lines in general
position, the rational orthogonal complement of the sixteen basic
divisor classes, with bilinear form divided by2, is
    M' ≅ U² ⊕ <-1,-1>.
This is the classical six-line calculation in Paranjape, Compositio
Math. 68 (1988), Lemma 1; the integral model is described in
[Schlickewei, thesis, Proposition 2.2.1.1](https://cvg.cit.tum.de/_media/spezial/bib/schlickewei_phd.pdf#page=54),
and in the v92 lattice convention.

Suppose the geometric Picard rank is18 and the rank-four
transcendental complement T' has rational square discriminant
(as required for its even Clifford algebra to be B×B). The
additional two-dimensional rational divisor complement in M'
is negative definite. Its discriminant is also square,
since the determinant class of M' is square and the two
spaces form a rational orthogonal direct sum. Diagonalization
and rescaling its second basis vector give <-a,-a>, a∈Q_+^*.
Now
    <-1,-1,a,a> ⊕ <-a,-a> ≅ U² ⊕ <-1,-1>.
By Witt cancellation,
    T' ≅ <-1,-1,a,a> = −Nrd((-1,a)_Q).
Consequently the quaternion half-spin algebra is B=(-1,a).
It is **split by Q(i)**, and in particular cannot ramify
at any prime p≡1 mod4, where −1 is a local square.

This is a real limitation of this *particular* six-line
rank18 square-discriminant geometric realization method:
it cannot realize a B of discriminant10, 15, or26, or
any other discriminant containing a prime congruent1 mod4.
It does not say that these quaternion algebras cannot
occur in rank-four T of a different K3 family. The v87
rational lattice constructions have no such restriction.
QM6, QM14 and QM38 are not excluded by this obstruction.
Conversely at the rational quadratic-form level an indefinite B
whose ramification places are all nonsplit in Q(i) contains Q(i)
by the quaternion embedding theorem, hence has presentation
(-1,a), a>0. Its binary complement <-a,-a> embeds in U²
with complement <a,a>. Finding a regular six-line period point
with this lattice still requires avoiding the forbidden mirrors
and is not implied merely by that rational embedding.

The obstruction also explains why simply replacing the
pentagon conic axes (square −6) by triangle conic axes
(square −10) does not produce QM10. The resulting B is
(-1,5), split since 5=1²+2². We give an actual geometric
control of this attempted extension.

## 2. Simultaneous Poncelet triangles, an explicit split family

Take C1 diagonal(1,1,1) and C2 diagonal(1,λ,λ^-1), with
λ²−3λ+1=0 (so λ+λ^-1=3). Then
    det(C1+t C2)=(1+t)(1+3t+t²)=1+4t+4t²+t³.
Both this pencil and its reverse satisfy the classical
Cayley triangle condition that the coefficient of t²
in the normalized square-root expansion vanishes.
See Cayley's criterion as stated in Hungerbühler et al.,
[Closed chains of conics carrying Poncelet triangles,
Theorem 4.1](https://doi.org/10.1007/s13366-016-0327-1).
Thus under the Poncelet porism we can choose one triangle
inscribed in C1 and circumscribed about C2, and another
inscribed in C2 and circumscribed about C1. Their six
sides are our branch lines.

The explicit pair at p101 has λ=24, λ^-1=80. The script
poncelet_conics.py enumerates tangential edges between
conic points and triangle cycles, finding 14 triangles
of each type. A valid pair of unordered triples of lines
(row coordinates) is
    (1,3,71), (0,1,93), (1,98,30),
    (1,17,35), (0,1,10), (1,84,66).
All twenty triple minors are nonzero. The C1∩C2
points are (11,22,1),(11,79,1),(90,22,1),(90,79,1);
none lies on any branch line. Restrict the product of
six branch forms to each conic using its explicit
degree-two rational parametrization. The resulting
degree-twelve functions are constant times exact
squares; the finite constants are 26,73. Evaluate
the two square roots at the four intersection points,
correcting the projective scale cubically. Their
relative signs, up to the common initial choice,
are (1,−1,1,−1). Thus the two difference classes
are orthogonal (intersection 2 times sum of signs).

This lifts to algebraic characteristic-zero data:
lift λ and starting vertices of the two triangles
from p101 to algebraic points on the smooth conics,
and choose tangent lines lifting the residue tangents.
The Poncelet condition closes the triangles; all open
regularity conditions checked in the finite example
persist. Along the smooth conics, intersections with
the branch arrangement are three pair vertices and
three tangencies, so the branch restrictions remain
squares over the algebraic closure. Choice of signs
after adjoining constants preserves the four relative
intersection signs by specialization. Resolving the
double plane gives each conic two smooth rational lifts
meeting at three tangent points, hence difference
square −4−2·3=−10. They are orthogonal to the sixteen
basic classes (the two lift intersections with each
basic class are equal).

The space of pairs of Poncelet triangles on the fixed
conic pair has dimension2 (each is a finite cover
of its starting-point conic, modulo cyclic choices).
The map to six-line configurations modulo projectivities
has finite generic fibers. In fact a conic through the
three nodes of one triangle, normalized to the axes,
has form AXY+BYZ+CZX. The three tangency equations
to the remaining lines are homogeneous quadrics in
(A,B,C). At the above finite arrangement their full
compact projective solution schemes are a single point
each: Groebner chart computations in finite_fiber.py/log
give (B/A,C/A)=(-1,41) and (-1,-37), with no other
projective chart points. By proper upper semicontinuity
the generic fiber of the conic-fitting conditions is
zero-dimensional. The two fixed conics with distinct
simultaneous eigenvalues have finite common stabilizer.
Thus the geometric polarized K3 moduli image is
two-dimensional. The independent two new classes
give rank at least18, and the rank≥19 polarized
K3 period loci have dimension at most1, so the
generic rank is exactly18.

It therefore supplies a concrete family with T' split
as <-1,-1,5,5>, rather than division QM10. It is an
informative positive geometric control for the obstruction.

## 3. A viable higher-curve design for D14 (not constructed yet)

The above obstruction allows D14, since (-1,7) has
ramification at 2 and7. But a smooth conic difference
axis cannot have square −14 in the regular six-line
setting. A conic can meet branch lines in pair nodes
and tangencies: each line has total intersection
degree2, so the graph of pair nodes is a union of
cycles on participating lines with others tangent.
The possible number of pair nodes k is 0,3,4,5,6,
and tangencies are 6−k. The difference squares
are −16+2k, giving a=8,5,4,3,2; only a=3 gives
the division algebra (-1,3). Thus to reach a=7 one
needs a higher splitting curve or different basic
lattice.

For a rational nodal plane curve of degree d, let δ
be its number of ordinary self-nodes, all off the
branch arrangement. Suppose the branch intersections
are k transverse visits to two-line nodes and
m=3d−k ordinary tangencies, so the restriction is
a square on the normalization. Let s of its δ
self-nodes have opposite lift signs on the two
branches. Then the lift components have arithmetic
genus δ−s, so self-intersection 2(δ−s)−2,
and mutual intersection m+2s. Their difference has
square
    4δ−4−2m−8s.
For a nodal rational cubic δ=1, if k=6 and m=3,
and its own node lies off the branch and has opposite
signs (s=1), the difference class has square −14.
The six pair-node graph can be a triangle on three
lines, each with one attached leaf: degrees 3,3,3,1,1,1,
with one tangency on each leaf. This makes all
line intersections degree3 and each branch intersection
even on the cubic normalization. Two orthogonal
such splitting cubic axes could yield a D14 K3
family of the required norm type. The existence of
a regular pair satisfying all curve singularity and
lift-sign constraints is not yet established; this
is a concrete target, not a claim of a new model.
