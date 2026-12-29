# v129 — A single six-dimensional double-plane family for all square-determinant rank-four quadratic forms

30 December 2026. This note constructs a universal geometric search space for the rank-four Asai/Kuga–Satake route. It does not match any newly specified Bianchi eigensystem. The quadratic-form input is elementary and the period/specialization argument is classical. No priority claim is made.

## 1. Statement

Let $\mathcal U$ be the family of double covers of $\mathbf P^2$ whose branch divisor is the union of **two smooth conics and two lines**, with all intersections transverse, all components distinct, and no triple intersection, followed by minimal resolution. Then:

1. $\mathcal U$ is a six-dimensional family in quasi-polarized K3 moduli, of very general geometric Picard number fourteen. The rank-eight rational orthogonal complement of its fourteen basic divisor classes, after rescaling its form by $1/2$, is
   $$
   M=U^2\oplus\langle-1,-1,-1,-1\rangle.
   $$
2. **Every nondegenerate rational rank-four quadratic form of real signature $(2,2)$ and square determinant embeds isometrically in $M$.**
3. Consequently every such form occurs (with this same rescaling by $1/2$) as the rational transcendental form of a geometric Picard-eighteen member of $\mathcal U$ over a number field. The proof gives a two-dimensional type-IV period subdomain meeting the branch family's period image for every such form, then supplies the number-field point by specialization.

In particular every indefinite rational quaternion algebra $B$, split or division, occurs as both even Clifford factors of the rank-four transcendental form of some member of this single branch family. There is no restriction on its ramification analogous to the $\mathbf Q(i)$ condition for the six-line family. This remains an existence result for rational forms and algebraic K3 surfaces, not a match of a prescribed compatible system.

Two lower-dimensional alternatives with quadratic fields $\mathbf Q(\sqrt{-5})$ and $\mathbf Q(\sqrt{-7})$ are recorded in Section 5.

## 2. The universal branch family

### 2.1. Nonempty stratum over $\mathbf Q$

For conics take
$$
 C:yz-x^2=0,\qquad D:x^2+y^2+z^2=0,
$$
and for lines take coefficient rows $(1,2,3)$ and $(2,3,5)$.

Both conics are smooth, with symmetric-matrix determinants $1/4$ and $1$. On the parametrization $[x:y:z]=[uv:u^2:v^2]$ of $C$, the restriction of $D$ is $u^4+u^2v^2+v^4$. The corresponding affine quartic has discriminant $144$ and no root at infinity, so the conics meet at four distinct transverse points. The four conic-dual tangency test values for the two lines are $23/4,14,14,38$, all nonzero. The two resultants of the quartic with the line restrictions to $C$ are $39$ and $273$, so neither line contains a conic-conic intersection. The values of the conic equations at the line-pair cross product are $-2$ and $3$. These exact rational calculations in regularity.py certify transversality, distinctness and absence of triple points.

These conditions are open in the branch parameter space; the example proves nonemptiness. The number of branch nodes is $4+8+1=13$: four conic-conic, eight conic-line, and one line-line. Each gives an $A_1$ on the double plane. A local equation for an ordinary crossing is $w^2=xy$ after a unit square root. The degree-six branch double cover has trivial canonical class, direct-image structure sheaf $\mathcal O\oplus\mathcal O(-3)$ and therefore vanishing $H^1(\mathcal O)$. Resolving the rational double points is crepant and preserves $H^1(\mathcal O)$, giving a K3. Marking the intersections by a finite cover étale over the open stratum, the relative blowups of the thirteen disjoint singular sections give a smooth proper projective family.

### 2.2. Moduli dimension and the lattice

The two conics contribute $5+5$ parameters, the two lines $2+2$. Quotienting the open stratum by projectivities subtracts eight parameters: the stabilizer is finite since on the first conic it preserves the four distinct intersections with the second conic, and an automorphism acting trivially on three distinct conic points is already trivial on the conic and on the plane. Thus branch moduli dimension is six.

It is also the quasi-polarized K3 moduli-image dimension. The pullback $h$ of a general line is a base-point-free nef degree-two class with exactly three sections ($\mathcal O(1)\oplus\mathcal O(-2)$ under the double-cover pushforward), and its complete linear system recovers the branch double plane by Stein factorization. Hence the branch data modulo projectivities can be recovered from the class $h$, with only finite ordering ambiguity.

The basic classes are $h$ and the thirteen exceptional curves, orthogonal with rational form
$$
 L_{\rm bas,\mathbf Q}=\langle2\rangle\oplus\langle-2\rangle^{13}.
