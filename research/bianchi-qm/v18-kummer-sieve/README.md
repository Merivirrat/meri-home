# v18 — Recovering genuine Bianchi forms on the rank-18 Kummer locus

**27 December 2026. Status:** a constructive benchmark for the rank-18 Asai criterion in [v17](../v17-k3/), with a general identifiability result explaining the limits of the sieve. We reconstruct 22 low-level, genuine non-CM rational Bianchi newforms over $\mathbf Q(i)$ (eleven conjugate pairs) using their Hecke data alone, without reading elliptic-curve equations from a database. These low levels are in previously tabulated ranges; the examples are independent reconstructions rather than a claim of new isogeny classes. The argument uses the published full newspace dimensions and modularity over $\mathbf Q(i)$ to identify the forms exactly, not just empirical trace agreement. It does not settle the unrestricted Eichler–Shimura conjecture or produce a new division-QM example.

## 1. A moduli sieve that can be run

The product Kummer locus is parameterized by two elliptic curves up to interchange and isogeny-related realizations. On the rational diagonal determined by complex conjugation, start with $K=\mathbf Q(i)$ and a general Weierstrass equation over $\mathbf Z[i]$:

$$
E:\quad y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6.
$$

We search the following coefficient representatives, without assuming a candidate equation for any selected target:

* $a_1,a_3$ have both components in $\{0,1\}$;
* $a_2$ has both components in $\{-1,0,1\}$;
* $a_4,a_6$ have both components in $[-8,8]\cap\mathbf Z$.

The first three restrictions are natural under integral changes of variables: first change $y$ by $sx$ to reduce $a_1$ modulo 2, then translate $x$ to reduce $a_2$ modulo 3, and finally translate $y$ to reduce $a_3$ modulo 2. Changes may enlarge the other coefficients, so the bounded search is not exhaustive over all elliptic curves. It also contains many equivalent models. Its exact size is $4\cdot9\cdot4\cdot17^4=12,027,024$ equations.

With the usual Weierstrass invariants $b_2,b_4,b_6,c_4,c_6,\Delta$, write $f(x)=4x^3+b_2x^2+2b_4x+b_6$. The quotient of $\operatorname{Res}_{K/\mathbf Q}E$ by $-1$ has a rational affine chart

$$
z^2=N_{K/\mathbf Q}f(u+iv).
$$

Its resolution is the associated Kummer K3 surface. At a rational split prime $p=v\bar v$ of good reduction, the mixed degree-two trace is $a_v a_{\bar v}$ and the coefficient of $X^2$ of the degree-four polynomial is $p(a_v^2+a_{\bar v}^2-2p)$. At an inert good prime it is $-a_v$, with the minus sign from the exterior-product action (see v17).

The sieve thus first operates on the **symmetric** pairs $(ab,a^2+b^2)$ rather than individual signed, labelled traces. It does not use an elliptic database to choose coefficients. Arithmetic over both residue fields is precomputed for all short-form pairs at each sieve prime: the original curve is isomorphic to $y^2=x^3-27c_4x-54c_6$ in characteristics other than 2 and 3. The signed trace lookup receives only the reduced $c_4,c_6$. For validation the independent point-count formula uses the original $f(x)$ and the explicit square set of the finite field, without using the short-model table.

## 2. Target selection and arithmetic outcome

