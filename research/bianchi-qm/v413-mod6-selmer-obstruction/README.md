# Simultaneous mod-2/mod-3 elliptic occurrence: genus-one descent and an explicit Hasse failure surviving every quadratic extension

## Main results and precise scope

Let K be a number field of characteristic zero. Given two prescribed finite paired Galois modules of elliptic type at levels 2 and 3, consider the connected full-level-6 twist C asking for a **single** elliptic curve realizing both modules, with their prescribed Weil-pairing orientations. There is an exact reduction of this genus-one twist to two much smaller genus-one covering curves of an explicit j=0 elliptic curve. Their separate local/global solubility is equivalent to that of C (for the compact curves; one must finally avoid cusps). The reduction is an ordinary isogeny-Selmer descent, not a higher-genus rational-point conjecture.

As a concrete benchmark, take over Q

    E2: y²=x³+4/3,         E3: y²=x³+60.

Prescribe E2[2] and E3[3], considered independently; use direct symplectic 3-congruence. Then:
- There are local elliptic curves matching both prescribed modules at every completion of Q, and hence at every completion of every extension field.
- There is no elliptic curve realizing both over Q or over **any quadratic extension of Q**, even if either orientation of the mod-3 pairing is allowed.

This is a Hasse failure for simultaneous finite residual occurrence, not just a failure of a chosen search. Its direct component is explained by the classical Selmer plane cubic. In particular these are two independently chosen residual controls, **not** asserted to come from one compatible characteristic-zero Bianchi system. Nothing here disproves generalized Eichler–Shimura or the semistable local theorem.

