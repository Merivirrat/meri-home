# Finite-support reduction and decidability for a fixed number of abelian-torsor cup obstructions

This general lemma formalizes the local-affine-hull minimality test from the D43/D228 level-nine examples. It concerns one specified finite-descent subgroup of the Brauer group, not all of Br(X), and makes no claim of universal effectiveness of rational points or generalized Eichler–Shimura. The standard Weil bound, finite-module duality, Lang's theorem, and descent-cup construction are classical; priority of the finite-support combination has not been established.

## Setup

Let K be a number field, X/K a smooth proper geometrically connected curve of genus g≥2, A/K an abelian variety, and h:X→A a morphism. Fix a prime ℓ. Assume the pullback ℓ-division torsor
Y = X ×_{A,[ℓ]} A
is geometrically connected. Equivalently the induced geometric monodromy map from π₁(X) to A[ℓ](Kbar) is surjective. It is *not* enough that h be nonconstant. This condition can be checked in many applications from odd-degree quotient maps and independence of elliptic factors (for ℓ=2 see the D43 reverse example). Write M=A[ℓ], M^D for the Cartier dual, and τ∈H¹(X,M) for this torsor. For ξ∈H¹(K,M^D) the normalized class b_ξ=τ∪ξ∈Br(X)[ℓ] has evaluation at x_v equal to the local Tate pairing of the Kummer class of h(x_v) with ξ_v. Constants in Br(K) do not affect the sum of local invariants. We consider finite families of these particular classes; their linear combinations are again of this form.

Fix an integer r≥1 for the **number of classes**, not the coefficient prime ℓ. Choose an explicit finite set S₀ containing all archimedean places, places above ℓ, and all places where X,A,h and Y fail smooth proper étale extension with geometrically connected special fiber for Y. Such an S₀ can be computed by spreading out the given morphisms, torsor, and geometric connectedness (proper smooth fibers have locally constant number of geometric connected components). At a place v outside S₀ write q=Nv.

Define
```
S_r=S₀ ∪ {v : q ≤ 4(1+ℓ^r(g−1))²}.
```
Then if a family of at most r normalized cup classes obstructs X(A_K), there exists another such family of at most r classes, each represented by a dual ξ unramified outside S_r, with the same obstruction property. Conversely of course such a restricted family is a family of global cup classes. Consequently existence of an obstruction by at most r classes of this particular type is a finite, effective decision problem for these explicit data, with the geometric connectedness condition supplied or verified. When X(A_K) is nonempty and some explicit family is known, the least number of classes within this subgroup is decidable by running the test for r=1,... up to that known bound. We do not assert termination of an unbounded search for an obstruction when there may be none.

## Proof of the large-prime evaluation lemma

Let ξ₁,...,ξ_s, s≤r, be any family and let E_v⊂F_ℓ^s be its vector of local evaluations on X(K_v), identifying (1/ℓ)Z/Z with F_ℓ. Let W_v be the image of the corresponding linear map on the full group A(K_v)/ℓA(K_v). For good v outside S₀ the reduction identifies this group with A(k_v)/ℓA(k_v) (the kernel of reduction is ℓ-divisible). Moreover the local Kummer image is precisely H¹_ur(K_v,M)≅H¹(k_v,M), by Lang's theorem for the connected abelian variety over k_v. Thus E_v⊂W_v. For good v the following canonical finite-field linear-duality description applies:
```
H¹(k_v,M)=M/(Frob−1)M,
Hom_Fℓ(H¹(k_v,M),F_ℓ)=Hom_{Frob}(M,F_ℓ).
```
Here the last F_ℓ is the constant module. Any linear map from the Kummer space to W_v therefore comes from a **surjective Frobenius-equivariant** map of finite étale modules M→W_v, W_v viewed as a constant module; the image on the Frobenius coinvariants is exactly W_v. This assertion does not require all ℓ-torsion or roots of unity to be rational over the residue field. The local Tate pairing furnishes precisely such a map via the given ξ_i; no separate choice of an embedding of μ_ℓ is needed for this description of the invariant values.

Push out the finite étale pullback torsor Y_k→X_k along M→W_v. It is a W_v-torsor C_v→X_{k_v} with constant group, geometrically connected by surjectivity of the geometric monodromy of Y. At any x∈X(k_v) its torsor class in H¹(k_v,W_v)≅W_v is the corresponding vector of evaluations. Each possible w∈W_v can be realized if the twist of C_v by −w has a k_v-point. All these twists are smooth proper geometrically connected curves of genus exactly
```
g_v=1+|W_v|(g−1)≤1+ℓ^r(g−1)
```
by the étale Riemann–Hurwitz formula. If q>4 g_v², Hasse–Weil gives #C_v^{(−w)}(k_v)≥q+1−2g_v√q>0. Thus every w is the evaluation vector of some k_v-point. Smooth Hensel lifting of X extends this to a K_v-point, and local values agree with the Kummer reduction. Consequently
```
E_v = W_v  (v outside S_r).
```
For dim W_v=0 this just says a good large place has a point, also by Weil. No upper bound on the number of local points lying above a given basepoint is assumed.

