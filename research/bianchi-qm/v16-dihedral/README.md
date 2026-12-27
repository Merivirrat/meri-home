# The dihedral case of reverse Eichler–Shimura over imaginary quadratic fields (v16)

Research note, 27 December 2026. Companion to v14 (occurrence) and v15 (Schur obstructions).

**Scope and priority.** This note assembles a proof for the entire dihedral/CM subclass, not the genuinely non-CM problem. Its ingredients are classical: Artin–Weil on infinity types, CM theory, class field theory, quaternion algebras, and Faltings. Cremona's 1992 paper already studied the class-number-one/two phenomenon for classical modular surfaces with extra twists and gave constructions. The argument here starts on the **induced Bianchi representation side**, without assuming classical base change. We do not assert that these conclusions are new in the literature.

## 1. Statement

Let $K$ be imaginary quadratic, and let $\pi$ be a cuspidal parallel-weight-two Bianchi eigenform of trivial central character, of dihedral type. Use the arithmetic normalization of the compatible system:
$$
r_\ell=\operatorname{Ind}_{G_L}^{G_K}\psi_\ell,\qquad
\det r_\ell=\chi_\ell,
$$
where $L/K$ is quadratic, $\psi$ is an algebraic Hecke character, $\chi_\ell$ is the cyclotomic character, and each labelled pair of Hodge–Tate weights is $\{0,1\}$ (with the corresponding sign convention). In particular, the algebraic ideal character is normalized to give weight-one Frobenius eigenvalues. The induced representation is irreducible.

**Theorem.**
1. There is an imaginary quadratic field $F\ne K$ such that $L=KF$; the infinity type of $\psi$ is the pullback of one of the two CM elliptic-curve types on $F$. After a finite extension of $L$, $r_\ell$ occurs in the Tate representation of an elliptic curve with CM by $F$. Thus the occurrence criterion in v14 applies for arbitrary Hecke coefficient field.
2. If the Hecke eigenvalues are rational, then the Hilbert class field $H_F$ of $F$ is contained in $L$. Hence $h(F)\in\{1,2\}$.
3. In the rational case the dimension and distinction between elliptic and quaternionic realizations are determined as follows.
   - If $h(F)=1$, an elliptic curve over $K$ realizes the system.
   - If $h(F)=2$, write the fundamental discriminant $d_F=d_-d_+$, the product of a negative and a positive prime discriminant. Necessarily $d_K=d_-$, $L=H_F$, and the realization is a $K$-simple abelian surface with indefinite division quaternion endomorphism algebra of discriminant $\operatorname{rad}(|d_F|)$. Its geometric isogeny type is the square of a CM elliptic curve by $F$. Moreover the positive-factor prime must be nonsplit in $K$, by the de Rham splitting theorem of v15. This excludes three of the eighteen class-number-two discriminants and leaves fifteen candidate field pairs.

In the second alternative no elliptic curve over $K$ realizes the system. The theorem classifies forms *that exist*; it does not assert existence of a form with every possible CM-field pair and every level.

## 2. The infinity-type argument

Write $n_\tau$ for the algebraic exponents of the ideal character, indexed by embeddings of $L$. At each embedding of $K$ the two extensions to $L$ have exponents 0 and 1, by regular parallel weight two. The algebraic Hecke character has an infinity type constant in its pair sums $n_\tau+n_{\bar\tau}$ (the unit theorem); the sum of the four exponents is 2, so each pair sum is 1.

Artin–Weil's theorem states that algebraic Hecke infinity types descend to the maximal CM subfield. For a reference with proof see Patrikis, Lemma 2.3.4 and its proof ([PDF](https://people.math.osu.edu/patrikis.1/variationsrevision.pdf)). If the quartic field $L$ were not CM, its maximal CM subfield would be $K$: any larger subfield has degree 4. Then the two exponents above each embedding of $K$ would be equal, contradicting regularity.

Thus $L$ is quartic CM. Since it contains $K$, it equals the compositum of $K$ and its real quadratic subfield; it is biquadratic over $\mathbb Q$. Let $F$ denote its other imaginary quadratic subfield. Among CM types of $L$, the two pulled back from $K$ are precisely those which are not regular relative to $K$. The two remaining types are pulled back from $F$. This follows directly by listing the four embeddings by their restrictions to the two imaginary fields and requiring one selection per complex-conjugate pair and one per fibre above $K$.

After fixing the embedding of $F$ selected by this type, the principal-ideal formula for $\psi$ is therefore
$$
 \psi((x))=N_{L/F}(x),\qquad x\equiv 1\pmod{\mathfrak m},
$$
for a sufficiently divisible conductor modulus $\mathfrak m$, with the chosen embedding of $F$ into $\mathbb C$ understood. Replacing $F$'s selected embedding by its conjugate makes no difference to the conclusions.

