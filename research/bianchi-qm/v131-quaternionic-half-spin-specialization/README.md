# v131 — Quaternionic rank-four specializations of the two rank-eight Kuga–Satake constituents

30 December 2026. A rational Clifford-module calculation in the rank-four, square-determinant locus of the universal rank-eight K3 period domain. This is a Hodge-theoretic decomposition up to isogeny, not a proof that the Kuga–Satake correspondence is algebraic on the entire rank-fourteen K3 family. The split case has substantial prior work (Poon, cited below); no absolute priority claim is made for the division case.

## 1. Setup and statement

Use the rescaled rational quadratic space
$$M=U^2\oplus\langle-1,-1,-1,-1\rangle$$
of signature $(2,6)$ from the two-conic, two-line K3 family of v129. Let $\mathbb H=(-1,-1)_\mathbf Q$ denote Hamilton's rational quaternion division algebra, not its real scalar extension. We use Clifford relations $v^2=q(v)$, where $q$ is the quadratic form. In a Kuga–Satake construction the complex structure on the real even Clifford algebra is left multiplication by the product $J=e_1e_2$ of an oriented orthonormal basis of the positive period plane. Changing a common positive scale of the quadratic form makes no difference to the even Clifford and weight-one Hodge construction after its standard similarity identification; here we work directly with the rescaled form.

Let a square-determinant rank-four subspace $T\subset M$ of signature $(2,2)$ contain the positive period plane; in the geometric application it is the rescaled rational transcendental form of a Picard-eighteen fiber. Put $C=T^\perp\subset M$. The complementary $C$ is negative definite of dimension four with square determinant.

Write
$$
 C^+(T)=B_+\times B_-,\qquad
 C^+(C)=B'_+\times B'_-.
$$
The two $B_\pm$ are isomorphic to the same rational indefinite quaternion algebra $B$, possibly split, and the two $B'_\pm$ are isomorphic to the same definite quaternion algebra $B'$. The result is:

