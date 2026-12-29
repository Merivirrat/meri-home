# v126 — Alternative double-plane families for quaternion discriminants not accessible to six lines

30 December 2026. A geometric construction and rational quadratic-form classification. The two branch strata, exact rational nonemptiness witnesses, and specialization argument below are independent of conjectural automorphy. They do not identify a K3 surface with a specified Bianchi system.

## 1. Statement

Write $V(c)$ for a rational quadratic space $V$ with its bilinear form multiplied by $c$; this is a rescaling, not a quotient lattice. Let $U$ be the rational hyperbolic plane.

Consider these two families of double covers of $\mathbf P^2$, resolving their rational double points.

* **Family $\mathcal F_2$:** the branch sextic consists of a smooth conic and four lines in general position. Exactly one line is tangent to the conic at one point, with multiplicity two. All remaining intersections of different branch components are transverse, no three components meet, and no intersection of two lines is on the conic.
* **Family $\mathcal F_3$:** the branch sextic consists of two smooth distinct conics and two distinct lines. The two conics meet with local intersection multiplicity three at one point and transversely at a second point. All other intersections are transverse, and no three components meet.

Each family has four dimensions of projective moduli. The resolved surfaces are K3 surfaces. The hyperplane class and exceptional curves span a rank-sixteen nondegenerate Néron–Severi subspace $L_{\rm bas}$. The very general geometric Picard number is sixteen, and the rational quadratic form of its orthogonal complement is

$$
 M_d:= L_{\rm bas}^{\perp}(1/2)\cong U^2\oplus\langle-1,-d\rangle,\qquad d=2,3.
$$

For any geometric Picard-eighteen member with square determinant of its rank-four rational transcendental form, there is a positive $a\in\mathbf Q^\times$ such that

$$
 T(X)_\mathbf Q(1/2)\cong \langle-1,-d,a,ad\rangle
       =-\operatorname{Nrd}_{(-d,a)}.
$$

In particular its two rational even Clifford factors are the quaternion algebra $(-d,a)$, which contains $\mathbf Q(\sqrt{-d})$. Conversely, **every indefinite rational quaternion algebra containing $\mathbf Q(\sqrt{-d})$** occurs as these two Clifford factors on some member of $\mathcal F_d$ of geometric Picard number eighteen over a number field. The converse is existential for the arithmetic parameters, not a prescribed-eigenform construction.

Consequently $\mathcal F_2$ admits rank-four quaternion-norm transcendental forms of quaternion discriminants $10$ and $26$, and $\mathcal F_3$ admits discriminant $15$. These discriminants are excluded in the square-determinant Picard-eighteen six-line family by the earlier $d=1$ calculation.

## 2. Nonempty explicit branch strata and singularities

### 2.1. Four lines and one tangent conic

Take the smooth conic $C: yz-x^2=0$ and four lines with coefficient rows

$$
 (0,1,0),\ (1,1,1),\ (2,3,5),\ (3,7,2).
$$

The first line $y=0$ has exactly double contact with $C$ at $[0:0:1]$: under the parametrization $[x:y:z]=[uv:u^2:v^2]$, its restriction is $u^2$. None of the other three lines contains this point.

For each other line the conic-dual tangency test (the adjugate of the nonsingular symmetric matrix of $C$, evaluated on the line coefficients) is nonzero. The four triple-line determinants are $-3,1,11,-13$; the values of $C$ at the six pairwise cross products of line rows are $-1,-25,-4,-7,-21,-786$. Thus the six line-line crossings and six remaining conic-line crossings are distinct ordinary nodes, and the specified tangency is the only nontransverse contact. These are exact rational nonvanishing witnesses, replayed in regularity.py.

### 2.2. Two conics with third-order contact and two lines

Take

$$
 C: yz-x^2=0,\qquad D: yz-x^2+xy=0.
$$

Their symmetric-matrix determinants are both $1/4$. Restricting $D$ to $[uv:u^2:v^2]$ gives exactly $u^3v$. Thus they have intersection multiplicity three at $P=[0:0:1]$ and one at $R=[0:1:0]$. Both are smooth there, so these intersection multiplicities certify the required contact and transverse crossing.

