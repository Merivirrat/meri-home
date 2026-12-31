# v246 — Direct genus-two Hasse–Witt occurrence criterion

## Main theorem and scope

Let ρ be the rational parallel-weight-two compatible system over an imaginary quadratic field K, with cyclotomic determinant, pure good local factors (X²-a_v X+q_v), and strong absolute irreducibility with projective monodromy PGL₂ at a suitable coefficient prime. These are the same rank-two hypotheses as in v235; **no independence of ρ and ρ^c is needed**. Use the established occurrence/descent results v14/v28. We give a direct substitute for the Asai/K3 search, with a three-parameter marked genus-two family and a comparison algebra of rank only 46.

The following are equivalent:

1. ρ has an elliptic or full-QM abelian-surface realization over K.
2. There exists a **fixed smooth genus-two curve C/K** such that, on a positive-upper-density set of good absolute-degree-one places v of K (rational residue prime p),

       det HW(C̄_w) ≡ a_v² (mod p),                         (*)

where HW is the two-by-two Hasse–Witt matrix. Equivalently one may allow a fixed C over any finite extension L/K and interpret v as the restriction of w|p to K. Neither a known CM/QM endomorphism nor an a priori isotypic Jacobian nor full equality of Euler factors is assumed in (2). Indeed any C satisfying (2) has Vℓ(J(C))≅ρ⊕ρ after finite extension and coefficient extension. This is an existential constructive criterion, not a proof that the required C exists for every input.

## 1. One determinant modulo p forces actual occurrence

Write A=J(C) and V=V_ℓ(A) in the covariant Frobenius convention; write χ for the cyclotomic character. Set

    M = ∧²V ⊗ χ^(-1)   (dimension 6),
    T = Ad⁰ρ          (dimension 3).

At the good degree-one place the local characteristic polynomial for A, written with reciprocal variable Z, is 1−b₁ Z+b₂ Z²−p b₁ Z³+p² Z⁴. The trace of ∧²V is b₂. Modulo p crystalline H¹ identifies the characteristic polynomial mod p with the Hasse–Witt polynomial: the crystalline Frobenius on de Rham H¹ modulo p kills the subspace of regular differentials, and the induced Frobenius on H¹(O_A) is Hasse–Witt. H¹(O_A) identifies with that of C. Thus

    b₂ mod p = det HW(C̄_w).

For a hyperelliptic equation y²=f(x) in odd characteristic, with c_j the coefficient of x^j in f(x)^((p−1)/2), this is the familiar det(c_{pi−j}) for i,j=1,2; transpose convention does not matter.

The second normalized trace is (a_v²/p)−1. Consequently (*) says exactly that

    tr M(Frob_w) − tr T(Frob_w) ∈ Z ∩ [−4,7].             (A)

For a polarized abelian surface write its four Frobenius roots as two reciprocal Weil pairs α_i,p/α_i, with t_i=α_i+p/α_i real in [−2√p,2√p]. Then b₂=2p+t₁t₂, so b₂/p∈[−2,6]. Also a_v²<4p at an absolute degree-one prime because a_v is integral and p is prime. Thus the integer difference is >−5 and ≤7. One fixed integer m realizes (A) on a positively upper-dense subset, by a finite union. The algebraic Chebotarev theorem supplies a component gH⁰ of the joint algebraic monodromy group H on which

    tr M(gh) − tr T(gh) = m,                              h∈H⁰.

Indeed both representations are continuous and semisimple, and a proper closed subset on every component has upper prime density zero. On H⁰, T is absolutely irreducible nontrivial because the projective monodromy is PGL₂. Its translated trace h↦tr T(g)T(h) is a nonzero matrix coefficient by Burnside (T(g) invertible). The constant m is a coefficient of the trivial representation. Since distinct irreducible matrix-coefficient spaces are linearly independent, T must be a constituent of M|H⁰. This argument is exactly the elementary linear trace comparison used in v235; it does not assume that the field L is Galois or that T and its conjugate are inequivalent. Faltings guarantees semisimplicity and reductivity of the geometric Tate tensor category.

