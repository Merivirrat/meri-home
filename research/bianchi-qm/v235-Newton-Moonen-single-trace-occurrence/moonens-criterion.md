# Detecting Bianchi occurrence by a single H² trace congruence

## Scope

This is the substantive new geometric reduction of this research round, supplied by a high-reasoning independent analysis and checked against the original cited results. It uses Moonen's published theorem for non-isotrivial variations of H² with h^{2,0}=1, not an unproved general Kuga–Satake algebraicity theorem or general Mumford–Tate. It requires an actual candidate smooth projective variety; it does not prove that every Bianchi input supplies one. No worldwide priority is claimed.

Let K be imaginary quadratic and ρ a genuine rational weight-two Bianchi compatible system in the covariant Tate normalization. We assume rational integral good traces, determinant cyclotomic, pure weight one, strong absolute irreducibility, and joint connected projective monodromy of ρ and ρ^c equal to PGL₂×PGL₂. This last condition excludes systems potentially equivalent up to scalar twist to their conjugates. Let

    W = Asai⁻ρ,       W0 = W ⊗ χ⁻¹.

W has weight two, and W0 restricts over K to (ρ⊗ρ^c)χ⁻¹. In particular W0 is absolutely irreducible on any finite-index Galois subgroup: the connected derived projective product acts via the external tensor product of the two standard representations (up to central factors).

## 1. Moonen's projective abelianization mechanism

**Proposition.** Let X/F be a smooth projective connected variety over a number field with h^{2,0}(X_C)=1. Assume X_C occurs as a fiber of a smooth projective family over a connected smooth complex algebraic base such that the variation of its whole H² is not isotrivial (nonconstant period map). If Ad⁰ρ occurs potentially in the coefficient-extended tensor category of H²_ét(X)(1), then the target rational compatible system is realized by an elliptic curve or full-QM abelian surface over K.

**Proof.** Apply Moonen, *On the Tate and Mumford–Tate conjectures in codimension one for varieties with h^{2,0}=1*, Theorem 6.2 with M=H² (so condition (a), the algebraic projector, is automatic: it is π₂ composed with the diagonal class and π₂). Condition (b) is exactly the non-isotriviality stipulated here. The proof, not just the statement of MTC, supplies the needed abelian-type carriers. With Moonen's §6.3 notation, the family of M(1) splits into a variable V and the constant generic divisor classes; the latter become constant after finite restriction. The V-fibers are motivated submotives, with E=End_VHS(V) a totally real or CM field; its action is motivated by Proposition 6.6. The proof of Theorem 6.2 also proves semisimplicity of the H² ℓ-adic representation (see §§5.5–5.6, 7.6 and 8.6), after finite restriction and hence before it by finite-index averaging.

We need only detect the projective simple factor J of type A₁ selected by Ad⁰ρ, as in the Newton proof in README. It acts nontrivially on some coefficient summand V_σ, because the constant divisor part cannot detect a nonabelian connected simple factor.

- If E is totally real and geometric monodromy of the variation is maximal, Moonen constructs the motivated isomorphism (6.10.1) identifying the norm of the even Clifford algebra C⁺_E(V) with an endomorphism subobject of H¹ of a Kuga–Satake abelian variety. Over coefficient algebraic closure the norm is the tensor product over embeddings σ of C⁺(V_σ), with the other components containing their unit elements. The exterior square of each V_σ occurs in C⁺(V_σ) as a representation of the orthogonal group (char 0). Any nonabelian simple factor acting nontrivially on a V_σ of dimension at least 3 acts nontrivially in its exterior square: the kernel of wedge² on GL of dimension at least 3 is finite central. In smaller dimension no nonabelian simple group can act through the orthogonal group. Thus the abelian carrier detects J. This use of C⁺ avoids any extra rank parity hypothesis.
- If E is CM, Moonen §§7.1–7.4 construct abelian varieties A,B and a rank-one E-motive U with Hom_E(H¹A,H¹B) ≅ V⊗_E U. Taking End_E on both sides removes U. The coefficient component End(V_σ) detects every connected nonabelian factor acting nontrivially on V_σ. This uses only the actual motivated comparison of §7.4; the triviality of the rank-one ℓ-adic realization separately proved in §7.5 is not needed for this adjoint argument.
- If E is totally real with nonmaximal monodromy, Moonen Proposition 6.4 reduces to dim_E V=4. The norm N_{E/Q}(V) is an abelian motive by Proposition 8.5 and §8.6, via its actual motivated identification with a Hom of H¹s. Its endomorphism representation contains End(V_σ) for each σ, by taking identities in the other factors of the tensor product. It again detects J.

