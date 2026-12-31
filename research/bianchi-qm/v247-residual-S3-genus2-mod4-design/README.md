# What a residual S3 system determines about a genus-two candidate

## Setup and boundary

Let K be a number field, and U the absolutely irreducible residual 2-dimensional representation over F₂ with image S₃ = GL₂(F₂). Let S/K be its splitting field and T its cubic subfield (up to K-isomorphism). We impose the *marked*, semisimple mod-2 hypothesis J(C)[2] ≅ U ⊕ U as a module over K. Isotypy over an unspecified extension, an unspecified stable lattice, or an arbitrary extension of U by U does not by itself imply this marking. The classification below does not prove existence of a genus-two variety realizing the characteristic-zero system. Even with this marking, finite tests prove necessary conditions only.

## Complete branch construction

In genus two the canonical map has target a K-projective line. The 2-torsion is the even subsets of the six geometric branch points modulo the full set; the Weil pairing is dot product in these binary coordinates. Permuting the branch points gives the exceptional isomorphism S₆ ≅ Sp₄(F₂). The 3-cycle in S₃ has no invariants on U⊕U, hence has two 3-cycles on the branch points. S₃ either preserves both triples (two transitive cubic orbits) or interchanges them (one regular S₃ orbit). Conversely on either such set the even-subset module is U⊕U: for two triples take the two natural 2-dimensional triple-even subspaces; for the regular orbit use the explicit equivariant decomposition below.

Up to a K-fractional-linear change of x and a scalar c in K*/K*², all possibilities are therefore:

* **two triples**: y²=c Norm_(T/K)(x−α) Norm_(T/K)(x−β), with α and β cubic generators and their conjugate triples disjoint.
* **regular**: y²=c Norm_(S/K)(x−γ), with γ primitive of degree 6 over K.

A K-rational point at infinity is never one of the marked branch points. In the first construction one can fix the first triple: unique fractional linear equivalence between any two equivariantly identified triples descends to K. The second triple then runs over the PGL₂(K) images of the first that are disjoint. In particular, translates of a fixed cubic explore only a small slice. In the regular case any primitive γ gives all six distinct conjugates; γ=α+t√disc(f) with t∈K is again only a slice.

The S₃-invariant symplectic forms on U⊕U correspond to nonsingular symmetric forms on its 2-dimensional multiplicity space (End_S₃ U=F₂). Up to congruence the two types are diag(1,1) and the alternating plane. Indeed for a transposition τ the quadratic function v↦<v,τv> is the parity of the subset's fixed entries. It vanishes identically on the regular type; it is nonzero in the two-triple type. This realizes the two multiplicity forms, respectively alternating and nonalternating.

## Universal, unlabelled mod-4 test

Assume a good prime over odd p of residue degree one; write t=a_v for the rational integral trace of the target of determinant p, with residual image above. For V = ρ⊗W with finite orthogonal W of rank 2 with rational traces, Frobenius gives b₁=Tt, b₂=εt²+p(T²−2ε), where T and ε are the trace and determinant on W. The six allowed (T,ε) are (−2,+), (−1,+), (0,+), (1,+), (2,+), (0,−). E.g., these follow by multiplying the four eigenvalues in the tensor product. This includes all scalar quadratic twists, since the list is symmetric under T↦−T. It tests only the existence of one of these six pairs at each prime, not the existence of one globally compatible W.

**Lemma.** For every genus-two representation with the regular residual marking, its characteristic coefficients mod 4 pass that prime-by-prime test, at *every* such good prime. For the two-triple marking, a mod-4 failure can occur only for a transposition, and only when b₁ ≡ 2 mod 4.

**Proof.** Work with h mod 2 and compare lifts of multiplier p modulo 4, writing g=g₀(I+2X), X∈sp₄(F₂), tr X=0. The first-order variations divided by two are tr(hX) for b₁, and tr(h)tr(hX)−tr(h²X) for b₂ (differentiate the sum of the principal 2-minors). The residual trace is always zero. Use the standard symplectic matrix J=[0,I;−I,0].

