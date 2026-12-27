# v17 — Adjoint and Asai realizations by K3 surfaces

**Status (27 December 2026).** A general reduction for potentially non-dihedral, rational weight-two Bianchi systems, not a proof of the unrestricted generalized Eichler–Shimura conjecture. The inputs are established Kuga–Satake theory, Faltings's theorem, and the occurrence argument in [v14](../v14-structure/). The individual low-dimensional Clifford identifications and the relation between rank-19 K3 surfaces and quaternionic abelian surfaces are classical. No claim of priority is made for the formulation below. The calculation in Section 5 is a test on a known geometric construction, not the discovery of a previously missing Bianchi form.

## 1. Conventions and the statement

Let $K$ be an imaginary quadratic number field, $c$ its nontrivial automorphism, and $\rho_\ell:G_K\to\operatorname{GL}_2(\overline{\mathbf Q}_\ell)$ the system of a rational weight-two Bianchi newform with trivial central character. We use the covariant Tate-module convention $\det\rho_\ell=\chi_\ell$ (the cyclotomic character), so arithmetic Frobenius has polynomial $X^2-a_vX+Nv$ at a good place. Assume that the projective algebraic monodromy group is $\operatorname{PGL}_2$. In particular, $\rho_\ell$ and its adjoint remain absolutely irreducible upon every finite base extension. For a regular irreducible two-dimensional system, the other irreducible projective-monodromy possibilities are the finite case (incompatible with distinct Hodge–Tate weights after finite extension) and the normalizer-of-torus case (dihedral); compare [v16](../v16-dihedral/).

For a projective K3 surface $X$ over a number field $F$, put

$$
T_\ell(X)=\left(\operatorname{NS}(X_{\overline F})\otimes\mathbf Q_\ell\right)^\perp
\subset H^2_{\mathrm{et}}(X_{\overline F},\mathbf Q_\ell(1)).
$$

The perpendicular is taken after the divisor cycle class map, for the cup-product pairing. We use this **Tate-normalized** weight-zero representation, and write $T_B(X)$ for the corresponding rational Betti quadratic space (the Tate twist does not change the following similarity-class arguments).

**Theorem A (rank 19, equivalence).** Under the above assumptions, the following are equivalent.

1. There exists an elliptic curve $E/K$ with $V_\ell E\otimes\overline{\mathbf Q}_\ell\simeq\rho_\ell$, or an abelian surface $B/K$ with quaternionic multiplication and $V_\ell B\otimes\overline{\mathbf Q}_\ell\simeq\rho_\ell^{\oplus2}$. The same statements about the compatible good-prime polynomials then hold at every $\ell$.
2. There exists a K3 surface $X$ over a finite extension $F/K$ with geometric Picard number 19 for which

$$
T_\ell(X)\otimes\overline{\mathbf Q}_\ell
\simeq \operatorname{Ad}^0(\rho_\ell)|_{G_F}
=\operatorname{Sym}^2(\rho_\ell)\otimes\chi_\ell^{-1}|_{G_F}.
$$

It is enough to have this exact isomorphism at **one** prime $\ell$. It is not enough to match finitely many Euler factors without a separate comparison certificate. The implication $1\Rightarrow2$ even constructs $X$ over $K$.

Moreover, if (2) holds, the rational quadratic space $T_B(X)$ gives the quaternion algebra governing the realization:

$$
D=C^+(T_B(X)),\qquad
D\otimes_{\mathbf Q}\mathbf Q_\ell \simeq C_\ell
$$

at every $\ell$, where $C_\ell=\operatorname{span}_{\mathbf Q_\ell}\rho_\ell(G_K)$ is the degree-two central simple algebra in [v15](../v15-schur/). If $D$ is split, the realization is elliptic; otherwise it is a quaternionic surface. This is a statement about the *even Clifford algebra*, not just the numerical discriminant of a lattice.

