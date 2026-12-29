# v132 — A terminating (inefficient) algebraic-cycle search for a universal-family model of a known K3 motive

30 December 2026. The fixed-motive theorem of v130, with the rank extension in general-embedding.md, is existential and uses complex periods. This note shows that an effective, though likely prohibitively large, search with an exact algebraic stopping certificate is possible. The certificate does not require computing periods, resolving the general Hodge conjecture, or guessing when sufficiently many Frobenius traces match. It is an algorithm for a **known K3 surface already carrying the motive**, not for producing geometry from an arbitrary Bianchi compatible system.

## 1. Input and output

Input:

* A smooth projective K3 surface $X_0$ over a number field $K_0$, specified by projective equations or an equivalent effective projective presentation.
* A certified geometric Picard number $\rho$ and algebraic divisors over a given finite extension of $K_0$ that span its geometric Néron–Severi group over $\mathbf Q$, including a positive class.

Assume $\rho\ge17$, or more generally that $T(X_0)_\mathbf Q(1/2)$ satisfies the rational embedding criterion of v130 into $M=U^2\oplus\langle-1\rangle^4$ (the universal two-conic, two-line double-plane complement). Write $r=22-\rho$.

Output:

* A finite number field extension and a smooth projective resolved double plane $X$ in the universal family (two smooth conics and two lines in transverse general position), with geometric Picard number exactly $\rho$.
* Explicit $\rho$ independent algebraic divisor classes on $X$ and an algebraic correspondence inducing an isometry
  $$T(X_0)_\mathbf Q\simeq T(X)_\mathbf Q$$
  of rational Hodge structures, and, over that finite extension, of transcendental $\ell$-adic Galois representations for every prime $\ell$.

The search terminates under these promises, but no useful height, field degree, cycle complexity or running-time bound is asserted.

## 2. Algebraic projectors onto the displayed complements

For either surface $Y$ choose a zero-cycle $o$ of degree one with rational coefficients. For instance any closed point divided by its degree suffices. Adopt the correspondence convention that a cycle on $Y\times Z$ acts from cohomology of $Y$ to cohomology of $Z$ by pullback, cup product with the cycle class, and pushforward. For a K3 surface there is no odd cohomology.

Suppose $D_1,\ldots,D_\rho$ are divisors on $Y$ with invertible intersection matrix $G=((D_i,D_j))$. For the target they need only be a displayed independent nondegenerate span, not a known complete set of divisor classes. We include the degree-two positive class $h$ in the target span. By the Hodge index theorem such an independent span is nondegenerate; alternatively its determinant is checked directly.

Define the rational algebraic correspondence

$$
 P_Y=\Delta_Y-o\times Y-Y\times o
           -\sum_{i,j}(G^{-1})_{ij}D_i\times D_j
       \quad\text{in }\mathrm{CH}^2(Y\times Y)_{\mathbf Q}.
$$

Its induced map on $H^0$ and $H^4$ is zero, and on $H^2$ it is the cup-orthogonal projection to the perpendicular of the displayed span. It is self-adjoint for cup product and is idempotent on cohomology. We do not need to test whether it is idempotent as a Chow correspondence. For $Y=X_0$ its image is exactly the known source transcendental space $T_0$. For the target $Y=X$ write $T_{\rm disp}$ for its image. Both images have rational dimension $r$. The target may in principle have more divisor classes than those displayed; the stopping certificate below will exclude that.

All the divisor intersections in $G$ and the degree of the point cycle are exactly computable by algebraic methods (Section 4).

## 3. A positive, numerical, exact stopping certificate

Given any candidate algebraic cycle $\Gamma\in \mathrm{CH}^2(X_0\times X)_{\mathbf Q}$, put

$$
 A=P_X\circ\Gamma\circ P_{X_0},\qquad
 D=A^t\circ A-P_{X_0}.
$$

Here $t$ transposes a correspondence; on second cohomology its action is adjoint for the cup form. Then $A$ induces a rational Hodge map $T_0\to T_{\rm disp}$ and vanishes on the other parts of source cohomology. The correspondence $D$ acts only on $T_0$ and is a cup-self-adjoint Hodge endomorphism there.

**Positivity lemma.** On the real source transcendental space the cup form is positive definite on the plane of types $(2,0)+(0,2)$ and negative definite on the real $(1,1)$ part. This is the Hodge–Riemann bilinear relation, since $T_0$ is perpendicular to the ample class in the source Néron–Severi group. Changing sign on the negative part gives a positive definite real Hodge metric. As $D$ is a Hodge endomorphism, it preserves these two orthogonal summands. Cup-self-adjointness implies self-adjointness for this positive definite metric. Hence $D$ is real-diagonalizable with real eigenvalues $\lambda_1,\ldots,\lambda_r$, and

$$
 \operatorname{tr}_{T_0}(D^2)=\sum_i \lambda_i^2\ \ge0,
 \qquad
 \operatorname{tr}_{T_0}(D^2)=0\quad\Longleftrightarrow\quad D|_{T_0}=0.
