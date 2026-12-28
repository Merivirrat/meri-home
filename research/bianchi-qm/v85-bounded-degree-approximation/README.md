# v85 — Bounded-degree finite approximation and quantitative obstructions

This note changes the inverse Bianchi construction problem into a precise finite-level approximation problem. Its compactness and isogeny arguments are classical ingredients applied to the fixed target representation; the new effective height/discriminant consequences explicitly use a December 2026 preprint as an input. It does not show bounded-degree approximations exist for arbitrary Bianchi forms.

Conventions: K is a number field; in applications it is imaginary quadratic. T is a rank-two free Z_ℓ-lattice with continuous G_K-action, cyclotomic determinant, and the relevant compatible, strongly absolutely irreducible weight-one rational-trace system ρ=T⊗Q_ℓ (covariant Tate convention). The integral split lattice hypothesis must be checked at the chosen prime, in particular for QM forms at primes splitting the quaternion algebra. No assertion is made for a nonsplit local Schur algebra.

## 1. Finite approximation over extensions of bounded degree

Let d_m be the least degree [L:K] of an extension embedded in Kbar for which an elliptic curve E/L has a G_L-equivariant isomorphism

    E[ℓ^m](Kbar) ≅ (T/ℓ^m T)|G_L.

Use infinity if the moduli space is empty. Define d_∞ similarly for actual integral Tate-module realization T_ℓ E ≅ T|G_L.

**Proposition 1.** The increasing sequence d_m has limit d_∞, with infinity allowed.

Proof. For ℓ^m≥3, the fine moduli space Y_m of elliptic curves together with an isomorphism of the finite étale group scheme T/ℓ^m T with E[ℓ^m] is a K-form of the usual full-level moduli scheme. One may construct it by finite Galois descent from a field over which T/ℓ^m is constant; full level at least three kills automorphisms. Use full level, not only one chosen symplectic component: an isomorphism may carry the determinant pairing to a scalar multiple of the Weil pairing. Geometric components of the smooth projective completion are the principal-level modular curves X(ℓ^m). This construction has a universal curve on the noncuspidal open. The transition maps forget part of the level, by restricting to the subgroup of ℓ^m-torsion using the natural multiplication-by-ℓ inclusion in the next finite module.