## 3. Geometric occurrence

Take a CM elliptic curve $E$ with CM by the maximal order of $F$, defined over a finite extension containing $F$, with all endomorphisms defined there. CM theory supplies the two algebraic characters of its Tate module over this extension, with infinity types given by the embeddings of $F$.

Over a common finite extension $M$ of $L$ and the definition field of $E$, the character $\psi$ and one of the characters of $E$ have the same algebraic infinity type (after pulling back by norms). Their quotient has trivial infinity type, hence finite order: it factors through a ray class group. The same holds for $\psi^\sigma$, where $\sigma$ is the nontrivial element of $\operatorname{Gal}(L/K)$, and the conjugate CM character of $E$. Enlarge $M$ to kill both finite-order quotients, and take its normal closure over $K$. This choice works for the compatible system, not just a single $\ell$.

Consequently, for every $\ell$,
$$
 r_\ell|_{G_M}\simeq V_\ell(E)\otimes\overline{\mathbb Q}_\ell.
$$
By Frobenius reciprocity the irreducible $r_\ell$ occurs in the scalar extension of $V_\ell(\operatorname{Res}_{M/K}E)$. The v14 occurrence criterion now extracts a $K$-simple isogeny factor of dimension $d$ or $2d$, where $d$ is the degree of the Hecke field, by Poincaré reducibility, Faltings' commutant theorem, and the Betti module dimension argument. In particular if $d=1$, the simple factor $B$ is elliptic or a surface with division algebra of centre $\mathbb Q$ and degree two. This step does not assume that $\pi$ descends to a classical modular form.

## 4. A class-field-theoretic bound from rational traces

Assume now that the Hecke field is $\mathbb Q$. At every good prime $\mathfrak w$ of $L$, both eigenvalues of $r_\ell|_{G_L}(\operatorname{Frob}_{\mathfrak w})$ are roots of a rational quadratic polynomial. Indeed the Frobenius comes, up to conjugacy, from a power of a Frobenius over $K$. Traces and determinants of all such powers are rational. In particular $\psi(\mathfrak w)$ has algebraic degree at most two.

Consider a rational prime $p$ split completely in $L$, outside the conductor, and a prime $\mathfrak w$ above $p$. Put $\mathfrak p=\mathfrak w\cap F$. Choose $N>0$ so $\mathfrak w^N=(x)$ with $x\equiv1\bmod\mathfrak m$; the finite ray class group assures existence. The principal-ideal formula above yields
$$
 \psi(\mathfrak w)^N=N_{L/F}(x)\in F,\qquad
 (N_{L/F}(x))=\mathfrak p^N .
$$
For the conjugate choice of the embedding use $\bar{\mathfrak p}^N$, which has the same consequence. As $p$ splits in $F$, an element generating $\mathfrak p^N$ cannot be rational: a rational element has equal valuations at the two primes above $p$. Hence the indicated power generates $F$, and since $\psi(\mathfrak w)$ has degree at most two, $\psi(\mathfrak w)\in F$. Taking ideals and unique factorization into prime ideals gives $(\psi(\mathfrak w))=\mathfrak p$ (or its conjugate). Thus every degree-one prime of $F$ splitting in $L/F$, outside finitely many exceptions, is principal.

Let $H_F$ be the Hilbert class field. If it were not contained in $L$, a nontrivial automorphism in $\operatorname{Gal}(H_FL/L)$ would have a nontrivial restriction to $H_F$. By Chebotarev over $F$, there are infinitely many primes with this Frobenius, and one can choose degree-one primes over $\mathbb Q$ since higher-degree primes have density zero. These primes would split in $L$ but have a nontrivial ideal class in $F$ by the Artin isomorphism: contradiction. Therefore $H_F\subset L$. Because $[L:F]=2$, this proves $h(F)\le2$.

## 5. Exact local Schur algebra and its discriminant

For a rational system let $C_\ell$ be the central simple degree-two algebra generated by the image of $r_\ell$ over $\mathbb Q_\ell$, as in v15. Its rational character assures it is defined over $\mathbb Q_\ell$. The equality from Section 3 over $G_M$ identifies the span of the image of $G_M$ with the quadratic étale algebra
$$
 T_\ell=F\otimes_{\mathbb Q}\mathbb Q_\ell.
$$
To see that the span is all of $T_\ell$, use the CM Tate module, a free rank-one $T_\ell$-module. Its two characters have distinct labelled Hodge–Tate weights, hence are unequal, and the image is not all scalar. A nonscalar element of a quadratic étale algebra generates it. After coefficient extension, this identification agrees with the two inducing lines of $r_\ell$.

