# v161. Direct-occurrence obstruction for regular polarized carriers

2026-12-30. A theoretical continuation of v86. This is a no-go theorem for a particular general geometric-realization strategy, **not** an Eichler–Shimura existence theorem. It allows the carrier to become reducible over an auxiliary extension and permits arbitrary algebraic character twists. No claim of worldwide priority.

## 1. Result

Fix an imaginary quadratic field K, a prime ℓ, and a two-dimensional semisimple representation ρ of G_K over \overline{Q}_ℓ. Use the covariant convention χ_ℓ has Hodge–Tate weight 1 and Frobenius determinant q. Assume:

* ρ is unramified outside finitely many places, de Rham at every ℓ-adic place, pure of weight 1, and of parallel labelled Hodge–Tate weights {0,1};
* det ρ = χ_ℓ;
* ρ and its nontrivial K/Q conjugate ρ^c remain projectively inequivalent on every finite extension of K, and each has projective algebraic monodromy PGL₂ (on every finite restriction). Joint connected projective monodromy PGL₂ × PGL₂ suffices.

These are explicit hypotheses; the claim is not about the dihedral or projective-base-change branch. Fix n≥1.

Let T be a totally real or CM number field. In the CM case let c denote its complex conjugation; in the totally real case let c be the identity on T. Suppose R is a finite-dimensional semisimple ℓ-adic representation of G_T, unramified outside finitely many primes, de Rham at every prime above ℓ, pure of weight W, and regular (its labelled Hodge–Tate weights at each embedding are distinct). Assume a polarization

    R^c ≃ R^∨ ⊗ μ,

where μ is a de Rham character of G_T whose labelled Hodge–Tate weight m is parallel. This includes the usual polarizing character restricted from the maximal totally real subfield, with the cyclotomic factor incorporated. Purity implies m=W.

**Theorem.** For every finite number field F containing K and T, no twist

    (Sym^n ρ)|G_F ⊗ θ

by a continuous ℓ-adic character θ can occur as a subquotient of R|G_F. In particular no such potential direct occurrence exists, even if R is no longer irreducible over F. For this conclusion θ is not required in advance to be algebraic or pure: those properties follow from the occurrence and hypotheses.

The theorem applies to a pure regular polarized automorphic carrier for which the stated Galois comparison and labelled Hodge–Tate properties are established. We do not assert them for an unspecified auxiliary representation merely because it is automorphic.

## 2. Proof

Enlarge F to a finite Galois extension of Q containing K,T and the original field; restriction is exact, regularity and purity persist. F is totally imaginary because it contains K. It need not be CM. In characteristic zero the restriction of a semisimple representation to a normal finite-index subgroup is semisimple (Clifford theory), so subquotients may be treated as constituent summands with multiplicities.

Fix one embedding σ:F→\overline{Q}_ℓ and an identification with algebraic complex embeddings. Choose a complex conjugation element c_σ acting on F so that σ∘c_σ is the conjugate-labelled embedding \barσ. This restricts to the nontrivial automorphism of K and the canonical complex conjugation of T (identity when T is totally real). Conjugation of the following classes is therefore unambiguous up to isomorphism. Set

    S=(Sym^n ρ)|G_F, S'=(Sym^n ρ^c)|G_F.

They are absolutely irreducible, pure of weight n, with Hodge–Tate weights {0,...,n} at every embedding. Their projective classes are distinct: Sym^n gives a faithful projective representation of PGL₂, and every algebraic automorphism of PGL₂ over an algebraically closed field of characteristic zero is inner. A projective equivalence of S and S' would thus give one of the original rank-two projective representations. Also S admits no nontrivial character self-twist. Indeed a character self-twist has finite order by determinant; on its finite-index kernel the intertwiner commutes with an irreducible symmetric power, so is scalar by Schur's lemma and the character is trivial. The same holds for S'.

Let X be the direct sum, with multiplicities, of all constituents of R|G_F in the projective class of S, i.e.

    X = ⊕_i (S⊗θ_i),