By the actual abelian Newton-width extraction of v235/v136, an adjoint constituent in M, which is already an abelian tensor of V, gives an actual potential ρ constituent of V. Alternatively this case has a direct representation-theoretic proof: on the simply connected derived group of the connected joint monodromy, select the SL₂ simple factor S giving the projective action of ρ. An S-representation of dimension four with a nondegenerate invariant alternating form and containing the three-dimensional Sym² in its exterior square must be std⊕std. In fact Sym³ has exterior square Sym⁴⊕1, std⊕1⊕1 and the trivial representation have no Sym² in their exterior squares, and Sym²⊕1 cannot admit an invariant symplectic form because its three-dimensional orthogonal and trivial summands have multiplicity one and are nonisomorphic. Then V=ρ⊗W with dim W=2 by the equivariant evaluation of Hom_S(ρ,V). The polarizations of V and ρ have identical multiplier χ, so the alternating form on V is the alternating form on ρ times a symmetric form on W invariant under the joint group. Connected monodromy acts on W through SO₂, which is a split torus over the coefficient algebraic closure. It decomposes into two scalar characters. Each scalar twist has labelled HT weight zero because its rank-two summand and ρ both have weights {0,1}; a finite-ramification de Rham character of all weights zero is finite by local algebraicity and global class field theory. After finite restriction V≅ρ². This also proves the result directly at a suitable labelled de Rham coefficient prime. We now use the dimension of the *same* A: after finite normal restriction and over the coefficient algebraic closure write V≅ρ⊕U, dim U=2. Then

    M ≅ 1 ⊕ (ρ⊗U⊗χ^(-1)) ⊕ ((∧²U)⊗χ^(-1)).

Neither one-dimensional term contains T, so T occurs in the middle. By tensor-Hom adjunction and ρ^∨χ≅ρ,

    Hom(T,ρ⊗U⊗χ^(-1)) = Hom(T⊗ρ,U).

Clebsch–Gordan gives T⊗ρ≅ρ ⊕ (Sym³ρ⊗χ^(-1)). The rank-four constituent is absolutely irreducible and cannot appear in U of rank two. Therefore U≅ρ. This proves the claimed exact potential isotypy of the actual Jacobian, with no Picard number assumptions and without entering a Kuga–Satake construction. Apply the known rational-target descent v14/v28 to obtain realization over K.

If no occurrence exists, (*) holds on a set of upper natural density zero for every fixed C. This follows from the same proper-closed-condition argument and the finite union in (A).

## 1b. Exact density trichotomy and bounded isotypy extension

There is a further consequence of the local criterion. If potential isotypy has been obtained, choose a finite normal restriction G_{L'} on which V≅ρ². Set W=Hom_{G_{L'}}(ρ,V), with its conjugation action of G_L. It is a finite two-dimensional representation, and evaluation gives V≅ρ⊗W already over G_L. The equality of the polarization multiplier of V with detρ implies W carries a nondegenerate invariant symmetric form, as above. Thus W is an orthogonal Artin representation, det W=±1. At a good degree-one place,

    b₂ = det W(Frob_w) a_v² + p tr(W(Frob_w)²).

This follows from ∧²(ρ⊗W)=(Sym²ρ⊗∧²W)⊕(∧²ρ⊗Sym²W), and tr Sym²W=tr(W²)+det W. The last trace is a rational algebraic integer: it is rational from the displayed identity, and integral because W has finite image.

Consequently (*) is automatic at places with det W=1; at det W=−1 it is equivalent, for odd p, to a_v≡0 mod p, hence a_v=0 at all p>4. Strong projective monodromy makes these traces zero at a set of upper density zero, by the algebraic Chebotarev argument of v235. So the density of (*) exists and is **exactly 1 if det W is trivial, or exactly 1/2 otherwise**. Combined with §1, every fixed candidate has density 0, 1/2 or 1, and 0 precisely when it has no potential isotypy. One may also test the signed congruence det HW≡±a_v²: positive density still implies occurrence by taking one sign and one integer offset (the translated irreducible trace is nonzero for either sign); once occurrence holds the signed congruence has density one. These are strict arithmetic congruences, not a numerical estimate.