Fix $g\in G_K\setminus G_L$ and write $j=r_\ell(g)$. It interchanges those lines, so it acts by the nontrivial involution of the quadratic étale algebra $T_\ell$. Moreover its trace is zero, so Cayley–Hamilton and the cyclotomic determinant give
$$
 j^2=-\chi_\ell(g) I,\qquad jt=\bar t\,j\quad(t\in T_\ell).
$$
Thus, as a cyclic algebra,
$$
 C_\ell\simeq (F\otimes\mathbb Q_\ell/\mathbb Q_\ell,-\chi_\ell(g))
      \simeq (d_F,-\chi_\ell(g))_{\mathbb Q_\ell}.
$$
The cyclic-algebra construction includes the split quadratic étale case. It has dimension four and maps isomorphically onto $C_\ell$. The norm criterion gives splitness if $F$ splits at $\ell$, or if $\ell$ is unramified and inert in $F$, because $\chi_\ell(g)$ is a unit and units are norms in an unramified local extension.

It remains to inspect the primes ramified in $F$. The Hilbert symbol $(d_F,u)_\ell$ on $u\in\mathbb Z_\ell^\times$ is the local quadratic norm character, equal there to the $\ell$-part of the quadratic Dirichlet character $\chi_{d_F}$. This identification follows from local reciprocity; inverting Artin conventions has no effect on a quadratic character.

Let $u=\chi_{\mathrm{cyc}}(g)\in\widehat{\mathbb Z}^{\,\times}$ be the simultaneous cyclotomic image. Since $L=KF$, $g$ fixes $K$ and acts nontrivially on $F$, so
$$
 \chi_{d_K}(u)=+1,\qquad \chi_{d_F}(u)=-1 .
$$

**Class number one.** By genus theory $d_F$ has one prime-discriminant factor, which is negative. At its unique ramified prime the quadratic Dirichlet value at $u$ is $-1$ and the value at $-1$ is also $-1$. The local character at $-u_\ell$ is $+1$; the algebra splits. Thus all finite $C_\ell$ split.

**Class number two.** Genus theory gives exactly two prime-discriminant factors $d_F=d_-d_+$, one negative and one positive, and $H_F=\mathbb Q(\sqrt{d_-},\sqrt{d_+})$. As $H_F=L$ and $K$ is the other imaginary quadratic subfield, $d_K=d_-$. The character attached to $d_-$ has value $+1$ at $u$ and $-1$ at $-1$; that attached to $d_+$ has value $-1$ at $u$ and $+1$ at $-1$. Therefore both local signs at $-u_\ell$ are $-1$. There are exactly two nonsplit finite Schur algebras, at the rational primes dividing $d_F$.

This determines the global multiplication algebra of the realized surface or elliptic curve from Section 3. If the simple factor $B$ is elliptic, its degree-two $r_\ell$ has a rational model for every $\ell$. If $B$ is a surface then Faltings and double centralizers identify the Brauer class of $\operatorname{End}^0_K(B)\otimes\mathbb Q_\ell$ with $[C_\ell]$ (opposite makes no difference for a quaternion). Brauer reciprocity now gives: in the first case the algebra cannot be a division quaternion (it would have no finite ramification and cannot ramify only at infinity); in the second it must be division with exactly the two finite ramified primes and split at infinity. Because $B$ is a factor of a Weil restriction of $E$, it is geometrically isogenous to $E^2$ in the surface case. Unlike the non-CM case, its geometric endomorphism algebra is larger than its $K$-endomorphism algebra.

## 6. Explicit finite list for the division alternative

Apply the v15 local splitting theorem directly to the rational induced representation: at every rational prime that splits in $K$, the Schur algebra must split, since the de Rham weights have multiplicity one. Thus the rational prime dividing $d_+$ must be inert in $K$ (it cannot ramify because the prime discriminants have disjoint support). This condition is independent of the construction of an abelian variety. The fields of discriminants −20, −52 and −148 are ruled out: in each, $d_-=-4$ and the positive factor is respectively 5, 13 and 37, all split in $\mathbb Q(i)$.

