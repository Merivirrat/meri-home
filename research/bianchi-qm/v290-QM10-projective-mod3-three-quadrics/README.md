# A source-only QM10 projective mod-three inverse as three quadrics

This is a concrete constructive residual witness mechanism for quaternion discriminant 10, not a theorem that every compatible Bianchi system admits an actual QM witness. Two known targets are independently recovered directly from their Hecke-reconstructed four-point algebras. The original Shimura coverings are classical; the point of this note is their use as an explicit Kummer norm-kernel inverse and two terminating subcases. No priority claim is made before a wider literature audit.

## 1. Exact inverse

Let K be a number field, ρ̄:G_K→GL₂(F₃) an actual residual representation with cyclotomic determinant, and R the quartic étale K-algebra of its projective action on the four lines. Since PGL₂(F₃)=S₄, the induced three-pairing algebra C comes from S₄/V₄=S₃, with sign given by the mod-three cyclotomic character. Choosing one of the two orientations identifies this affine three-point action with a Kummer cubic C=K[θ]/(θ³−d), for d∈K*/K*³. Indeed the translation group V=C₃ is the cyclotomic module μ₃; a lift of the sign action is described by its H¹(K,μ₃) cocycle. The two conventions invert d. This includes the appropriate reducible étale algebras. Once the cubic action is fixed, the V₄-torsor class lies in
```
ker(C*/C*² → K*/K*²),
```
because V₄ is the kernel of the norm on Res_C μ₂ and the norm sequence splits via the diagonal (degree three odd). The three pairings and this squareclass δ determine the full four-point action up to the finite choices of identifications (the split semidirect product S₄=V₄⋊S₃). For a separable quartic polynomial with roots x_i, the δ representatives can be taken as the squared differences of the two block sums for the three pairings; choose a primitive element with these nonzero, or use the equivalent norm-kernel Kummer class. In the two controls below these are explicitly nonzero.

Set q(X)=3X²−2X+3, Q(X)=9X⁴+6X³−5X²+6X+9, and F(h)=27h²+46h+27. For the standard fixed-Rosati, maximal-order, fully marked QM10 problem, an allowed marked coarse parameter with the specified projective mod-three representation exists if and only if, for one of the finite possible identifications of C and its norm-one class, the following three homogeneous quadrics have an allowed K-point:
```
δ Z² = −3θ² U² + 2θ UV − 3V²   (Z∈C)
```
in the five coordinates of P⁴ over K. Here U,V∈K, u=U/V, h=d u³. Exclude degenerate parameters h=0,∞,±1 and F(h)=0 corresponding to star parameters 0,∞,2,27. If subsequently using a non-CM descent theorem, impose the requisite pointwise non-CM/free automorphism conditions as well. The formulas for the recovered star and two square roots are
```
t=8h/(1+h)²,   B=2(h−1)/(h+1),   A=√(−F(h))/(1+h).
```
Then A²=t−27, B²=4−2t. The square root of −F(h) exists by norming the three quadrics, since N(δ) is square.