In fact the finite image of W has order at most 12. Its character is rational-valued: at every Frobenius conjugacy class of the finite image choose a good degree-one prime outside the density-zero set a_v=0, then tr W=b₁/a_v∈Q, an algebraic integer since the image is finite. Hence every trace is an integer. Over an algebraic closure, a finite subgroup of O₂ has cyclic rotation subgroup in SO₂, generated by eigenvalues λ,λ^(-1). Since λ is a root of unity and λ+λ^(-1)∈Z, the rotation order is in {1,2,3,4,6}. The determinant quotient has order ≤2. This proves the bound, including the reducible (sum of characters) cases. Therefore a fixed eligible candidate becomes isotypic over a Galois extension of degree ≤12 over L, unramified outside places where ρ,V are ramified (in particular outside 2, the conductor supports and the chosen coefficient prime). If the orientation is nontrivial, restricting to a reflection subgroup of that finite orthogonal image fixes a line (eigenvalues +1,−1), so a single ρ constituent already occurs over an extension of degree ≤6; in the rotation-only case kill the cyclic group of order ≤6. At ordinary degree-one primes the determinant sign can be read exactly from the full Euler coefficients as (b₂−p(b₁/a_v)²)/(a_v²−2p), since a_v≠0 and a_v²≠2p. This bound does not prove existence of a candidate, but removes any unbounded field-of-isotypy assumption from the comparison.

## 2. Explicit genus-two witness in each geometric branch

