# v141 candidate refinement: Jac(C_R) as an elliptic Weil restriction

For an A4-valued étale quartic algebra R/K and the genus-three curve C_R of v140, its Jacobian is isogenous over K to a Weil restriction of a **single quadratic twist of a fixed non-CM elliptic curve**. This is an explicit descent calculation, not a uniform Chabauty or Mordell algorithm. The geometric decomposition is a classical V4 quotient argument; the particular formula below is new relative to these project notes.

## 1. Geometric decomposition

Over a splitting field identify r=(r1,r2,r3,r4) and put

    r1=x+y+z, r2=x-y-z, r3=-x+y-z, r4=-x-y+z.

The trace zero relation is automatic; Tr r²=4(x²+y²+z²). On the conic x²+y²+z²=0, the product is 2(x⁴+y⁴+z⁴). Thus C_R over the split field has the model

    x²+y²+z²=0,    v²=-2(x⁴+y⁴+z⁴)

with x,y,z of weight 1 and v of weight 2. The three nontrivial double-transposition elements of V4 in A4 act as two sign changes on x,y,z, equivalently a single sign change projectively; v is unchanged. In the z=1 chart the quotient by the involution fixing r1+r2=2x (permutation (12)(34), equivalently x→−x after projective scaling) is

    v² = -4(y⁴+y²+1).

It has genus 1 by four separate branch points (characteristic zero). The other two quotients are identical by cyclic permutation of x,y,z. A second V4 involution acts on this quotient by (y,v)→(-y,v) and on its regular differential dy/v by -1; hence its induced Jacobian automorphism is [-1] (characteristic zero, differential action determines the group endomorphism).

The common geometric Jacobian is E0: Y²=X(X²+2X−3). To verify the even-quartic Jacobian formula, for a quartic W²=aY⁴+bY²+c the map X=aY², Z=aYW has degree two to Z²=X(X²+bX+ac); the function X on the elliptic curve has divisor 2(0,0)−2O, so the associated double cover's Jacobian is the quotient by (0,0), with equation Y²=X(X²−2bX+(b²−4ac)). Apply to W=v/2, a=b=c=-1. Then j(E0)=35152/9, not an algebraic integer, so E0 is non-CM.

For each involution sigma_i, the invariant subspace of H^0(C_R,Omega^1) has dimension 1 because the quotient genus is 1. Write t for the full V4-invariant dimension and m_i for the three nontrivial character multiplicities. Then t+m_i=1 and t+m_1+m_2+m_3=3 force t=0, m_i=1. The three quotient pullbacks give independent one-dimensional tangent directions; the induced homomorphism from the product of the three Jacobians to Jac(C_R) is an isogeny.

## 2. Precise arithmetic descent

Let L be the cubic resolvent étale algebra of R, whose geometric points are the three unordered pair partitions of four roots, equivalently the three involutions. The selected genus-one quotient is defined over L, whether or not it has a rational point. Weil restriction of its Jacobian descends the above isogeny:

    Jac(C_R) ~ Res_{L/K} E',

where E'/L is the Jacobian of that quotient. The descent is valid for field or product L because the product map is Galois equivariant after indexing by the partitions, and isogeny can be checked geometrically.

In the case R=K[alpha]/(alpha⁴+2j alpha−j), j≠0,-16/27, put s=alpha1+alpha2=−(alpha3+alpha4), z0=s². Factoring the quartic into the two pairs gives the resolvent

    z0³+4j z0−4j²=0.

Distinctness holds on the nonspecial locus, and z0≠0. Hence L=K[z0] with this cubic relation (interpreted as étale algebra). The stabilizer of a partition in A4 is the group V4. The subgroup fixing s is exactly the selected involution subgroup: the other two elements interchange the pairs, negating s. Thus the residual action of G_L on the chosen quotient Jacobian is a quadratic character, with field L(s)=L(√z0), as verified by the differential sign in §1. The fixed model of the Jacobian is therefore

    E' = E0^(z0): Y²=X(X²+2z0 X−3z0²).

This yields, for all the above A4-valued quartic algebras (including nontransitive ones), the concrete arithmetic isogeny

    Jac(C_R) ~_K Res_{L/K}(Y²=X(X²+2z0 X−3z0²)).

For the known v36 full-A4 target, L is a cyclic cubic field over K, the same residual cubic quotient of the A4 torsion field, and E' is an elliptic curve over a number field of absolute degree 6. In particular the Mordell–Weil rank of Jac(C_R)(K) equals rank E'(L). The mapping reduces computing a genus-three Jacobian's Mordell–Weil group to an explicit elliptic curve with full rational 2-torsion over the cubic resolvent field. It can make 2-descent, rank bounds and Chabauty practical in some cases. It does not ensure rank<3 or that Chabauty determines all points in every case; these are separate computations.

## 3. v36 explicit model and independent exact tests