The two lines $(1,1,1)$ and $(2,3,5)$ avoid $P,R$, are transverse to both conics, and their pair intersection has conic values $-7,-13$. The four conic-dual tangency test values are $3/4,1,14,51/4$, all nonzero. This checks the entire open incidence condition: four distinct line-conic crossings on each of the two lines, one line-line crossing, and one transverse conic-conic crossing. Hence there are ten ordinary nodes and exactly one third-order contact. The calculations are included in regularity.py.

### 2.3. Resolution and relative families

In characteristic zero, two smooth local branch components with intersection multiplicity $m$, and no third component through the point, may be written in formal local coordinates as $y=0$ and $y-f(x)=0$, where $f(x)=x^m$ times a unit. The other branch factors are units. After taking a square root of the unit locally, the double-cover equation is $w^2=y(y-f(x))$. Changing variables to $2w\pm(2y-f(x))$ expresses its singularity as $UV=x^{2m}$ times a unit. Thus it has type $A_{2m-1}$: transverse crossings yield $A_1$, ordinary tangency yields $A_3$, and third-order contact yields $A_5$.

The only singularities are therefore:

|family|ordinary $A_1$ singularities|higher singularity|
|---|---:|---|
|$\mathcal F_2$|12|$A_3$|
|$\mathcal F_3$|10|$A_5$|

The branch divisor has degree six, so the standard double-cover canonical-bundle formula gives trivial canonical class, because $K_{\mathbf P^2}+\mathcal O(3)=0$. The pushforward of the structure sheaf is $\mathcal O\oplus\mathcal O(-3)$; its first cohomology vanishes. These rational double points have crepant minimal resolutions preserving $H^1(\mathcal O)$. Thus the resolved projective surfaces are K3 surfaces.

All required regularity conditions (smooth conics, distinct components, transverse ordinary crossings, exact contact order, absence of other incidences) are open in their respective branch strata, with the exact examples above proving nonemptiness. Mark the designated contacts and all pair-intersection points, taking finite covers étale on this open. In families the singular sections have the indicated fixed local types. Simultaneous resolution by the usual successive blowups gives smooth proper projective families after shrinking if necessary. Indeed, in the completed relative local ring the equation has form $UV=X^{2m}$ up to a unit, by the same coordinate change: smooth marked components permit relative formal coordinates, and their prescribed contact order implies that the initial coefficient of the contact power series is a unit. Blowing up the relative singular section leaves $U'V'=X^{2m-2}$ in the $X$-chart and smooth other charts. Repeating resolves the singularity. The other singular sections are disjoint. Each center is a relative section or a marked finite étale union of sections. These algebraic blowups have these smooth relative local charts and resolve each fiber; auxiliary finite marks for the exceptional components do not change dimensions.

## 3. Dimension and generic Picard number

A smooth conic has a five-dimensional parameter space. For $\mathcal F_2$, its designated tangent moves in the one-dimensional dual conic, and the other three lines have two parameters each. Thus the branch parameter space has dimension $5+1+3\cdot2=12$. The projective stabilizer is finite: the four lines in general position, viewed as dual points, form a projective frame, so their ordered stabilizer is trivial.

For $\mathcal F_3$, fix $C$. The moving contact $P\in C$ has dimension one. Restriction of quadratic forms to $C\simeq\mathbf P^1$ is the surjection

$$
 H^0(\mathbf P^2,\mathcal O(2))\longrightarrow
 H^0(C,\mathcal O_C(2))\cong H^0(\mathbf P^1,\mathcal O(4)).
$$

Its kernel is the equation of $C$. Requiring vanishing to order at least three at a fixed $P$ imposes three independent linear conditions, giving a three-dimensional vector space (projective dimension two) of candidate second conics. The exact-order-three, smoothness and fourth-transverse-contact conditions give an open therein, nonempty by Section 2.2. The contact point is unique, so there is no extraneous parameter. Two additional lines give four more parameters, for total dimension $5+1+2+4=12$.

A projective automorphism stabilizing the ordered two conics fixes their order-three and transverse intersection points separately. On the first conic it also preserves the two points of intersection with the first transversal line, distinct from the contacts. The action on that pair has at most two possibilities and its kernel fixes at least three distinct points of the conic, hence is trivial on the conic and therefore on the plane. Thus the stabilizer is finite.