## Removing the large places

For one given global family ξ₁,...,ξ_s, evaluations are zero at all but finitely many good places since the classes are unramified there. The sum of all large-place images W=Σ_{v∉S_r} W_v is a well-defined subspace of F_ℓ^s generated by finitely many nonzero terms. Every element of W is attained by independent choices at those places, by the preceding equality and the definition of an adelic point on a proper variety. Let π:F_ℓ^s→F_ℓ^s/W. The original family has a Brauer–Manin obstruction precisely if zero is not attainable as the projected sum of the small S_r-place evaluation vectors (assuming X has points locally everywhere; otherwise obstruction is automatic for any family). The quotient π corresponds to at most s linear combinations of the original dual ξ_i. For each combination and every v outside S_r its local pairing vanishes on the full Kummer image. At good v∤ℓ that image is the unramified subgroup of H¹(K_v,M); by local Tate duality its exact annihilator in H¹(K_v,M^D) is the unramified subgroup. Hence each combined global ξ is unramified away from S_r. This completes the support reduction. The argument would be false if only a finite sample of local points, or even the affine hull rather than the full evaluation *image*, were substituted for E_v=W_v in this step.

## Effectivity for fixed r

The finite module M^D and a splitting field are computable from the given abelian variety. Global H¹ unramified outside the explicit S_r is a finite effectively computable F_ℓ-vector space. One elementary, expensive method is to use cocycles into the semidirect product M^D⋊im(G_K→Aut M^D): the splitting field of each cocycle has bounded degree ≤|M^D|·|im| and is unramified outside S_r; enumerate the finitely many such Galois fields by Hermite-Minkowski (effective local discriminant bounds in bounded degree), compute the homomorphisms lifting the fixed action to each finite quotient, and divide by coboundaries. One need not use a conjectural Tate–Shafarevich computation. Standard explicit étale/class-field methods may be much smaller.

Enumerate all families of dimension ≤r in this vector space (basis choices are immaterial). At each place S_r compute the finite evaluation sets. One exact procedure is to enumerate the finite H¹(K_v,M) by bounded-degree local extensions, test solubility of the smooth proper twists of Y for each candidate class, and retain precisely the classes realized by X(K_v). Pair these with the local ξ_i using finite local Tate duality. This is decidable using exact local arithmetic: the fibers of the local norm/cup constraint may be expressed as finite étale twists of suitable torsors, or as first-order polynomial conditions over the p-adic local field with exact algebraic coefficients. Local solubility of a given smooth proper variety over a number field completion is decidable by running congruence obstruction and exact Hensel witness searches in parallel (compactness yields a finite obstruction when there is no point; smoothness supplies a witness when there is). Include real/complex places by exact semialgebraic or algebraic checks. No omitted large-place evaluations remain for these unramified dual classes. Test finite sums of evaluation sets for zero. This establishes the decision claim for fixed r, not a practicable uniform complexity bound.

## References and limitations

Finite cup/descent obstruction framework: [Stoll, Finite descent obstructions and rational points on curves](https://arxiv.org/abs/math/0606465), especially §7; [Colliot-Thélène–Xu](https://doi.org/10.1112/S0010437X0800376X) for finite Poitou–Tate pairing. Hasse–Weil and Lang are standard finite-field facts. A direct priority anchor for the evaluation/projection combinatorics is [Berg–Pagano–Poonen–Stoll–Triantafillou–Viray–Vogt, BLMS 2024, §3](https://doi.org/10.1112/blms.12999), which also constructs examples requiring arbitrarily many Brauer generators for the entire group. This note isolates the explicit Weil-bound support cutoff and consequent decision algorithm for connected abelian torsor pullbacks, not a first claim that multiple classes can be necessary. The exact reduction H¹_ur=Kummer requires good abelian reduction and ℓ distinct from residue characteristic. The connectedness hypothesis is indispensable. In applications with a quotient isogeny whose degree is prime to ℓ, connectedness can survive replacing the elliptic maps by these quotients. No statement here limits other elements of Br(X), higher-order torsors, or nonabelian descent.