For j=(-787+168w)/1849, w²=-19, write r=b alpha+c alpha²+d(alpha³+3j/2). Tr r=0 and Tr r²=-j(12bc−8bd−4c²−3jd²). Parametrize its conic by

    b=4u²+3j v², c=4u(3u−2v), d=4v(3u−2v).

This parameterization is defined over K, has no common zero on P¹ since j≠−16/27, and is projection from the known conic point (1:0:0). It yields a degree-eight hyperelliptic polynomial via minus the determinant of the 4×4 multiplication-by-r matrix. The script check_jacobian.py evaluates it over each degree-one residue field at p≤400 where the quartic cover reduction is distinct, and compares #C_R(F_p) to the Frobenius trace sum from the elliptic twists at each F_p-root of the cubic resolvent. For irreducible cubic the Weil-restriction trace is zero, and for split cubic it is the sum of three traces. 72 exact checks pass, 48 irreducible and 24 split cubic. This is an independent arithmetic check of the twist sign and isogeny, not a new target construction.

A deliberately bounded rational-point search uses coefficients of u,v in basis 1,w, |a_u|,|b_u|≤20 and 0≤a_v≤7, |b_v|≤7, up to scalar, plus infinity. It tests the squareclass of minus Norm(r) using exact integer arithmetic (scale by 16·1849^5, a square). Among 165,246 distinct parameters there is exactly one whose value is a square: u/v=2/3, recovering the original j. This recovers the known point but is not an exhaustiveness proof for all K-rational points.

## 4. Limit and potential use

The reduction is valuable because geometric occurrence at discriminant six now forces a point on a genus-three curve determined by target mod4 traces, and its Jacobian is a controlled elliptic Weil restriction. If the elliptic rank, generators and p-adic conditions can be certified, arithmetic descent or Chabauty plus a Mordell–Weil sieve can sometimes certify all points/Torelli candidates without effective abc. No uniform rank inequality follows from these computations. The next task is to certify the rank of E' over the exact cubic resolvent field and then use local arithmetic to solve C_R(K), before comparing any competing j to the full Hecke system.

No first-discovery or general Eichler–Shimura solution claimed. Primary geometric inputs are cited in v140 independent-audit; the V4 decomposition and quadratic twist are proved above directly.

## 5. Refinement: compute the twist before knowing j; effective rank-zero branch

Take any primitive trace-zero generator beta of the determined quartic étale algebra R, with polynomial T⁴+bT²+cT+d. Choose it outside the finite union of pair-sum-zero hyperplanes (this can be done by enumerating exact integral linear combinations, since K is infinite); then all three squared pair sums are nonzero and distinct. In the full A4 case a primitive generator cannot have an even polynomial, since negation would preserve a pair partition; in any case the finite rejection test is effective. The cubic resolvent is now

    L = K[Z]/(Z³+2b Z²+(b²−4d)Z−c²).

Indeed, writing the pair factors (T²−sT+u)(T²+sT+v) gives u+v=b+s², uv=d, s(u−v)=c, giving exactly the displayed cubic for Z=s². Its squareclass over the corresponding resolvent field depends only on the order-two character of the stabilizer that interchanges pairs, not on beta. Thus the elliptic twist E0^(Z) and the rank-computation reduction are available from the target's full mod-2 field **before the unknown j is found**. This is especially important for actual inverse construction.

A genuine unconditional effective subcase: if a rigorous elliptic descent certifies rank E'(L)=0 (for an étale product, take any zero-rank factor), enumerate the finite group E'(L) by torsion bounds using good primes and division polynomials. Let D_i/L be the chosen genus-one quotient of C_R. It need not have a rational point. Choose any L-defined positive-degree effective divisor D0 (e.g. a hyperplane intersection in a projective model), of degree m. The map P↦[mP−D0] from D_i to its Jacobian E' is a finite L-morphism, becoming a translate of multiplication-by-m after a geometric point is chosen. Therefore all D_i(L) can be found by solving the finite fibers over E'(L); similarly pull back these points through the degree-two quotient C_R→D_i, then retain precisely the K-points. This argument does not require a rational point on the genus-one torsor or a rational base point on C_R. It is unconditional once a rank-zero certificate is given. No uniform rank-zero assertion is made.

## 6. Priority update

The geometric E³ decomposition and the exact j(E)=35152/9 are **known**, not new: Jennifer Paulhus, [*Decomposing Jacobians of curves with extra automorphisms* (Acta Arithmetica 2008), §3.2.4, equation (11)](https://www.jenpaulhus.com/research/PaulhusActaArith08.pdf) proves them for the genus-three curve y²=x⁸+14x⁴+1 with automorphism group S4×C2. Our split trace-norm curve has the faithful permutation S4 action together with its hyperelliptic involution; the same geometric model/decomposition is thus a classical precedent. We retain the elementary independent argument because its specific involutions determine the **arithmetic twist parameter** over the cubic resolvent and hence the inverse-construction algorithm. The arithmetic formula and target-specific Hecke/point search are the contributions of this project note; broader priority of those refinements is not claimed.
