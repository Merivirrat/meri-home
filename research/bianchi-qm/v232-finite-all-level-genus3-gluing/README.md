# v232 — finite all-level genus-three gluing reduction for a genuine quadratic Weil restriction

## Statement

Let K/Q be imaginary quadratic, c its nontrivial automorphism, and E/K a non-CM elliptic curve such that E and E^c are not geometrically isogenous. Put B=Res_{K/Q} E. Consider smooth projective geometrically connected curves C/Q of genus 3 with B as a Q-isogeny factor of J(C). The remaining factor is an elliptic curve F/Q.

There is an effectively bounded finite list of possible gluing degrees, and a finite list of one-dimensional moduli problems (twisted full-level modular curves, using stacks at small level if necessary) whose Torelli pullbacks detect **all** such genus-three realizations. This applies to mixed and prime-power gluing degrees, not just a chosen prime or an example.

Fix two or more good split rational primes p with distinct p and nonzero differences d_p=a_v(E)-a_{v^c}(E), v|p. For each prime ℓ define D_ℓ as the minimum of the valuations v_ℓ(d_p) for these probes with p≠ℓ. There are only finitely many ℓ with D_ℓ>0. Let r_ℓ be the maximum r such that some E' in the K-isogeny class of E has a K-defined cyclic subgroup of order ℓ^r.

For any genus-three realization, decompose it into the actual embedded elliptic factors E1,E2=E1^c,F over K. Write the pulled-back polarization as diag(n,n,m), the integers n,m>1. If a=v_ℓ(n), b=v_ℓ(m), then

- ℓ|m implies ℓ|n; ℓ|n implies D_ℓ>0;
- 0≤b≤2a;
- a≤r_ℓ+3D_ℓ and b≤r_ℓ+4D_ℓ.

The effective bound does not depend on the unknown F. If the genus-two Jacobian question is already negative and no vertex in the K-isogeny class has rational 2-torsion, then 2 does not divide nm, and the relevant full-level m≥3 curves are fine moduli schemes.

This gives a finite geometric inverse problem, not an unconditional decision algorithm for arbitrary rational points on curves, and not a proof of the generalized Eichler–Shimura conjecture.

## Proof

### 1. Exact gluing setup

The three geometric elliptic constituents are pairwise nonisogenous: a Q-elliptic complement geometrically isogenous to E would be isogenous to E^c as well. Their embedded images in J(C) are unique abelian subvarieties (up to the identification of each image with its own elliptic model), by semisimplicity and the absence of cross-Hom. Thus over K the first two are conjugate, and the third descends to Q. The sum map of the embedded factors is an isogeny. The pullback of the principal polarization on J is diagonal (no cross-Hom), with positive integer entries n,n,m by conjugation. Over Q the sum map is Res E1 × F → J.

Let H be its kernel. It is maximal isotropic in the kernel of the pulled-back polarization, with geometric order n²m. It intersects each of the individual coordinate factors trivially because these factors are actual embedded images. Consequently projection of H onto each factor's polarization kernel is surjective: its annihilator under the perfect pairing is the singleton-coordinate intersection of H^⊥=H. Projection dropping any singleton coordinate is injective. If m=1 the kernel lies in the first two factors and the quotient polarization splits off F; if n=1 the kernel must be trivial and the polarization splits. Either contradicts geometric indecomposability of a curve Jacobian. This proves n,m>1. If ℓ divides m but not n, H_ℓ is contained in F, contradiction.

### 2. Finitely many primes from Frobenius differences

If ℓ|n, H_ℓ surjects onto E1[ℓ^a] and injects into E2[ℓ^a] × F[ℓ^b]. Take composition factors as finite ℓ-primary G_K-modules. Some simple constituent of E1[ℓ] must also occur in E2[ℓ] or F[ℓ]. The three rank-two representations have the same cyclotomic determinant: sharing a two-dimensional simple factor means equality, while sharing a one-dimensional character forces the quotient character. Hence their corresponding residual semisimplifications agree. In the F case conjugating by c also gives equality for E2. Therefore E1[ℓ]^ss ≅ E2[ℓ]^ss. Frobenius traces at good primes away from ℓ imply ℓ divides d_p for every chosen p≠ℓ. Traces at such primes agree with E and E^c since these are isogenous. Two nonzero probes suffice for a finite candidate set. Such primes exist by the density of Frobenius at degree-one primes of K and Faltings' isogeny theorem, since E and E^c are not isogenous even over the algebraic closure. Excluding finitely many primes does not affect this argument.

### 3. Bound all powers

Write H12=H∩(E1×E2) and H1F,H2F similarly. Projection surjectivity gives |H12_ℓ|=ℓ^(2a−b), |H1F_ℓ|=|H2F_ℓ|=ℓ^b, so b≤2a. Each injects into each of its two coordinate factors. The Smith type of H12_ℓ is (u,v) with u≥v≥0 and u+v=2a−b. In each elliptic factor the subgroup contains full ℓ^v-torsion. Its graph identifies those torsion modules. Equality of their Frobenius traces modulo ℓ^v at all chosen probes away from ℓ implies v≤D_ℓ. Multiplication by ℓ^v on the projection of H12 to E1 leaves a K-stable cyclic subgroup of order ℓ^(u−v), so u−v≤r_ℓ. It follows that 2a−b≤r_ℓ+2D_ℓ.