The geometry of level-6 congruence curves for a common reference elliptic curve is classical: see [Rubin–Silverberg, Mod 6 representations of elliptic curves](https://www.math.uci.edu/~asilverb/bibliography/xsixproc3.pdf) and [Chen, Explicit families of elliptic curves with the same mod 6 representation, arXiv:1403.7557](https://arxiv.org/abs/1403.7557), especially Sections 2–4. We adapt the quotient construction to independently specified residual modules and give an explicit Selmer-curve benchmark. No worldwide priority claim about this benchmark is made.

## 1. Exact quotient geometry over K

The projective geometric deck group of X(6)→X(1) is
     
    G = S3 × A4 = PSL2(Z/6Z).

Its degree is 72; the full principal congruence subgroup is torsion-free and has 12 cusps of width 6, giving genus one. Let H2=C3 be the unique normal order-three subgroup of S3, and H3=V4 the normal order-four subgroup of A4. They are characteristic in their respective factors, so their actions and all quotient morphisms descend on the twisted curves. Denote

    C = twisted X(6),   C_X = C/H2,   C_Y = C/H3,
    Z = C/(H2×H3).

Then C_X→Z has degree 4 and C_Y→Z has degree 3. All of these quotient morphisms are geometrically étale. Here is an elementary argument even for independent target modules. Over an algebraic closure choose an origin on C; its automorphism group is its translation group semidirect the origin-preserving group of order at most 6. The kernel of the induced G→Aut(C,origin) is an abelian normal group of size at least 72/6=12. Its projections to S3 and A4 are abelian normal subgroups, hence contained respectively in C3 and V4. The kernel is therefore exactly H2×H3. Nontrivial translations are fixed-point-free. Riemann–Hurwitz gives genus one for all three quotients. This also shows geometrically C has j-invariant zero.

The square and cubic quotient maps can be computed over K as follows. Assume first that E2/K is a reference elliptic curve realizing the prescribed level 2 module and E3/K realizes the **oriented** level 3 module. The former always exists: choose an étale cubic algebra for the three nonzero 2-torsion points, choose a generator of trace zero with distinct conjugates, and use its monic cubic as an elliptic polynomial. The latter is part of the input here, or follows if its genus-zero twist has points locally everywhere by Hasse–Minkowski. Thus the assumption of both separate references is no loss in an everywhere locally soluble paired-level-6 problem.

Write E2 in short form y²=x³+A x+B, put T=K[theta]=K[x]/(x³+Ax+B), and let D2=-16(4A³+27B²) and D3 be the discriminants of the two reference models. These are nonzero; powers due to a changed integral model have no effect on their square/cube classes. Set

    d=D2,    alpha=D3^(-1),   b=alpha² d³.

For clarity all formulas below are for direct congruence to the selected E3. If a reverse orientation is required, replace alpha by D3, by the reverse formula in Chen §4.

### 1a. The mod-2 parameter and its exact discriminant

The mod-2 twist X_(E2)(2) is a rational line parameterizing root configurations, with coordinates (u:v). Indeed its three roots can be taken to be the conjugates of

    beta = u theta + v(theta²+2A/3).

They have trace zero, and u,v give exactly the trace-zero subspace of the étale cubic algebra (modulo scaling), with the collision points removed. This description works for a nonsimple étale cubic as well, since over the algebraic closure all labeled three-point configurations on the affine line can be translated to center zero and scaled. Their unordered elliptic quadratic twist does not affect the mod-2 module or j; the labeled geometry is exactly the full projective level-2 twist. For distinct i,j,k,
     
    beta_i−beta_j=(theta_i−theta_j)(u−v theta_k).

Hence for N(u,v)=Norm_(T/K)(u−v theta), the short model with these roots has exactly

    Discriminant = D2 N(u,v)².

As usual, with its Weierstrass invariants c4,c6,

    j=c4³/(D2 N²),      j−1728=c6²/(D2 N²).

Consequently the quadratic subcover of j on the mod-2 twist is generated by y=c6/(D2 N), with j−1728=d y². Its geometric degree is two over the j-line: the nontrivial character is the sign character of the S3 permutation on the three roots, by the formula for the discriminant.

### 1b. The mod-3 parameter and its exact discriminant cubeclass

The direct symplectic 3-congruence family of E3 is the fine full-level-3 twist. By the explicit Rubin–Silverberg/Fisher family recalled in Chen Theorem 2.6 and Proposition 3.4, for E3:y²=x³+a x+b0 its discriminant on the rational parameter (lambda:mu) is

    Delta(lambda,mu)=D3 F(lambda,mu)³,
    F=lambda^4+(2a/9)lambda² mu²+(4b0/27)lambda mu³−(a²/243)mu^4.

In particular this is the **direct** symplectic family, even when j(E3)=0. The forms are polynomial identities in a,b0 on the smooth discriminant locus; a=0 is allowed. For reverse congruence the product Delta·D3, instead of the quotient, is a cube (Chen §4, especially Proposition 4.2). These conclusions do not depend on an unspecified orientation of a cubic resolvent.

In the direct case x=c4/F gives j=alpha x³, hence the quotient by V4 is the degree-three cover adjoining this cube root of j. The generator x is defined over K by these explicit formulas, not merely over K(mu3). Over the algebraic closure the cover has branch at j=0 and infinity, and degree three; over K its possibly nonconstant deck group has the correct cyclotomic conjugation. This avoids any assumption that K contains mu3. A different selected orientation uses the inverse cubeclass as above.

### 1c. The common pointed quotient and the two small coverings

The two subfields described above have relatively prime degrees two and three over K(j). Their compositum is therefore precisely K(Z) (degree six; kernel H2×H3). It has model

    Z: d y²=alpha x³−1728,     j=alpha x³.

This is smooth genus one after completion, with rational origin at infinity, and its short Weierstrass form via X=alpha d x, Y=alpha d² y is

    Z': Y²=X³−1728 b.

The cover C_Y→X_(E2)(2) is obtained by also adjoining x with alpha x³=j; its degree is three. In the mod-2 coordinate above x³=c4³/((alpha D2)N²). Set c=alpha D2. Writing t=c4/x gives t³=c N². Then z=t²/(cN) satisfies z³=N/c, and conversely t=c z². Thus a plane cubic equation for C_Y is exactly

    C_Y: Norm_(T/K)(u−v theta)=c z³.                       (1)

These substitutions are birational on the dense open with nonzero invariants; both sides are smooth projective genus-one curves after completion. The plane cubic itself is smooth because the binary cubic N has three distinct geometric roots, so the partial derivatives cannot all vanish when z=0, and at z≠0 its z-derivative is nonzero.

Likewise C_X is the double cover of the mod-3 parameter adjoining y with d y²=j−1728. In the direct family, j−1728=c6²/(D3 F³), so W=c6/(D3 F y) satisfies

    C_X: W²=(d/D3)F(lambda,mu).                            (2)

Again this is an equality of function fields with the corresponding smooth projective completions. The branch points are the four distinct cusps on the level-3 parameter.

## 2. Isogeny-Selmer descent; local or global simultaneous realization

The natural map C→C_X×_Z C_Y is an isomorphism. Indeed over the algebraic closure the function fields of the latter factors have relatively prime degrees four and three over K(Z); their composite has degree twelve, the degree of C→Z. Both maps are finite étale, so their fiber product is smooth, and this proves geometric connectedness and equality with C by degree comparison. The map is already defined over K.

Over any extension field L/K, if C(L) is nonempty, both C_X(L) and C_Y(L) are nonempty. Conversely suppose each has an L-point (compact curves). Their images in Z(L) are cosets of their respective Jacobian isogeny images. The degree-four map on Jac(C_X)→Z has kernel its full 2-torsion; thus it factors as multiplication by 2 and an L-isomorphism, and its image is [2]Z(L). The image of the degree-three map on Jac(C_Y)→Z contains [3]Z(L) by the dual isogeny. Their images as cosets must meet because [2]Z(L)+[3]Z(L)=Z(L). Explicitly if initial images are P and Q, set R=Q−P; translate the point of C_X using the Jacobian identification to change its image by −2R, and the point of C_Y using its dual three-isogeny by −3R. Both now map to the same point. This gives an L-point on their fiber product C.

The Jacobian J of C has short model

    J: Y²=X³+b.

Indeed C→Z has Jacobian isogeny of kernel order twelve containing all two-torsion, so it factors through [2] and a cyclic degree-three isogeny J→Z. The order-three subgroup is invariant under the order-three CM automorphism, since H2 is normal in the full geometric deck group; the dual subgroup in Z is also invariant under the order-three automorphism, hence is the unique one so invariant on a j=0 curve. In the displayed Mordell model it is the subgroup with x-coordinate zero. The ordinary degree-three isogeny from Y²=X³+B with this kernel has target y²=x³−27B. Here B=−1728b, and −27B=46656b=6^6 b; scaling gives the displayed J. This identification is over K: the kernel is a K-defined subgroup scheme, and its elliptic quotient is unique over K.

More intrinsically write u:J→Z for the degree-twelve covering isogeny. Its kernel, the translations H2×H3, is killed by six. Choose an algebraic point of C over the rational origin of Z. Its differences under Galois are a cocycle in J[u]; the cover class lies in H¹(K,J[u]), the usual isogeny-covering classification. If C is everywhere locally soluble, this class lies in the u-Selmer group, and the exact sequence is

    0 → Z(K)/u J(K) → Sel_u(J/K) → Sha(J/K)[u] → 0.

Here Sha[u] means the kernel of the induced map to Sha(Z/K), annihilated by multiplication by six. The class of C has a K-point precisely when its finite Selmer class is in the displayed Mordell–Weil image. Thus certified vanishing of Sha(J)[6] is sufficient for compact solubility of every such everywhere-local twist, and explicit 2/3-isogeny descent and certified Mordell–Weil data can sometimes decide the question without any finiteness assumption on the whole Sha. The two smaller models (1), (2) are an explicit alternative route to the same decision, by the preceding fiber-product argument.

To produce an actual elliptic curve one must avoid the cusps (finite in number); over a local infinite field any point of a smooth genus-one curve yields infinitely many points by a local smooth parameter, so this is automatic locally. Globally it is automatic if the Jacobian has positive rank and C is soluble, or if the prescribed residual action excludes a rational cusp (for example an irreducible mod-2 representation fixes no nonzero 2-torsion vector, whereas a cusp stabilizes one). Otherwise one must check the finite rational points and their j-values. No unconditional Sha vanishing is asserted.

## 3. The explicit direct Hasse failure

Take the two independent references over Q as above. Exact discriminants are

    D2=-432(4/3)²=-768=−2^8·3,
    D3=-432·60²=−1555200=−2^8·3^5·5²,
    c=D2/D3=1/2025=(1/45)².

Put theta³=−4/3. Then N(u,v)=u³+(4/3)v³. Equation (1) becomes

    u³+(4/3)v³=z³/2025.

Substitute z=15 w and multiply by 3 to obtain exactly

    3u³+4v³−5w³=0.

This is the classical Selmer cubic after w↦−w. By [Selmer, The diophantine equation ax³+by³+cz³=0, Acta Math. 85 (1951), 203–362](https://doi.org/10.1007/BF02395746) it has no Q-point. For completeness its local solubility is elementary: at p not dividing 30 it is a smooth plane cubic over F_p, with a point by the positive Hasse–Weil lower bound and then a Q_p-point by Hensel. At p=2 choose u=1,v=0,w³=3/5 (unit cube map bijective). At p=5 choose w=0,u=1,v³=−3/4 (unit cube map bijective since 3 prime to p and p−1). At p=3 choose u=0,v=1,w³=4/5, which is a cube because 4/5≡−1 mod9 and the cube map 1+3Z_3→1+9Z_3 is onto by the 3-adic logarithm. There is an immediate real point, e.g. u=1,v=0,w=(3/5)^(1/3).

Meanwhile C_X has a Q-point: equation (2) has F(1,0)=1 and d/D3=D2/D3=(1/45)². This point also follows simply from the reference E3 itself, whose discriminant has the prescribed squareclass d. Therefore both small covers are everywhere locally soluble. The coprime-isogeny argument of Section 2 proves C has points at every completion of Q, not merely separate unrelated local congruences. Avoiding finitely many cusps gives actual local elliptic witnesses with both prescribed paired modules. Base-changing these local witnesses gives the same conclusion over every extension field.

On the other hand C_Y has no point over any quadratic field K. If it had a K-point, its image as a closed point of C_Y/Q would give a rational divisor of degree 1 or 2. A rational degree-three divisor is cut out by a plane line. In the degree-two case an integral combination of these degrees gives a Q-rational divisor of degree one, and Riemann–Roch on the genus-one curve gives a rational effective divisor of degree one, hence a Q-point. This contradicts Selmer; the degree-one case directly contradicts him. This argument uses no finiteness of Sha. It proves that the direct paired simultaneous twist has no rational point over Q or any quadratic extension, because it maps to C_Y.

As a consistency check, the displayed J is isomorphic over Q to Y²=X³−1555200: b=D2³/D3²=D3/45^6. This is the known Jacobian of the Selmer diagonal cubic (isomorphic to x³+y³+60z³=0 with its rational origin), as expected from quotient by multiplication by two.

## 4. Reverse orientation cannot circumvent the example

For an elliptic curve realizing the two **unpaired** residual modules, the mod-3 linear identification is either direct or reverse (determinant unit 1 or −1 in F3); mod-2 is automatically symplectic. We already excluded the direct case globally.

For the reverse case, Section 1 uses alpha=D3 rather than D3^(-1). Then the necessary norm cubic has c=D2 D3. Factorization gives

    D2 D3=2^16·3^6·5² = 50 · (2^5·3²)³.

After scaling z the equation is exactly

    3u³+4v³=150 z³.                                      (3)

We show that (3) has no point over any finite extension L/Q_3 of ramification index e≤2 (hence over every completion at 3 of every quadratic number field). Normalize the additive valuation v_L to be integral, so v_L(3)=e. For a hypothetical primitive integral triple at least one coordinate is a unit. Reduction modulo the maximal ideal forces v_L(v)>0. Then both u and z must be units: if u also lies in the maximal ideal, the left side has valuation at least min(e+3,3)>e, whereas z must be a unit, impossible; if z is in the maximal ideal and u a unit, the left side has valuation e<3, whereas the right has higher valuation, impossible.

Divide (3) by 3z³ and write r=u/z, s=v/z. We get

    r³−50=−(4/3)s³.

In the residue field of characteristic three the unique cube root of 50=−1 is −1, so r=−1+t with v_L(t)≥1. Then r³+1=3t−3t²+t³ has valuation at least min(e+1,3)>e. It follows that r³−50=(r³+1)−51 has valuation exactly e, since 51=3·17. The right side has valuation 3v_L(s)−e, which would force 3v_L(s)=2e. Neither e=1 nor e=2 allows this for an integral valuation. Contradiction.

Thus the reverse orientation has no local point at 3 over every quadratic field. Combining with Section 3, there is no global elliptic curve with the two prescribed unpaired residual modules over Q or **any** quadratic extension, while direct local witnesses exist everywhere.

## 5. Consequences and limits for Bianchi occurrence

A single symplectic level-5 twist in the semistable setting can be solved globally by the conic Hasse principle (our companion theorem); imposing a second small torsion layer changes the arithmetic qualitatively. The genus-one level-6 example above locates a concrete obstruction in a 3-primary Tate–Shafarevich class, not in local Galois compatibility. It also supplies concise exact models (1),(2) for testing simultaneous mod-2/mod-3 target modules from another source, provided the correct orientation and separate references are used.

The example's two residual modules were chosen independently from two elliptic curves; they have not been checked or asserted to belong to any one compatible system at all places. In particular it is not an example of a nonoccurring compatible rational Bianchi weight-two representation. The potential use for a genuine Bianchi input is to compute its two residual modules, test local paired compatibility (not automatic for every mod-3 orientation), and solve the specific low-dimensional isogeny descents when possible. This is a finite-layer obstruction and a constructive method, not a proof of general occurrence.

### Additional exact check for the reverse j=0 specialization

Some intermediate formulas in Chen §4 use an affine chart with a nonzero a, so the reverse discriminant cubeclass used in the counterexample can be verified directly from the nonsingular universal reverse family in Chen Theorem 2.6. With a=0, b0=60 and k=−60/54, its scaled invariants are

    c4*=4(lambda^4−8 k lambda mu³)/k²,
    c6*=−8(lambda^6+20 k lambda³ mu³−8 k² mu^6)/k³.

Put U=lambda³ and V=k mu³. The exact polynomial identity

    U(U−8V)³−(U²+20UV−8V²)²=−64 V(U+V)³

gives

    c4*³−c6*² = −4096 mu³(lambda³+k mu³)³/k^5.

For the short form y²=x³−27 c4* x−54 c6*, the actual discriminant is 2^6 3^9(c4*³−c6*²); the reference discriminant is D3=−2^6 3^9 k². Multiplying therefore yields the exact cube

    Delta* D3 = (2^8 3^6 mu (lambda³+k mu³)/k)^3.

Thus the reverse assertion is valid in the precise a=0 case of our example, without using a singular affine-chart formula.