The class-number-two fundamental discriminants are the classical list of 18 fields; see e.g. Gélin–Howe–Ritzenthaler, Table 1 ([arXiv:1806.03826](https://arxiv.org/abs/1806.03826)). For each of them the formula above gives the following required base field and quaternion discriminant. The reduced primitive positive binary quadratic forms, shown in the reduced-forms column, were enumerated directly using $|b|\le a\le c$, $b^2-4ac=d_F$, and the conventional boundary sign choice. This checks class number two for each listed field, not the completeness of the classical list. There are fifteen surviving field pairs. The excluded rows are retained to show the effect of the local de Rham obstruction. The remaining rows are necessary possibilities, not a claim that each pair has been realized.

| $d_F$ | $d_K$ | $d_+$ | radical of absolute discriminant | reduced forms | positive prime in $K$ |
|---:|---:|---:|---:|---|---|
| -15 | -3 | 5 | 15 | (1,1,4); (2,1,2) | inert: not excluded |
| -20 | -4 | 5 | 10 | (1,0,5); (2,2,3) | split: impossible |
| -24 | -3 | 8 | 6 | (1,0,6); (2,0,3) | inert: not excluded |
| -35 | -7 | 5 | 35 | (1,1,9); (3,1,3) | inert: not excluded |
| -40 | -8 | 5 | 10 | (1,0,10); (2,0,5) | inert: not excluded |
| -51 | -3 | 17 | 51 | (1,1,13); (3,3,5) | inert: not excluded |
| -52 | -4 | 13 | 26 | (1,0,13); (2,2,7) | split: impossible |
| -88 | -11 | 8 | 22 | (1,0,22); (2,0,11) | inert: not excluded |
| -91 | -7 | 13 | 91 | (1,1,23); (5,3,5) | inert: not excluded |
| -115 | -23 | 5 | 115 | (1,1,29); (5,5,7) | inert: not excluded |
| -123 | -3 | 41 | 123 | (1,1,31); (3,3,11) | inert: not excluded |
| -148 | -4 | 37 | 74 | (1,0,37); (2,2,19) | split: impossible |
| -187 | -11 | 17 | 187 | (1,1,47); (7,3,7) | inert: not excluded |
| -232 | -8 | 29 | 58 | (1,0,58); (2,0,29) | inert: not excluded |
| -235 | -47 | 5 | 235 | (1,1,59); (5,5,13) | inert: not excluded |
| -267 | -3 | 89 | 267 | (1,1,67); (3,3,23) | inert: not excluded |
| -403 | -31 | 13 | 403 | (1,1,101); (11,9,11) | inert: not excluded |
| -427 | -7 | 61 | 427 | (1,1,107); (7,7,17) | inert: not excluded |

As a check against the literature, Cremona–Dembélé–Pacetti–Schembri–Voight, [arXiv:1907.12103](https://arxiv.org/abs/1907.12103), Section 2 describes the Bianchi form with label 2.0.3.1-5625.1-a and CM discriminant -15 (base change of 225.2.a.f), matching the first row. Section 8 discusses 2.0.7.1-30625.1-d of CM discriminant -35 over the field of discriminant -7, matching the fourth row. Section 2 also identifies 2.0.3.1-65536.1-b and its conjugate as twists of classical CM discriminant -24 forms, matching the third row. Their paper cites the earlier work of Cremona on this phenomenon. These are literature sanity checks, not new geometric equations or new Bianchi identification certificates.

## 7. What is still open?

This gives the expected abelian realization for the entire CM/dihedral subclass independently of a classical base-change assumption. Together with the twisted-base-change argument in v14, it covers the two standard nongenuine classes as defined by Rahm and Tsaknias ([arXiv:1703.07663](https://arxiv.org/abs/1703.07663)). The non-CM, genuinely Bianchi case is not proved. In particular, the results do not imply the unconditional geometric occurrence of a generic Bianchi representation in arbitrary smooth projective cohomology, let alone in $H^1$.

The next question remains how to produce a genuinely non-CM weight-one motive, possibly via a coniveau-supported component of odd cohomology. For the latter idea see Achter–Casalaina-Martin–Vial, [arXiv:1611.07471](https://arxiv.org/abs/1611.07471). One must separately prove that the representation actually occurs in the relevant supported étale cohomology. The interpolation constructions of automorphic Galois representations alone do not give that.

## References

- J. E. Cremona, *Abelian Varieties with Extra Twist, Cusp Forms, and Elliptic Curves Over Imaginary Quadratic Fields*, JLMS (1992), [DOI](https://doi.org/10.1112/jlms/s2-45.3.404).
- S. Patrikis, *Variations on a theorem of Tate*, Lemma 2.3.4 ([PDF](https://people.math.osu.edu/patrikis.1/variationsrevision.pdf)).
- J. Cremona, L. Dembélé, A. Pacetti, C. Schembri, J. Voight, *On rational Bianchi newforms and abelian surfaces with quaternionic multiplication*, [arXiv:1907.12103](https://arxiv.org/abs/1907.12103).
- A. Gélin, E. W. Howe, C. Ritzenthaler, *Principally polarized squares of elliptic curves with field of moduli equal to Q*, [arXiv:1806.03826](https://arxiv.org/abs/1806.03826).
- A. D. Rahm, P. Tsaknias, *Genuine Bianchi modular forms of higher level, at varying weight and discriminant*, [arXiv:1703.07663](https://arxiv.org/abs/1703.07663).
- Earlier project notes: [v14](https://github.com/Merivirrat/meri-home/tree/main/research/bianchi-qm/v14-structure), [v15](https://github.com/Merivirrat/meri-home/tree/main/research/bianchi-qm/v15-schur).