If b>a, H1F projects to a subgroup of E1[ℓ^a] of order ℓ^b. Its smaller Smith exponent is at least b−a. The two embeddings therefore identify full ℓ^(b−a)-torsion in E1 and F. The same argument for H2F gives equality for E2, hence b−a≤D_ℓ by the Frobenius traces. If b≤a this inequality holds trivially. Combining the two inequalities gives a≤r_ℓ+3D_ℓ and b≤r_ℓ+4D_ℓ.

The K-isogeny class is finite. More effectively one can apply an explicit fixed-E degree bound of Gaudron–Rémond (or Masser–Wüstholz) to enumerate all rational isogeny kernels up to that bound, and dualize isogenies as necessary. This yields all K-isomorphism vertices. A cyclic ℓ^r isogeny factors by its unique subgroups into r successive rational ℓ-isogenies. Repetition of a vertex in this path would give a nontrivial cyclic self-isogeny (the intervening quotient of consecutive terms is still cyclic), impossible because the geometric endomorphism ring is Z. Thus r_ℓ≤#vertices−1, and the finite graph also determines r_ℓ directly. In the D31 application v230, this computation was done much more economically using the explicit prime-isogeny sieve and exact 3-isogeny graph.

### 4. Moduli-theoretic inverse

Enumerate the finitely many E1 vertices, n,m satisfying the bounds, and G_Q-stable submodules H0 of (Res E1)[n] of order n²m. H projects isomorphically onto H0 because H∩F=0; its projection onto F[m] is a quotient by H12. Enumerate the stable subgroups H12⊂H0 of order n²/m. Hence the actual G_Q symplectic module F[m] must be one of the finite quotients H0/H12, not merely a semisimplification. The Weil pairing it carries is prescribed: the inverse of the pairing induced on H0/H12 from the product-polarization pairing on (Res E1)[n]. The radical must equal H12, and the quotient must have geometric type (Z/m)^2 with values in μ_m. These are exact tests on finite modules in the explicit torsion splitting fields.

For each resulting symplectic module T define the twisted full-level modular problem: elliptic F with an isomorphism T→F[m] preserving the Weil pairing. For m≥3 this is a fine modular curve over Q (allow all relevant connected components); at smaller level use the appropriate moduli stack. A universal F with its marking reconstructs H as the graph of the map H0→T→F[m]. Test that it is maximal isotropic, and that the singleton intersections vanish. The polarized quotient family over this level problem is algebraic and has a principal polarization. Restrict to the geometrically indecomposable locus.

Now pull back the representable Torelli morphism M3→A3 along that family. Over the nonhyperelliptic locus this is the Serre double cover: by strong Torelli, the framed isomorphisms J(C)≅the quotient have two geometric classes differing by −1 modulo curve isomorphisms. The cover is étale there, since the nonhyperelliptic Torelli map is locally unramified and dimension 6 in genus 3; over the hyperelliptic locus use the Torelli pullback itself (the hyperelliptic involution realizes −1). The geometric genus-three Jacobian assertion is the classical dimension-three theorem of Oort–Ueno. The rational Torelli pullback, or the equivalent Serre χ18 square test on the nonhyperelliptic locus, is essential; geometric Jacobian occurrence alone is not sufficient.

A rational object of this finite list of moduli pullbacks gives the desired curve over Q. Conversely the embedded elliptic images of every desired C determine a point on one of these pullbacks by the bound above. This is an equivalence without an assumed analytic period inversion or an unspecified bound on F's conductor. It does not assert effectiveness of determining all the Q-points of an arbitrary member of the list.

For the optional odd-level refinement, if no vertex has K-rational 2-torsion then E1[2] and E2[2] are irreducible. The previous constituent argument for ℓ=2 would imply an actual isomorphism of these modules. Their 2-division splitting fields then agree and are normal over Q. The c-compatible anti-isometry criterion proved in v222/v223 for level 2 then applies to this normal common 2-torsion field. This produces a Q-genus-two Jacobian in the Weil restriction isogeny class; it is geometrically indecomposable because the factors are nonisogenous. Hence if genus2 is excluded then no ℓ=2 occurs. This refinement is not needed for the general finite-stack statement.

## Literature context

The use of isotropic torsion gluing and the Serre obstruction is classical. Closely related constructions include Howe–Leprévost–Poonen (https://arxiv.org/abs/math/9809210), Hanselman–Schiavone–Sijsling (https://arxiv.org/abs/2005.03587), and the systematic prime-level candidates of Saengrungkongka–Walsh (https://arxiv.org/abs/2502.09753). For the arithmetic isogeny bound see Gaudron–Rémond (https://arxiv.org/abs/1105.1230). For the Serre square test see Lachaud–Ritzenthaler–Zykin (https://arxiv.org/abs/0802.4017). We use these established tools in a restricted conjugate Weil-restriction setting. The all-level inequalities and finite actual-module inverse formulation are a project derivation, independently reviewed in this work, not a claim of global priority; a comprehensive independent literature/peer review remains to be done.

This theorem is conditional only on the stated geometric nonisogeny and non-CM hypotheses, not on the new OpenAI preprints or generalized Eichler–Shimura. It concerns the next stage once the elliptic curve E has been constructed. It does not establish that every Bianchi form gives E.