$$

Although the cup form itself is indefinite, the Hodge condition is what makes this test positive. Testing merely a cup-self-adjoint arbitrary linear map would not suffice.

The trace is an algebraic intersection number:

$$
 s=\deg(D^2\cdot\Delta_{X_0})=\operatorname{tr}_{T_0}(D^2)\in\mathbf Q.
$$

Indeed the diagonal-intersection formula gives the alternating cohomological trace of a degree-zero correspondence by Poincaré duality and the Künneth decomposition; here $D^2$ acts only in degree two, so no other cohomological terms or signs occur. The zero criterion is therefore an exact rational numerical equality, independent of analytic period coordinates.

If $s=0$, then $A^t A$ is the identity on $T_0$, so $A:T_0\to T_{\rm disp}$ is an isometry. Its domain and target have the same dimension, hence it is an isomorphism. In particular $T_{\rm disp}$ has no nonzero rational class of type $(1,1)$: its inverse image would be such a class in $T_0$, contrary to the defining transcendental condition and Lefschetz $(1,1)$.

Thus the displayed target span is the entire geometric Néron–Severi space. Indeed if a divisor class were outside that span, subtract its rational cup-orthogonal projection to the span; the result would be a nonzero rational $(1,1)$ class in $T_{\rm disp}$. This proves $\rho(X)=\rho$ from the certificate, without requiring a separate Picard upper bound for each candidate.

The map is a Hodge isometry induced by an actual rational algebraic correspondence over the current number field. By Betti–étale comparison the same isometry identities hold on $\mathbf Q_\ell$-cohomology, and all the relevant projector and correspondence maps are Galois equivariant over that field. Thus their transcendental realizations are isomorphic over one finite extension, simultaneously for all $\ell$. The transpose gives the inverse on these cohomological subspaces. No equality of correspondences modulo rational equivalence is asserted.

## 4. Why the stopping scalar is computable

A proof of termination should not assume an oracle for deciding rational equivalence of cycles. Only numerical intersections of explicitly specified algebraic cycles are needed, and we give an exact computational reduction.

Expand the scalar in Section 3 as the alternating traces of

$$
 (A^t A)^2-2A^t A+P_{X_0}.
$$

This identity holds at the level of induced cohomological maps since $P_{X_0}$ is a projector and $A$ factors through it. For a cyclic sequence of codimension-two correspondences between smooth projective surfaces, the trace of the composite is the degree of the product of their pullbacks under consecutive projections on the cyclic product of surfaces (equivalently use the diagonal-intersection formula). This follows from the projection formula and the compatibility of the diagonal class with cup-product duality. For a trace of a single correspondence one uses the diagonal explicitly. Expanding each $P_Y$ into its finitely many displayed cycles therefore reduces the computation to finitely many degrees of products of explicit cycles on smooth projective varieties. For a cyclic chain with $k$ factors, the ambient product has dimension $2k$ and all factors are pulled-back cycles of codimension two, so the total codimension is exactly $2k$. We can compute these numbers without constructing a Chow representative for every intermediate composition.

Here is one general exact method for any such top-degree intersection, including when the cycles do not meet properly. Let $V$ be a smooth projective variety of dimension $n$ over the current number field, and let $Z_i$ be integral closed subvarieties of codimensions $c_i$ with $\sum_i c_i=n$. Extend linearly for rational cycles. For their structure sheaves the Chern character has no terms below codimension $c_i$, and its codimension-$c_i$ term is $[Z_i]$, by the leading-cycle property of the Riemann–Roch transformation. Hirzebruch–Riemann–Roch for the derived tensor complex then gives

$$
 \deg\prod_i[Z_i]
    =\chi\bigl(V,\mathcal O_{Z_1}
           \mathbin{\otimes^{\mathbf L}}\cdots
           \mathbin{\otimes^{\mathbf L}}\mathcal O_{Z_k}\bigr).
$$

To verify the formula, multiply their Chern characters: the lowest possible degree is already $n$, and its term is exactly the desired intersection. All other terms, including the positive-codimension terms of the Todd class, exceed $n$. Thus no transversality or regular-embedding assumption on the individual singular subvarieties is needed.

The integer Euler characteristic in this formula is computable by finite polynomial algebra. Choose a projective presentation of $V$ over the number field. Coherent sheaves can be specified by finite graded modules over its homogeneous coordinate ring. Iteratively surject direct sums of suitable twists of $\mathcal O_V$ onto each sheaf and compute the kernel using graded syzygies. Since $V$ is smooth of dimension $n$, its local rings are regular of dimension at most $n$; after $n$ such syzygies the final kernel sheaf is locally free (the local global-dimension bound for regular local rings). This constructs a finite locally free resolution. Its final locally free sheaf may be represented by a finite graded module rather than a sum of twists, which is sufficient.