$$
Their rank is fourteen. The type-IV period domain of the orthogonal complement has rank eight and dimension six. The marked period map has a nonempty analytic open image there, by the dimension-six moduli image and local Torelli at maximal-rank characteristic-zero points. The very general period in that open has no additional rational Hodge class, since such classes lie on countably many proper Hodge hyperplanes. Thus the geometric generic Picard number is fourteen.

For the rational form, the scaled K3 lattice $\Lambda_{\rm K3}(1/2)$ has Witt class $\langle-1\rangle^{16}$: use the rational standard sum of eight squares for $E_8$, and the pairwise basis change taking $\langle-1/2,-1/2\rangle$ to $\langle-1,-1\rangle$. The Witt class of $L_{\rm bas,\mathbf Q}(1/2)$ is $\langle1,-1^{13}\rangle=\langle-1^{12}\rangle$. Accordingly the rank-eight complement after scaling has Witt class $\langle-1^{4}\rangle$, which by Witt decomposition gives
$$
 M=L_{\rm bas,\mathbf Q}^{\perp}(1/2)\simeq U^2\oplus\langle-1,-1,-1,-1\rangle.
$$
We do not require the basic classes to be integrally saturated.

## 3. Universal rational embedding theorem

Let $q$ have dimension four, signature $(2,2)$ and square determinant. Orthogonalize over $\mathbf Q$, choosing two negative entries followed by two positive ones. If the absolute value of the first negative entry is $\lambda>0$, rescaling the form by $1/\lambda$ yields $\langle-1,-d_0,a_0,b_0\rangle$ with $d_0,a_0,b_0>0$. The determinant condition gives $d_0a_0b_0$ square, so $b_0/(d_0a_0)$ is square. Therefore
$$
 q\simeq\lambda\langle-1,-d_0,a_0,d_0a_0\rangle
       =-\lambda\,\operatorname{Nrd}_{B},\qquad
 B=(-d_0,a_0).
$$
Here $B$ is a rational quaternion algebra split at the real place.

### 3.1. Choose a presentation with a three-square discriminant

For each odd finite prime $p$ ramified in $B$, choose a nonzero residue of an integer $d$ modulo $p$ with $\left(\frac{-d}{p}\right)=-1$. Impose also $d\equiv3\pmod8$. The Chinese remainder theorem gives a coprime residue class modulo $8$ times the product of these odd primes. Dirichlet's theorem gives a positive prime $d$ in that class; it is automatically distinct from the odd ramified primes. The quadratic field $K_d=\mathbf Q(\sqrt{-d})$ has discriminant $-d$. It is nonsplit at every odd ramified prime by construction. It is also nonsplit at $2$ (the discriminant is $5\bmod8$), so this property holds at every ramified prime of $B$ even when $2$ ramifies. There is no real ramified prime.

By the local-invariant embedding criterion for a quadratic field in a quaternion algebra, $K_d$ embeds in $B$. This applies to split $B$ as well (there are then no ramified primes). Skolem–Noether realizes the nontrivial involution of $K_d$ by an invertible quaternion $j$, whose square commutes with $K_d$ and is fixed by that involution, hence is in $\mathbf Q^\times$. Writing its square as $a$, we obtain the isomorphic presentation $B=(-d,a)$. Since $B$ is split at infinity and $-d<0$, we have $a>0$.

By the classical three-square theorem, the positive prime $d\equiv3\pmod8$ is a sum of three integer squares,
$$
 d=b^2+c^2+e^2.
$$

### 3.2. Isometric embedding, including the scalar

Identify the negative four-space $\langle-1,-1,-1,-1\rangle$ of $M$ with the negative reduced norm of Hamilton's rational quaternions $H=(-1,-1)$. The vectors $1$ and $b i+c j+e\,ij$ in $H$ are perpendicular, of positive norm $1,d$ respectively.

By the four-square theorem any positive rational $\lambda=m/n$ is a rational sum of four squares: write $mn$ as a sum of four integer squares and divide the coordinates by $n$. Choose a quaternion $h\in H^\times$ of norm $\lambda$. Left multiplication by $h$ scales the norm pairing by $\lambda$ (multiplicativity of reduced norm, then polarization), so these two vectors have perpendicular images of negative norms $-\lambda,-\lambda d$ in the negative four-space of $M$.

In the first hyperbolic plane of $M$ choose the vector $u+(\lambda a/2)v$ for a hyperbolic basis $u,v$; its norm is $\lambda a$. In the second take $u'+(\lambda ad/2)v'$ of norm $\lambda ad$. These are perpendicular to one another and to the negative four-space. Their span together with the two quaternion vectors is therefore an isometric copy of
$$
 \lambda\langle-1,-d,a,ad\rangle=-\lambda\,\operatorname{Nrd}_B\simeq q