Data: [Cremona's bianchi-data](https://github.com/JohnCremona/bianchi-data) at pinned commit 73d00de01edf963b8ed144f0ac8a9f9460155a96. Start with the first 100 published records in the Gaussian field, select rational weight-two records with base-change and CM flags both zero, require the six training primes $13,17,29,37,41,5$ to be prime to the norm of the level, and require unequal squared Hecke traces at at least one split good prime. This leaves **22 labels**, representing eleven conjugate pairs. The asymmetry rules out a twist of a base change with trivial determinant condition; the explicit ordinary-field checks below also certify the geometric non-CM, non-conjugate-isogeny property of the recovered curves.

The original data are not redistributed. The replay script downloads the pinned input files and checks their Git blob SHA hashes; see [sources.json](sources.json). The prime indexing is the order of the 167 rows of fieldinfo-1 (norms through 997), using $i=-b\pmod p$ for HNF $(p,b,1)$.

| Training primes used in order | Surviving equations matching some Asai target | Surviving equations matching some labelled target |
|---|---:|---:|
| 13 | 1,838,321 | 964,721 |
| +17 | 35,624 | 8,484 |
| +29 | 699 | 137 |
| +37 | 114 | 86 |
| +41 | 114 | 86 |
| +5 | 114 | 86 |

The first column is a joint sieve across 22 targets, not counts for a single target. The labelled column is an exact simultaneous comparison within the same box. All counts include equivalent Weierstrass equations and are not a count of distinct curves.

Validation at the rest of the 167 listed places (excluding **all** places over rational primes dividing the target level norm, and including the rational prime 2 for labelled checks when it is good) gives:

* All 22 targets have a candidate with the full labelled trace comparisons. There are 70 equations in the surviving box with this property, including duplicates.
* 94 equations agree with the full Asai split/inert comparison (at odd rational primes prime to the level); of these, 24 do not pass the naive labelled check on their displayed model. Sixteen are exactly isomorphic over $K$ to a recovered labelled curve, but their displayed discriminants include an extra factor $2^{12}$ in norm and the literal equation has bad reduction at 2. Eight are quadratic twists by 2 of a recovered labelled curve. Both statements have exact Gaussian square certificates in [result.json](result.json).
* The remaining 20 fail the held-out comparison. This is why training-only matches are not proofs.

For one chosen smallest-discriminant representative per label, 3,616 signed good-place comparisons were made (164 or 165 per label). In addition, for one representative per conjugate pair, the affine norm-double-plane chart itself was independently enumerated over $\mathbf F_p$ at odd good rational primes through 53. All **142** point counts equal $p^2$ plus the prescribed mixed trace, including at inert primes. The rank-18 assertion is not inferred from these finite point counts: it follows from the geometry and the ordinary-reduction checks in Section 3.

### Representative equations

Each pair $(a,b)$ denotes $a+bi$. The omitted conjugate label has its own explicitly verified model in the JSON certificate. The last column gives a split rational prime where the two ordinary reductions have distinct imaginary quadratic Frobenius fields.

| Bianchi label (field prefix 2.0.4.1) | $(a_1,a_2,a_3,a_4,a_6)$ | Norm of minimal discriminant | Full newspace dimension | Witness prime |
|---|---|---:|---:|---:|
| 106.1-a | (0,1), (1,-1), (1,1), (0,-1), (0,-1) | 27136 | 1 | 13 |
| 194.1-a | (0,1), (1,-1), (1,0), (-4,-4), (0,4) | 3104 | 2 | 29 |
| 194.1-b | (0,1), (0,1), (0,1), (0,-1), (1,0) | 12416 | 2 | 17 |
| 233.1-a | (0,0), (-1,1), (1,0), (0,-1), (0,0) | 233 | 1 | 5 |
| 257.1-a | (0,1), (0,-1), (1,0), (0,0), (0,0) | 257 | 1 | 13 |
| 277.1-a | (0,1), (-1,1), (1,1), (1,-2), (0,0) | 277 | 1 | 5 |
| 314.1-a | (0,1), (-1,1), (1,0), (0,-1), (0,0) | 628 | 1 | 5 |
| 362.1-a | (0,1), (1,-1), (0,1), (1,1), (0,0) | 1448 | 1 | 13 |
| 509.1-a | (1,1), (-1,-1), (0,1), (1,0), (0,0) | 509 | 1 | 5 |
| 538.1-a | (0,1), (1,1), (1,0), (0,-1), (0,0) | 4304 | 2 | 5 |
| 538.1-b | (0,1), (-1,1), (0,0), (1,0), (-1,0) | 8608 | 2 | 5 |

For instance, the label 2.0.4.1-233.1-a gives the independently found curve

$$
y^2+y=x^3+(-1+i)x^2-ix.
$$

Here $b_2=-4+4i,\ b_4=-2i,\ b_6=1,\ \Delta=13+8i$. The corresponding K3 over $\mathbf Q$ has the chart

$$
z^2=N_{\mathbf Q(i)/\mathbf Q}\left(4(u+iv)^3+(-4+4i)(u+iv)^2-4i(u+iv)+1\right).
$$

At $p=5$ the two elliptic traces are $-2,-3$, and the ordinary Frobenius fields are $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-11})$. At inert $p=3$, the affine chart count is 13, agreeing with the signed Asai trace $4$. These are direct outputs of the sieve and validation, not supplied equations.