Tensor the finite locally free complexes for the sheaves, giving a bounded complex representing their derived tensor product. Each term is again represented by finite graded modules, using tensor products over the homogeneous coordinate ring and sheafification. Its Euler characteristic on $V$ equals its Hilbert polynomial evaluated at zero. The latter is exactly computable by standard Gröbner-basis Hilbert polynomial algorithms; the Euler characteristic of the complex is the alternating sum over its finitely many terms. Alternatively compute coherent cohomology by the effective projective-scheme algorithms. All operations use exact number-field and polynomial arithmetic.

This gives an actual terminating routine for the scalar $s$ for each candidate and for the divisor Gram matrices in Section 2. It does not require deciding rational equivalence, the existence of a cycle with a prescribed cohomology class, or the dimension of the full target Néron–Severi group.

## 5. Exhaustive search and termination

The following search can be ordered by the size of its finite descriptions, or dovetailed, so that no finite candidate is postponed forever.

1. Enumerate finite extensions of $K_0$ (using irreducible polynomials over it and primitive elements) and coefficients in them. Enumerate two conics and two lines satisfying the regularity conditions of the universal double-plane branch family. These conditions are finite polynomial nonvanishing, smoothness and intersection tests. Form the double cover and its resolved smooth projective K3 $X$. The resolution of the thirteen ordinary double points is effective by blowups; one may enlarge the field in the enumeration to mark all the nodes. Projective embeddings and equations of these blowups are computable from the Rees algebra presentations.
2. Enumerate finite descriptions of divisors on this $X$, including the fixed positive hyperplane pullback and the fourteen basic divisor classes whenever convenient. Enumerate $\rho$ displayed classes (allowing finite integer or rational combinations) and check the invertible Gram condition in Section 2. This enumerates any spanning set of the full geometric Néron–Severi group once its divisors are defined over the enumerated field. Determine rational degree-one point cycles, by including some closed point or its field of definition among the enumerated data.
3. Enumerate codimension-two algebraic cycles on $X_0\times X$ as finite rational combinations of closed integral subvarieties in projective presentations. Such subvarieties, their dimensions and components can be enumerated by their finite homogeneous ideals and checked by standard Gröbner basis, dimension and primality/primary-decomposition algorithms over the number field. There is no need to enumerate classes modulo rational equivalence.
4. Construct the projector correspondences and evaluate $s$ by Sections 2–4. If $s=0$, stop and return the model, divisor classes, cycle and intersection certificate. Otherwise continue.

Every candidate test is finite. Soundness follows from the positivity lemma, the divisor-rank argument and algebraic comparison in Section 3.

For termination use the fixed-motive occurrence theorem of v130: under the embedding hypothesis there exists over a finite number field extension a member of the universal family of the same geometric Picard number, and a rational algebraic correspondence inducing a rational transcendental Hodge isometry (obtained through the fixed period, Buskin and spreading). Enlarge the field to define a spanning set of its Néron–Severi group and the necessary point cycles. All this is finite algebraic data and therefore occurs somewhere in the enumeration. Its projector-truncated correspondence is an isometry, giving $s=0$. The exhaustive search consequently terminates with a valid model and certificate.

This proof supplies neither a practical bound on when termination occurs nor a usable complexity guarantee. The result is an effective existence/search theorem by exhaustive finite certificates, not a feasible general-purpose implementation. It begins with an already realized K3 surface and certified source divisor data. It does not convert an unexplained automorphic compatible system into algebraic geometry.

## 6. Possible use and boundaries

If a known quaternionic abelian pair has already supplied a rank-four K3-type motive together with a proof that it is realized on a number-field K3 (with certified source Picard rank), this algorithm can in principle find a universal-family double plane carrying that motive. One could instead search an explicitly specified algebraic source summand on a known variety, but then one must separately provide its algebraic projector, its nondegenerate polarization, and the existence of an algebraic isometry to a target in the family; these hypotheses are not supplied by the present theorem for arbitrary abelian or automorphic input. In other weights and motives the Hodge-metric positivity and trace signs must be checked anew.

## 7. Ingredients

* v129 and v130 (including general-embedding.md): universal branch family, rational embedding theorem and fixed-motive transfer.
* N. Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*, J. Reine Angew. Math. 755 (2019), DOI https://doi.org/10.1515/crelle-2017-0027 , https://arxiv.org/abs/1510.02852 .
* Classical Lefschetz $(1,1)$, Hodge–Riemann bilinear relations and correspondence trace formulas; see D. Huybrechts, *Lectures on K3 Surfaces*, Chapter 3, and standard accounts of algebraic correspondences.
* W. Fulton, *Intersection Theory*, Chapter 18 (Riemann–Roch for coherent sheaves, including the leading-cycle term), and the regular-scheme locally free resolution construction. SGA 6 develops the corresponding coherent-sheaf and Riemann–Roch framework.
* G. G. Smith, *Computing global extension modules for coherent sheaves on a projective scheme*, https://arxiv.org/abs/math/9807170 (an effective sheaf-cohomology approach using Gröbner bases and syzygies; the simpler Euler/Hilbert-polynomial computation above is sufficient here).

This combines classical algebraic correspondences and effective commutative algebra with the earlier geometric occurrence proof. No first-discovery claim is made.