1. $C^+(M)\simeq M_4(\mathbb H)\times M_4(\mathbb H)$, and the two generic eight-dimensional abelian-variety constituents of its regular Kuga–Satake Hodge structure arise from the two simple left modules of rational dimension sixteen.
2. The Brauer classes satisfy
   $$[B']=[\mathbb H]+[B]\quad\text{in }\operatorname{Br}(\mathbf Q).$$
   In particular the ramified places of $B'$ are the symmetric difference of those of $\mathbb H$ and $B$.
3. On this period subdomain, **each** of the two ambient rational weight-one constituents of dimension sixteen decomposes as follows:
   * For division $B$, it is two copies of the regular left $B_+$ weight-one structure plus two copies of the regular left $B_-$ structure. The corresponding eight-dimensional abelian variety is isogenous to $A_+^2\times A_-^2$, where $A_\pm$ are abelian surfaces with an action of $B^{\rm op}$. These surfaces are the two half-spin Hodge constituents of $T$.
   * For split $B$, it is four copies of the two-dimensional standard left $B_+$ structure plus four copies of the standard left $B_-$ structure. The corresponding eight-dimensional abelian variety is isogenous to $E_+^4\times E_-^4$ for elliptic curves $E_\pm$.

The assertions are about Hodge structures and corresponding abelian varieties up to isogeny. In particular they hold for the genuine independent quaternionic rank-four situations investigated earlier. If additionally $\operatorname{End}_{\rm Hdg}(T)=\mathbf Q$, the Hodge-group argument in Section 5 guarantees that in the division case $A_\pm$ are simple, non-isogenous, with full rational endomorphism algebra $B^{\rm op}$, rather than potentially decomposable surfaces with extra CM endomorphisms. Without this extra hypothesis the decomposition and quaternion action still hold, but simplicity is not asserted.

## 2. The ambient Clifford algebra

For $N=\langle-1,-1,-1,-1\rangle$, let $e_1,\dots,e_4$ be its orthogonal unit basis, with $e_i^2=-1$. The products $e_1e_2,e_1e_3$ square to $-1$ and anticommute, so generate $\mathbb H$. The volume element $\omega_N=e_1e_2e_3e_4$ is central in $C^+(N)$ and squares to $1$. The PBW monomials show that adjoining $\omega_N$ gives a direct sum of two copies of $\mathbb H$ under the two idempotents $(1\pm\omega_N)/2$. Thus
$$C^+(N)=\mathbb H\times\mathbb H.$$
In the full Clifford algebra, any invertible odd generator exchanges those idempotents by conjugation. The two equal corners are each $\mathbb H$, since odd elements anticommute with $\omega_N$, and therefore the full Clifford algebra is $M_2(\mathbb H)$ (the usual matrix algebra from two complementary equivalent idempotents).

Adding a rational hyperbolic plane on the level of full Clifford algebras multiplies the matrix size by two. For completeness, choose isotropic generators $u,v$ with $uv+vu=1$. In $M_2(C(V))$ send a vector $x\in V$ to $\operatorname{diag}(x,-x)$, send $u$ and $v$ to the two off-diagonal matrix units, and use the defining Clifford relations. These matrices generate $M_2(C(V))$, and dimensions agree, so they give $C(V\perp U)\simeq M_2(C(V))$.

Two hyperbolic planes give $C(M)\simeq M_8(\mathbb H)$. Since the discriminant of $M$ is square and the dimension is eight, the rational normalized volume element $\omega_M$ satisfies $\omega_M^2=1$. The even algebra is centralizer of $\omega_M$. Its two idempotents $(1\pm\omega_M)/2$ are complementary and conjugate by any invertible nonisotropic vector (which is odd), so their matrix ranks over $\mathbb H$ are four each. It follows that
$$
 C^+(M)\simeq M_4(\mathbb H)\times M_4(\mathbb H).
$$

Each block $D_\pm=M_4(\mathbb H)$ has one simple left-module isomorphism class, represented by $\mathbb H^4$ of rational dimension sixteen. Write $S_\pm$ for fixed simple left ideals in these blocks. The Kuga–Satake Hodge structure on the regular left module $C^+(M)$ has complex structure given by left multiplication by $J$. A left ideal is stable under this complex structure. Equivalently it is the image of right multiplication by an idempotent, which commutes with $J$.

The ordinary Kuga–Satake polarization restricts to each of these rational weight-one Hodge subspaces: for a polarized weight-one structure a complex-structure-invariant real subspace has nondegenerate restriction, by positivity of the polarization with the complex structure. Thus these subspaces are themselves polarizable. The usual equivalence between polarizable rational weight-one Hodge structures and complex abelian varieties up to isogeny gives eight-dimensional abelian varieties for $S_+$ and $S_-$. The regular module consists of four copies of each $S_\pm$, since each $M_4(\mathbb H)$ is four copies of its simple left module. In the very general rank-eight situation these are the usual two simple, non-isogenous eightfolds (with Hamilton quaternion endomorphisms), as in Poon, Theorem 3.1.1 cited below. At special periods we retain the same simple **Clifford modules**, without presuming they remain simple Hodge structures.

## 3. Parity corners and the Brauer relation

For the nondegenerate orthogonal decomposition $M=T\perp C$, multiplication gives an injective algebra map
$$
 C^+(T)\otimes C^+(C)\hookrightarrow C^+(M).
$$
Even elements from the two subspaces commute, and injectivity follows from the PBW basis on their concatenated ordered bases (equivalently the graded tensor product for the full Clifford algebras). The normalized rank-four volume elements $\omega_T,\omega_C$ square to one. Their primitive central idempotents in the respective even algebras are $p_s=(1+s\omega_T)/2$ and $q_t=(1+t\omega_C)/2$, for $s,t=\pm1$. Up to the choice of overall volume sign we have $\omega_M=\omega_T\omega_C$.

The center of the rank-four even Clifford algebra consists of the two volume factors. Each simple component is a quaternion algebra; for $T$ its real type is split since its signature is $(2,2)$, while for $C$ it is Hamilton type by negative definiteness. The two components of each are isomorphic (e.g., conjugation by an invertible odd vector exchanges them). In particular $B_s\otimes B'_t$ is a central simple rational algebra of degree four, rational dimension sixteen.

The four pairwise orthogonal nonzero idempotents
$$
 e_{s,t}=p_s q_t=\tfrac14(1+s\omega_T)(1+t\omega_C)
$$
belong to the ambient halfspin block determined by $st$ (with possible exchange of its two labels). Inside each $D_\pm$ there are exactly two such complementary idempotents. A nonzero idempotent $e$ of $D_\pm=M_4(\mathbb H)$ gives a matrix corner $eD_\pm e\simeq M_k(\mathbb H)$, with reduced degree $2k$ for some positive integer $k$. Each corner contains the unital copy of $B_s\otimes B'_t$ with unit $e_{s,t}$ from the injection above. Consequently its dimension is at least sixteen and $k\ge2$. Since the two complementary idempotents have matrix ranks adding to four, both have $k=2$. The corner and included algebra then have the same rational dimension:

$$
 e_{s,t}D_\pm e_{s,t}\simeq B_s\otimes B'_t
                         \simeq M_2(\mathbb H).
$$

Comparing Brauer classes proves $[B]+[B']=[\mathbb H]$, as asserted. This derivation uses the actual algebra corners, rather than assuming a tensor formula for even Clifford Brauer classes of an orthogonal sum. It also gives the multiplicities needed below.

For example, if $B$ has rational discriminant $6$ (ramified at $2,3$), then $B'$ is definite ramified at $3$ and infinity; for $B$ of discriminant $14$, $B'$ is definite ramified at $7$ and infinity. If $B$ is split, $B'=\mathbb H$. These are immediate local-invariant computations.

## 4. Weight-one specialization on both ambient modules

At the given period the orthonormal positive plane lies in $T$, so $J\in C^+(T)_\mathbf R$. It commutes with the central idempotents of $C^+(T)$ and with $C^+(C)$; hence every $e_{s,t}S_\pm$ is a rational Hodge substructure. In each $S_\pm\simeq\mathbb H^4$ precisely two such summands are nonzero, corresponding to the two pairs of signs with the prescribed product. Each has $\mathbb H$-rank two by the corner rank calculation, or rational dimension eight. The two summands use different $s$, one for $B_+$ and one for $B_-$.

Write $J_s$ for the projection of $J$ to $B_s\otimes\mathbf R$; it has square $-1$. Because the subspace $e_{s,t}S_\pm$ is a left module under the embedded $B_s$, its complex structure is precisely the action of $J_s$.

* If $B$ is division, every left $B_s$ module of rational dimension eight is free of rank two. A module isomorphism with $B_s^{\oplus 2}$ intertwines the action of $J_s$, hence respects the weight-one Hodge structure. Each regular left $B_s$ with this complex structure is polarizable by transport from a summand of the polarized Hodge space, has rational dimension four, and gives an abelian surface $A_s$. Right multiplication by $B_s^{\rm op}$ gives its quaternion endomorphisms. The complementary ambient sign gives the same Hodge structures because only the $T$-volume sign $s$, not the $C$ sign $t$, enters $J_s$.
* If $B$ is split, each $B_s$ is $M_2(\mathbf Q)$. Its standard simple left module has rational dimension two. The dimension-eight summand is a direct sum of four such standard modules, with $J_s$ acting on each. They give a polarizable two-dimensional rational weight-one Hodge structure, hence an elliptic curve $E_s$, repeated four times.

Thus both ambient halfspin constituents specialize to $A_+^2\times A_-^2$ in the division case and $E_+^4\times E_-^4$ in the split case, up to isogeny, as claimed. These constituent weight-one structures coincide with those of the halfspin construction applied directly to $T$: its regular even Clifford module is $B_+\oplus B_-$ with complex structure given by the same left multiplication $J$. For division $B$ this gives $KS(T)\sim A_+\times A_-$; for split $B$ it gives $KS(T)\sim E_+^2\times E_-^2$. (Here $KS(T)$ uses the even regular module.) The dimension check for the full ambient regular module is
$$
 KS(M)|_T\sim
 \begin{cases}
 A_+^{16}\times A_-^{16},& B\text{ division},\\
 E_+^{32}\times E_-^{32},& B\text{ split},
 \end{cases}
$$
both of total complex dimension sixty-four, as required.

These decompositions are for the Hodge structures with their inherited polarizability, not for a specified principal polarization. No Rosati-symmetry claim about the displayed volume projectors is needed: any rational complex-structure-invariant subspace of a polarizable weight-one structure acquires a polarization by restriction and represents an abelian variety up to isogeny.

## 5. Simplicity and independence

A division quaternion action alone on an abelian surface does **not** logically imply geometric simplicity or that this is its full endomorphism algebra. For example, more endomorphisms may occur on a CM-square surface. The following sufficient hypothesis settles the desired genuine case:
$$
 \operatorname{End}_{\rm Hdg}(T)=\mathbf Q.
$$
For an irreducible polarizable rational Hodge structure of K3 type with this endomorphism field, Zarhin's theorem gives its Hodge group as $\operatorname{SO}(T)$. To see the implication for these weight-one constituents, consider the Hodge circle acting on $C^+(T)$ by left multiplication with $\cos\theta+\sin\theta\,J$ (up to the usual orientation convention). This lies in $\operatorname{Spin}(T)_\mathbf R$, and its conjugation action on $T$ is the Hodge circle of the Tate-normalized K3-type structure, rotating its positive plane through $2\theta$. The connected rational group generated by the weight-one Hodge circle is therefore contained in $\operatorname{Spin}(T)$ and projects onto $\operatorname{SO}(T)$. The latter projection is the finite central spin covering, so the group must be all of $\operatorname{Spin}(T)$.

For a rank-four negative quaternion norm form of signature $(2,2)$, the spin group is $\operatorname{SL}_1(B)\times\operatorname{SL}_1(B)$, with the two halfspin representations given by the two components of the even Clifford algebra. Equivalently this is the usual spin covering of the norm space, acting by $x\mapsto u x v^{-1}$ for norm-one $u,v$. Hence on the regular module $B_s$ its first or second norm-one factor acts by left multiplication and the other acts trivially.

The linear span of the norm-one group in its standard left algebra is the full quaternion algebra (after scalar extension this is the assertion that $\operatorname{SL}_2$ spans $M_2$, and descends over $\mathbf Q$). The commutant on the regular module is therefore exactly right multiplication by $B_s^{\rm op}$. Thus in the division case
$$
 \operatorname{End}^0(A_s)=B_s^{\rm op};
$$
this is division, so by Poincaré reducibility the abelian surface is simple over the algebraically closed ground field. The two surfaces have no nonzero Hodge homomorphisms between them: the spin factor acting on one acts trivially on the other, and the standard representation has no invariant vector or covector. Consequently they are non-isogenous.

The same group argument in the split case yields non-isogenous non-CM elliptic curves for this endomorphism-free rank-four Hodge situation. Without the sufficient hypothesis the decomposition of Section 4 still holds, but neither independence nor full-endomorphism equalities are asserted.

For the genuine independent quaternionic rank-four Asai situations considered earlier, this calculation describes the specialization once the known half-spin Hodge factors are identified. It does not itself identify any new Bianchi representation with a particular period.

## 6. Relation to previous work and arithmetic scope

F. Poon, *Kuga-Satake construction on families of K3 surfaces of Picard rank 14*, arXiv:2504.08270v2, https://arxiv.org/abs/2504.08270v2, Theorem 3.1.1 gives the very general decomposition into two simple, non-isogenous abelian eightfolds with totally definite quaternion endomorphisms, repeated four times each in the regular Kuga–Satake variety. Theorem 5.0.2 and Remarks 5.0.6–5.0.7 describe the split rank-four specializations of the eightfolds as $E_1^4\times E_2^4$ (including other relevant rank-eight lattice domains). This is substantial prior work for the ambient and split setting. Our calculation gives the complementary division-quaternion module multiplicities and the Brauer relation of the negative algebraic complement, for the specific rational form of this branch family. No exhaustive priority survey has been made.

For the endomorphism-free criterion in Section 5, see Yu. G. Zarhin's theorem on Hodge groups of K3-type structures, as presented in D. Huybrechts, *Lectures on K3 Surfaces*, Chapter 3, Theorem 3.9 in the author's draft (https://www.math.uni-bonn.de/people/huybrech/K3.html). The spin covering and Clifford module calculations are independent of arithmetic comparison conjectures.

The assertions above are statements about rational polarized Hodge structures and complex abelian varieties up to isogeny. If a number-field model of the usual Kuga–Satake abelian variety is chosen (after a finite extension), Hodge homomorphisms between the complex abelian varieties are algebraic and their abelian subvarieties and isogenies descend to a finite extension of the field of definition. This observation does not prove algebraicity of the Kuga–Satake correspondence from the K3 surface, nor construct these factors by explicit equations, nor establish a Galois comparison with a specified automorphic form. Those are separate geometric and arithmetic tasks.