$$
inside $M$.

This proves the universal rational embedding theorem without assuming a fixed quadratic field embeds all the quaternion algebras. Allowing the auxiliary prime $d$ to depend on $B$ is what removes the earlier ramification restriction.

## 4. Realization in the same branch family over a number field

### 4.1. A complex Picard-eighteen surface

The embedding of Section 3 supplies a rational subspace $T_0\subset M$ of signature $(2,2)$; its complement is negative definite of dimension four. Consider an oriented positive real two-plane in $T_{0,\mathbf R}$, in the same component of the type-IV domain of $M$ as the nonempty analytic open branch-family period image of Section 2.2.

The real special orthogonal identity component acts transitively on such oriented positive planes. Rational isometries are dense in this component in the needed sense, by the rational Cayley transform $X\mapsto(I-X)(I+X)^{-1}$ on the skew-adjoint space near the identity: rational matrices there are dense, so the closure of rational points contains a real identity neighborhood and therefore the identity component. Choose a real isometry moving our plane into the open period image, then a rational approximation $g$ still moving it there. The type-IV subdomain of the rational translate $T'=gT_0$ thus has nonempty open intersection with the same branch family's period image.

Every period in this subdomain has four extra rational $(1,1)$ classes in the negative complement, so there are at least eighteen algebraic divisor classes by Lefschetz $(1,1)$. Avoid in this open subdomain the countably many additional proper rational Hodge hyperplanes in $T'$. By Baire category this produces a complex Picard-eighteen fiber whose entire rational transcendental form is precisely $q$ after the chosen scale $1/2$.

This step does not merely realize an abstract period somewhere on K3 moduli: the rational movement puts it inside the period image of the specified double-plane family.

### 4.2. A number-field Picard-eighteen fiber

We use the same algebraic specialization mechanism as in v126, now with four additional divisor classes rather than two.

The open branch family with its relative resolution is given over $\overline{\mathbf Q}$, with finite marks for the basic classes if necessary. At the complex Picard-eighteen point take integral multiples of the four extra rational classes. They are classes of line bundles by Lefschetz $(1,1)$. Adding sufficiently large powers of a relative ample line bundle makes them effective on this fiber, so they can be represented by effective Cartier divisors.

Take the fiber product of four relative Hilbert schemes (with the four fixed Hilbert polynomials) over the original base. Choose the irreducible component over $\overline{\mathbf Q}$ whose complexification contains the chosen quadruple of divisors, and restrict to the open containing this point on which the universal flat divisors are relative effective Cartier divisors. Subtract the same ample twists as relative line bundles. The intersection matrix of these four classes and the fourteen basic classes is constant on the resulting irreducible component; at the chosen complex point it has rank eighteen and the prescribed form. The geometric generic Picard number is therefore at least eighteen.

It is at most eighteen by specialization to the chosen complex point. For the noetherian base of a smooth proper family, Maulik–Poonen, Proposition 3.6(a,c), gives injectivity of geometric Néron–Severi under specialization in characteristic zero; their Proposition 3.1 gives invariance under algebraically closed field extension. The generic Picard number over $\overline{\mathbf Q}$ is exactly eighteen.

Finally their Theorem 1.1 supplies a closed $\overline{\mathbf Q}$-point with the same geometric Picard number as the generic fiber, including over the countable field $\overline{\mathbf Q}$. The branch equations, resolution and finitely many classes descend to a number field. The entire algebraic rational subspace of this fiber is the span of the eighteen given classes, since Picard number is eighteen. Its rational transcendental form after rescaling is the original $q$ (the rank-22 K3 rational form and the matrix of the algebraic classes determine the complement by Witt cancellation).

Thus the fixed two-conic, two-line family realizes **every** square-determinant rational signature-$(2,2)$ form over a number field, including all indefinite quaternion norm forms and all their positive rational scalings. This says nothing yet about equality of a prescribed Galois representation with that of the K3 surface; a separate search and finite comparison, such as the earlier quaternionic certificate when applicable, are needed for that arithmetic objective. The arithmetic specialization proof is existential, not a prescription for a particular eigenform.

## 5. Two further four-dimensional branch strata ($d=5,7$)

These smaller families may be useful when targeting the associated quaternion embedding condition directly. They are not needed for the universal existence theorem above.

### 5.1. A smooth cubic and conic with order-five contact, plus one line

Take $C:yz-x^2=0$ and the smooth cubic
$$
 F=xy^2+z(yz-x^2)=0.
