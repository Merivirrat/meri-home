# v135 — Exact arithmetic orientation character of the two-conic/two-line family

30 December 2026. We prove the determinant formula previously proposed and tested empirically in [the November 15 rStation rank-eight discussion](https://rstation.ai/r/hodge_conjecture/posts/63), under the precise regularity and branch-definition assumptions stated below. The proof uses a universal Kummer character, ordinary Picard–Lefschetz degenerations, and two exact finite-field calibrations. In particular the arithmetic constant is determined, not guessed from a fit. This proves a Galois orientation formula, not a new geometric realization of a Bianchi eigensystem. The formula itself and the A1/A3 boundary insight were already present in that discussion; we do not claim worldwide priority for this proof.

## 1. Formula and scope

Let $k$ be any number field. Suppose that two smooth conics and two distinct lines are individually given over $k$ by forms

$$Q_i(x)=x^t A_i x\quad (i=1,2),\qquad L_j(x)=\ell_j^t x\quad (j=1,2),$$

where $x$ has three homogeneous coordinates, the $A_i$ are symmetric $3\times3$ matrices (cross-term coefficients are divided by two), and $\ell_j$ are nonzero columns. Assume all pairwise intersections are transverse and no three components meet. Let $X$ be the smooth resolution of the double plane $y^2=Q_1Q_2L_1L_2$, allowing also an arbitrary constant scalar twist. There are thirteen ordinary double points. Write $N$ for the rational span of the line pullback and the thirteen exceptional divisor classes, and $M=N^\perp$ for its rank-eight complement in $H^2(X)(1)$. The notation does not assume geometric Picard rank fourteen: at a Picard jump, $M$ is still the basic rank-eight complement, not the actual smaller transcendental space. Generic lattice and family references are in v129/v134.

Set $P_0=\ell_1\times\ell_2$, and use the homogeneous resultant normalized by the value 1 on coordinate powers. Define nonzero squareclasses in $k^*/k^{*2}$:

$$D_H=\det A_1\det A_2\,Q_1(P_0)Q_2(P_0)\,\operatorname{Res}(Q_1,Q_2,L_1)\operatorname{Res}(Q_1,Q_2,L_2),$$

$$D_N=\operatorname{disc}_t\det(A_1+tA_2)\prod_{i,j=1}^2(-\ell_j^t\operatorname{adj}(A_i)\ell_j),\qquad D_M=D_HD_N.$$

All factors are nonzero under regularity. Write $\chi_d$ for the quadratic character attached to $d\in k^*/k^{*2}$. For every coefficient prime $\ell$,

$$\boxed{\det H^2_{\mathrm{et}}(X_{\bar k},\mathbf Q_\ell(1))=\chi_{D_H},\qquad \det M_\ell=\chi_{D_M}.}$$

At geometric Picard rank fourteen, the second formula is exactly the transcendental orientation character. At higher Picard rank it must be divided by the determinant of the additional algebraic directions to obtain the actual transcendental determinant. The first formula holds without such a correction. Both formulas assume that the two conics and two lines are individually defined over $k$ as above. Descent to models with conjugate components not individually defined over $k$ requires accounting for the permutation descent; no assertion about this additional descent is made here.

These are squareclasses, so direct coordinate and scaling changes do not affect the answers. For example the exponent of each conic's scaling in $D_H$ is $3+1+2+2=8$, and of each line's scaling it is $2+2+4=8$. Alternatively the formulas follow from the cohomological identification below. The constant twist of the double cover changes the sign only on the anti-invariant cohomology of the covering involution, which has even dimension eight. (The invariant part has dimension fourteen; for a proof, the quotient of the smooth cover after the initial plane blow-ups is that blown-up plane, whose rational $H^2$ has basis the line and thirteen exceptional classes. Pullback identifies its rational cohomology with the invariants by transfer.) Consequently neither displayed determinant changes under such a twist.

## 2. Universal family and possible boundary factors

Work first over $\mathbf Q$ with variable ordered coefficient tuples in affine space $\mathbf A^{18}$, and let $U$ be the nonempty open regular-configuration locus. Blow up the disjoint finite étale node schemes of the relative plane (all pairwise intersections). The strict transforms of the four branch components are smooth and disjoint; they have total class twice the line bundle given by three times the plane line class minus the sum of exceptional divisors. Taking the double cover using the displayed product section gives a smooth proper family over $U$. This construction also gives a smooth proper family over the regular locus in characteristic different from 2. Its fibers are the desired resolved K3 surfaces.

Use coefficient prime 2 for the determinant of the Tate-normalized $H^2$. Poincaré duality makes the latter orthogonal, so its determinant is a rank-one quadratic étale local system, i.e. a class in $H^1_{\mathrm{et}}(U,\mu_2)$. Because $U$ is a smooth open subset of a factorial affine space, $\operatorname{Pic}(U)=0$ (a Weil divisor on $U$ extends by closure to one on the affine space, which is principal). The Kummer exact sequence therefore identifies the determinant class with a unit of $U$ modulo squares. Over $\mathbf Q$, the only such units are constants times powers of the irreducible equations of the codimension-one boundary components: write the unit as a rational function and take its divisor on the entire affine space.

The codimension-one boundary components are the following:

- a singular conic (generically rank two with one transverse self-intersection), equation $\det A_i=0$;
- a tangency between a conic and a line, or between the conics (generically a single simple tangency);
- triple concurrency of one conic with the two lines, equation $Q_i(P_0)=0$;
- triple concurrency of the two conics with one line, equation $\operatorname{Res}(Q_1,Q_2,L_j)=0$.

There are no other divisorial failures of regularity: zero forms and coincident smooth components have codimension at least two, and multiple independent degeneracies, higher-order contacts or fourfold concurrence form proper subloci of the listed conditions. For clarity, the listed divisors have the indicated generic configurations by irreducible incidence constructions. The variety of rank-at-most-two symmetric matrices is irreducible and smooth along the generic rank-two locus. For simple tangency, prescribe the point and tangent direction, impose the corresponding linear conditions on the coefficients of each tangent component, and vary in a connected flag variety; this gives an irreducible incidence locus with one transverse quadratic contact generically. For triple concurrency, choose the common point, impose one linear condition on each of its three components, and otherwise choose generic coefficients. Its image is an irreducible divisor. The equations for the six non-tangency divisors are reduced: determinant has simple vanishing at rank two; the first triple equations are primitive nonzero linear forms in the conic coefficients over the field of line coefficients (the cross-product coordinate squares have gcd 1); for the second triples fix transverse conics and move the line through precisely one of their four points, so the resultant has a simple factor in the moving line. This also proves irreducibility of the requisite resultant factors over $\mathbf Q$ (the incidence image is irreducible, with multiplicity one).

The exponent modulo two of a boundary equation in the Kummer class equals the determinant monodromy around a small complex meridian at its generic smooth point. Indeed a Kummer square root of a local parameter to odd valuation changes sign around a meridian; comparison of topological and étale local systems identifies this with cohomological monodromy. We compute these exponents next.

## 3. Local determinant monodromy

A proper analytic surface degenerating by one ordinary double point with a transverse smoothing parameter has Picard–Lefschetz monodromy a reflection in a nonzero vanishing class of square $-2$, acting by $-1$ on its vanishing direction and by $+1$ on the orthogonal complement. Its determinant on $H^2$ is $-1$. For disjoint ordinary double points the local monodromies multiply, so only the number of ordinary double points mod two matters here. It is necessary to take account of the resolution of the persistent double points already present in every member of this family. We give local partial resolutions proving the precise signs, rather than treating a singular unresolved double-plane fiber as a smooth family.

### 3.1 Conic becomes singular: one reflection

A generic rank-two conic degenerates to two distinct intersecting lines. Its self-intersection is away from the other branch components. The rank-two determinant divisor is smooth and its normal parameter is a transverse smoothing of that branch node. Taking a local square root of the product of all other branch factors (a holomorphic unit), the double cover near the self-node is analytically an ordinary double point smoothed transversely. All original thirteen moving pairwise nodes specialize disjointly and resolve smoothly. There is exactly one additional ordinary double point. The determinant sign is $-1$ for either conic determinant divisor.

### 3.2 Pair tangency: two reflections on full cohomology

Near one simple tangency between two smooth branch components, parametrize a transverse disk by $t$. By analytic coordinates and the one-variable Morse/Weierstrass normal form the branch equations are locally equivalent to $Y=0$ and $Y=X^2-t$. The other branch factors are units and can be absorbed by a local square root. The double cover equation $z^2=Y(Y-(X^2-t))$ is locally

$$uv=q^2,\qquad q=X^2-t,$$

up to invertible complex coordinate scales. At $t\ne0$ there are two persistent ordinary double points. Resolve them by blowing up the ideal $(u,q)$ in this analytic family. This blow-up is an isomorphism away from the singular points (where one complementary factor is a unit the ideal is principal). Its two affine charts, taking the strict graph of the ideal, are:

$$q=ua,\ v=ua^2,\qquad t=X^2-ua,$$

$$u=qb,\ bv=q,\qquad t=X^2-bv.$$

For $t\ne0$ these resolve the two ordinary nodes, giving their minimal resolutions. At $t=0$ there is exactly one ordinary double point in each chart, at $(X,u,a)=(0,0,0)$ or $(X,b,v)=(0,0,0)$ respectively, not on the overlap $ab=1$. Each projection to $t$ is explicitly a nondegenerate quadratic smoothing. The two points are distinct and all other persistent nodes resolve as before. The local modifications glue to the usual resolution off a small neighborhood of the degeneracy. Thus the monodromy on the smooth resolved nearby fibers has two Picard–Lefschetz reflections, and determinant $+1$ on full $H^2$. This establishes the needed sign on each tangency divisor independently of root-label or simultaneous-resolution sign conventions. In contrast, on $N$ the two moving node classes are exchanged, contributing $-1$; this explains the tangency factor in the complementary determinant.

### 3.3 Triple concurrency: one reflection after resolving the moving nodes

Near a transversal triple of branch curves use two moving branch equations as coordinates $x,y$. The third is $f(x,y,t)=a x+b y-t+\text{higher terms}$ with $a,b\ne0$, and $f(0,0,t)$ has a simple zero at the concurrence parameter (by generic transverse crossing of the incidence divisor). Other factors are units. The local double cover is $z^2=xy f(x,y,t)$.

Blow up the intersection section $x=y=0$ in the plane across the disk. In the chart $y=xu$, divide the cover coordinate by $x$ to obtain

$$Z^2=u f(x,xu,t).$$

There is a second chart with the roles of $x,y$ reversed. The two other persistent pairwise node sections (the third branch meeting the two strict transforms of the first branches) now specialize to the distinct points $u=0$ and $u=\infty$ on the exceptional line. The two branch curves still meet transversely there, so each section admits the smooth relative resolution just as in the regular family. But at $t=0$ there is one more singularity at $x=0,u=-a/b$ (away from both sections), where $u$ is a unit and the other factor has leading form $x(a+bu+O(x))-t$. Its quadratic part in the local spatial coordinates is an ordinary double point, and its derivative in the parameter direction is nonzero. Thus after the indicated resolutions exactly one ordinary double point is smoothed transversely. This gives determinant $-1$. The computation is local and applies equally to either type of triple incidence in §2.

### 3.4 Determinant class so far

The six reduced factors of $D_H$ correspond exactly to the divisors of negative full-cohomology monodromy; all tangencies have positive determinant. The local meridian calculation and Kummer description imply for one rational constant $c\in\mathbf Q^*/\mathbf Q^{*2}$

$$\det H^2_{\mathrm{et}}(X)(1)=\chi_{cD_H}$$

on the entire regular ordered-coefficient family over $\mathbf Q$. This does not yet determine the arithmetic constant $c$: topological monodromy alone cannot do so.

## 4. Complementary determinant from the node permutation

The fourteen classes spanning $N$ are independent, orthogonal with self-intersections $2$ and $-2$, and linearly span a Galois subrepresentation. The hyperplane class is fixed and the thirteen exceptional classes are permuted (there is no sign ambiguity in an effective divisor class). Their determinant after Tate twist is the sign of the permutation of the nodes. The one line–line point is rational, and for the individually given components the other nodes belong to the disjoint four two-element sets $Q_i\cap L_j$ and the four-element set $Q_1\cap Q_2$.

For the two-element sets, the squareclass of the binary restriction discriminant is $-\ell_j^t\operatorname{adj}(A_i)\ell_j$. Indeed choose basis columns $u,v$ for the line; their cross product is a nonzero scalar multiple of $\ell_j$, and the determinant of the restricted quadratic form equals $(u\times v)^t\operatorname{adj}(A_i)(u\times v)$. Its binary discriminant is minus four times that determinant, giving precisely the squareclass. This expression is coordinate-independent up to a square.

For the four-element quartet, its three partitions into pairs correspond to the three singular members of the pencil of the conics. Over the algebraic closure each is the union of the two lines joining each chosen pair among the four points; no three are collinear, and the conics are smooth/transverse. These three singular members are distinct and accounted for by the degree-three polynomial $\det(A_1+tA_2)$ (the member at infinity is smooth). The permutation $S_4\to S_3$ on these three partitions has Klein four kernel consisting of even permutations, and sends a transposition to a transposition. Therefore the quartet orientation character is exactly the quadratic discriminant character of this cubic pencil polynomial. Taking the product proves $\det N=\chi_{D_N}$. Orthogonal direct sum now gives $\det M=\chi_{cD_M}$.

The resultant normalization in §1 can be implemented without ternary elimination. On a line with one coefficient $c_\ell\ne0$, eliminate that coordinate, giving two binary quadratics. Their fixed-degree homogeneous Sylvester resultant times $c_\ell^4$ is the normalized ternary resultant; the fourth power is irrelevant to squareclass. A fixed-degree homogeneous resultant is important even if the dehomogenized leading coefficient vanishes. Reordering the coordinates introduces no sign here (the resultant change-of-variables exponent is $2\cdot2\cdot1=4$).

## 5. Arithmetic constant: good reduction and exact finite-field calibration

For every odd rational prime $p$, the regular configuration locus has a point over $\overline{\mathbf F}_p$: two generic smooth conics have four transverse intersections and one can choose generic transverse lines subsequently avoiding those points and the relevant finite incidence sets. One such point is defined over a finite residue field. Lift its coefficients to the integers of the associated finite unramified extension of $\mathbf Q_p$. By the smooth proper construction in §2, $H^2$ with coefficient prime 2 is unramified at this lift by smooth proper base change. Every factor of $D_H$ is a $p$-adic unit (2 is invertible and the reductions are regular). If $v_p(c)$ were odd, the quadratic square root of $cD_H$ would be ramified, still after the finite unramified extension. Contradiction. Thus the only possible arithmetic constants are

$$c\in\{1,-1,2,-2\}\quad\text{modulo rational squares}.$$

We distinguish them by exact good reductions at 5 and 7. Let $q=p^f$. For a regular member over $\mathbf F_p$, define the projective character sum

$$S_f=\sum_{P\in\mathbf P^2(\mathbf F_{p^f})}\chi_{p^f}(Q_1Q_2L_1L_2(P)),$$

where the quadratic character takes value 0 at zero and the product is homogeneous of even degree. The singular double plane has $1+q+q^2+S_f$ points. Resolving each $\mathbf F_q$-rational node adds exactly $q$ points (the exceptional nonsingular conic over a finite field is a projective line); nonrational nodes make no contribution. The same node permutation term and the line class contribute exactly $q$ times the number of fixed node classes plus $q$ on $N$ without Tate twist. Thus $S_f$ is the trace of the unnormalized rank-eight $M$ over $\mathbf F_{p^f}$. This holds for any Picard rank.

If $e_j$ are its elementary Frobenius coefficients, Newton identities determine $e_1,\ldots,e_4$ from $S_1,\dots,S_4$. Orthogonality after dividing eigenvalues by $p$ implies

$$e_{8-j}=\varepsilon p^{8-2j}e_j,\qquad \varepsilon=\det(M(1))(\operatorname{Frob}_p)\in\{\pm1\}.$$

In particular $e_4=\varepsilon e_4$, so a nonzero $e_4$ proves $\varepsilon=+1$ without any numerical eigenvalue or sign inference.

Take the following two independent explicit controls:

| $p$ | $Q_1$ | $Q_2$ | $L_1,L_2$ |
|---:|---|---|---|
|5|$yz-x^2$|$x^2+y^2+z^2$|$x$, $x+2y+3z$|
|7|$yz-x^2$|$4x^2+xy+3xz+y^2+6yz+3z^2$|$x+y+z$, $x+y+3z$|

`calibrate.py` independently evaluates all eleven factors modulo the designated prime, using rational matrices and fixed-degree Sylvester resultants, and directly counts each projective character sum using exact finite-field polynomial arithmetic. (The finite-field irreducible polynomials are explicitly chosen and checked by the script.) Its complete output is `calibrate.log`.

| $p$ | $D_H$ factor residues | $D_N$ factor residues | product $D_M$ | $(S_1,S_2,S_3,S_4)$ | $e_4$ |
|---:|---|---|---:|---|---:|
|5|4,1,4,3,1,4|4,3,4,1,4|4|0,-80,0,200|750|
|7|2,2,3,2,1,6|1,6,2,3,1|4|5,-87,314,-5563|3430|

All residues nonzero verify regularity, and both products are squares. Both $e_4$ are nonzero, so both normalized determinants are $+1$. A separate root computation at 5 (`p5_control.json`, `p5_independent.py` and log) used $Q_1=yz-x^2$, $Q_2=3x^2+3xy+2xz+y^2+3yz+4z^2$, $L_1=y+2z$, $L_2=x+y+2z$, giving traces $(-2,44,-278,-1464)$, $e_4=750$ and square product $D_HD_N$. This independently corroborates the first calibration. The p7 model was already checked by a different finite-field norm method in v129's Picard-14 control.

Consequently $c$ is a square modulo 5 and modulo 7. In the four possible squareclasses only $1$ satisfies both conditions (at 7 the possible classes are $1,2$; at 5 the class $2$ is nonsquare). Thus **$c=1$** in the rational squareclass group. This completes the proof at coefficient prime 2.

For any number-field specialization and any other coefficient prime $\ell$, the normalized determinants of its $H^2$ at primes of good reduction away from $2\ell$ coincide with those computed at coefficient prime 2: the Frobenius characteristic polynomial of smooth proper $H^2$ is independent of the coefficient prime by the trace formula, purity, and rationality of the zeta function. Equivalently for K3 surfaces the degree-two polynomial is the entire nontrivial cohomological factor of the zeta function. The finite quadratic characters are therefore equal by Chebotarev. The same reasoning applies to $M$ after dividing by the explicit node character. No equal-prime crystalline assumption, conjectural Hodge cycle, or moduli-lattice conjecture is needed.

## 6. Consequences and limits

The orientation cover on this ordered regular family is the actual Kummer cover associated to $D_M$ (not just a numerically fitted squareclass). For a rank-18 specialization intended to realize a prescribed rank-four Asai system, the extra four divisor classes supply a finite determinant character; its product with the target determinant must be $\chi_{D_M}$. This is a necessary arithmetic restriction and is complementary to the residual permutation-field obstruction of v134. It is not an equality of the full transcendental systems. At specializations where the extra directions are individually defined over the base, their determinant is trivial and the target's orientation directly fixes the squareclass of $D_M$.

The proof concerns regular double-plane branch presentations. It neither proves generalized Hodge/endomorphism conjectures on the whole rank-eight family, nor asserts that an arbitrary compatible Bianchi representation occurs in this family. The prior rStation post explicitly advertised the eleven-factor formula as empirical; here the arithmetic constant and all boundary exponents follow from the universal Kummer and local smoothing argument, with exact finite-field calibration.

## Sources

- The prior empirical determinant formula and the distinction between full cohomology and node orientation appear in [rStation, 15 November 2026, rank-eight discussion, orientation-cover comment](https://rstation.ai/r/hodge_conjecture/posts/63).
- For the classical family and lattice, see Koike–Shiga–Takayama–Tsutsui, [arXiv:math/0003145](https://arxiv.org/abs/math/0003145), and Garbagnati–Sarti, [*Kummer surfaces and K3 surfaces with* $(\mathbf Z/2\mathbf Z)^4$ *symplectic action*](https://sarti.pages.math.cnrs.fr/home/GarbagnatiSarti_RMJ.pdf), §5.2.
- Standard technical inputs: the étale Kummer exact sequence (invertible 2); comparison with complex topological cohomology; the ordinary Picard–Lefschetz formula for a transversal surface node; smooth proper base change; Lefschetz trace, zeta rationality and purity over finite fields; Chebotarev. All local resolution charts and the arithmetic calibration used here are given explicitly above.
