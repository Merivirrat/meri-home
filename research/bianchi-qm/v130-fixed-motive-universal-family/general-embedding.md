# An unrestricted rank-two through rank-five embedding theorem, and the larger-rank obstruction

30 December 2026. This is a strengthening of the rational embedding step in v129 and the fixed-motive occurrence result in v130. It uses classical local and global quadratic-form classification. No priority claim is made.

## 1. Exact rational criterion

Let

$$
 M=U^2\oplus\langle-1,-1,-1,-1\rangle
$$

be the rescaled rank-eight rational complement of the fourteen basic divisor classes of the universal two-conic, two-line double-plane family. Its signature is $(2,6)$.

**Theorem.** Every nondegenerate rational quadratic space $q$ of rank $r$ and real signature $(2,r-2)$ embeds isometrically in $M$ for $2\le r\le5$. Neither a square determinant nor a particular quaternion presentation is required.

There is also an exact larger-rank criterion. For $6\le r\le7$, put $m=8-r$ and set

$$
 d=\det(M)/\det(q)\quad\text{in }\mathbf Q^\times/\mathbf Q^{\times2},
 \qquad
 e_v=\epsilon_v(M)\epsilon_v(q)(\det(q),d)_v,
$$

where $\epsilon_v$ is the Hasse invariant defined by the product of Hilbert symbols of pairs of *distinct* diagonal entries, and $(\, ,\,)_v$ is the local Hilbert symbol.

* If $r=6$, then $d$ is positive. The embedding exists exactly when $e_p=1$ at every finite prime $p$ for which $-d$ is square in $\mathbf Q_p$.
* If $r=7$, then $d$ is negative. The embedding exists exactly when $e_v=1$ at every place $v$.
* If $r=8$, an embedding exists exactly when $q\simeq M$, which is the ordinary determinant-and-Hasse equivalence test (the signature is already fixed).

These conditions concern rational isometric embeddings, not integral primitive lattice embeddings.

## 2. Proof

An embedding of $q$ into $M$ is equivalent to an orthogonal decomposition $M\simeq q\perp c$ with a negative definite rational form $c$ of dimension $m=8-r$. For $m>0$, its necessary determinant is $d$ as above. The orthogonal-sum formula

$$
 \epsilon_v(q\perp c)=\epsilon_v(q)\epsilon_v(c)
                     (\det(q),\det(c))_v
$$

forces $\epsilon_v(c)=e_v$.

The proposed signs are $+1$ for all but finitely many places, and Hilbert reciprocity gives $\prod_v e_v=1$. Indeed each Hasse product for a global diagonal form has product one, and the cross Hilbert symbol does as well. The real determinant sign of $d$ is $(-1)^m$, since the signatures of $M$ and $q$ have negative indices $6$ and $r-2$. Their difference is $8-r=m$. Moreover the real Hasse sign is exactly $(-1)^{m(m-1)/2}$: the negative definite real $m$-space gives an orthogonal decomposition at the real place with the correct signature, hence the orthogonal-sum formula computes its sign as $e_\infty$. Thus all real and reciprocity conditions hold automatically.

### Complement dimension at least three

At every finite prime $p$, a ternary form over $\mathbf Q_p$ can have any prescribed determinant squareclass $d_p$ and either Hasse sign. Here is a direct way to see the local existence, including $p=2$:

* The form $U\perp\langle-d_p\rangle$ is isotropic and has determinant squareclass $d_p$ (the hyperbolic plane has determinant $-1$).
* Let $D_p$ be the quaternion division algebra over $\mathbf Q_p$, presented as $(a,b)$. The reduced norm on its pure-quaternion subspace is the anisotropic ternary form $\langle-a,-b,ab\rangle$. Its determinant is a square. Multiplying this form by a representative of $d_p$ gives determinant squareclass $d_p^3=d_p$ while preserving anisotropy.

The two forms have the same dimension and determinant but are not isometric, so the local Hasse invariant distinguishes them by the classification of forms over $\mathbf Q_p$. They therefore realize both signs. Appending $\langle1\rangle$ as often as necessary preserves determinant and Hasse invariant. This supplies a local $m$-dimensional form with the required $d_p,e_p$ at each finite prime whenever $m\ge3$.

The compatibility conditions for global existence are now precisely those already verified: fixed global determinant, local signs trivial at almost all places and with product one, and the prescribed real signature. By the existence theorem for rational quadratic forms with prescribed invariants, there exists one global rational form $c$ of dimension $m$, determinant $d$, these signs, and negative definite real signature. In particular this is not merely an assertion that independent local complement spaces exist; the compatibility theorem produces a single global complement. Local equivalence and Hasse–Minkowski classification then imply $q\perp c\simeq M$. This proves the theorem for $r\le5$.

### Complement dimension two

A binary form with determinant $d_p$ is of the shape $\langle u,d_p/u\rangle$. Its Hasse invariant is

$$
 (u,d_p/u)_p=(u,-d_p)_p.
$$

Consequently it is always $+1$ if $-d_p$ is square. Otherwise both signs occur by nondegeneracy of the local Hilbert symbol. This proves the stated necessary finite-place condition for $r=6$ and, if it holds, gives all required local binary forms. The global existence theorem applies again (its binary condition is exactly the one just checked). Since $m=2$, the real sign is $-1$ and the determinant positive, compatible with negative definite signature. Thus the condition suffices as well.