These comparisons are given in the category of motivated motives over C. For the fixed arithmetic X, spread the finite data of abelian varieties, motivated correspondences (algebraic cycles and the Lefschetz operations used to represent them), and equalities over a finitely generated F-algebra, shrink to a smooth integral connected base supporting smooth projective families, and specialize at a closed point. The original complex point remains in the base; the tensor identifications and idempotent relations hold after specialization by proper smooth base change, since they are relations between morphisms of lisse cohomology sheaves on a connected base. Equivalently apply André's motivated deformation principle to these relations. This produces the same abelian-type carrier and comparison over a finite extension of F; no general Hodge conjecture or field-of-definition assertion about an unrelated complex abelian variety is being assumed. See v130 for the simpler algebraic-correspondence spread mechanism in the K3 case.

Work in the connected joint reductive monodromy of H², the target adjoint and the Tate modules of those abelian varieties. The quotient to PGL₂ can now be detected by an abelian tensor carrier, since J acts nontrivially there. More explicitly, the kernel of projection to the abelian Tate monodromy is normal. Its image in the target PGL₂ would be either trivial or all; in the latter case its identity component's derived group contains the simple factor J up to central isogeny, impossible since J acts nontrivially on the abelian carrier. Thus the target Ad⁰ρ factors through that Tate monodromy, and belongs to its tensor category by faithfulness. Apply v136 §1 or the independent Newton proof in this folder to obtain actual potential H¹ occurrence, then v14/v28 descend and classify the realization over K. QED.

The hypotheses of this proposition are exactly a non-isotrivial whole-H² family as in Moonen 6.2; one cannot simply assume any h^{2,0}=1 Hodge structure has a motivated Kuga–Satake correspondence. A version with a submotive is possible subject to Moonen's additional invariant algebraic projector condition.

## 2. A single trace modulo the residue characteristic

Let the spin Euler polynomial of Ind_K^Q ρ at a good rational prime p be

    1 − A_p T + B_p T² − p A_p T³ + p² T⁴.

The exterior square decomposition

    wedge² Ind ρ = χ ⊕ (χε_K) ⊕ W

with ε_K the quadratic character of K/Q gives the trace u_p of W:

    u_p = B_p − p(1+ε_K(p)).
    u_p = a_v a_cv at split p=v cv;   u_p = −a_v at inert p.

The inert sign is Asai minus, not Asai plus. In particular B_p≡u_p mod p.

**Theorem.** For an actual X/Q satisfying the proposition, write h_p=Tr(Frob_p | H²(X)) in the weight-two geometric eigenvalue convention. If

    h_p² ≡ B_p² mod p

at good rational primes of positive upper Dirichlet density, then the target rational Bianchi system has elliptic/QM realization. The same holds over a number field F for good places of absolute degree one, with W restricted to F and the rational p lying below that place. In particular the primes in the Q statement may all be inert in K; there is no incorrect assumption that those primes have density one as primes of K.

**Proof.** For each such p choose ε_p=±1 with h_p ≡ ε_p u_p mod p. The Weil bounds |h_p|≤b₂(X)p and |u_p|≤4p imply h_p−ε_p u_p=m_p p with integer |m_p|≤b₂+4. A finite pigeonhole argument gives one pair (ε,m) with equality on a positive upper density subset. Thus with M=H²(X)(1),

    Tr M(Frob_p) − ε Tr W0(Frob_p) = m

on this subset. Use compatible normalizations for H² and W (duality if needed). M and W0 are semisimple, so the joint algebraic monodromy G is reductive on its identity component. This trace equality defines a closed conjugacy-invariant condition. By algebraic Chebotarev (equivalently approximation by finite quotients and Haar measure of proper algebraic analytic subsets), it contains a whole component g₀G^0. On G^0 the equality is the equality of matrix coefficient functions

    Tr(M(g₀)M(h)) = ε Tr(W0(g₀)W0(h)) + m    for all h∈G^0.

W0|G^0 is absolutely irreducible and nontrivial by independence of the two projective factors. Its matrix coefficient on the right is nonzero: Burnside says the images of G^0 span End(W0), and W0(g₀) is invertible. Spaces of matrix coefficients of distinct irreducible rational representations of a connected reductive group are linearly independent (Peter–Weyl in the coordinate algebra, or Schur orthogonality via a compact form after coefficient extension). Hence W0 occurs in M|G^0. Passing to the corresponding finite extension including K, End(W0) contains Ad⁰ρ as an invariant tensor constituent. The proposition applies. QED.