**Theorem B (rank 18, sufficient criterion).** Let

$$
R_\ell=(\rho_\ell\otimes\rho_\ell^c)\otimes\chi_\ell^{-1}
$$

over $K$. Suppose a K3 surface $Y/F$ for some finite extension $F/K$ has geometric Picard number 18 and $T_\ell(Y)$ over $\overline{\mathbf Q}_\ell$ is isometric, up to scaling the invariant pairing, to $R_\ell|_{G_F}$. Then assertion (1) of Theorem A holds. The isometry condition is automatic from a representation isomorphism if $R_\ell|_{G_F}$ is absolutely irreducible. This includes the independent-factor case with connected derived monodromy $\operatorname{SL}_2\times\operatorname{SL}_2$.

In particular a rank-18 K3 surface over $\mathbf Q$ realizing either Tate-normalized Asai sign is sufficient, since those signs become equal on $G_K$. No converse for rank 18 is asserted for arbitrary QM surfaces.

## 2. Proofs

### 2.1 Removing the central character

Suppose that on some finite extension $F/K$ a two-dimensional constituent $W$ of an abelian Tate module has the same projective representation as $\rho_\ell|_{G_F}$. Conjugate the projective maps so they agree. Their ratio is a continuous scalar character $\eta$ with $W\simeq\rho_\ell|_{G_F}\otimes\eta$. It is defined over a finite coefficient field after enlargement and is de Rham at places over $\ell$: for instance it occurs in $W\otimes\rho_\ell^\vee$ as a subrepresentation, and the category of de Rham representations is closed under subquotients.

At every labelled embedding the weights of $\rho_\ell$ are $\{0,1\}$ in our convention, and those of $W$ are contained in $\{0,1\}$. A common scalar shift therefore has weight zero. The character $\eta$ is unramified outside finitely many primes and has finite image: by local class field theory a de Rham character of weight zero is smooth on the units at $\ell$; away from $\ell$, local class field theory identifies the inertia image with the image of local units, a finite group modulo a pro-$p$ group ($p\ne\ell$). Its image in the units of a finite $\ell$-adic coefficient field is consequently finite. Global class field theory then places it in a ray class quotient of finite order. Over a further finite extension $\eta$ is trivial.

Alternatively, with a Tate-module spin convention in which the spinor similitude is exactly $\chi_\ell$, the standard spin factors below have determinant $\chi_\ell$, and $\eta^2=1$ directly.

Thus $W$ gives an actual occurrence, not merely a projective occurrence. Apply v14: Weil-restrict the abelian variety, obtain $\rho_\ell$ as a constituent over $K$ by Frobenius reciprocity (or the induction/coinduction adjunction), and select a simple isogeny factor by Faltings. The rational Hecke field gives center $\mathbf Q$ and Schur multiplicity either 1 or 2. This produces assertion (1). Comparing the resulting abelian good-prime polynomials with the compatible automorphic system gives all $\ell$; no new geometric conjecture is invoked in this step.

### 2.2 The spin-lifting argument