**Proof using actual Hecke geometry.** [Elkies, Shimura Curve Computations, §4.2 eq.(57)](https://arxiv.org/pdf/math/0005160#page=28) computes the map from X₀^*(3) to X^*(1) for discriminant 10:
```
t=(6x−6)³/((x+1)²(9x²−10x+17)).
```
Here the star quotients are by the D-Atkin–Lehner group, not also the level-three isogeny involution (w₃ acts on the source). [Hill–Lawson §5.3](https://arxiv.org/pdf/0902.2603#page=33) uses exactly this parameter normalization, with special values t=0,∞,2,27, and the marked cover has function field K(t,√(t−27),√(4−2t)). Over its free locus the base change of the Hecke cover is the actual marked X₀(3) cover, since the prime-to-three Atkin–Lehner isogenies act on the eA[3] lines and the square of the corresponding two-sided ideal is central. Thus the computed quartic is the genuine projective residual four-line action, not just a random degree-four map with similar branch type.

Substitute s=2/(x−1), y=108/t−4, X=4s+3. The map becomes (2s²+3s+3)²=ys and hence the depressed quartic
```
P_y(X)=X⁴+30X²−16yX+225+48y.
```
The pair-sum square resolvent U=(x_j+x_k)² is U³+60U²−192yU−256y²=0. With ξ³=h and t as above, one root is U=4Q(ξ)/ξ² and the other roots are obtained by multiplying ξ by the cubic roots of unity. This is an explicit polynomial identity (audit.py). The marked B-square root makes h=(2+B)/(2−B) a K-element, so equality of the cubic pairing action is exactly h=d u³ up to the allowed identifications/orientation. Finally
```
Q(X)q(X)=27X⁶+46X³+27=F(X³),
N_{C/K}(q(θu))=F(d u³).
```
On a marked point −F(h) is a square, so the three pair-sum squareclasses are precisely [−q(ξ)]. Equality with δ is equivalent to the displayed three quadrics, and norming them supplies the A-square root in the converse direction. This recovers the full quartic action, not merely its cubic quotient.

Geometrically the three quadrics are the fiber product of three square-root coverings of P¹_u branched at six distinct points (three disjoint root pairs: q has simple roots and q(X),q(ζ₃X) have no common root). The three geometric squareclasses are independent by their disjoint branch divisors. Thus the degree-eight cover is connected, with six order-two branch points, and has genus 5. Its product-square-root genus-two quotient is W²=−27 d² u⁶−46d u³−27 after dividing out the square norm of δ.

## 2. Two exact source-derived recoveries

**D43 2.0.43.1-256.1-e.** The full mod-three quartic recovered from Hecke data in v268 is P=X⁴+(a−2)X³−3X²−(a+1)X+1, a²−a+11=0. The standard resolvent of pair products R_i=x_jx_k+x_lx_m is R³+3R²+9R+5. Let θ³=2; R=θ²−θ−1, checked by substitution. Its norm-kernel class from pair differences is δ=1−3a+4θ²−4θ. Choose u=−1. Put s=2a−1, s²=−43, Q₀=3θ²+2θ+3. The exact identity
```
δ/(−Q₀) = ( 3/(2(1+θ)) + s(1+θ)/(2Q₀) )²
```
proves the three-quadratic condition. Hence h=−2, t=−16, A=s, B=6. This is the v81 parameter (Baba–Granath j_BG=t/8=−2 in our earlier normalization).

**D228 2.0.228.1-81.1-a.** The v277 mod-three quartic is X⁴+8X²+aX−2, a²=−57. Its pair-sum-square resolvent factors as (U+1)(U²+15U+57), so C=K×K(√−3), d=1. With s²=−3 and ω=(−1+s)/2 take θ=(1,ω), δ=(−1,(−15−s)/2). Choose u=−3. In the first component −q(−3)=−36. In the second, −q(−3ω)=(27+21s)/2, and
```
(27+21s)/(−15−s)=(3−4s)²/19,
√19=a/s in K(s).
```
Hence h=−27, t=−54/169, A=−9a/13, B=28/13. This recovers the known v33/v34 j_BG=−27/676.

audit.py verifies every polynomial/field identity by exact rational arithmetic. Independently, quartic-isom.gp builds the *actual absolute source fields* of the two recovered input quartics and exhibits an exact root of P_y in each, with a nonzero eight-dimensional K-basis matrix determinant (adjoining the four powers of the root to the two base-field basis powers). Thus the full K-quartic algebras agree even without trusting the Kummer orientation computation. Both replays complete with empty error streams. These are independent source-only inversions of previously realized QM parameters, not new geometric examples.

## 3. An unconditional terminating S-unit subcase

Fix S containing the residue characteristics 2,3,5. Restrict the inverse search to h∈O_{K,S}*. This says the star parameter does not meet t=0 outside S, since outside residue characteristic 2 the valuation of t is |v(h)| if v(h)≠0, and ≤0 if v(h)=0. It is an additional condition, not implied by good reduction of a QM surface.

The marked condition W²=−F(h) gives (27h+23)²+27W²=−200. In L=K(√−3), or the split quadratic étale algebra if √−3 already lies in K, set α=27h+23+3√−3 W. Then αα^c=−200, and elimination gives
```
54 α h = (α−50)(α+4).
```
Because h is an S-unit, α is integral and unit outside S_L by its norm identity, and both factors α−50 and α+4 are S_L-units (they are integral away from S, product is a unit there). Thus X=α/50 and Y=(50−α)/50 solve X+Y=1 in S_L-units. Classical effective S-unit algorithms (Baker bounds and reduction; e.g. [Alvarado et al.](https://arxiv.org/abs/1903.00977)) enumerate all such pairs. In the split case use the two conjugate scalar components over K, imposing their product. Check αα^c=−200, α+4 unit, h recovered by the elimination formula in K and in d·K*³, and the full three-quadratic squareclasses. This terminates unconditionally for the specified S-unit subcase, with no unknown height/rank bound. Both controls lie in this subcase. The empty result of this branch cannot exclude unrestricted marked parameters.

## 4. Rank-zero auxiliary subcase, including torsors without a chosen point

For any field factor F₁ of C, write θ₁,δ₁ for its coordinates. A solution of the three quadrics gives X=θ₁u and a point on the genus-one curve Γ:δ₁Y²=Q(X), since Q(X)q(X)=F(h), δ₁Z₁²=−q(X), and W²=−F(h); take Y=W/(δ₁ Z₁). All these denominators are nonzero on the allowed locus. Its Jacobian is explicit by binary quartic invariants (for Q the invariants are I=889, J=−48026, and a twist of an elliptic curve with full rational two-torsion; no assumption of a rational point on Γ is necessary).

If rank J(F₁)=0 is certified for any such factor, the entire corresponding inverse search terminates: the morphism Γ→J, P↦[P−ιP] with hyperelliptic involution ι, is defined over F₁ and geometrically is [2] plus translation, degree four. Bound the torsion exponent N of J(F₁) by two exact good-reduction group orders at distinct residue characteristics. Then every F₁-point of Γ lies in the finite scheme η⁻¹(J[N]) of degree 4N², computable by algebraic equations. Enumerate its F₁-points, retain X/θ₁∈K, and check remaining quadrics/marking. This is unconditional upon the rank-zero certificate and requires neither finite Sha nor a chosen origin of Γ. For all allowable identifications repeat the test; no claim of completeness when any required branch lacks a certified rank-zero factor.

The two controls serve to illustrate the *limit* of this subcase: the known parameters give infinite-order points on the nontrivial auxiliary factors by exact arithmetic (further independent analysis in the next calculation). D228's rational factor is y²=−Q(x): its minimal Jacobian [0,−1,0,−296,−1680] has rank zero over Q but its −57 twist has rank two, hence rank two over K. Thus one must not declare the unrestricted inverse point computation complete in these control cases. The effective S-unit branch and the direct squares above remain valid.

## 5. A useful conductor comparison without prime-to-coefficient order

Let s be odd, v∤s. Suppose two integral two-dimensional s-adic representations with cyclotomic determinant and **finite** inertia have isomorphic reductions modulo s at v. On inertia determinant is one. The reduction map is injective on each finite inertia image because the principal congruence kernel of GL₂(Z_s) is torsion-free, so both inertia kernels, and therefore the kernels on every higher ramification subgroup, are exactly the residual kernels of the same representation. In characteristic zero any nonidentity finite-order SL₂ element has no eigenvalue 1: otherwise its two eigenvalues are 1 and finite order forces it to be the identity. Consequently the invariant dimension under each ramification subgroup is two if it acts trivially, zero otherwise. Their complete Artin conductors agree, even when finite inertia order is divisible by s. This sharper rank-two observation bypasses the prime-to-s averaging qualification in v285; finite inertia and cyclotomic determinant remain essential. It is especially applicable at coefficient 3 if the already constructed candidate's local reduction at 3 and the actual Caraiani–Newton lifting hypotheses are independently checked.

When an inverse search above supplies a non-CM fully marked point, a matching linear determinant-cyclotomic mod-3 lift kills the sign descent by v283 (the marking is already defined, no further Atkin–Lehner step). One must check the candidate's 3-adic reduction and residual finite-flat model separately: the 12e small-ramification criterion in v285 does *not* hold at 3. For an already constructed actual full QM surface one may instead use the mod-11 residual comparison and rational-newspace route of v287. These are positive occurrence tests given the low-level geometric construction; neither automatically guarantees a solution for every R.