Dividing by the eight-dimensional projective linear group gives four dimensions in both cases. This is also the dimension of the image in quasi-polarized K3 moduli: let $h$ be the pullback of a general line through the singular double plane and resolution. The class is nef and base-point-free, $h^2=2$, and the complete linear system $|h|$ has three independent sections by the double-cover pushforward $\mathcal O\oplus\mathcal O(-3)$ (twisting by $\mathcal O(1)$ gives no extra section). Its morphism reconstructs the double-plane map and branch sextic via Stein factorization. Therefore the branch arrangement up to projectivity can be recovered from the K3 surface with marked class $h$; ordering components introduces only finite ambiguity.

The exceptional curves and $h$ are independent: the exceptional intersection matrix is a sum of negative definite root lattices, while $h$ is orthogonal to them with positive square two. The rank is $1+12+3=16$ for $\mathcal F_2$ and $1+10+5=16$ for $\mathcal F_3$. After locally marking them, the period map takes values in the type-IV domain of their rank-six orthogonal complement, of dimension four. Since the quasi-polarized moduli image has dimension four, local Torelli yields an analytic open image in this type-IV domain at a point of maximal differential rank in characteristic zero. One can take a local slice to projective equivalence and use the ordinary marked K3 period map there. The rank-six complement of signature $(2,4)$ has no additional rational algebraic class at periods outside the countable union of proper rational Hodge hyperplanes. Thus the very general member and geometric generic member have Picard number exactly sixteen.

This uses local Torelli, not an assumption that every period belongs to the branch stratum.

## 4. Rational lattice calculation

We work over $\mathbf Q$; primitive saturation of the displayed algebraic classes does not change their rational orthogonal complement.

The K3 lattice is $\Lambda=U^3\oplus E_8(-1)^2$. Each rational $U(1/2)\cong U$, and rational $E_8$ is the standard sum of eight squares (its usual realization as a lattice in $\mathbf Q^8$). Scaling a pair of entries $-1/2,-1/2$ by the change of basis with columns $(1,1),(1,-1)$ gives $-1,-1$. Hence the Witt class of $\Lambda(1/2)$ is $\langle-1\rangle^{16}$, with hyperbolic terms omitted.

For either $d=2,3$, the displayed basic lattice has rational form

$$
 L_{{\rm bas},\mathbf Q}=\langle2\rangle\oplus\langle-2\rangle^{16-2d}\oplus A_{2d-1}(-1).
$$

In $\langle-1/2\rangle^{2d}$ the coordinate-sum-zero subspace is $A_{2d-1}(-1)(1/2)$, with complement generated by the all-ones vector of norm $-d$. Since $\langle-1/2\rangle^{2d}\cong\langle-1\rangle^{2d}$ as above, in the rational Witt group

$$
 [A_{2d-1}(-1)(1/2)] =
 [\langle-1\rangle^{2d}]-[\langle-d\rangle].
$$

Thus

$$
 \begin{aligned}
 [L_{{\rm bas},\mathbf Q}(1/2)]
  &= [\langle1,-1^{16-2d}\rangle]
     +[\langle-1^{2d}\rangle]-[\langle-d\rangle]\\
  &= [\langle-1^{15},d\rangle],\\
 [M_d]&=[\Lambda(1/2)]-[L_{{\rm bas},\mathbf Q}(1/2)]
       =[\langle-1,-d\rangle].
 \end{aligned}
$$

Here $-1^n$ means $n$ diagonal entries equal to $-1$. Since $M_d$ has dimension six, Witt decomposition and cancellation give the exact rational isometry $M_d\cong U^2\oplus\langle-1,-d\rangle$, of determinant squareclass $d$. The root-lattice Gram identity is checked by the matrices in regularity.py. We make no claim that the displayed root lattices and $h$ generate the entire integral Néron–Severi lattice.

## 5. Picard-eighteen square-determinant classification

In any geometric Picard-eighteen member, the orthogonal complement of the sixteen basic classes in the algebraic rational subspace is negative definite binary by the Hodge index theorem. Denote its rescaled form by $C_2\subset M_d$. Then

$$
 M_d=C_2\perp T(X)_\mathbf Q(1/2).
$$

Suppose $T(X)_\mathbf Q$ has square determinant. Rescaling a four-dimensional form by $1/2$ preserves the determinant squareclass. Thus $C_2$ has determinant squareclass $d$. Diagonalize it as $\langle-a,-b\rangle$ with $a,b>0$. Since $ab/d$ is square in $\mathbf Q^\times$, $b/(ad)$ is square, and $C_2\cong\langle-a,-ad\rangle$. Subtracting this in the Witt group from $M_d$ and applying Witt cancellation in dimension four yields