We use the arithmetic Kuga–Satake construction in characteristic zero, not merely the existence of a complex torus. Choose a polarization of $X$ or $Y$ and pass to a finite field of definition of all divisor classes and of a lift to the GSpin Shimura moduli space. Put $P$ equal to Tate-normalized primitive second cohomology. There is an abelian variety $A$ over that finite extension for which the Clifford module is a Tate-module realization, and a Galois lift into $\operatorname{GSpin}(P)$ whose orthogonal projection is the actual action on $P$. For the characteristic-zero construction and the local-system compatibility see Madapusi Pera, [Section 4 of arXiv:1301.6326](https://arxiv.org/abs/1301.6326), and McAndrew, [Theorem 4.9 and its proof](https://arxiv.org/abs/2210.13675), in particular the passage from level structures to $T_\ell A$. The choice of homology versus cohomology may dualize the Clifford representation; the two-dimensional projective dual is the same, and Faltings semisimplicity gives the constituent in the Tate module.

Write $P=T_\ell\perp N_0$, where $N_0$ is the primitive algebraic subspace and is fixed pointwise after this extension. The entire inverse image of $\operatorname{SO}(T_\ell)$ (acting identically on $N_0$) in $\operatorname{GSpin}(P)$ is $\operatorname{GSpin}(T_\ell)$. Indeed, the natural inclusion of even Clifford algebras gives the subgroup $\operatorname{GSpin}(T_\ell)$, surjecting as an algebraic group onto $\operatorname{SO}(T_\ell)$; both have the same central kernel $\mathbf G_m$ in the projection. This argument can be checked after algebraic closure of the coefficient field, which suffices for finding constituents.

Over an algebraically closed characteristic-zero field:

* In dimension 3, $C^+(T)\simeq M_2$, $\operatorname{GSpin}(T)\simeq\operatorname{GL}_2$, and the orthogonal action is the traceless adjoint action. The left regular module contains the standard two-dimensional spin factor.
* In dimension 4, $C^+(T)\simeq M_2\oplus M_2$ and
  $\operatorname{GSpin}(T)\simeq\{(g,h)\in\operatorname{GL}_2^2:\det g=\det h\}$.
  Its two standard factors are the two half-spin modules. The vector action can be modeled on two-by-two matrices as $x\mapsto gxh^{-1}$; its two projective factors are the projections to $\operatorname{PGL}_2^2$. Equivalently the normalized tensor action of two two-dimensional representations with common determinant has the same projective factors. The two factors can be interchanged by changing orientation.

The inclusion $C^+(T)\hookrightarrow C(P)$ in the Clifford regular representation ensures that the indicated standard factors occur: the left regular representation on $M_2$ contains two copies of its standard module, and on $M_2\oplus M_2$ contains both. This argument needs only a finite extension and does not require a globally chosen rational primitive idempotent in a division algebra.

If the vector action is $\operatorname{Ad}^0\rho_\ell$, the adjoint identification, which is unique up to similarity of the invariant quadratic forms, recovers the projective class of $\rho_\ell$. If it is $R_\ell$, the product of the canonical alternating forms supplies the symmetric tensor pairing; the two projective half-spin factors are $\overline{\rho_\ell}$ and $\overline{\rho_\ell^c}$, where the bars here mean projectivization. We can select the first of them. In both cases Section 2.1 applies and proves the implication to an abelian realization. This establishes (2) implies (1) in Theorem A, as well as Theorem B.

### 2.3 The converse in rank 19

Given (1), take the abelian surface $S=E^2$ in the elliptic case and $S=B$ in the quaternionic case. Over an algebraic closure of the coefficient field, $V_\ell S=\rho_\ell\otimes M$, with $M$ a trivial two-dimensional multiplicity space. The elementary exterior-power identity gives

$$
\bigwedge^2(\rho_\ell\otimes M)\otimes\chi_\ell^{-1}
=
(\operatorname{Ad}^0\rho_\ell\otimes\bigwedge^2 M)
\oplus (\mathbf 1\otimes\operatorname{Sym}^2 M).
$$

In Tate-normalized cohomology this is the same decomposition, by duality. The first summand has dimension 3 and remains absolutely irreducible over finite extensions; the second is three-dimensional trivial. Faltings's homomorphism theorem implies the Tate theorem for divisors on abelian varieties (using a polarization to identify divisor classes with Rosati-symmetric homomorphisms). Over a field of definition of all classes, it follows that $\operatorname{NS}(S_{\overline K})$ has rank 3 and its perpendicular is the adjoint summand. Since the summands are distinguished by their dimensions and their action, the perpendicular has the specified action over $K$ itself.

Take the Kummer surface $X=\operatorname{Km}(S)$, resolving $S/\{\pm1\}$. The resolution adds sixteen divisor classes, and pullback via the resolved degree-two quotient identifies the transcendental rational cohomologies, up to scale of their quadratic forms. Therefore $X/K$ has geometric Picard number 19 and the required full $T_\ell$. This uses an actual quotient over $K$, not a complex period point with unknown arithmetic field of definition.

### 2.4 Recovering the Schur class from the K3 lattice

Let $C_\ell$ be the degree-two central simple algebra of v15; it is defined because all traces are rational. Its trace-zero subspace $C_\ell^0$ is an adjoint representation over $\mathbf Q_\ell$, with nondegenerate invariant quadratic form $q(x)=-\operatorname{nrd}(x)=x^2$ (the last equality denotes the central scalar). If (2) holds, absolute irreducibility of the adjoint on $G_F$ implies that the isomorphism descends to $\mathbf Q_\ell$: the rational Hom space becomes one-dimensional after scalar extension and any nonzero map is an isomorphism. The two invariant symmetric forms are proportional by Schur's lemma. Betti–étale comparison identifies the rational Betti form with the étale one, up to irrelevant scaling.

For a quaternion algebra $(a,b)$ in characteristic zero the trace-zero form has diagonal coefficients $(a,b,-ab)$ in the basis $i,j,ij$. The even Clifford algebra of a diagonal ternary form $(x,y,z)$ has symbol $(-xy,-xz)$. Applying this to $(a,b,-ab)$ yields $(-ab,a^2b)\simeq(-ab,b)\simeq(a,b)$. A common scalar factor in the diagonal changes the two entries only by squares. Consequently

$$
C^+(T_B(X))\otimes\mathbf Q_\ell \simeq C_\ell .
$$

First this conclusion holds at the particular $\ell$ used in (2). Once (1) is established, the same conclusion holds at every $\ell$ **if** the K3 adjoint comparison is known at every $\ell$. In fact it is: both systems are compatible, their common good-prime traces over $F$ coincide by the one-prime isomorphism, and their semisimplicity follows for the K3 transcendental cohomology from the arithmetic Kuga–Satake lift and Faltings (it is a subrepresentation of an endomorphism representation of an abelian Tate module, whose reductive algebraic monodromy gives semisimplicity under tensor operations). Chebotarev and Brauer–Nesbitt then give the other comparisons.

The quaternion algebra $D$ is indefinite since the real signature of $T_B(X)$ is $(2,1)$ up to convention/overall sign. If the abelian realization is a simple QM surface with all its endomorphisms defined over $K$, its endomorphism algebra has these same local Brauer classes by the double-centralizer argument of v15; quaternion algebras are isomorphic to their opposites and are determined globally by their ramification sets. If the elliptic realization exists, every local $C_\ell$ splits. This proves the final assertion of Theorem A. In combination with v15, the even Clifford algebra of any qualifying K3 lattice must split at every rational prime split in $K$.

## 3. Concrete Hecke filters

Use geometric Frobenius on unnormalized weight-two cohomology. For adjoint de-normalized by multiplying the three eigenvalues by $q=Nv$, the target polynomial is

$$
(X-q)\left(X^2-(a_v^2-2q)X+q^2\right).
$$

Indeed the unnormalized eigenvalues are $\alpha_v^2,\alpha_v\beta_v=q,\beta_v^2$. The fixed eigenvalue $q$ at good primes does not by itself mean the geometric Picard rank is 20; the adjoint representation need not have a global invariant line.

For the Asai system, using characteristic polynomials in $X$:

* At a good rational prime $p$ split as $v\bar v$, put $a=a_v,b=a_{\bar v}$. Both Asai signs have polynomial

$$
X^4-abX^3+p(a^2+b^2-2p)X^2-p^2abX+p^4 .
$$

This follows by expanding the four products of the two Frobenius eigenvalue pairs. From its first two nontrivial coefficients one recovers $ab$ and $a^2+b^2$, hence the unordered pair of squares $\{a^2,b^2\}$. Orientation and the simultaneous sign still need separate information.

* At a good rational prime $p$ inert in $K$, the nontrivial coset representative acts on the tensor by a flip with one factor of $\rho_\ell(\operatorname{Frob}_v)$ ($Nv=p^2$). After diagonalizing this two-by-two matrix, there are two eigenvalues $\alpha_v,\beta_v$ and a two-by-two block with eigenvalues $\pm p$. Thus the Asai-plus polynomial is

$$
(X^2-a_vX+p^2)(X^2-p^2).
$$

For the minus sign replace $a_v$ by $-a_v$. The mixed part of $H^2$ of a Weil-restricted abelian surface uses the minus sign, due to exchanging two degree-one factors in the exterior product. At inert primes its trace is therefore $-a_v$. The determinant of either normalized Asai sign is the character of $K/\mathbf Q$ (the flip has determinant $-1$). This determinant character is not the same datum as the lattice discriminant.

The polynomials for the normalized representations are obtained by scaling each eigenvalue by $q^{-1}$ or $p^{-1}$. For a K3 candidate, compute the algebraic contribution from the actual Galois action on its geometric divisor lattice before subtracting it from point-count traces; replacing that action unconditionally by 19 or 18 fixed divisors at every prime gives wrong answers.

## 4. Why two different K3 strategies are needed

An adjoint surface over $\mathbf Q$ whose restriction to $K$ realizes $\operatorname{Ad}^0\rho_\ell$ forces the adjoint to be invariant under $c$. In particular at split primes it forces $a_v^2=a_{\bar v}^2$. One cannot in general descend a rank-19 candidate to $\mathbf Q$. Even potential projective equivalence on a normal finite-index subgroup implies full projective equivalence when the projective image of that subgroup is Zariski dense: conjugation by each group element agrees on that dense image, so the two conjugating elements differ by an element of the trivial centralizer of $\operatorname{PGL}_2$ in itself. This rules out the adjoint-over-$\mathbf Q$ shortcut for the unequal-squared-trace cases.

The rank-18 Asai strategy instead retains information on both conjugate factors. Theorem B explains exactly what a genuine geometric realization of the higher automorphic lift would buy: a return to weight-one abelian cohomology through the two half-spin factors, followed by descent to $K$. The mere existence of the automorphic Asai representation, or of its compatible Galois system, does **not** prove existence of a K3 surface. In particular it is not permissible to replace this step by the analytic existence of the Asai $L$-function. See [Loeffler–Williams, p-adic Asai L-functions of Bianchi modular forms](https://arxiv.org/abs/1802.08207), and [Baldi, Recognizing Galois representations of K3 surfaces](https://arxiv.org/abs/1807.02579), whose general recognition result assumes major conjectures.

## 5. Reproducible check: a rank-18 Kummer surface over Q

Let $K=\mathbf Q(i)$ and let

$$
E:\ y^2=x^3+(1+i)x+1.
$$

At $p=13$ the two traces are $6,-4$ (ordinary Frobenius fields both $\mathbf Q(i)$); at $p=29$ they are $-6,-4$ (ordinary fields respectively $\mathbf Q(\sqrt{-5})$ and $\mathbf Q(i)$). Ordinary elliptic reductions with different endomorphism fields are not isogenous even over the algebraic closure of the finite field. Hence $E$ and $E^c$ are not geometrically isogenous; comparison of the ordinary fields at 13 and 29 also proves that $E$ is non-CM. This is a geometric test of the independent-factor case, without making a new modularity certification.

For $A=\operatorname{Res}_{K/\mathbf Q}E$, its Kummer surface over $\mathbf Q$ has geometric Picard number 18: over $\overline{\mathbf Q}$ the product $E\times E^c$ has precisely two independent divisor classes, and the sixteen exceptional classes are added. The mixed transcendental cohomology is Asai-minus. A particularly simple affine chart of the quotient is

$$
z^2=(u^3-3uv^2+u-v+1)^2+(3u^2v-v^3+u+v)^2 .
$$

Indeed, on the product set $x_1=u+iv,\ x_2=u-iv,\ z=y_1y_2$. The invariant equation is the norm of $f(u+iv)$ with $f(x)=x^3+(1+i)x+1$. Its smooth projective Kummer model is obtained from the quotient by resolving its sixteen nodes. The bad primes excluded from the check are 2, 5 and 17, since the norm of $4(1+i)^3+27$ is $425$.

For every odd good prime through 199 (43 primes), the chart was enumerated directly over $\mathbf F_p$ and compared with a separate computation of elliptic traces (at inert primes using all squares of $\mathbf F_{p^2}$). The independently computed counts agreed exactly:

* split: $\#\mathrm{chart}(\mathbf F_p)=p^2+ab$;
* inert: $\#\mathrm{chart}(\mathbf F_p)=p^2-a_v$.

For the resolved projective Kummer surface one can also compute its predicted count from the two factors and the rational nodes:

$$
\#X(\mathbf F_p)=1+p^2+
\begin{cases}
2p+ab+p\,t_1t_2 & p\text{ split},\\
-a_v+p\,t & p\text{ inert},
\end{cases}
$$

where $t_j$ counts the rational 2-torsion points of the indicated elliptic factor (including the origin) and $t$ counts $E[2](\mathbf F_{p^2})$. The split algebraic trace includes the two factor classes; the inert algebraic trace from these two is zero. The exceptional curves are permuted with the 2-torsion nodes. This formula also follows by averaging $\#A(\mathbf F_p)$ and $\#A^{(-1)}(\mathbf F_p)$ for the quotient, then adding $p$ for each rational node (each exceptional conic over a finite field is a projective line). The projective counts in the certificate are calculated by this formula, not by independent projective enumeration.

Files [check.js](check.js) and [check.json](check.json) supply a standalone replay in Node.js and exact machine-readable results. The published rows were calculated with integer arithmetic in JavaScript and the exact source was replayed, reproducing all 43 rows. They are not a finite-prime proof of Theorem A or B, which are proved in Section 2.

## 6. Next research step

The rank-19 condition turns the geometric part of rational non-CM Eichler–Shimura into a precise equivalent search problem on arithmetic K3 surfaces. Existing one-dimensional lattice-polarized K3 families on modular and Shimura curves offer a concrete way to attempt this search, including non-split even Clifford algebras. See [Elkies, Shimura curve computations via K3 surfaces of Néron–Severi rank at least 19](https://arxiv.org/abs/0802.1301), and [Morrison, On K3 surfaces with large Picard number](https://web.math.ucsb.edu/~drm/papers/k3Picard.pdf). The rank-18 route allows search over a rational base, using the inert-prime sign as an additional filter. Compare [Kumar–Kuwata on the K3 surfaces associated to products of elliptic curves](https://arxiv.org/abs/1409.2931).

A practical search should first choose a finite set of genuine Hecke systems independently of known elliptic/QM equations, build their adjoint and Asai target lists, choose explicit K3 families with provable geometric Picard lower bounds, filter candidate parameter values over suitable finite fields, reconstruct low-height algebraic parameters, and certify a global Galois comparison. For a rank-19 candidate the Clifford algebra gives a second independent filter, including the v15 splitting obstruction. For a rank-18 candidate count inert as well as split primes. The finite tests are necessary conditions and must not be confused with global descent or an existence theorem.

The unresolved step is still to prove that every relevant genuine Bianchi system admits one of these K3 realizations (or to provide another route to abelian cohomology). The present equivalence isolates that step precisely and shows why an actual higher-rank geometric realization, unlike a formal automorphic lift, would suffice.