* Identity: use g₀=diag(I₂,pI₂). The variations of b₁,b₂ both vanish.
* Involution: h=I+N, N of rank 2, image=kernel an isotropic plane since <Nv,Nw>=<v,N²w>=0. A symplectic basis puts h=[I,S;0,I] with S symmetric invertible. A lift is g₀=[I,S;0,pI]. Its b₁ and b₂ are 0 and 2 modulo 4. Since h²=I, b₂ is fixed for all lifts. In the regular type hJ⁻¹ is alternating (<v,hv>=0), while JX is symmetric; tr(hX)=0 as well. In the nonalternating type both trace lifts are possible abstractly.
* Order 3: h²+h+I=0, so the variations of b₁,b₂ coincide. The unique class of double 3-cycles has representative diag(A,A^(-t)) mod 2, with A in SL₂(Z) of trace −1. Lift it to diag(A,p A^(-t)); its characteristic polynomial is (Z²+Z+1)(Z²+pZ+p²), so b₂−b₁ ≡1 mod 4. Hence possibilities are (0,1),(2,3).

For t even (identity or transposition), the only admissible pair after imposing both b₁ even and the residual b₂ even is (0,2) modulo 4. For t odd, the actual order-3 pairs (0,1) and (2,3) satisfy the formula via a reflection or scalar respectively. This proves the lemma. The exhaustive check in mod4.py lists exactly these possibilities by running all 1024 fixed-multiplier lifts for each representative and both multipliers 1,3 modulo 4. Importantly (0,1) on a 3-cycle forces ε=−1 and (2,3) forces ε=+1. A prescribed quadratic determinant character, or a simultaneous requirement that the signs extend to one global character, can thus impose additional obstructions already modulo 4. Full labeled mod-4 matrices contain much more than these two coefficients.

## Explicit labelled equations on the marked field