$$
It is smooth: its three partial derivatives are $y^2-2xz$, $2xy+z^2$, and $2yz-x^2$. If any coordinate is zero, their simultaneous vanishing forces all three to vanish. Otherwise multiplying the three equations gives $1=-8$, impossible in characteristic zero. Restricting $F$ to $[uv:u^2:v^2]$ on $C$ gives $u^5v$, so the cubic and conic have exact order-five contact at $[0:0:1]$ and transverse sixth intersection at $[0:1:0]$. The line $x+y+z=0$ avoids both points and is transverse to both curves; their affine restriction discriminants are $-3$ and $-23$, with no common root and no root at infinity (regularity.py). Thus the branch divisor has six ordinary nodes and one $A_9$ on its double cover.

For the dimension, a conic has five parameters and the contact point one. Restriction from plane cubics to $C$ gives the surjective map of a ten-dimensional space onto $H^0(\mathbf P^1,\mathcal O(6))$ (dimension seven), with kernel the conic equation times a linear form. Vanishing at least five at a fixed point gives five independent linear conditions, so the candidate cubic is in a projective four-space. Smoothness and exact-order-five contact give a nonempty open (witness above); the remaining line gives two parameters. Total $5+1+4+2=12$, projective quotient dimension four. The stabilizer is finite since it fixes the two distinct conic-cubic contacts and preserves the two further intersection points with the line on $C$.

### 5.2. Two smooth cubics with order-seven contact

Take the smooth Weierstrass cubics
$$
 E:y^2z-x^3+xz^2-z^3=0,\qquad
 G:y^2z-x^3+2xz^2-z^3=0.
$$
Their smoothness follows, for example, by the nonzero cubic discriminants (also checked by projective gradient Gröbner bases in regularity.py). Their difference is $xz^2$. At the flex $O=[0:1:0]$ the line $z=0$ meets $E$ three times, and the line $x=0$ meets it in $O$ and $[0:\pm1:1]$, each simply. Thus their scheme intersection on $E$ is exactly $7O+[0:1:1]+[0:-1:1]$. Both curves are smooth at $O$ and at the two simple intersections, so the branch divisor has one exact order-seven contact and two transverse nodes. Its double cover has $A_{13}$ and two $A_1$ singularities.

For the dimension, a smooth plane cubic $E$ has nine parameters and a marked contact point one. The line bundle $\mathcal O_E(3)(-7P)$ has degree two on the genus-one curve, hence two independent sections by Riemann–Roch, and is base-point-free. A general section has divisor $Q+R$ with two distinct points avoiding $P$ (the induced degree-two map to $\mathbf P^1$ has finitely many branch fibers, and the fiber through $P$ can be omitted). Restriction of plane cubics to $H^0(E,\mathcal O_E(3))$ is onto with one-dimensional kernel generated by $E$. Its preimage of the two-dimensional space of sections vanishing seven at $P$ is therefore three-dimensional, projective dimension two. Lifting a general such section and adding multiples of the equation of $E$ gives a pencil of cubics smooth outside the base points for a general member by Bertini. At the two simple intersections smoothness is automatic, and at $P$ the possible singular gradient is removed by avoiding one pencil parameter. Thus smoothness with exact order-seven contact is a nonempty open (explicit witness above). Total $9+1+2=12$ parameters, projective quotient four, since a stabilizer preserving $E$ and the unique high-contact point restricts to an automorphism of a smooth elliptic curve fixing a point, a finite group in characteristic zero; its kernel in the plane is trivial.

### 5.3. Rational forms

For both strata the singularities are exactly $A_{2d-1}$ and $16-2d$ ordinary $A_1$, for $d=5,7$ respectively. They can be resolved in families by the successive blowups described in v126 (local $UV=X^{2m}$). The basic rank is sixteen, the same quasi-polarized moduli-image argument gives four-dimensional period image and very general Picard number sixteen, and the identical scaled Witt-class computation gives
$$
 L_{\rm bas}^{\perp}(1/2)\simeq U^2\oplus\langle-1,-d\rangle.
$$
Consequently the rank-eighteen square-determinant classification and converse of v126 apply with these values of $d$: the quaternion form is $(-d,a)$, and all indefinite quaternion algebras containing $\mathbf Q(\sqrt{-d})$ occur existentially even over number fields. Unlike the universal family, these smaller strata fix the quadratic embedding field in advance.

## 6. References and limitations