$$
 T(X)_\mathbf Q(1/2)\cong\langle-1,-d,a,ad\rangle.
$$

The quaternion algebra $(-d,a)$ with generators $i^2=-d,\ j^2=a,\ ij=-ji$ has reduced norm $\langle1,d,-a,-ad\rangle$ in the basis $1,i,j,ij$. This proves the asserted negative norm-form identity. For a diagonal rank-four form of square determinant the even Clifford algebra is a product of two quaternion algebras, each described by the standard Hilbert-symbol formula using pairwise products of diagonal coefficients with a minus sign. Here the formula gives $(-d,a)$ in both factors, unchanged up to isomorphism by scaling (since each product changes by a square). Thus these are the factors for the original transcendental form.

The algebra is indefinite because $a>0$, and contains $\mathbf Q(\sqrt{-d})$. A finite prime split in this quadratic field cannot ramify in it. Conversely the nonsplitting of all ramified primes in this quadratic field is sufficient for the field to embed in a quaternion algebra (the Albert–Brauer–Hasse–Noether local-invariant embedding criterion). In particular:

* $(-2,5)$ has discriminant $10$, and $(-2,13)$ has discriminant $26$. At the indicated odd prime, $-2$ is a nonsquare, so that prime ramifies, while all other odd primes and the real place split. Reciprocity forces ramification at $2$.
* $(-3,5)$ has discriminant $15$. At $3$, $5$ is a nonsquare modulo $3$; at $5$, $-3$ is a nonsquare. The other odd primes and real place split, so reciprocity gives splitting at $2$.

This explains why these branch strata permit the previously excluded quaternion discriminants.

## 6. Converse: period density and arithmetic specialization

### 6.1. Rational and complex existence in the same branch family

Let $B$ be an indefinite rational quaternion algebra containing $\mathbf Q(\sqrt{-d})$. By Skolem–Noether a generator $i$ of that subfield has a complementary invertible generator $j$ inducing its nontrivial field automorphism. Then $j^2=a\in\mathbf Q^\times$ and $B=(-d,a)$. Since $B$ splits over $\mathbf R$ and $-d<0$, necessarily $a>0$.

In the two hyperbolic planes of $M_d=U^2\oplus\langle-1,-d\rangle$, take rational vectors of norms $-a,-ad$, for example $e-af/2$ and $e'-ad f'/2$ in hyperbolic bases. Their complementary vectors $e+af/2$ and $e'+ad f'/2$ have norms $a,ad$. The resulting rational rank-four complement $T_0$ is exactly $\langle-1,-d,a,ad\rangle$, of signature $(2,2)$.

The type-IV period domain of $M_d$ is the space of oriented positive two-planes in $M_{d,\mathbf R}$. Choose an oriented positive plane $P\subset T_{0,\mathbf R}$ in the same domain component as the nonempty analytic open subset $\mathcal U$ supplied by Section 3. The identity component of the real special orthogonal group acts transitively on this component. Rational points are dense there in the sense needed: the Cayley transformation
$$
 X\longmapsto (I-X)(I+X)^{-1}
$$
from skew-adjoint matrices for the rational form gives a rational chart near the identity. Rational skew-adjoint matrices are dense in the corresponding real vector space. Hence the closure of rational points contains a neighborhood of identity and thus the whole real identity component. Choose a real isometry taking $P$ into $\mathcal U$ and approximate it by a rational isometry $g$ closely enough that $gP$ remains in $\mathcal U$.

Thus the type-IV subdomain of the rational $T'=gT_0$ meets the same branch family's period image in a nonempty relatively open subset. Its orthogonal complement in $M_d$ is negative definite binary. At every period in this subdomain the two extra rational classes are of Hodge type $(1,1)$. Avoid the countably many proper rational Hodge hyperplanes in $T'$ (proper because no nonzero vector is perpendicular to all its positive planes). A Baire-category argument gives a complex period in the open subdomain with no further rational $(1,1)$ classes. By Lefschetz $(1,1)$, this is a Picard-eighteen member of the same explicit branch family, with exactly the desired rational $T'$.

The relatively open period image matters: merely embedding a form into the K3 lattice would not ensure that its period avoids forbidden degenerations of the branch stratum.

### 6.2. Arithmetic existence without specifying a Bianchi target

The very general complex point itself need not be defined over $\overline{\mathbf Q}$, so a second step is required.

