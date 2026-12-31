# A rank-two rational subgroup of the negative comparison Jacobian

Let A,B,P,Q be the four rational points in GRAPH-RATIONAL-MODELS.md, with origins h=0,1/4,−9/28 and the fourth tangent point. Set G₁=A−P, G₂=B−P, G₃=Q−P. In the small coordinate frame these four points are [1:0:0],[0:1:0],[0:0:1],[1:1:1]. The line z=0 cuts out 2A+2B and y=x cuts out 3P+Q. Consequently **G₃=2G₁+2G₂** in the rational Jacobian. We prove G₁ and G₂ independent, not that the whole rank is two.

At p=11 and p=19 the jet-frame quartic has smooth reduction and all the displayed projective point coordinates reduce, as checked by direct reduction (the section-space computation additionally asserts each point is on the reduced curve). The previously independently counted orders are 1040 and 6320. Project via multiplication by N/5 on the group of order N: the image has exponent dividing 5 and order at most 5. Normalizing the nonzero image of G₁ as 1 in F₅, the exact rows on G₁,G₂,G₃ are

    11: (1,2,1)      19: (1,4,0).

Their first two columns have determinant 2 modulo 5. J(Q) has no 5-torsion (its torsion order divides 4 by v327). The two distinct reductions therefore show that G₁,G₂ are independent in J(Q)/5 and hence integrally independent. The four point differences generate a subgroup isomorphic to Z². The same replay gives rows (1,2,1), (1,3,3), (1,4,0), (1,2,1) at 23,29,31,37, fully consistent with the exact line relation.

## Verification of the arithmetic

Use section-space Jacobian arithmetic, as in [Khuri-Makdisi, Linear algebra algorithms for divisors on an algebraic curve](https://arxiv.org/abs/math/0105182). Set D₀=2H of degree 8 for a hyperplane H and write V_n=H⁰(nD₀) as homogeneous polynomials of degree 2n modulo the quartic. Degrees of regular line bundles at least 2g+1 ensure basepoint freeness and surjectivity of the product maps used here. For an effective divisor D of degree 8 represent its class D−D₀ by W_D=H⁰(2D₀−D) ⊂ V₂. For the four point differences, add one and the same fixed effective degree-seven divisor of other rational points (using tangent jets for repeated points), taking differences removes it.

Given W_D,W_E, their product spans W=H⁰(4D₀−D−E), dimension 14. Compute U={t∈V₃ : t V₁⊂W}, which is H⁰(3D₀−D−E) of dimension 6. A nonzero u∈U has divisor D+E+F as section of 3D₀. Then {s∈V₂ : sU⊂uV₂}=W_F. This follows by basepoint freeness after subtracting D+E, also at points shared by these divisors. F−D₀ is the negative sum of the input classes. The identity is represented by D₀, and a matrix W_D is zero as a class iff {s∈V₁ : sV₁⊂W_D} is nonzero. All spaces, multiplication tables and quotients use exact linear algebra in the finite field, not a hash of point representatives. The code checks the intermediate dimensions, the order conditions and the final comparisons.

    python bianchi-genus-one-qm14/graph-mw-small.py 11 5
    python bianchi-genus-one-qm14/graph-mw-small.py 19 5
    python bianchi-genus-one-qm14/graph-negative-small.py

A bounded exact search in the last small model at height≤500 in the ratio x:y finds just the three non-base points; on the positive small model up to 1000 no non-base point appears. These box searches are not proofs of completeness. The rank lower bound does not use them.