Classical inputs: rational Witt decomposition and Clifford forms, local quaternion embedding criterion (Albert–Brauer–Hasse–Noether), Skolem–Noether, the Chinese remainder and Dirichlet prime theorems, the classical three-square and four-square theorems, the K3 lattice and local Torelli, and specialization of Néron–Severi groups.

* D. Huybrechts, *Lectures on K3 Surfaces*, Cambridge Studies in Advanced Mathematics 158 (2016), chapters 1–3, 6 (local Torelli, Prop. 6.2.8 in author's draft), 14 (lattices), https://www.math.uni-bonn.de/people/huybrech/K3.html .
* D. Maulik and B. Poonen, *Néron–Severi groups under specialization*, Duke Math. J. **161** (2012), no. 11, DOI https://doi.org/10.1215/00127094-1699490 , https://arxiv.org/abs/0907.4781 . Proposition 3.1, Proposition 3.6(a,c) and Theorem 1.1 are the precise specialization inputs.
* v126 gives the expanded common branch-resolution, rational Clifford-classification and Hilbert-incidence specialization argument for $d=2,3$.

No exact prior formulation of this combination is asserted to be absent. The geometric occurrence of a given rational quadratic form is strictly weaker than the geometric occurrence of a prescribed automorphic compatible system. The latter still requires selecting actual parameters and proving matching Galois traces.

Run: python regularity.py (SymPy only). The script and log give rational nonvanishing and smoothness controls for all three branch strata.

## 7. Exact arithmetic Picard-14 control (separate from the existential Picard-18 theorem)

In addition to the rational regularity example of Section 2.1, an
explicit member over the rational numbers has exact geometric Picard
number 14:
```
C = yz-x²
D = 4x²+xy+3xz+y²+6yz+3z²
L = x+y+z
M = x+y+3z
w² = C D L M.
```
The branch configuration has good reduction at 7: the conics are
nonsingular, the conic-conic restriction is the squarefree quartic
t⁴+t³+3t²+3t+3, the four conic-dual tangency tests are nonzero
(3,6,4,2), the two lines contain no common conic intersection,
and their pair intersection is on neither conic. These are exact
finite-field checks in pic14-control/verify.py.

For q=7^f, put S_f equal to the sum of the quadratic character of
C D L M over P²(F_q), including zero character on branch. The double
cover before resolution has 1+q+q²+S_f points. Resolving each rational
ordinary node adds q points (its smooth exceptional conic has q+1
points); nonrational nodes make no change to the rational-point count.
Writing r_f for the number of rational branch nodes, the H² trace
of the resolved K3 is q(1+r_f)+S_f. The fourteen-dimensional basic
algebraic cohomology consists of the hyperplane class and the
permuted exceptional-node classes, with trace q(1+r_f).
Thus the traces on the rank-eight orthogonal complement are exactly
S_f irrespective of the rationality of the individual nodes.

Direct finite-field summation (pic14-control/count.cpp)
gives S_1=5, S_2=−87, S_3=314, S_4=−5563. The finite fields are
built with the irreducible polynomials X+1, X²+1, X³+X²+1,
and X⁴+X³+1 modulo 7. Newton identities give the first four
coefficients; the middle coefficient 3430 is nonzero, so orthogonal
reciprocity forces normalized determinant +1 and gives
```
P(X)=X⁸−5X⁷+56X⁶−343X⁵+3430X⁴−16807X³
     +134456X²−588245X+5764801.
```
The normalized P(7X)/7⁸ has no cyclotomic factor: all orders with
Euler totient at most eight are checked in verify.py. Every divisor
over the algebraic closure has normalized Frobenius eigenvalue a root
of unity, so the rank-eight complement has no geometric divisor class.
The geometric Picard number of the reduction is exactly 14. Smooth
proper specialization is injective on rational Néron–Severi groups;
the characteristic-zero member already has the fourteen displayed
divisors. This proves its Picard number is exactly 14 and gives a
concrete arithmetic base control of the universal six-dimensional
family. It is not a Picard-18 specialization or a Bianchi trace match.

Replay: compile count.cpp with g++ -O3; pipe the line
`15 4 1 3 1 6 3 1 1 1 1 1 3` to the resulting executable.
Then run verify.py (SymPy). The stored logs give the exact outputs.

The independent implementation `pic14-control/independent_count.py`
uses a different field presentation: i²=−1 for F49, θ³=2 for
F343, and j²=2+i over F49 for F2401 (norm 5, nonsquare).
It evaluates each quadratic character via its norm to F7, rather than
the first implementation's multiplication tables, and independently
reproduces affine/infinity contributions (3,2), (−85,−2), (312,2),
(−5561,−2), all regularity tests, and the same noncyclotomic polynomial.