and Y=⊕_j(S'⊗η_j) the conjugate projective class. By hypothesis X is nonzero. The sums are canonically determined isotypic sums of projective-twist classes. Each θ_i and η_j is unramified outside finitely many primes and de Rham: it is a one-dimensional subrepresentation of the Hom from S or S' to the corresponding constituent. Thus class field theory identifies it with the ℓ-adic avatar of an algebraic Hecke character, with a labelled integer Hodge–Tate weight at every embedding. Purity of R and S gives weight w=W−n for all these characters.

For clarity, the elementary archimedean relation used below is

    h_σ(θ)+h_\barσ(θ)=w,                               (1)

and likewise for η. It is valid also for a Galois totally imaginary field F which is not CM. In general the logarithms of absolute values of a finite-index subgroup of global units span the hyperplane of sum zero at the complex places (Dirichlet's unit theorem). The infinity type of an algebraic Hecke character is trivial on such units. Hence its conjugate-pair sums are constant, namely the exponent of its norm character in absolute value; Frobenius purity identifies that constant with w. This uses the convention h_σ(χ_ℓ)=1. For μ, parallel HT m implies at good primes absolute Frobenius value q^m, whereas the polarization and purity of R imply q^W; hence m=W. The same follows from the ordinary algebraic-character norm relation.

Restrict the polarization to G_F and conjugate by c_σ. It identifies

    Y^{c_σ} ≃ X^∨ ⊗ μ,

because in R^{c_σ} the constituents in the S projective class come exactly from Y; on the dual side they come exactly from X, since

    S^∨ ≃ S ⊗ χ_ℓ^{-n},

and duality commutes with scalar twists. The class S' cannot contribute to the S class after duality. In particular Y is nonzero. Uniqueness of scalar twist characters and semisimplicity identify multisets (with multiplicity) of the corresponding characters.

At σ write A=(h_σ(θ_i))_i and B=(h_σ(η_j))_j. Formula (1) gives the twist weights in Y^{c_σ} as w−B; the twist weights in X^∨⊗μ as

    m−n−A = w−A.

Consequently A=B as multisets. But the Hodge–Tate weights of X are the multiset union of {a,a+1,...,a+n} over a∈A, and Y has exactly the same multiset. These two direct sums have disjoint projective classes, so their contributions to R|G_F both occur. Every one of these weights is repeated, contradicting regularity. Restriction to F does not change the weights at the chosen label inherited from T. This proves the theorem.

The argument for T totally real is included: c_σ fixes T, so R^{c_σ}≃R and the same comparison is just essential self-duality.

## 3. Application and exact scope

* The natural automorphic induction of a genuine weight-two Bianchi representation to Q has Hodge–Tate weights {0,0,1,1}. This is nonregular. One cannot fix the difficulty by passing to an arbitrary finite field, twisting its symmetric powers by algebraic Hecke characters with widely separated infinity weights, and hoping the resulting induced representation is both regular and essentially selfdual. If the proposed pure carrier satisfies the polarization, its direct constituent is forbidden by the theorem.
* This is stronger than an obstruction stated only for an irreducible carrier on the connected group. It applies to direct symmetric-power twist constituents even after the auxiliary representation splits over a finite extension. It also works with a CM base T and conjugate polarization, not just selfduality over Q.
* Plethysm and other tensor constructions in arbitrary-dimensional regular representations are not excluded by the direct-occurrence theorem; §5 below gives a stronger result for low-dimensional generators. Nor does it exclude nonregular carriers (in particular Asai, tensor induction, weight-two paramodular lifts), nonpolarized regular carriers, a general motive outside this class, or a direct geometric construction. These are possible research routes. No implication from regularity of a representation to regularity of its tensor constructions is used.
* The hypotheses really matter: ignoring polarization, induction of ρ twisted by a nonparallel algebraic weight character of K can have distinct Hodge–Tate weights, e.g. two labelled intervals {0,1} and {3,4} after a suitable choice of algebraic character. Such a carrier is not essentially selfdual when the two projective classes are distinct. This illustrates why simply asking for regular algebraic induction alone evades the obstruction but does not supply the usual polarized geometric realization results.

No step assumes the latest OpenAI arithmetic tensor geometry claims. Those tools could assist comparison or effectivity if an actual geometric carrier were constructed; they do not turn an impossible direct polarized regular occurrence into one.

## 4. References and priority

- G. Boxer, F. Calegari, T. Gee, J. Newton and J. Thorne, *The Ramanujan and Sato-Tate conjectures for Bianchi modular forms*, Forum Math. Pi 13 (2025), DOI [10.1017/fmp.2024.29](https://doi.org/10.1017/fmp.2024.29). Theorem A establishes Ramanujan for weight ≥2 Bianchi forms; their potential automorphy method is not an assertion of the abelian geometric occurrence in this note.
- F. Calegari, *Reciprocity in the Langlands program since Fermat's Last Theorem*, [survey](https://www.math.uchicago.edu/~fcale/papers/Survey.pdf), § on non-regular induction from imaginary quadratic fields; already explains the classical Harris–Soudry–Taylor nonregular selfdual route and congruences.
- T. Berger, L. Dembélé, A. Pacetti, M. H. Şengün, *Theta lifts of Bianchi modular forms and applications to paramodularity*, [arXiv:1404.5142](https://arxiv.org/abs/1404.5142), Thm. 4.1, provides the actual paramodular weight-two lift. It is not a general geometric existence theorem.
- J.-P. Serre, *Abelian ℓ-adic representations and elliptic curves*, algebraic characters and local algebraicity; the conjugate pair-sum relation also follows directly from Dirichlet's unit theorem as above.
- T. Barnet-Lamb, T. Gee, D. Geraghty, R. Taylor, *Potential automorphy and change of weight*, [arXiv:1010.2561](https://arxiv.org/abs/1010.2561), definitions of polarizable regular algebraic automorphic representations.

A targeted reading located the standard nonregular induction obstacle and the existing theory of polarizable automorphic representations. It did not establish priority of the more general direct-constituent argument above; the proof is supplied here, with an independent internal mathematical check. Not peer reviewed.

## 5. Tensor obstruction in dimensions at most seven

There is a further consequence which removes the direct-constituent qualification for **low-dimensional** generators.

**Corollary.** Retain the hypotheses on ρ, and let a finite family R_i consist of pure semisimple regular polarized representations as in the theorem, possibly over different totally real or CM base fields T_i. If dim R_i≤7 for every i, then after any common finite extension containing K and all T_i, no nontrivial symmetric power Sym^nρ (even up to a scalar twist), nor Ad⁰ρ, can occur as a subquotient of a tensor construction from the R_i, their duals, Tate and one-dimensional characters, sums and summands. In particular no such family can recover either of the two target projective SL₂ factors through its tensor category. This does not assume that the individual carriers remain irreducible on restriction.

**Proof.** Enlarge to a common finite Galois F/Q. Include ρ, ρ^c, the R_i, their finite Galois conjugates and the de Rham polarizing characters and their conjugates in a faithful block-diagonal representation; take the connected algebraic monodromy group H after a further normal finite extension. Including all conjugates makes conjugation a block permutation with intertwiners, so the preimage of H⁰ is normal. Semisimplicity on finite restrictions makes H reductive. Enlarging F again does not change H. Since ρ and ρ^c have independent connected projective monodromies, the simply connected cover of H^der has two distinct simple factors J,J' of type SL₂ mapping onto their respective PGL₂ images. To see this, the surjective morphism H^der→PGL₂×PGL₂ must be surjective on a simple factor for each target, and a single simple factor cannot surject independently to both.

Conjugation by a complex conjugation c_σ swaps these factors. This is a well-defined action on the joint group: on the two ρ blocks it exchanges them, on R_i it acts via the polarization isomorphism R_i^{c_σ}≃R_i^∨⊗μ_i, and on the characters by conjugation (included in the direct sum). Taking a normal finite extension making H connected preserves this action.

The labelled Hodge–Tate cocharacter of H for a fixed embedding σ projects to the cocharacters of the two target projective groups with root weight of absolute value 1, because the target two-dimensional representations have labelled weights {0,1}. One may justify the cocharacter via the tensor-compatible Hodge–Tate comparison (see [Dospinescu–Paškūnas–Schraen, §5, Lemma 5.1](https://doi.org/10.1007/s00029-025-01045-6)): the grading on every de Rham representation and its subquotients is a tensor grading of the fiber functor after extending coefficients to C_ℓ, hence induces a cocharacter of H; equivalently it preserves the tensor invariants of the joint representation. A simply connected cover may require rational cocharacter lifts, but the differences between successive weights in each SL₂ string are still 1. The center only shifts weights of an irreducible representation by a common amount.

For any irreducible constituent U of R_i|G_F, pull it back to the simply connected derived factors; the resulting derived representation is an external tensor product of irreducible highest-weight modules, with a scalar central action. If U is nontrivial on both J and J', it contains two positive-length weight strings of step 1. Their tensor-product weights repeat: for any fixed weight of the other factors, lowering one step in the first string or in the second gives the same weight. This contradicts regularity of R_i.

If U is nontrivial on J but trivial on every other derived factor, then U is projectively Sym^aρ for some a≥1: both projective representations agree on J (the highest-weight module), kill all other simple factors and the connected center, and H is generated by its derived subgroup and connected center. The ratio, after conjugating the projective representations, is a scalar character. The direct-occurrence theorem forbids U. The same argument applies to J'.

The only remaining possibility for a constituent seeing J is that it sees some other nontrivial simple factor besides J and not J'. Its dimension is at least 2×2=4. Conjugate polarization supplies another constituent U^{c_σ∨}⊗μ_i of the same R_i|G_F (up to the equivalent inverse polarizing character convention); it sees J' and not J, so is distinct and has the same dimension. Thus dim R_i≥8, contradiction. Equivalently, this constituent is obtained by comparing multisets in R_i^{c_σ}≃R_i^∨⊗μ_i; explicitly if U occurs in R_i, U^{c_σ} occurs in R_i^{c_σ}, and dualizing/twisting by μ_i places U^{c_σ∨}⊗μ_i in R_i.

Therefore J and J' act trivially on all R_i, as on de Rham one-dimensional characters. Arbitrary additional one-dimensional characters can also be adjoined after the Hodge–Tate argument: in the enlarged joint monodromy the kernel of projection to H is a subgroup of a torus, so the derived groups map isogenously and still supply the same projective factors, while the new characters kill them. This remains true on every tensor construction and every subquotient. They act nontrivially on Sym^nρ and Ad⁰ρ; further finite restriction leaves the connected group unchanged. QED.

**Sharp scope.** Dimension eight here is a necessary lower bound for a regular polarized generator seeing either connected projective factor, not a construction or claim of optimality. Abstract weight-counting alone need not rule out a four-dimensional constituent supported on J and an auxiliary factor and its four-dimensional conjugate partner (e.g. disjoint equal-sum multisets {0,1,6,7} and {2,3,4,5}). No actual pure geometric or automorphic carrier with those multisets has been constructed. General tensor constructions using higher-dimensional regular polarized generators remain open.

This gives a concrete constraint on higher automorphic approaches: ordinary dimension-two, three, four, five, six or seven regular polarized carriers cannot recover the genuine Bianchi projective representation even by combining arbitrarily many of them in tensor constructions, under the above hypotheses. A nonregular carrier or a genuinely larger carrier is required for this approach, or one must leave the polarizable class. The previous v86 obstruction applied to regular essentially conjugate-self-dual auxiliary representations irreducible over their original base, even after restricting further; this version adds a genuinely new case of carriers which are already reducible and pure, and allows mixed generators. v86 remains stronger for irreducible carriers in arbitrary dimensions.

## 6. Higher-dimensional escape criterion and the new comparison question

The low-dimensional bound can be improved to all dimensions under an extra, very specific Hodge-comparison hypothesis. Suppose for every irreducible constituent U of R_i|G_F (including multiplicities) we have the **full** labelled equality

    HT_{\barσ}(U) = W_i − HT_σ(U)

as multisets at the same coefficient embedding, not merely the equality of determinant weight sums. Then the tensor obstruction in §5 holds without any bound on dim R_i.

Indeed, if U sees J it cannot see J' by the internal repeated-weight argument. Polarization supplies a distinct constituent U^{c_σ∨}⊗μ_i seeing J'. Its σ weights are W_i−HT_{\barσ}(U)=HT_σ(U); hence R_i is not regular. Therefore no constituent sees either target SL₂.

This isolates an exact potential escape condition for a reducible regular polarized carrier of dimension at least eight: some constituent must lack the individual full conjugate-complement weight relation, even though the whole R_i is pure and its determinant satisfies the expected relation. The equality is additional, not a consequence of scalar Frobenius purity.

For example, the equality holds for an actual weight-W Hodge/Betti/de Rham motive cut out by a projector defined over the base extension, with a fixed formal coefficient-field embedding and compatible comparison at both labels: complex conjugation of the varieties and the projector is anti-holomorphic on complex points, and interchanges Hodge bidegrees (p,q) and (q,p), acting linearly on the external formal coefficient field. A bare hidden ℓ-adic constituent is not known to possess such a projector. In particular any proposed application of arithmetic tensor geometry or the adelic Hodge-comparison results must first genuinely establish these projectors and comparisons for the carrier's constituents, rather than assuming them. The newer work on Mumford–Tate and synthetic cohomology of abelian varieties does not establish this for an arbitrary nonabelian automorphic Galois representation. This is a statement of an obstruction conditional on labelled Hodge comparison; it is not a positive occurrence proof and does not independently certify the OpenAI preprints.

Additional precise references: Serre, *Abelian ℓ-adic representations and elliptic curves*, Ch. III Appendix A.7 ([text](https://www.math.mcgill.ca/darmon/courses/18-19/gs/serre-mcgill.pdf)); Schappacher, *Periods of Hecke characters*, § infinity types, p.17 ([text](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1988a_PeriodsHecke.pdf)); Conrad, *Lifting global representations with local properties*, §6 ([text](https://math.stanford.edu/~conrad/papers/locchar.pdf)). They support the local algebraicity, global character and conjugate pair-sum claims. 

### Conditional automorphic-decomposition version

There is also a less restrictive way to use existing Hodge purity at an intermediate field. Let T'=TK, a CM field. Suppose a regular pure polarized carrier R, after restriction to T', is a sum of absolutely irreducible Galois representations of regular algebraic cuspidal automorphic pieces with the expected labelled HT comparison and Clozel's archimedean purity relation for their weighted, common purity normalization. These are explicit assumptions about the chosen prime and the decomposition (e.g. in an isobaric solvable-base-change approach); we do not postulate irreducibility for an unknown nonpolarized cuspidal system. Each such irreducible piece U has the complementary labelled HT multisets at T'. Its polarizing partner U^{c∨}⊗μ must then be the very same constituent, since otherwise regularity of R is contradicted by identical weights. Thus each U is itself essentially conjugate self-dual over T'. Apply the irreducible tensor no-go of v86 over T' (after any further common finite restriction) to each U. In this setting the direct sum cannot circumvent the obstruction in any dimension. This is conditional on the actual cuspidal companion decomposition and irreducibility/comparison, not a universal assertion about arbitrary regular semisimple ℓ-adic representations.

Clozel's purity lemma is *Motifs et formes automorphes : applications du principe de fonctorialité*, Lem. 4.9 (1990); for a precise modern formulation, see Raghuram, [*Eisenstein cohomology for GL_N … over a totally imaginary number field*, §2.3, equation (2.3)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/eisenstein-cohomology-for-mathrm-gln-and-the-special-values-of-rankinselberg-lfunctions-over-a-totally-imaginary-number-field/6BE4D5098BC7A4F4BE0D087D5793F430).