Take a smooth proper projective family of resolved K3 surfaces over $k=\overline{\mathbf Q}$, with finite markings of the sixteen basic divisors as necessary. The complex Picard-eighteen point of Section 6.1 arises on its complexification. Multiply the two extra rational algebraic classes to integral classes. Choose line bundles with these classes by Lefschetz $(1,1)$. Fix a relative ample line bundle on the resolved family. Twisting the two line bundles on the chosen fiber by large positive powers of it makes them effective (eventual positivity of the Hilbert polynomial and Serre vanishing). Choose effective Cartier divisors representing them.

Take the fiber product of the two relative Hilbert schemes with their respective fixed Hilbert polynomials over the $k$-parameter variety. It is of finite type. The two effective divisors determine a complex point. Pick a $k$-irreducible component whose complexification contains it (over algebraically closed $k$, these components are geometrically irreducible). Restrict to the open locus where the two universal flat divisors are relative effective Cartier divisors, and take the reduced component. Subtract the same powers of the relative ample line bundle to obtain relative line bundles representing the desired two extra classes.

The intersection matrix of the two extra classes together with the sixteen marked basic classes is constant on this component: intersection numbers of relative line bundles in a connected smooth proper family are locally constant, for example by their fiberwise Riemann–Roch polynomials. At the chosen point these classes are independent with the prescribed form. Thus the geometric generic Picard number is at least eighteen.

It is at most eighteen as well: the original complex point is a specialization of the generic point of the complexified component, and specialization of geometric Néron–Severi groups in a smooth proper family is injective in characteristic zero. Precisely, Maulik–Poonen, Proposition 3.6(a,c), gives this inequality for a specialization on a noetherian base, and their Proposition 3.1 says that extension of algebraically closed fields preserves the Néron–Severi group. Hence the generic geometric Picard number of this component over $k$ is exactly eighteen.

Apply Maulik–Poonen, *Néron–Severi groups under specialization*, Theorem 1.1, which guarantees a closed fiber of the generic Picard number in a smooth proper family over an irreducible variety over an algebraically closed characteristic-zero field, including the countable field $\overline{\mathbf Q}$. The resulting point has coordinates in $\overline{\mathbf Q}$. The branch equations, resolution and finitely many chosen divisor classes descend to a finite number field. This fiber has geometric Picard number exactly eighteen. Its algebraic rational intersection subspace is exactly the span of the eighteen known classes, and its transcendental rational form is the desired quaternion negative norm form. No claim about integral primitive saturation is needed.

This establishes arithmetic existence, but is not an effective algorithm for choosing a closed point with prescribed local Frobenius data. In particular it does **not** imply that an arbitrary rational weight-two Bianchi eigensystem occurs in the resulting transcendental Galois representation. It supplies branch families in which to search.

## 7. Sources and scope

The ingredients are classical quadratic forms, double-plane K3 surfaces, local Torelli, and specialization of divisors. No priority for this family-specific combination is asserted.

* D. Huybrechts, *Lectures on K3 Surfaces*, Cambridge Studies in Advanced Mathematics 158 (2016), chapters 1–3, 6 (local Torelli, Prop. 6.2.8 in author's prepublication draft), and 14 (lattices). Author's draft page: https://www.math.uni-bonn.de/people/huybrech/K3.html .
* D. Maulik and B. Poonen, *Néron–Severi groups under specialization*, Duke Math. J. **161** (2012), no. 11, DOI https://doi.org/10.1215/00127094-1699490 , arXiv https://arxiv.org/abs/0907.4781 . Used here: Proposition 3.1, Proposition 3.6(a,c), Theorem 1.1; Theorem 1.7 gives a stronger p-adic non-density theorem but is not needed here.
* For the separate six-line baseline, U. Schlickewei, *The Hodge conjecture and the Kuga–Satake construction*, thesis, Prop. 2.2.1.1 (citing Paranjape and Matsumoto–Sasaki–Yoshida), https://cvg.cit.tum.de/_media/spezial/bib/schlickewei_phd.pdf#page=54 . Its generic lattice is $U(2)^2\oplus\langle-2,-2\rangle$, which after rescaling gives the similarly treated $d=1$ case.

The accompanying script and log provide exact rational checks of the two nonempty incidence strata and the scaled root-lattice Gram computation. Run: python regularity.py (SymPy only).