For a K3 surface h_p = #X(F_p)−1−p², so the inert test is simply (#X(F_p)−1)² ≡ a_v² mod p. For a regular double-plane w²=H(x,y,z), deg H=6, with only ordinary double points and with the resolution taken, it is a coefficient extraction test:

    h_p ≡ [(xyz)^(p−1)] H^((p−1)/2) mod p  (p odd good).

To see this directly, express the double-cover count as p²+p+1 plus Σ_{P∈P²(F_p)}χ(H(P)); resolving a rational ordinary double point adds p points and other nodes give no change in rational point count, so this is valid modulo p. The character sum is the indicated coefficient modulo p: summing the homogeneous polynomial H^((p−1)/2) over all affine triples kills every monomial except the one whose three positive exponents are p−1, and dividing by p−1 converts from nonzero affine triples to projective points. Thus no additional Hasse–Witt convention is needed for this family.

## 3. Rank-four rigidity after the trace condition

After finite restriction we have the actual W summand in H². Take a density-one set of good absolute-degree-one primes in a field containing K with both rank-two factors ordinary (rational trace nonzero except density zero and p>4). At these places W has slopes (0,1,1,2) in every conjugate p-adic valuation. The Newton polygon of H² of good reduction lies above its Hodge polygon (weak admissibility; characteristic polynomial compatibility for smooth proper geometry), and h^{2,0}=h^{0,2}=1. Since W already contributes the single slope 0, a second slope <1 would put the Newton polygon at index 2 strictly below the Hodge polygon. All remaining slopes must be ≥1. Poincaré duality in H² (using cup powers of a polarization), or the sum of slopes, gives that all remaining slopes are exactly 1. This works for each conjugate p-adic valuation because the Frobenius polynomials of H² and W have rational coefficients. The remaining polynomial is their quotient. Its roots divided by p are algebraic units at all finite places and have complex absolute values one at all embeddings. Kronecker gives roots of unity of uniformly bounded degree; the remaining semisimple representation is potentially trivial by connected monodromy and Chebotarev (finite-valued trace on a dense set is constant on the identity component). Moonen's proven divisor Tate theorem identifies this entire remaining part as geometric divisor cohomology. Therefore the transcendental H² rank is exactly 4; for a K3, geometric Picard rank 18 follows automatically. This is compatible with, but does not require, the earlier v136 cubic-identity rank-four criterion.

## 4. Why the ordinary Siegel cohomology route is not a shortcut

The Berger–Dembélé–Pacetti–Şengün weight (2,2) Bianchi theta lift is a limit of discrete series with singular Harish–Chandra parameter (1,0). For ordinary cohomology with any finite-dimensional algebraic coefficient system the relevant infinitesimal character must agree with that of the algebraic coefficient dual, which is regular (dominant weight plus root half-sum). Thus one cannot directly put this singular-weight representation into usual relative Lie algebra cohomology by choosing a different algebraic coefficient. Horawa–Prasanna, *Motivic action for Siegel modular forms* (https://arxiv.org/abs/2307.04115), distinguish the coherent low-weight and ordinary Bianchi cohomology sides; their conditional motivic-action comparison is not an unconditional weight-one geometric occurrence theorem. This is why the intermediary in this note is H² of a K3-type geometry rather than a presumed ordinary Siegel-cohomology summand.

## References and boundaries

- B. Moonen, *On the Tate and Mumford–Tate conjectures in codimension one for varieties with h^{2,0}=1*, https://arxiv.org/abs/1504.05406; author manuscript https://www.math.ru.nl/~bmoonen/Papers/TMTCC1.pdf, Theorem 6.2, Proposition 6.6, (6.10.1), §§7.1–7.7, Proposition 8.5 and §8.6.
- Berger–Dembélé–Pacetti–Şengün, https://arxiv.org/abs/1404.5142, Thm. 4.1.
- Serre/Pink, Frobenius tori; Faltings; algebraic Chebotarev and strong irreducibility as in v136/v84 and the main README.
- Motivated correspondences over C and their spread/specialization follow André's theory; the argument concerns actual supplied motives and comparison isomorphisms, not retrospective construction by an unproved Hodge assertion.

The trace criterion is a sufficient relation on a positive-density set of primes. A finite prefix, even one with exact equality, does not establish that hypothesis. The next separate step uses this criterion to translate a possible occurrence into precise arithmetic growth of coefficients of a formal coordinate change.