Work now over a field M containing all six branches, μ₄, and over which a definite *monic odd* model Y²=Π₁⁵(X−eᵢ) is fixed, W₆=∞. If making the model monic required extending M, that extension restricts the conclusion accordingly; do not silently ignore a scalar quadratic twist. Write Dᵢ=Wᵢ−∞. For g∈G_M, N_J=(g−I)/2 mod 2 is well-defined. Let κᵢⱼ be the quadratic Kummer character of eᵢ−eⱼ. By the usual x−T Kummer map paired with Dⱼ, <N_JDᵢ,Dⱼ>=κᵢⱼ(g) when i≠j; the diagonal is the sum, from g′(eᵢ). See [Schaefer, JNT 51 (1995), 219–232](https://www.sciencedirect.com/science/article/pii/S0022314X8571044X), or [Poonen's notes, chapter on hyperelliptic descent](https://www-math.mit.edu/~poonen/papers/curves.pdf). In the convention N_u(v)=<v,u>u one has N_J=Σκᵢⱼ N_(Dᵢ+Dⱼ), since <Dₖ,Dᵢ+Dⱼ>=δₖᵢ+δₖⱼ; these ten rank-one operators give the independent coefficients of sp₄. Reversing eᵢ−eⱼ does not change its character since −1 is a square.

If seeking literal mod-4 equality with doubled (not just potentially isomorphic) target under this fixed marking and lattice, write the target infinitesimal matrix as n=Σλᵢ N_(uᵢ) for the three nonzero uᵢ of U. The necessary and sufficient equations for restriction to G_M and this labeling are the following edge groups, each equality being an equality of characters. They do not by themselves imply equality on the quotient Gal(M/K), equality mod 8 or characteristic-zero realization.

* Two triples: edges 13,14,24,34 equal λ₁; 23,15,25,35 equal λ₂; 45 equals λ₃; 12 equals λ₁+λ₂+λ₃.
* Regular orbit: edges 13,15,34 equal λ₁; 23,24,35 equal λ₂; 12,14,25 equal λ₃; 45 equals λ₁+λ₂+λ₃.

To reproduce, label 1,2,3 by 1,r,r² and 4,5,6 by s,rs,r²s in the regular S₃ action. Let Aᵢ,Bᵢ be the complementary pairs to position i in each triple, indices modulo 3. In the two-triple marking the bases are A and B. In the regular marking use Cᵢ=Aᵢ+Bᵢ and Fᵢ=Aᵢ₊₁+Bᵢ₋₁. Each triple realizes the standard module, each summand is isotropic, and the cross pairing is <Cᵢ,Fⱼ>=1 if and only if i≠j. Apply n separately on the two summands. The pure Python script labeled.py checks the Galois equivariance, the pairing and the ten labeled equations. Changing the marking or target lattice may change which equations apply.

## D31 source-only pilot

The target is 2.0.31.1–5050.10-c; the selected 32 trace triples in source.gp derive from the project's pinned John Cremona bianchi-data snapshot 73d00de01edf963b8ed144f0ac8a9f9460155a96, file newforms.31.1-5120 (blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e). The exact 32 degree-one odd good primes and root a modulo p with matching coefficients are in source.gp; the upstream full row is not redistributed here. The v219 unique residual cubic is f=X³−X²+(2a−1)X+a+3 with a²−a+8=0 and disc(f)=172−63a; the script verifies the irreducibility, nonsquare discriminant, absolute defining sextic and the embedded copy of K. Neither generator nor filter uses any elliptic curve model.

For 144 nonzero t=u+va with |u|,|v|≤8 modulo sign, try f(X)f(X+t), and Norm_(K(√d)/K) f(X+t√d), where d=disc(f). Verify every sextic is smooth. At every nonsingular local check assert the residual mod-2 compatibility, compute the characteristic coefficients by exact finite-field arithmetic, compare the six orthogonal coefficient pairs. The program stops early for a curve only after a mod-4 rejection, proving all higher tests then fail. First family: 144/144 fail mod 4, and all fail mod 8 by p≤19. Second family: all 144 pass every available mod-4 check (4,392 good reductions in the 32-prime list), but all fail mod 8 by p≤47. This proves a negative result for the displayed finite collections and their scalar twists only. No conclusion for all parameters, neither branch classification is discarded, and there is no claim of global priority.

Replay (Python 3.10+ for int.bit_count, PARI/GP 2.17.2):

    python mod4.py
    python labeled.py
    gp -fq residual.gp

## Independent replay and stable-lattice applicability

All three original local/group scripts replayed byte-for-byte in a fresh root directory, including 8,192 symplectic lifts, the labeled equations and 4,912 exact finite-prime reductions of the two pilot families. The separate global-mod4.md supplies an exact elementary orientation and transposition square criterion, including a positive anti-shift family that always matches the exact doubled characteristic coefficients modulo 4. Its four companion verification scripts were also independently replayed: 2,048 oriented edge/multiplier cases, 288 global orientation checks, 144 exact cubic squareclasses, and 4,488 anti-shift mod4 checks.

There is one sufficient case where the initially marked semisimplicity hypothesis follows from characteristic-zero isotypy. Suppose over the actual comparison field the rational 2-adic representation is V ≅ ρ⊕ρ over Q₂ and a stable lattice for ρ has absolutely irreducible residual image. The Z₂-span of its group image is M₂(Z₂) by matrix coefficient density mod2 (absolute irreducibility) and Nakayama. Any stable lattice in the sum of two copies is invariant under all matrix units, and hence is the tensor product of that 2-dimensional reference lattice with a multiplicity lattice of rank two. Its mod2 and mod4 representations really are the doubled modules. Thus the marked branch classification and labeled finite equations apply when this absolute-residual hypothesis holds on the field of actual isotypy. If it fails on that restriction, or the isotypy only holds potentially and the descent has a nontrivial finite multiplicity representation, the marking must be justified separately; we make no universal claim.

The ordinary local mod4 invisibility is specific to unlabeled trace-polynomial tests with flexible orthogonal-defect trace and determinant, not a statement that numbered torsion or global characters carry no information. The global orientation and Q-square formulas isolate precisely the stronger constraints. For the v246 restricted witness classes (exact doubling or E×E^χ_d) both positive-translation pilot parameter lines have the wrong orientation over the D31 field in all parameters, not just the 144 samples: χ_{−1},χ_{−d} are neither trivial nor χ_d since both −1 and −d are nonsquares. This still does not prohibit all other finite orthogonal multiplicity representations or prove general nonoccurrence.