## 3. Why the 22 selected identifications can be certified

For every one of the 22 representatives, the norm of $\Delta$ is $2^k p$, where $p$ is the single odd prime dividing the level norm. If the level norm is odd then $k=0$; otherwise $k>0$ and $c_4$ is a unit at $(1+i)$. The odd prime is split and exactly one prime above $p$ divides $\Delta$, with valuation one. Its HNF agrees with the prime dividing the level generator in the input. Thus reduction is good away from the stated bad ideals; valuation one implies multiplicative reduction at the odd ideal; the $c_4$-unit criterion implies multiplicative reduction also at the dyadic ideal when present. The model is locally minimal at these bad ideals. Therefore the **conductor ideal**, not just its norm, is exactly the target level. All of these assertions are checked in the program, using integral invariants and the level generator.

By Caraiani–Newton, [arXiv:2301.10509v4, Theorem 1.1 and Corollary 7.1.2](https://arxiv.org/abs/2301.10509v4), every elliptic curve over $\mathbf Q(i)$ is modular. The conductor and parallel-weight condition therefore place the resulting form in the indicated newspace. We cross-checked two published dimension tables: the GL2 cusp(new) column of dims/dimtabeis.1.all.newdims, using the exact HNF of the level, and the per-level newspace-data files giving the orbit dimensions. In 14 levels the full newspace is one-dimensional, so identification is immediate. In four levels it is two-dimensional with two rational eigenforms; in those spaces the Hecke operator at $(5,2+i)$ has distinct eigenvalues on the two lines, so the exact labelled point count at this prime distinguishes them. This certifies all eight labels in the four two-dimensional spaces without requiring a conjecture about completeness of a rational-only list. The dimension data are adopted from the published computation, not recomputed from arithmetic group homology here; the certificate gives their source line and exact Git blob ID. The numerical 3,616 comparisons are thus additional checks, not the reason finite matching is treated as a proof.

For each representative, two good ordinary reductions have distinct imaginary quadratic endomorphism fields. In fact the certificate finds a single split prime where the conjugate primes suffice for the two different fields. Ordinary reductions of a CM elliptic curve would have the same CM endomorphism field; and two geometrically isogenous elliptic curves must have geometrically isogenous good reductions, hence the same ordinary endomorphism field. This proves that each $E$ is non-CM and not geometrically isogenous to $E^c$. Consequently $\operatorname{NS}(E\times E^c)$ has geometric rank 2, and its Kummer resolution adds 16 divisor classes. The eleven charts yield genuine rank-18 K3 models, and their transcendental systems realize the Asai-minus systems of the corresponding forms. Also $\operatorname{Km}(E^2)$ gives rank-19 K3 realizations of their adjoints by v17. This establishes an actual construction on this product locus, not an appeal to an unknown K3 recognition conjecture.

## 4. A general limitation and identifiability theorem

Let $\rho,\sigma$ be two-dimensional representations of $G_K$ over an algebraically closed coefficient field of characteristic zero, with common determinant $\chi_\ell$. Assume their conjugate pairs have connected derived algebraic monodromy $\operatorname{SL}_2\times\operatorname{SL}_2$, so their normalized tensor representations remain absolutely irreducible on every finite-index subgroup. Then

$$
\operatorname{Asai}^{+}(\rho)\simeq\operatorname{Asai}^{+}(\sigma)
\quad\Longleftrightarrow\quad
\sigma\simeq \rho\otimes\eta\ \text{or}\ \rho^c\otimes\eta,
$$

where $\eta$ is the restriction to $G_K$ of a quadratic (possibly trivial) character of $G_{\mathbf Q}$. The same holds for the minus sign.

**Proof.** Restrict an Asai isomorphism to $G_K$ and normalize by the common determinant. The tensor pairings are symmetric, and by absolute irreducibility any equivariant linear isomorphism is a similarity of the unique orthogonal forms. Over the algebraic closure the two simple factors of $\mathfrak{so}_4\simeq\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ are intrinsic up to interchange. Applying the vector-to-projective-half-spin description of v17 therefore gives equality of the unordered projective pairs. Choose orientation so that $\sigma=\rho\otimes\eta$ for a scalar character. Its determinant forces $\eta^2=1$. The normalized tensors are related by $\eta\eta^c$. An absolutely irreducible representation which remains irreducible upon every finite-index restriction has no nontrivial finite self-twist: restrict an intertwiner to the kernel of the twist, apply Schur's lemma there, then return to the full group. Hence $\eta\eta^c=1$, or $\eta=\eta^c$.

Since $K$ is imaginary quadratic, complex conjugation provides an order-two lift of the quotient $G_{\mathbf Q}/G_K$, giving a semidirect product. Any invariant quadratic character of $G_K$ extends to a quadratic character of $G_{\mathbf Q}$ by taking its value on this lift to be $+1$ or $-1$. Conversely tensor induction of a restricted quadratic character is trivial: on $G_K$ the two factors multiply to 1 and on the other coset the tensor-induction scalar is its value at a square, also 1. Interchanging the two inducing factors leaves the Asai representation unchanged. The two signs differ by the fixed quadratic character of $K/\mathbf Q$, so the conclusion also holds for the minus sign. $\square$

This explains the exact twist ambiguity seen in eight recovered models; at odd split primes both signed traces are multiplied by a common sign and at inert primes a rational quadratic character is trivial on the squared Frobenius. One cannot hope to recover the original label or quadratic twist from Asai data alone even given infinitely many exact coefficients. On the product Kummer locus the labelled trace sieve is accordingly stronger (as quantified in Section 2); the conceptual value of Asai is not an improvement in simple point-count filtering, but the possibility of geometric realization in a different family.

There is a second limitation: under the non-dihedral hypotheses of v17, if a genuinely independent-factor Asai system is realized by the Kummer of a product of elliptic curves over some finite extension, the projective half-spin factors come from those very elliptic curves. Removing the scalar character as in v17 and applying v14 gives an abelian realization over $K$ which is potentially elliptic. If a simple surface were necessary over $K$, potential absolute irreducibility would force all its geometric endomorphisms to descend to $K$ (the commutant stays unchanged); yet over the extension the surface would be isogenous to the square of a non-CM elliptic curve, with split endomorphism algebra $M_2(\mathbf Q)$. This contradicts the necessity of a division quaternion algebra. Thus the product construction cannot solve the genuinely non-CM division-QM case.

## 5. Reproduction and next stage

[sieve.mjs](sieve.mjs) is a standalone Node.js 18+ implementation; [result.json](result.json) gives the exact search counts, representative equations, local conductor certificates, separating eigenvalues, independent point counts and twist certificates. Run:

    node sieve.mjs > replay.json

The source performs the same exact integer arithmetic run in JavaScript for this checkpoint. It downloads the pinned Hecke/dimension data and checks Git object IDs before parsing; no elliptic-curve database is used.

The next question is not whether we can repeat this bounded search at larger levels; rather it is how to move **off the product locus**. The natural target is a rank-19 family with non-split ternary even Clifford algebra, on a Shimura curve. The corresponding adjoint eigenvalues can be searched directly with the level and local Schur restrictions of v15 and v17. For higher rank-18 surfaces outside product constructions, one needs arithmetic realizations of the half-spin factors rather than simply starting from elliptic curves. See Elkies, [arXiv:0802.1301](https://arxiv.org/abs/0802.1301), and Nagano, [Icosahedral invariants and Shimura curves](https://www.numdam.org/item/JTNB_2017__29_2_603_0/). The present experiment shows the precise advantages and limitations of the Asai approach; it does not establish existence for all genuine Bianchi forms.