Equivalently, the signs $e_v$ define a rational quaternion algebra by reciprocity, ramified precisely at the places with $e_v=-1$. It is definite because $e_\infty=-1$. The binary complement exists exactly when $\mathbf Q(\sqrt{-d})$ embeds in that algebra, by the Albert–Brauer–Hasse–Noether embedding criterion: none of its ramified places can split in the field. In a presentation $(-d,b)$ of this definite quaternion algebra one has $b<0$, and the binary complement is $\langle b,d/b\rangle$.

### Complement dimensions one and zero

When $m=1$, the unique form of determinant $d$ is $\langle d\rangle$ and its Hasse signs are all $+1$. Since $d<0$, the real signature is automatically the required one. Matching these signs is therefore necessary and sufficient by local/global classification.

When $m=0$, the required embedding is an isomorphism, so ordinary equivalence of the rank-eight forms is necessary and sufficient.

## 3. Consequence for fixed K3 motives

Let $X_0$ be a projective K3 surface over a number field with geometric Picard number $\rho\ge17$. Its rational transcendental Hodge space $T_0$ has dimension $r=22-\rho$ in the range $2\le r\le5$, signature $(2,r-2)$, and may have square or nonsquare determinant. Apply the theorem to $q=T_0(1/2)$. The precise scale is important: the rational embedding into $M=L_{\rm bas}^{\perp}(1/2)$ becomes an isometric embedding of the original form $T_0$ into the *unscaled* basic complement.

The fixed-period occurrence argument of v130 now applies without a determinant assumption:

1. Move the image of the actual oriented positive period plane of $T_0$ by a rational isometry of $M$ into the analytic open period image of the universal double-plane branch family. Rational isometries are dense in the real identity component by the Cayley-chart argument in v129. The resulting period has exactly this embedded transcendental Hodge space: within $T_0$ there is no nonzero rational $(1,1)$ class, by the definition of transcendental and Lefschetz $(1,1)$. All orthogonal directions are algebraic. Thus the resulting complex member $X$ has $\rho(X)=\rho(X_0)$ and a rational Hodge isometry $T(X)_\mathbf Q\simeq T_0$.
2. Both full rational second cohomology lattices are the rational K3 form. Witt cancellation gives an isometry on the complements of the two transcendental subspaces, and both such complements are of Hodge type $(1,1)$. Extend the transcendental isometry to an isometry of full rational Hodge structures $H^2(X_0,\mathbf Q)\simeq H^2(X,\mathbf Q)$.
3. By Buskin's theorem this rational Hodge isometry of projective K3 surfaces is induced by an algebraic correspondence. Spread the double-plane member and correspondence over a smooth integral finite-type base over $\overline{\mathbf Q}$, with the original complex fiber coming from the generic-field embedding. The adjoint identities of the cohomological isometry hold in the relative lisse cohomology upon spreading (proper smooth base change and cycle-class compatibility with flat fiber restriction), since they hold at the geometric generic point by complex comparison.
4. Specialize to a closed $\overline{\mathbf Q}$ point of this base on the good family. The corresponding algebraic correspondence remains an isometry of $H^2$ for every coefficient prime, and in Betti cohomology it is a Hodge isometry; hence the Picard number and transcendental rational Hodge structure are preserved. The data descend to a finite number field extension of the field of definition of $X_0$. The induced isometry of the transcendental $\ell$-adic Galois representations is then defined over that finite extension (for all $\ell$ using the same correspondence).

Thus **every number-field projective K3 surface of geometric Picard number at least seventeen has its fixed transcendental motive realized, up to the stated algebraic-correspondence isometry and finite extension, in the universal two-conic, two-line family**. The same result for Picard number fourteen, fifteen or sixteen holds when the corresponding embedding criterion in Section 1 is satisfied. The determinant-free Picard-eighteen case strictly strengthens v130's initial square-determinant hypothesis, and also covers Picard nineteen and twenty and the rank-five/Picard-seventeen case.

All statements still concern already geometrically realized K3 structures. They do not supply a K3 motive for an arbitrary compatible system not known to occur geometrically, nor do they compute the arithmetic parameters or correspondence for a specified Bianchi label.

## 4. References

The local and global quadratic-form input is exactly J.-P. Serre, *A Course in Arithmetic*, Graduate Texts in Mathematics 7 (Springer, 1973), Chapter IV §2.3 (local classification, Theorem 7), §3.3 (global equivalence, Theorem 9, and prescribed invariants, Proposition 7, pp. 44–45). In particular Proposition 7 states both the binary condition at places where the determinant is $-1$ modulo squares and the unrestricted dimension-at-least-three existence with the reciprocity and real-sign conditions. See the publisher: https://link.springer.com/book/10.1007/978-1-4684-9884-4 . The optional binary formulation uses the standard Albert–Brauer–Hasse–Noether quaternion embedding criterion.

For the geometric argument see v129 (period image and rational density) and v130 (fixed Hodge isometry and spreading). The required algebraicity theorem is N. Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*, J. Reine Angew. Math. 755 (2019), DOI https://doi.org/10.1515/crelle-2017-0027 , https://arxiv.org/abs/1510.02852 .
