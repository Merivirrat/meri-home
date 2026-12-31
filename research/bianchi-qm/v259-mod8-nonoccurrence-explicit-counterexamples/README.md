# v259 — The mod8-to-mod4 lifting theorem is sharp: an explicit residual-S3 2-adic counterexample one level higher

This is a counterexample to an overgeneralization of v258, **not** a counterexample to Bianchi Eichler–Shimura. Its 2-adic representation is not of Hodge–Tate type {0,1} and is not a weight-two compatible system.

## Proposition

There is a number field K, and a continuous representation ρ:G_K→GL₂(Z₂) with cyclotomic determinant and surjective residual mod-two image S₃, whose mod-eight representation cannot be realized by any elliptic curve over K. In particular the existence of a cyclotomic mod16 lift (or even infinitely many compatible lifts of the same representation) does not in general imply mod-eight elliptic occurrence. The example works over a totally imaginary quartic number field as well.

## Explicit construction

Let K=Q(√2), and let L be the splitting field over Q of

    f(X)=X³−39X−94.

The discriminant is −1296=−36², f is irreducible by the rational-root test, and Gal(L/Q)=S₃ with unique quadratic field Q(i). Hence L and K are linearly disjoint, and Gal(LK/K)=S₃. The integral rank-two representation σ obtained from the augmentation lattice of the three-letter permutation module has determinant sign, and its mod-two reduction is the faithful natural S₃-module: the three nonzero vectors are the three differences of pairs reduced modulo2. On G_K the sign equals the mod-four cyclotomic character χ₄ with values ±1 because √disc f=36i.

The image of the 2-adic cyclotomic character χ₂ on G_K lies in

    {±1}·(1+8Z₂)=⟨−1⟩ × 9^(Z₂),

since √2=ζ₈+ζ₈⁻¹ and its stabilizer is the classes ±1 mod8. The element 9 is a topological generator of 1+8Z₂, as its 2-adic logarithm has valuation3. Define a continuous character of this subgroup by

    λ((-1)^ε9^j)=3^j, j∈Z₂.

The continuous power on the right is well-defined, since 3=(-1)(-3) and -3∈1+4Z₂ (or 3^(2^n)→1). Then λ²=9^j=χ₂/χ₄. Compose λ with the cyclotomic character of G_K. It follows that ρ=λ·σ has exact determinant χ₂, and its residual image is still S₃ since λ values are odd. In particular this supplies genuine compatible lifts modulo every power of 2, not merely a single finite mod16 representation. At finite level m≥4 the character can be computed from χ mod2^(m+1), sending the generators −1 and 9 to 1 and 3 in (Z/2^m)*.

## The obstruction over the local field of residue 41

The rational prime 41 splits in K, and f has the three distinct roots 2,5,34 modulo41. Thus at either v above 41 both σ and the cyclotomic factors are unramified; arithmetic Frobenius acts on σ as identity. Since χ₂(Frob_v)=41≡9 mod32, the exponent j in the preceding decomposition is 1 modulo4. Consequently λ(Frob_v)≡3 mod8 and

    ρ₈(Frob_v)=3I.

Assume for contradiction an elliptic curve E over the local field K_v realizes this mod-eight representation. In particular E[8] is unramified.

* If E is potentially good, its actual 2-adic inertia is finite; the kernel of reduction modulo8 in GL₂(Z₂) is torsion-free (squaring a nontrivial matrix in 1+2^sM₂ with s≥3 increases its exact congruence depth by one, while an odd power preserves it). Hence its inertia is trivial and E has good reduction.
* If E is potentially multiplicative, it is a quadratic twist of a Tate curve. The twisting character must be unramified, because a ramified sign would give −1 on the diagonal of E[8] on some inertia element, whereas the Tate curve has diagonal 1 on inertia at this odd place. Its Frobenius diagonal entries modulo8 are then ±1 and ±41≡±1; it cannot be the scalar matrix 3I, even after conjugation.

In the good case let F be the arithmetic q-power Frobenius endomorphism of the elliptic reduction over F₄₁ and let a be its integral trace. The endomorphism F−[3] kills the full E[8] as an étale subgroup scheme. Therefore it factors through the multiplication-by-eight isogeny, whose degree is 64, so

    deg(F−[3])=41−3a+9

is divisible by64. On the other hand a≡6 mod8 because the Frobenius matrix is scalar3, and |a|≤2√41 by Hasse. Hence a belongs to {−10,−2,6}, giving respective positive degrees {80,56,32}. None is divisible by64. Contradiction.

This elementary local obstruction kills mod-eight occurrence over K altogether; it does not rely on failure to find a point in a finite search. The same construction remains valid over the totally imaginary quartic extension Q(√2,√−5): the prime41 splits completely there, the cubic splitting field remains linearly disjoint (no quadratic subfield Q(i) in this biquadratic field), and the same local obstruction applies at residue41.

## Interpretation and relation to the preceding theorem

The v258 theorem states that if a cyclotomic mod-four representation has a cyclotomic mod-eight lift, it has infinitely many elliptic realizations at level four. Our explicit ρ therefore certainly has elliptic mod-four realizations, even though the given mod-eight representation has no elliptic realization. The new argument shows that the analogous unconditional step from sixteen to eight is false even for a compatible infinite 2-adic representation and globally surjective residual S3 image. The "all levels" existence condition of v254 must not be replaced by mere existence of Galois-representation lifts. The new obstruction is strictly not a Bianchi counterexample: after a finite extension, σ is trivial, λ has square the cyclotomic character up to finite character, and the resulting representation is not Hodge–Tate (its square-root character would have half-integral Sen weight). It cannot satisfy the parallel weight-two hypothesis of interest.

check.py independently checks the cubic arithmetic, character properties at successive finite levels and degree obstruction; the proofs above cover all higher lifts. This is a concrete counterexample and a simple complementary finite-level limitation. We make no novelty claim for the classical Tate curve, Néron–Ogg–Shafarevich or Hasse bound or for general nonrealizability results; this explicitly flags why extrapolating the v258 statement is wrong.


## Independent stronger control in Hodge type {0,1}

The accompanying weight-one-CM.md constructs a different continuous rank-two cyclotomic system directly over Q using CM discriminant −43, removes its finite Teichmüller cubic character at 2 and replaces it with a different finite crossed character. This preserves good-weight Hodge–Tate weights {0,1}, purity and algebraic-integral traces, while retaining full S3 residual image. Its unramified Frobenius at 41 is again scalar 3 mod8. The exact trace is (11±√129)/2, which is **not rational**, and the representation is potentially reducible over the CM field. The same local obstruction therefore applies over the imaginary quadratic field Q(i), where 41 splits and the residual S3 image remains full. This is a counterexample for a nonrational CM coefficient system, not for a rational Bianchi target. The exact Hilbert class polynomial, point counts and mod-eight computations were independently replayed (cm-check.py, cm-verify.gp). It is useful because it shows that Hodge type/purity alone, without the coefficient and global geometric conditions of the conjecture, cannot justify a blanket mod-eight realization theorem.