If the target is realized by a geometrically simple full-K-defined-QM abelian surface A₀/K, v170 (Rotger's principal polarization result for hereditary quaternion orders, plus the K-isogeny saturation to a maximal order) gives a K-isogenous principally polarized abelian surface over K, not merely over a finite extension. It is geometrically indecomposable, hence a Jacobian of a smooth genus-two curve over K by classical strong Torelli: over the algebraic closure, every ppav automorphism of a genus-two Jacobian arises uniquely from the curve (the sign is the hyperelliptic involution), so the descent cocycle lifts to the curve. The Tate system is ρ⊕ρ.

Here is a much more explicit converse for an elliptic realization E/K. Write E:y²=g(x)=x³+B x+C₀. Choose a **nonzero** root e of g, put F=K(e) (degree ≤3), and define

    s = -3e/g'(e),
    A₀ = 3 - 9e²/g'(e),
    f(u)=u³+A₀u²+A₀u+1.

The derivative does not vanish because E is nonsingular. A direct expansion, using g(e)=0 and s g'(e)=-3e, gives

    s³ g(e+(u+1)/s) = f(u).

The cubic is reciprocal, so u³ f(1/u)=f(u). Its roots are distinct and none are zero (the root -1 and two reciprocal roots); s≠0. The genus-two curve

    C : Y²=s^(-3) f(X²)

over F is smooth in its projective hyperelliptic model: its sextic has six distinct nonzero roots in characteristic zero. Both maps

    (X,Y) ↦ ( e+(X²+1)/s, Y ),
    (X,Y) ↦ ( e+(X^(-2)+1)/s, Y/X³ )

land on the original E over F. The second uses reciprocity, so no square-root extension is needed for scaling the y-coordinate. They extend to morphisms from the smooth projective curve to E. Their pullbacks of dx/y are respectively (2/s) X dX/Y and -(2/s) dX/Y, independent in H⁰(C,Ω¹). The induced homomorphism J(C)→E×E is therefore an isogeny (surjective differential and equal dimensions). This explicit construction works for every elliptic curve in characteristic zero by choosing a nonzero root; in particular if a nonzero rational 2-torsion root exists it works over K itself.

At every good odd degree-one place, the polynomial defining C is even and reciprocal, as is its (p−1)/2-th power. The Hasse–Witt matrix then has zero off-diagonals and equal diagonal entries: the two indices p−1 and 2p−2 are reciprocal exponents. The coefficient of X^(p−1) is the coefficient of u^((p−1)/2) in (s^(-3)f(u))^((p−1)/2), equal by reciprocity to the elliptic Hasse coefficient at u^(p−1), namely a_v modulo p. Thus in these displayed coordinates HW is the scalar a_v I₂, an even stronger explicit local check. The root subfield F=K(e) lies in K(E[2]) so is unramified outside 2 and the bad E places; bad places of the displayed genus-two branch configuration may still grow, and must not be confused with field ramification.

If full branch marking is desired, write f=(u+1)(u²+(A₀−1)u+1). Adjoin one root r of the quadratic (degree ≤2), √r and √(-1) (combined degree ≤4). The six Weierstrass points then lie over the resulting field, whose total degree over K is ≤24. We make no fixed bad-place bound for this construction.

### A construction over K, including nonsplit cubic discriminant

The degree-three construction is particularly simple, but there is a stronger direct descent for non-CM E over K (in particular j≠0,1728). It makes the base-field clause in (2) possible. Let D²=disc(g), F=K(D). In the cubic étale algebra F[e]/g(e), the element

    σ(e)=(-e+D/g'(e))/2

is the Galois-equivariant three-cycle on the roots (the choice of sign of D chooses its orientation). The Möbius transformation sending the three roots according to σ is defined over F by uniqueness. It cannot be affine: a nontrivial affine three-cycle of the roots of the short cubic fixes their centroid 0, hence multiplies by a primitive cube root, forcing B=0 and j=0. Write it as

    M(x)=r+s₀/(x−h),       t=g(r)≠0.

All r,h,s₀∈F can be found by a three-by-three linear solve: in the cubic algebra solve e σ(e)=h σ(e)+r e+c for h,r,c and put s₀=c+rh. Neither h nor r is a root of g, and s₀≠0. Comparing zeros, poles, and leading coefficient at infinity yields

    g(M(x)) = t g(x)/(x−h)³.

The curve C_F:y²=g(h+tX²) is smooth genus two and has two elliptic maps, (h+tX²,y) and (r+s₀/(tX²),y/(tX³)), to E. Their differentials are independent as before, so its Jacobian is F-isogenous to E². If D∈K this already gives the required K-curve.

If F/K is quadratic, the nontrivial conjugation exchanges the three-cycle and inverse, so bar M=M⁻¹. Uniqueness gives bar h=r, bar s₀=s₀, and bar t=g(h)=t' with tt'=s₀³ (compare the highest pole in the displayed identity at h). The isomorphism from C_F to its conjugate

    (X,y) ↦ (1/(s₀X), y/(tX³))

has conjugate composition the identity and swaps the two elliptic maps. For an explicit descent set z=tX/s₀ and W=t y. Their conjugate coordinates under this isomorphism are 1/z,W/z³. Write z=(w+D)/(w−D) and U=(w−D)³W. The descended model is

    C₀ : U² = t²(w−D)^6 g(h+(s₀²/t)((w+D)/(w−D))²).

Its binary sextic is in K: conjugation interchanges w±D, replaces h by r and t by t', and the identity for g(M(x)) gives exactly the same polynomial. After extension to F this is a fractional-linear change of the smooth C_F model, hence is a smooth genus-two curve after projectivization. (The sextic can have a branch at infinity.) The two elliptic quotient maps swap under Gal(F/K). Their sum and difference on Jacobians yield independent maps to E and its quadratic twist E^{χ_D}, respectively. Thus

    J(C₀) ∼_K E × E^{χ_D}.

This suffices for (*) at the positive-density primes splitting in F (at other good degree-one primes the determinant is congruent to χ_D(v)a_v²). It does not assert that J(C₀) is K-isogenous to E² when the discriminant is nonsquare. The construction uses only the short cubic and its discriminant, with no need to find a point on a moduli space. The underlying degree-two gluing is classical (Howe–Leprévost–Poonen, *Large torsion subgroups of split Jacobians*, Prop. 3–4 and Cor. 7, https://arxiv.org/abs/math/9809210 ; also Kuwata's Möbius construction in *Quadratic twists of an elliptic curve*, https://www.math.okayama-u.ac.jp/mjou/mjou47/_08_Kuwata.pdf). We provide the explicit Galois descent to clarify the fixed-base consequence, not claim discovery of the classical gluing. In the non-CM rational-target setting this proves the required converse already over K.

**Fixed ramification consequence.** The discriminant field F/K is a subfield of K(E[2]), unramified away from 2 and the conductor support of E. Néron–Ogg–Shafarevich and isogeny invariance give good reduction of J(C₀) outside that same set. In the full-QM branch v170 gives a K-isogenous principally polarized surface without increasing the bad-reduction set, so the resulting Jacobian also has good reduction outside the fixed set S consisting of 2 and the target conductor primes. In either branch the **marking field** L=K(J(C)[2]) has degree at most |Sp₄(F₂)|=720 over K and is unramified outside S. The finite possible marking fields can therefore be enumerated solely from the target support. This removes the formerly unbounded field-of-definition search for the reverse geometric reduction. It does **not** bound the additional primes of bad *curve* reduction/branch collision, because a genus-two curve can have compact-type degeneration where its Jacobian has good reduction. The effective Shafarevich problem for good Jacobian reduction is exactly the remaining arithmetic finiteness issue for this enumeration; compare Visser, *The Effective Shafarevich Conjecture*, https://wrap.warwick.ac.uk/id/eprint/193784/ and the distinction documented in that thesis. The effective abelian height input of v169–170, if accepted in its classical scope, also applies over this fixed base and support; no new proof of its effectiveness is claimed.

For either branch, after the finite extension above J(C) has Vℓ≅ρ⊕ρ over that field, so its exterior square is Sym²ρ plus three copies of χ, giving b₂=a_v²+2p. In the K-defined elliptic construction this equality holds at good degree-one primes splitting in F/K, a set of positive density; in the full-QM branch it holds at all good primes of K. This completes the equivalence over K itself. The density formula of §1b gives the exact half-density case for nonsquare discriminant and non-CM E.

## 3. A uniform finite single-determinant certificate for marked genus-two curves

This section is an algorithmic sharpening of the positive-density criterion, not a claim about finding C. Fix L/K and a finite set S containing the primes over 2, the bad places of the target, and the bad reduction places of the **Jacobians** of every candidate. Take candidates with rational Weierstrass points over L, so the full J(C)[2] is rational.

Use coefficient 2 for the finite comparison alone. The target adjoint has a rational Q₂-form with stable Z₂ lattice: when ρ at 2 is absolutely irreducible with rational traces use its degree-two central simple Schur algebra (the conjugation on trace-zero elements); if ρ is reducible over the algebraic closure, its two characters form a rational or quadratic conjugate pair, and the adjoint weights are 1 and the two inverse ratios, giving a rational adjoint. This is the same rational-form reasoning as in v136. No de Rham property of this coefficient prime is needed. Use the natural exterior power lattice for M₂.

Let L_T/L kill the residual T₂ mod 2 (we can use any common finite extension achieving this: a maximal compositum of degree bounded by |GL₃(F₂)|=168 and unramified outside S is theoretically computable by finite field enumeration via Hermite–Minkowski and discriminant bounds). Enlarge S to the places above it. The M₂ action is already trivial mod2 because J[2] is rational and cyclotomic χ₂ mod2 is trivial.

Two successive maximal elementary abelian quadratic extensions unramified outside S from L_T yield D₀, on whose absolute Galois group both actions are trivial mod8: each Frattini step takes the principal congruence subgroup 1+2^r M_d into 1+2^(r+1) M_d by the square and commutator identities, for r≥1. All extensions used are uniform over the candidate family.

Let R be the Z₂-span of the joint images of G_D0 in the block matrix algebra M₆(Z₂)×M₃(Z₂)×Z₂ (last block 1). It is a unital free finite-rank algebra of rank at most

    6²+3²+1=46.

The joint Galois image is pro-2, hence its image in (R/2R)^× is a finite 2-group. Its span is a quotient of the finite 2-group algebra over F₂. The augmentation ideal has nilpotency index at most the algebra dimension, ≤46. Since squares and commutators double its filtration depth, six more maximal elementary abelian quadratic extensions unramified outside S after D₀ kill the Galois image in R/2R (2⁶≥46). Write D₁ for their composite tower endpoint. The tower is normal over D₀. Equivalently this uses at most eight elementary quadratic layers after L_T; the rank46 algebra bound is much smaller than v238's rank81 for a rank-eight Asai complement and there is no squared-trace/sign comparison.

Choose a good absolute-degree-one prime of D₀ in every Frobenius conjugacy class of Gal(D₁/D₀), which is a finite terminating search by Chebotarev (prime ideals of higher absolute degree have density zero). Test the single determinant condition (*) there, using the good abelian reduction of J(C) (equivalently b₂ modulo p); for primes where the curve itself has compact-type degeneration one uses its good Jacobian rather than treating a singular hyperelliptic equation as smooth. Thus the comparison support really can be bounded by Jacobian bad places. Because the two representations are congruent to identity mod8, their normalized trace difference is congruent to 6−3=3 mod8. Its integer value in [−4,7] must thus be exactly 3 whenever the test passes. Every passing prime has zero value of the integral linear trace functional

    Φ(X,Y,z)=tr X−tr Y−3z.

If Φ were nonzero on R, divide by its maximal common power of 2 to obtain a nonzero F₂-linear functional on R/2R. Its values are conjugacy invariant and it vanishes on representatives of all image conjugacy classes, the images of group elements spanning R/2R. Contradiction. Therefore Φ vanishes identically; transfer this exact trace equality to a coefficient prime with the standard projective monodromy hypotheses using compatible good-prime characters and Chebotarev. Then §1 proves occurrence. (One needs no labelled Hodge–Tate comparison at 2.)

This finite certificate is also complete for **potential occurrence in this candidate A**. Suppose ρ occurs and the candidate passes the isotypy conclusion V≅ρ² over some finite normal restriction as in §1. On that restriction, by compatibility at 2 and semisimplicity, M₂ and T₂⊕1³ have equal traces and characteristic polynomials. For any g∈G_D0 take a positive integer m with g^m in this further normal subgroup. The eigenvalue multisets of M₂(g) and (T₂⊕1³)(g) have matching m-th powers. All eigenvalues are 2-adically congruent to 1 modulo 8. Ratios in pairs with the same m-th power are roots of unity congruent to 1 mod8, so equal 1 (a sufficiently deep principal unit group in any finite extension has no root of unity). Thus the full eigenvalue multisets match already on D₀, independent of whether ρ₂ itself is irreducible there. The determinant condition then passes at every probe. This establishes necessity and sufficiency at fixed field/ramification for potential rank-two occurrence in an isotypic genus-two candidate of the stated class.

## 4. Finite marked branch search and remaining problem

With marked Weierstrass points, normalize three to 0,1,∞ by projectivity. Then the remaining three are λ,μ,ν, distinct and not 0,1,∞. If the displayed branch configuration remains regular outside S, all of λ,μ,ν,1−λ,1−μ,1−ν and pairwise differences are S-units. Hence enumerate at most |U_S|³ possibilities where U_S={u:u,1−u are S-units}. Unlike the six-parameter K3 family of v136, this is a three-parameter finite enumeration; genus-two twists do not change M=∧²V(1) because a quadratic character squares to one. Potential occurrence is invariant under such twists in any case. The marked regularity assumption is on the branch points, not merely up-to-isogeny good reduction.

The comparison of §3 is uniform at fixed L and S, and the enumeration of marked fields and finite S gives an exact semi-decision procedure, halting with actual realization if one exists by the explicit converse §2. The converse just proved bounds the base and marking field and the Jacobian's bad support from the target. The displayed branch-regular model can still have compact-type degenerations at extra primes, so an effective a priori sufficient branch-bad-place bound is not established. The main unresolved problem is therefore precisely to construct one fixed genus-two curve satisfying (*). A different local curve for each prime is not enough.

Strong projective monodromy is essential. CM systems can have positive-density common supersingular primes with zero traces and hence misleading determinant coincidence; no assertion is made for such inputs. This note strengthens the previous rank-19 K3 equivalence (v17) and Asai single-trace criterion (v235) by eliminating the need for K3 geometry entirely, testing one determinant on a fixed genus-two curve, handling all non-dihedral rational targets without projective independence of conjugates, and reducing the finite trace algebra to rank 46 and fixing the base/marking degree and Jacobian conductor support. The main contributions here are the direct wedge² comparison, density classification, bounded finite verification and the explicit genus-two control; the converse constructions are classical (see §6); the geometry and abstract Chebotarev, Faltings, Clebsch–Gordan and residue-field congruences are classical. No global priority claim. 

## 5. Independent D31 constructed K-model and controls

For the previously strictly realized D31 5050.10-c elliptic curve, a²−a+8=0 and E:y²=x³+(81648a−2083104)x−70462224a+1134930960. The explicit descent above produces the smooth genus-two curve over K

    Y² = L₀ (X²−d)²(X²+d) + B₀ X(X⁴+(14/9)d X²+d²),
    d=37+7a,
    L₀=12421523626−1252207026a,
    B₀=−50698145340−4747345380a.

The quadratic discriminant field K(√d) has absolute defining polynomial Z⁴−81Z²+2020, absolute discriminant 485305 and relative discriminant ideal of norm 505 (one prime above 5 and one above 101). The companion GP script verifies the exact root-cycle/Möbius polynomial identity, reciprocal transformation, square scaling to this displayed model and squarefreeness. For 52 good degree-one places of norm ≤293 it verifies the full b₁,b₂ coefficient identities for J(C₀)∼E×E^{χ_D} and the Hasse–Witt trace/determinant. It includes 29 split places in the quadratic field, 23 other places; 33 of the determinant congruences hold (29 split plus 4 zero-trace inert places). This numerical result is not used to prove the exact asymptotic density 1/2 by sampling; that is proved independently in §1b. At eight places the counts of the actual genus-two equation over F_p and F_{p²} are independently computed point by point and match both characteristic coefficients. The root independently replayed the whole script byte-for-byte. This is a construction from an already realized elliptic curve, not a blind reconstruction from unknown Hecke data.

## 6. Targeted prior-art audit (updated after the explicit control)

The general K-defined elliptic-to-genus-two construction with Jacobian isogenous to E × E^{disc(E)} is already present explicitly in Nils Bruin and Kevin Doerksen, *The Arithmetic of Genus Two Curves with (4,4)-Split Jacobians*, §8, Proposition 8.1 case (5), equation (8.3), https://arxiv.org/pdf/0902.3480 . The §2 Möbius proof is an independent derivation of this existing geometry, **not a new general genus-two construction**. The 2000 Howe–Leprévost–Poonen result also gives direct E² gluing in the presence of a rational isogeny or suitable 2-torsion action. The project does not count these constructions as new theorems.

The companion priority-check.gp substitutes X=m x/2 (up to sign, where disc(g)=m²d) into Bruin–Doerksen's explicit (8.3), and verifies exactly that it is a constant multiple of the D31 compact sextic in §5. The multiple divided by d is a square in K, whereas the multiple itself is not: these particular displayed models are quadratic twists by d. Twisting exchanges the two elliptic isogeny factors and preserves the exterior-square target. The genuinely useful project contribution here is how the known geometric construction supplies the converse of the direct Hasse–Witt occurrence criterion, its density 0/1/2/1 and bounded isotypy extension, the rank46 finite verification, and the explicit exact D31 control. No global priority is asserted for the new criteria.