The complex gonality of these geometric components tends to infinity by [Abramovich, A linear lower bound on the gonality of modular curves, Theorem 0.1](https://arxiv.org/abs/alg-geom/9609012). For N=ℓ^m≥3 the index in PSL₂(Z) is ℓ^(3m)(1−ℓ^(−2))/2, and the bound is 7/800 times the index. By the consequence of Faltings due to Frey, if the geometric gonality is >2D, a curve over a number field has only finitely many points of degree ≤D. For a twisted scheme with several geometric components, split them over a finite extension; the relative degree of any geometric point over the larger field is at most its original degree, so finiteness follows componentwise. The sets S_m of geometric noncuspidal points with [K(x):K]≤D are therefore finite at all sufficiently large m.

If d_m≤D for arbitrarily large m, restriction shows S_m is nonempty at every level. The compatible transition maps between the nonempty finite sets at sufficiently high levels have a nonempty inverse limit (finite branching/König lemma, or compactness of the product of discrete finite sets). Choose compatible geometric points x_m in it. Their residue fields K(x_m) are nested subfields of Kbar since the morphisms are defined over K. The degrees are positive integers ≤D, so the fields stabilize at a single field L of degree ≤D. The universal elliptic curve and fine level structures now give a fixed elliptic curve over L and a compatible system of identifications at every high level. They form an isomorphism of integral Tate modules over L; the compatible restrictions at earlier levels are automatic. Conversely an actual T_ℓ isomorphism gives every approximation. Hence if d_m is bounded it stabilizes at an integer D₀, and d_∞≤D₀; the reverse inequality is immediate. If unbounded, the monotone limit is infinity. ∎

This is an existence equivalence, not a uniform construction of approximations. For fixed D the high-level starting point need not itself extend to all levels; however the eventual images of higher levels in a fixed finite S_m stabilize precisely to points with an infinite compatible chain. There are only finitely many geometric isomorphism classes of elliptic curves among degree≤D approximations at all sufficiently high levels, and each of those classes supports an actual realization over some degree≤D field. A rational Tate-module isomorphism can be made an integral one by replacing E by an isogenous elliptic curve: scale the target lattice to contain the given one, and quotient by the finite Galois-stable ℓ-power subgroup corresponding to the overlattice.

The threshold above which the level sets are finite is explicit (their actual enumeration by Faltings is not):

| ℓ | D=1 | D=6 | D=12 | D=100 |
|---|---:|---:|---:|---:|
| 2 | 4 | 4 | 5 | 6 |
| 3 | 2 | 3 | 3 | 4 |
| 5 | 2 | 2 | 2 | 3 |
| 7 | 2 | 2 | 2 | 2 |

Entries are sufficient exponents m from the stated Abramovich inequality, not the minimum possible exponents or the level at which all extraneous points disappear.

**Projective variant.** If instead one has genuine conjugacies of projectivized representations over Z/ℓ^m (not merely equal projective eigenvalues), lift each conjugator to GL₂. The ratio of the two representations after conjugation is a scalar character, and the equal determinants force its square to be one. At odd ℓ it has image of size at most two and at ℓ=2 of size at most four. Over its kernel, of bounded additional degree, the full finite-level representations match. Proposition 1 then applies to a uniformly bounded-degree sequence of such projective approximations.

### 1.1 QM version with fixed moduli datum

Fix an indefinite rational quaternion division algebra B with maximal order O, ℓ split in B, an abstract isomorphism O⊗Z_ℓ ≅ M₂(Z_ℓ), and the idempotent e=diag(1,0). Consider a **fixed** fine PEL Shimura curve Y carrying abelian surfaces with specified O-action and compatible polarization type, and a fixed neat level away from ℓ. The moduli problem and all forgetful maps are taken over a fixed number field on which the datum is defined. The rank-two finite group object eA[ℓ^m], defined using the O-action modulo ℓ^m, is the Morita factor. Adjoin an isomorphism with T/ℓ^m. This is a finite étale torsor of bases over Y, twisted by the given action. Full Morita factor level is equivalent to full O-module level by Morita equivalence. No restriction to a single pairing component is necessary.

Over the complex numbers its connected components are congruence covers of the fixed arithmetic Fuchsian groups with full principal level at ℓ^m. Above each particular base component, the stabilizer of a full basis is the kernel of the same reduction of the action of the lattice on its rank-two Morita lattice, regardless of which basis is chosen. The indices grow to infinity: their nested intersection is trivial in the projective action by faithfulness of the ℓ-adic embedding, while the torsion-free cocompact lattice is infinite. The genus grows (Riemann–Hurwitz on the neat compact cover), and the congruence Shimura gonality estimate also in [Abramovich, Theorem 1.1 and §1.8](https://arxiv.org/abs/alg-geom/9609012) bounds gonality below by a positive multiple of genus minus one. Uniform unboundedness follows because there are finitely many base components. Thus the same proof with Frey applies. For this fixed datum:

    bounded-degree realizations at arbitrarily high finite levels
    ⇔ a bounded-degree realization as eT_ℓ A.

The moduli curve, polarization and away-level group are fixed; this is not a theorem uniform in all quaternion discriminants or all PEL data. The converse in this equivalence is an integral realization in that datum. For a rational realization and an ℓ-unimodular compatible polarization with away-level given up to similitude, one may also adjust by an O-stable ℓ-isogeny. After scaling, let U=eT_ℓ A be contained in the target M with index ℓ^r. The full Morita overlattice has index ℓ^{2r}; scale the polarization pairing by ℓ^r, which is perfect on the new lattice, so the subgroup of A[ℓ^r] is maximal isotropic for the scaled polarization. The quotient carries the new compatible polarization, and prime-to-ℓ elementary divisors are unchanged. One should not assert preservation of arbitrary prescribed ℓ-divisible polarization types or all exact away-level flags. The integral equivalence suffices; fix additional data when necessary.

This gives a concrete *construction target*: use one fixed Shimura family and control the degrees of finite-level points, instead of forcing an elliptic model in a case predicted to have quaternionic geometry. At the moment no such uniform degree bound is established for arbitrary Bianchi forms.

## 2. Local finite approximations: what is available

Let v be a good, absolute residue-degree-one place of K, residue characteristic p≠ℓ, where the system is unramified and matches the rational Bianchi trace a_v with |a_v|≤2√p. The polynomial X²−a_v X+p has distinct roots since p is not a square. Waterhouse's classification, [Theorem 4.1](https://archive.numdam.org/item/10.24033/asens.1183.pdf), supplies an elliptic curve E₀/F_p of precisely that polynomial; for p≥5 every integral Hasse trace is admissible (including the supersingular trace zero). The rational unramified Frobenius representation of T is therefore isomorphic to V_ℓ E₀. An arbitrary stable integral lattice can be matched by an ℓ-primary isogeny of E₀, as above, defined over the finite field. Lift a nonsingular Weierstrass model to the local ring; prime-to-p torsion is identified by specialization. This gives an elliptic curve over K_v with T_ℓ exactly the local target lattice, simultaneously for every m.

At an absolute degree-one good place v over the coefficient prime p=ℓ>2, suppose in addition the rank-two lattice is crystalline with the elliptic weight-one Hodge numbers and its crystalline Frobenius polynomial matches the expected ordinary good Euler polynomial, with the appropriate dual convention. The weight range gives an integral height-two dimension-one p-divisible group over Z_p by Fontaine–Laffaille/Breuil–Kisin. Its special-fiber isocrystal is isomorphic to that of E₀[p^∞] for a Waterhouse elliptic curve E₀/F_p: Frobenius is linear there and the matching polynomial has distinct roots. Multiply a quasi-isogeny of special-fiber p-divisible groups by a power of p to obtain an actual isogeny. Quotient E₀ by its finite kernel, producing E₁ with the desired special-fiber p-divisible group. Serre–Tate then lifts E₁ along the given p-divisible group; the zero-section ample divisor supplies algebraization (or use a fine prime-to-p level after an unramified extension). This gives a local elliptic realization of the entire lattice. Equal-prime crystalline Frobenius compatibility is a separate input from crystalline weights, as in v84 (AHTW preprint).

Over an imaginary quadratic K the other residue degrees are two. At good v with distinct Frobenius roots, the Hasse bound still holds for q=p². If p does not divide a_v, Waterhouse supplies the ordinary class. If p divides a_v then a_v/p ∈ {−2,−1,0,1,2}; for the nontrivial cases the roots are p times roots of unity, and a residue extension of degree two (trace zero) or three (trace ±p) makes the polynomial scalar of an admissible supersingular isogeny class. When the original Frobenius is semisimple this is sufficient for rational conjugacy after that unramified local extension. No claim is made about a repeated-root nonsemisimple target Frobenius, or arbitrary bad places.

Thus local realizability, even at arbitrary precision, is consistent with genuine QM rather than elliptic global geometry. Potential-points results such as Moret–Bailly can impose finitely many local open conditions on each twisted moduli curve over some finite extension, but do not give an extension-degree bound uniform in the depth of the tower. That missing uniform bound is now highlighted by Proposition 1.

## 3. Effective height control for finite congruences from the new Vojta input

Here we work at ℓ=2, with T an integral split lattice unramified outside finite S containing all places above 2,3 and the archimedean places. Let E/L for L/K finite have E[2^m]≅T/2^m over L, with m≥4. We do **not** assume E has good reduction outside S_L or that L is unramified outside S. Put F=L K(T/2T). The full 2-torsion is rational over F, so E_F has a Legendre parameter λ∈F\{0,1}, with

    j(E)=256(λ²−λ+1)³/(λ²(1−λ)²).

The curve can be a quadratic twist of a Legendre model; only its j-invariant is used in the height bound.

For every finite v outside S_F, inertia acts trivially on E[2^m]. If E has potentially good reduction there, finite inertia in the torsion-free group 1+4M₂(Z₂) is trivial, so E has good reduction by Néron–Ogg–Shafarevich. For potentially multiplicative reduction the Tate representation is twisted by a quadratic character; a ramified character would have an inertial eigenvalue −1, incompatible with identity modulo four (in any stable integral basis). Hence multiplicative reduction, possibly nonsplit, remains. The Tate-curve inertia gives 2^m | v(q_Tate)=−v(j), since the prime-to-residue-characteristic tame Kummer character on a uniformizer is surjective onto Z₂(1), and the unit part is unramified on inertia.

At an odd place where λ meets 0,1,∞ define d_v respectively v(λ), v(1−λ), or −v(λ), a positive integer. The displayed j formula gives −v(j)=2d_v (the unit coefficient 256 is harmless). Thus every such contact outside S satisfies d_v≥2^{m−1}. Define normalized counting by N_F=(1/[F:Q]) Σ_{contacts} log Nv and δ_F=log|Disc F|/[F:Q]. Let N_S be the normalized sum over **all** finite places above S, a bound for the excluded contacts. Using h(1−λ)≤h(λ)+log2 and the product formula, the weighted sum of the positive contact multiplicities over all finite v is at most 3h(λ)+log2: the three types are positive valuations of λ, positive valuations of 1−λ, and negative valuations of λ respectively. Hence

    N_F ≤ N_S + 2^{1−m}(3h(λ)+log 2).          (1)

The new [effective truncated Vojta preprint, December 11, 2026, Corollary “Three marks”](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026) explicitly gives for each degree bound b and rational η>0 a computable C(b,η) with

    h(x) ≤ (1+η)(N_F(0,1,∞;x)+δ_F)+C(b,η)     (2)

for algebraic x of degree≤b and **any field F containing x**. This field transfer is relevant: the truncated count can drop under extension, but its loss is bounded by the relative different contribution to δ_F, precisely as the corollary proves. We use (2) as a conditional input. In contrast, the moving binary forms and uniform curve-height statements in the related ABC preprint explicitly do not claim effective error constants; these are not our effectivity input.

Take η=1/3, b≥[F:Q], combine (1) and (2), and use m≥4. The coefficient of h from the contact term is at most (4/3)3/8=1/2. We obtain

    h(λ) ≤ (8/3)(N_S+δ_F) + 2 C(b,1/3) + (log 2)/3.      (3)

The degree-six j-map then gives h(j)≤6h(λ)+c_j with computable absolute c_j. This is a uniform bound for **every high-precision congruent elliptic curve**, even those with new bad primes. For a fixed field L it is a computable height bound independent of m and E, conditional on the stated preprint. For variable L of degree ≤D, [F:Q] is bounded by D[K(T/2):Q], N_S is bounded by the sum of log p over the finitely many rational primes below S, and δ_F≤δ_L+δ_{K(T/2)} (root discriminant inequality for composita). Hence

    h(j(E)) ≤ C_{K,T,S,D} (1+δ_L).                       (4)

The constant is effective if the effective three-marks input holds. Bounded degree alone does **not** bound δ_L. It is important not to turn (4) into a height bound independent of the discriminant.

### Extension to an arbitrary split coefficient prime

The bound (4) extends to any ℓ once ℓ^m≥32. Now set F=L(E[2]) (degree at most six over L) rather than the fixed 2-division field of T; S includes places above 2,3,ℓ. The inertia argument is unchanged: for ℓ odd the kernel modulo ℓ is torsion-free, and for ℓ=2 use level at least four. Outside S_L every bad prime is multiplicative and ℓ^m divides −v_L(j). For a contact at w of F outside S_F we have −v_F(j)=2d_w≥ℓ^m, so

    N_out ≤ (2/ℓ^m)(3h(λ)+log 2).                     (5a)

There is no fixed discriminant bound for F/L, but it is controlled by these same contacts. Outside S_L, the extension F/L is unramified at good places. At a multiplicative place the mod-2 inertia from the Tate curve has order at most two; since the residue characteristic is odd, ramification is tame with local different exponent e−1≤1. Every ramified prime above such a place is a contact prime for λ, as j has a pole there. Their total normalized contribution to δ_F−δ_L is at most N_out. At primes over S, a local extension of degree ≤6 has different exponent ≤e−1+e v_L(e) (apply the elementary bound from the derivative of an Eisenstein polynomial after the unramified part). After dividing by the global degree and summing, these finitely many places contribute at most

    C_S^ram = Σ_{rational p below S} (1+v_p(6!)) log p.

Consequently δ_F≤δ_L+C_S^ram+N_out. Apply the same effective three-marks Corollary with b≥6[L:Q] and η=1/3 to F. Counting both the radical and discriminant contributions gives

    h(λ) ≤ (4/3)(N_S+δ_L+C_S^ram+2N_out)+C(b,1/3).

On substitution of (5a), the coefficient of h on the right is 16/ℓ^m≤1/2. Therefore h(j)≤C_{K,T,S,D}(1+δ_L) for all ℓ^m≥32 and bounded [L:K]≤D, conditional on the effective three-marks input, including coefficient primes other than two. This proof avoids pretending that the field containing the full 2-torsion has a uniformly bounded discriminant independent of the candidate's new bad primes.

### Finite candidate consequence

For a fixed L, (3) and Northcott yield a finite effectively enumerable list of λ (or j) for all m≥4, assuming the preprint. With bounded degree and bounded δ_L, Hermite finiteness additionally makes the fields finite and enumerable. After fixing j, choose a reference elliptic curve over L. For j≠0,1728, the candidates are quadratic twists. Outside S_L and the reference bad places a ramified twist would have the nontrivial scalar inertial eigenvalue −1, so is excluded modulo four; consequently only finitely many squareclasses occur, given by S-unit/S-class computations. For j=0,1728 the automorphism groups are μ₆ and μ₄ respectively, and the same finite-ramification argument applies to twists by these groups (extend to include their roots of unity, or enumerate finite bounded-degree unramified-outside-S descent data). Strongly irreducible non-dihedral characteristic-zero targets cannot come from these CM j-invariants, so they can simply be excluded in the inverse Bianchi search.

The resulting finite list of candidates can be checked with a strict Galois comparison theorem when its hypotheses hold, including v83 in the common cyclic-cubic residual case. This is not a claim that effective Shafarevich enumeration for elliptic curves is new; the height control of *finite congruences without an a priori conductor bound* is the relevant reduction. The new effective height input does not prove the existence of a high-level point.

## 4. A quantitative obstruction to elliptic approximation of a known QM system

Here is a useful application with an actual given, geometrically simple QM abelian surface A/K, whose O-action is defined over K and whose quaternion algebra splits at ℓ. Put T=eT_ℓ A, rank two. For an elliptic curve E/L agreeing with T/ℓ^m over L, there is an unconditional effective height obstruction. We first give a direct graph argument to explain the mechanism, then use the substantially stronger known 2023 Gaudron–Rémond theorem.

More generally let A,B be abelian varieties over L with no nonzero homomorphisms in either direction, and let H_A⊂A[ℓ^m], H_B⊂B[ℓ^m] be Galois-stable subgroups each of order ℓ^{rm}, isomorphic equivariantly. Form the graph Γ⊂A×B of their isomorphism and the quotient q:A×B→C by Γ. Its degree is ℓ^{rm}. For every isogeny f:C→A×B over L, the endomorphism fq of A×B is block diagonal since the cross Hom groups vanish. Each diagonal block kills the respective H, so each degree is at least ℓ^{rm}. Multiplicativity of degrees gives deg f≥ℓ^{rm}. By the [Gaudron–Rémond isogeny theorem, Theorem 1.4](https://lmbp.uca.fr/~gaudron/art13.pdf) this forces

    ℓ^{rm} ≤ ((14g)^{64g²} [L:Q] · max(h_F(A×B), log[L:Q],1)²)^{α(g)},
    g=dim A+dim B,  α(g)=2^10 g³.                 (5)

Here h_F is stable Faltings height in the theorem's normalization, and the isogeny theorem supplies an isogeny **from the quotient back to the known-height product**, so no estimate of h_F(C) is silently used.

Apply (5) to A the simple QM surface, B=E, r=2, g=3, H_A=eA[ℓ^m] and H_B=E[ℓ^m]. Geometric simplicity in dimension two implies the cross Hom groups vanish over every extension. Since h_F(A×E)=h_F(A)+h_F(E),

    max(h_F(A)+h_F(E), log[L:Q],1)
      ≥ ℓ^{m/α(3)} / sqrt((42)^{576}[L:Q]),   α(3)=27648.      (6)

In particular, for extensions of bounded degree, the stable height of an elliptic approximation grows at least exponentially in the precision m up to explicit fixed constants. This conclusion is unconditional for a given A and the stated finite torsion match; constants are very large, so we do not claim a useful numerical threshold at small m.

### Sharper 2023 congruence bound

The preceding exponent is not optimal. The primary reference is Gaudron–Rémond, [Nouveaux théorèmes d'isogénie (2023)](https://lmbp.uca.fr/~gaudron/art20.pdf), DOI 10.24033/msmf.484, Theorem 1.5(1), Theorem 1.8 and Notations 1.1–1.2. For the isogeny support of C=A×E, their parameter is

    n = Σ_i 2(dim C_i)²/rank_Z End_L(C_i),

with C_i the pairwise nonisogenous L-simple factors. Here A is absolutely simple with full QM defined, hence rank End_L(A)=4, and rank End_L(E) is either 1 or 2. Thus n=2+2/rank End_L(E)≤4. In their notation the exponent of the cokernel of

    Hom_L(A,E) → Hom_{G_L}(A[N],E[N])

divides the square root of d, where d≤Υ^(2n); Υ is bounded by Theorem 1.8 by an explicit constant depending on n times

    [L:Q] · H,  H=max(1, log[L:Q], h_F(A×E)+(3/2)dim(A×E)).

This applies even though A,E are different factors: both are in the category generated rationally by the isogeny support of C.

Compose the Morita projection A[ℓ^m]→eA[ℓ^m] with the given congruence isomorphism to E[ℓ^m]. This is an equivariant homomorphism of exact additive order ℓ^m, and Hom_L(A,E)=0. Therefore the established finite-level theorem directly gives ℓ^m≤Υ^n. Since n≤4, there is an explicit absolute c>0 (from the maximum of the constants for n=3,4) such that

    H ≥ c · ℓ^{m/4}/[L:Q].                          (7)

When all CM endomorphisms of E are L-rational, n=3 and m/3 replaces m/4. No improvement of the 2023 isogeny theorem is being claimed. This is the appropriate much sharper known tool for the problem, rather than relying only on the 2014 estimate (6).

Combining (7) with (4) and its arbitrary-ℓ extension and the standard stable Faltings-height upper comparison h_F(E)≤h(j(E))/12+O(1) (Silverman; see also Pazuki, [Modular invariants and isogenies](https://arxiv.org/abs/1611.01094), Lemma 3.2 for explicit comparisons) gives the conditional **ramification/discriminant obstruction** for bounded-degree elliptic approximation of a known absolutely simple QM target:

    δ_L ≥ c_{A,K,D,S} · ℓ^{m/4} − C_{A,K,D,S}.        (8)

The constants are effective if the stated three-marks preprint holds. Here δ_L is the logarithm of the root discriminant, not the root discriminant itself. In particular no such approximations in extensions of simultaneously bounded degree and bounded root discriminant can persist to arbitrary precision. Proposition 1 proves the stronger qualitative assertion that for this QM target the degrees themselves must tend to infinity, **without** the Vojta preprint: an actual potential elliptic realization would make the geometrically simple A isogenous to E² by Faltings, impossible. Formula (8) instead quantifies a necessary ramification cost for any finite bounded-degree approximations that do occur. It is not a rate for minimal degree, because δ_L may grow without bound even at bounded degree and the height constant depends on the degree bound.

The torsion-graph/isogeny construction is classical (cf. Zywina and Lombardo in effective open-image arguments and Masser's congruence techniques); the sharper finite-level congruence-height obstruction is directly contained in the 2023 theorem, not novel. Compare also the recent manuscript [Pineda Montoya, Torsion maps, congruence levels and the Frey–Mazur problem for abelian varieties](https://hexagonmath.org/pdf/2612.02301v1), Corollary 4.6, for related height obstructions; we do not assume its broader claims. The combination with the effective three-mark bound to obtain (8) is the specific application here, without a claim of worldwide priority.

## 5. What still has to be constructed

The unconditional equivalence in §1 reduces potential elliptic or fixed-QM occurrence to bounded-degree finite-level approximation. The local result in §2 and potential extension methods suggest ways to find finite approximants, but no theorem yet gives a uniform degree bound for arbitrary target ρ. For known genuine QM cases it is mathematically impossible to get such a bound using elliptic rather than QM moduli. The new Vojta framework yields exact height and ramification constraints on that attempt and a conditional finite candidate algorithm. One can pursue fixed-type Shimura curves, or the projective spectral route of v84 instead.

Related literature and priority: [Snowden–Tsimerman, Constructing elliptic curves from Galois representations](https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/constructing-elliptic-curves-from-galois-representations/E56D2E30BD312DBC20A333468560AAD3) and [Krishnamoorthy–Yang–Zuo, Constructing abelian varieties from rank 2 Galois representations](https://arxiv.org/abs/2208.01999) use bounded geometry plus compatible finite-level realizations over arithmetic surfaces; those hypotheses require actual geometric monodromy of a family and do not apply to a representation of G_K treated as a constant sheaf. [Ellenberg–Hall–Kowalski, arXiv:1008.3675](https://arxiv.org/abs/1008.3675) uses tower gonality and Frey finiteness; Frey, *Curves with infinitely many points of fixed degree*, Israel J. Math. 85 (1994), 79–83. The exact compactness argument above is an application to fixed target twists. Waterhouse (1969), Tate, Breuil–Kisin, [Katz's Serre–Tate local moduli](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf), and Gaudron–Rémond (2014) are established inputs. The OpenAI [effective truncated Vojta](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026) claim remains a recent preprint; its use is isolated in §§3 and 4. No claim of solving generalized Eichler–Shimura is made.
