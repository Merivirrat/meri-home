# v92 — The geometric half-spin map: level, degree, and a finite inverse problem

29 December 2026. Fifth and final GPT-6.3 Astra Ultra batch of the session. The original theoretical derivation was independently audited: the discriminant identities, local norm lattice conditions, complete boundary analysis (including the order of the Hodge form), and rigidity argument are detailed below. No arithmetic inverse has yet been solved. In particular neither of the two unknown rational functions below has been recovered, and the arithmetic constant twists/markings are not determined. No claim of worldwide priority.

We work geometrically over an algebraically closed field of characteristic zero embedded in C, on the one-parameter norm-form curve from [v91](../v91-norm-trace-parameter-family/). Use rho for the six-line parameter formerly called q, to avoid conflict with the quadratic form. Write z=xi(rho), v_i for the cyclic triple, x_i=C_i A_{i+1}. The three-line order is the one in [v90](../v90-norm-form-QM6-descent/), and we retain its actual double-cover product without a variable additional twist.

**Result.** On the smooth projective fourfold cover of the parameter line

    a²=z²-9, b²=z⁴+54z²-243,                                 (1)

the genus is 33. Each geometric half-spin projection lifts to the discriminant-six Shimura curve with the canonical ramified-prime level at 2 (the degree-three covering found in v89). Each projection has degree 28. With appropriate choices of the geometric coordinates, they can be written in the form h_+=a(R+bS), h_-=a(R−bS), deg R≤26, deg S≤38, and each corresponds to j=−4(h³+h^{-3})²/27. A specified finite system of ramification constraints has only finitely many maps of this degree; determining which map is the actual period map requires an independent period or monodromy comparison. This is a finite inverse problem on the given subfamily, not a proof of occurrence or a practical complexity estimate.

## 1. Discriminant and the two quadratic characters

The nine-entry matrix D for the last three lines, in the order (4,6,5), has six permutation products. Its even products are p=(z−1)², q0=1, r=(z+1)², and its odd products are x_i (up to cyclic reindexing). Since sum x_i=z²+3, det D=z². The rational identities from the v91 formula are

    x_i=B+D0 v_i,  B=(z²+3)/3, D0=z(z²−9)/18,
    v_i³−3v_i−18/z=0,
    f(X)=(X−B)³−3D0²(X−B)−(18/z)D0³.

For p,r as above,

    f(p)/p = −z²(z−3)³(z+9)/108,
    f(1)   = −z²(z⁴+54z²−243)/108,
    f(r)/r = −z²(z+3)³(z−9)/108.                            (2)

These polynomial identities are independently expanded in identities.py. The twenty triple-line determinants consist (up to sign) of one basic coordinate determinant 1, the nine entries, the nine two-by-two minors, and det D. Each two-by-two minor is a difference between one even and one odd permutation product divided by their one common entry. The nine denominators cancel the nine entries. Hence the product of the twenty determinants is, up to sign, det D times the product of the three f-values. Modulo squares this is (z²−9)(z²−81)(z⁴+54z²−243). Since the cubic for v_i splits on the parameter curve, its discriminant 108(1−81/z²) is a square geometrically. Thus the determinant product has square class

    (z²−9)(z⁴+54z²−243).                                   (3)

For the two new divisor difference characters chi1,chi2, the exact conic restrictions from v88 give their product square class as s(b0+1−s), where b0 is its line parameter. The additional scalar twist from normalization cancels in the product. In v90's normalized matrix notation, s=(f−d)/(e−d), b0=(s−1)(1−d/f), so

    s(b0+1−s) = −d(f−d)(f−e)/(f(e−d)²)
              ~ −df(f−d)(f−e).

Using d=1/A, e=sigma² C, f=sigma² A/C, and x1=C sigma A, x2=sigma C sigma² A, this has square class x1 x2 (p−x1)(r−x2). The cancellation is direct:
f−d=(p−x1)/(AC sigma A), f−e=(x2−r)/(C sigma C). Moreover, with n=v_i³−3v_i=18/z,

    x_i=v_i²(v_i²−9)²/(v_i²−3)³,
    p−x_i=z(z−3)[12−(z+3)v_i]/18,
    r−x_i=z(z+3)[12−(z−3)v_i]/18,
    12−(z+3)v_i=−3(v_i−3)²(v_i+2)/(v_i²−3),
    12−(z−3)v_i=3(v_i+3)²(v_i−2)/(v_i²−3).

Since (v_i+2)(v_i−1)²=n+2, (v_i−2)(v_i+1)²=n−2 and n²−4 is a square geometrically, the square class is

    chi1 chi2 ~ z²−9.                                      (4)

All displayed non-character identities are exact rational-function checks; nonzero constant square classes disappear over the geometric field.

For the rank-six orthogonal complement M of the sixteen basic divisors, the determinant local system on the smooth six-line configuration space is the quadratic character of the product of all triple determinants. Here is a local verification of the sign. At a general divisor where three lines become concurrent, the local double cover is, after absorbing a unit over the geometric local base, w²=xy(x+y+t) with t a transverse parameter. Blow up the relative intersection x=y=0 and normalize. In the chart y=xv the equation becomes w'²=v(x(1+v)+t). The intersections at v=0 and in the other chart account for the persistent nodes; near v=−1, v is a unit and the remaining equation is an A1 smoothing with parameter t (coordinates x,v+1). Its vanishing cycle has Picard–Lefschetz reflection and determinant −1. The other lattice directions from resolved nodes remain fixed. Each irreducible determinant boundary therefore enters exactly once. There are no other divisorial sources for that character in the generic affine coefficient space: on the complement of the twenty triple determinants, the simultaneous resolution at the ordinary nodes is smooth with the marked classes; a quadratic function-field character with zero boundary valuations differs by a constant square class, trivial over the geometric base. Pull back to the v91 curve; the valuations, including their parities, pull back as well. This argument does not presume the arithmetic constant class or a normalization over Q.

Rationally M=T⊕<E1,E2> for a generic member (rank18). Hence (3),(4) give

    det T ~ z⁴+54z²−243.                                   (5)

Thus (1) kills the product sign on the two divisor axes and the orientation interchange of the two half-spin factors respectively.

## 2. The genus-33 cover

Over the geometric field use an equivalent parameter u on the trace-zero conic, with a primitive cube root zeta:

    v_i=zeta^i u+zeta^{-i} u^{-1}, i=0,1,2,
    n=u³+u^{-3}, z=18u³/(1+u⁶).

This birationally parametrizes the ordered triple locus. The map to z has degree 6; branch values 0 (two points of index3), ±9 (three points each of index2). The points z=infinity are six simple poles. Neither ±3 nor the four roots of z⁴+54z²−243 is a branch value; these six values are distinct. The two covers in (1) have respectively 12 and 24 simple branch points, disjoint, and poles of even order. Thus independent and of composite degree4. The Riemann–Hurwitz formula is 2g−2=−8+2(12+24)=64, giving g=33. The cover b alone has genus 11. This is geometry over algebraic closure; arithmetic twists of the double covers are separate.

## 3. Integral level restriction on the two projections

Let M'=M with the bilinear form divided by 2, using the LPS integral six-line lattice. It is the odd unimodular U²⊕<-1,-1>. The two E_i span <-3,-3> in M'. Saturation follows from the v89 calculation (saturation is unchanged on rescaling the lattice), so their orthogonal T' has determinant9 and rational norm form <-1,-1,3,3>=−N on B=(-1,3). Over Q, the orientation-preserving orthogonal group is the equal-norm pair group on B acting by x↦g_+ x g_-^{-1}, modulo common scalar. Rational points lift to pairs by the central G_m exact sequence and Hilbert 90. This also identifies the two projective factors.

At 2, an integral norm forces the lattice T'_2 into the unique maximal order O_2 of the division algebra (valuation of the norm is twice the division valuation in the corresponding normalization). The determinant of the maximal order for the bilinear form Trd(x bar(y))/2 has valuation -2 (its trace discriminant is 2², dividing the four-dimensional pairing by 2 gives determinant 2^{-4} times that). Hence T'_2 has index 2. Mod the unique prime ideal P_2, the residue trace pairing forces its image in O_2/P_2=F4 to be an isotropic subspace of dimension at most one over F2. Indeed integrality of Trd(x bar(y))/2 means trace zero modulo 2. Since the index is exactly2, the image is a line and the lattice is the full inverse image of this line; a norm-one unit with prescribed residue (surjectivity of the residue map on these units, e.g. the unramified quadratic unit subgroup of order 3) takes the line to F2. We may thus use L2=Z2+P2.

Preservation by g_+,g_- of equal norm implies equal valuations. After common central scaling, either both are units or both are a unit times a division uniformizer. The action on P2/2O2≅F4 in the latter case is scalar times residue Frobenius; it cannot be the identity. The marked six-line family has trivial action on M/2M=T'_basic/2, hence also on its primitive sublattice T'/2T' (v89), and on P2/2O2 as a quotient of a stable subquotient. This excludes odd valuations. In the unit case preserving the residue F2 line forces common residue a of the two units; on P2/2O2 the action is multiplication by a/a²=a^{-1}, so triviality forces a=1. This is the canonical F4^* level restriction of v89 on each factor, not equality of its whole monodromy group.

At 3, integral norm forces T'_3 into the unique maximal order, which has determinant valuation2, equal to that of T'_3. Thus it is that maximal order. Its discriminant group is P3^{-1}/O3≅F9 additively (2 is a unit at 3). For units g_± the scalar multiplication on this group has F3-determinant the ratio of reduced norms of their residues, hence 1. Odd equal valuations add the division uniformizer conjugation, inducing F9 Frobenius of determinant −1. By unimodular gluing with <-3,-3> in M', the discriminant-group determinant equals the product of the signs on the two axes, chi1 chi2. Thus the a-cover removes odd valuation at 3; the b-cover removes the orientation exchange.

For all other finite primes, T' is self-dual in the split 4-dimensional norm space (odd primes with determinant a unit). Local hyperbolic bases identify it with the matrix lattice M2(Z_l); its stabilizer by equal-norm pairs consists of matrix units up to common scalar power of l (e.g., elementary divisors of the left/right lattices in the equality g_+ M2(Z_l) g_-^{-1}=M2(Z_l)). In the division places we already imposed the even-valuation condition. A single rational scalar therefore normalizes the rational pair to unit conditions at every finite prime, with norm +1 (the geometric period component gives the real positive sign). The local left/right orders at split primes patch to maximal orders in B; each is rationally conjugate to the standard maximal order of B over Q by the indefinite quaternion Eichler/strong-approximation theorem (see [Voight, §17 and §28](https://jvoight.github.io/quat-book.pdf)). Changes of such identification preserve the kernel of reduction to F4^* at 2.

It follows that on the cover (1) both projective factors of monodromy are contained, up to conjugation, in

    Gamma2=ker(O^1/{±1} → F4^*).

This is exactly the geometric degree-three level subgroup described in [v89](../v89-QM6-level2-descent/), not the claim that the monodromy equals Gamma2×Gamma2. Two half-spin period maps descend geometrically to X6(P2), of genus0 and six orbifold points of order2: the cubic covering kills the two order-three stabilizers on X6 and leaves the two order-two points, each with three lifts. The maps extend to compact Riemann surfaces: all boundary degenerations below have finite local monodromy after the stable changes, or equivalently use the monodromy theorem and the anisotropic rational norm form (nontrivial unipotent orthogonal monodromy would have a rational isotropic vector). The latter also rules out a cusp. Holomorphic maps between these compact algebraic curves are algebraic over C. This paragraph determines the geometric level, not the arithmetic spin marking.

## 4. The Hodge line degree, including all degenerations

We audited each local rescaling of the branch equation, including z=0, ±1 and infinity. The basic relative holomorphic form on the double plane is

    Omega=i_Euler(dX∧dY∧dZ)/sqrt(XYZ L4 L5 L6),

in the original coordinates. It is a meromorphic section of the parabolic Hodge line on the parameter line. At each boundary use a local finite base change sufficient to resolve rational double points simultaneously; the relative holomorphic form in the stable model has order zero because its extension on the smooth minimal K3 is nowhere zero. The rational order downstairs is the upstairs order divided by the ramification index. We explicitly track factors in changing the three coordinates and scaling the last three line rows.

### (i) z=infinity (six simple poles)

Choose the index where v0 tends to 0; the other two tend to opposite sqrt(3). The formula for x(v) gives the valuations of x_i as (2,−3,−3). The A_i=((3−v_i)/v_i)² have valuations (−2,0,0), the C_i=x_i/A_{i+1} have (2,−3,−1). For rows (4,5,6) the valuation matrix is

    [-2  0  2; 0  -1  0; -3  0  0].

Take row scaling orders (0,1,1) and coordinate substitution orders (2,0,−1). The new valuation matrix is

    [0 0 1; 3 0 0; 0 1 0].

The sum of the six scaling orders is 3 (all entries integral, the two lowest permutation products attain order0). The three vanishing entries are in distinct rows and columns. Every 2×2 minor is a unit (support has a unique permutation product of order zero). The full determinant has order1, as det D was z² of order −2 and the total shift is 3. Thus the limiting six lines have distinct lines, ordinary triple points only: three involving two axes and one last line, and one involving all three last lines. No four lines meet: the two-axis vertices each have at most one last line, and the last-line concurrent point cannot lie on an axis since their pairwise minors are nonzero. The double plane has only ADE singularities (ordinary double and triple branch points).

Under these operations the coordinate volume has factor t^(sum c), and the old branch product has factor t^(sum c−sum r) relative to the new one (first three lines are coordinate axes). Hence old Omega=t^((sum c+sum r)/2)Omega_new and order is 3/2 at each of six points.

### (ii) z=0 (two points of order three)

Let h be a uniformizer. Then z has order3, v_i order−1, x_i=1+nonzero O(h²), and p,r=1+O(h³). All entries of D are units with leading value 1. Relation (2), or p−x_i and r−x_i from §1, shows every two-by-two minor vanishes to EXACT order2: x_i−1's leading coefficient is the nonzero leading term of D0 v_i, of order2. After diagonal row and column normalizations by units, first row and column can be set exactly to 1 and all entries differ from 1 by O(h²). Choose one new coordinate proportional to the first last-line expression, writing L4=h² L'_4. The coordinate determinant is h², and the other two last lines also acquire h² factors, so divide all three by h² to obtain integral expressions. The limiting first three lines have triple determinant of order2; the last triple has order 6+2−6=2; the three-line determinants involving 2 first+1 last have order 0+2−2=0, and those with 1 first+2 last have order 2+2−4=0. Thus two distinct ordinary triple points and no coincident or quadruple lines; this is again an ADE double plane. Old Omega=h^(2−3)Omega_new, so order −1 at each of two points.

### (iii) z=1 and −1

At z=1 one v_i=3, with A0 and x0 of order2, C0 order2 and C2 order−2, others units. The rows (4,5,6) have valuations [2,0,2;0,−2,0;0,0,0]. Row orders (−2,0,0) and coordinate orders (0,2,0) give [0,0,0;0,0,0;0,2,0] and total shift0; determinant unit. There is one zero entry and no four-line concurrence. All possible vanishing two-by-two minors have even order: p−x0 has order2, every other permutation-product difference is a unit by (2); normalized minors divide these differences by a unit or the entry of order2. At z=−1 one v_i=−3, A_i all units, exactly one C_i vanishes to order2 and only the corresponding r−x_i is zero of order2; no rescaling needed. Again only ordinary triple boundary, all orders even and Hodge order0.

### (iv) z=±3, ±9, and the four quartic roots

At ±3 all x_i=4, only differences from the even product equal to 4 vanish to order1; all entries and det D are units. There are three simultaneous distinct ordinary triple points. At ±9, the z-map ramifies of index2, the one zero difference (from an x_i=100) has order2 in the parameter and the other entries/minors and det D are units. At each quartic root a single f(1)-difference vanishes to order1, the others and det D are units. No four-line incidence occurs with all entries and full determinant units. All these are ADE degenerations with Hodge order0, and at all other parameter values the branch is smooth apart from the prescribed ordinary nodes.

The degree of the parabolic Hodge line on the rational parameter line is therefore

    deg L_{2,0}=6*(3/2)+2*(−1)=7.

Pulling back to (1) gives degree28. The two geometric projective factors parametrize the two ruling lines on the rank-four period quadric (the rank-one matrices in B_C≅M2(C)); the tautological (2,0) line is the tensor of the two weight-one tautological lines. On the canonical level orbifold X6(P2) each weight-one line has rational degree half of the orbifold cotangent degree (square of the standard automorphy factor, up to degree-zero finite characters). Its orbifold cotangent degree is −2+6/2=1, so the weight-one degree is 1/2. The two map degrees d+,d− therefore satisfy

    (d_+ + d_-)/2=28.

The determinant-deck involution b→−b exchanges the two rulings and hence their projection degrees (possible fixed modular coordinate changes do not change degrees). We conclude d+=d−=28. This derivation does not rely on fitted point counts.

## 5. Function form and rigorous finite inverse problem

On the source conic of v89's cubic level map let h=(gamma+sqrt(-3) beta)/alpha. Since (gamma+sqrt(-3)beta)(gamma−sqrt(-3)beta)=−alpha², its cubic map sends the ratio to −h^6. The formula r+r^{-1}=2+27j/4 gives exactly

    j=−4(h³+h^{-3})²/27.

The six order-two elliptic values are h^6=−1. The cyclic deck group acts by h→zeta_3 h. The common removed odd-valuation coset at 3 from the a-cover is the w3 Atkin–Lehner in each projective factor; the lift commutes with the order-three deck action, since at 2 the element is a unit and residue multiplication is commutative. On the canonical conic w3 sends the first coordinate to its negative (Baba–Granath Corollary 3.11), so each of its lifts has form h→−zeta_3^i h, and the order-two lift is h→−h. The a-deck involution on our cover has order2 and induces the nontrivial w3 downstairs; thus after choosing the geometric projection coordinates the induced transformation is h→−h. Define the coordinate of the second projection by the b-deck interchange, so no alignment of arbitrary modular coordinate conventions is presumed. The commuting deck involutions then give

    h_+=a (R(rho)+b S(rho)),   h_-=a (R(rho)−b S(rho)).

These are meromorphic maps on the compact cover; R,S are functions of the parameter line. The function a has pole degree24 (six simple poles of z, each with four lifts). Hence h_+/a has degree at most52, invariant under a-flip, and descends to the curve D:b²=z⁴+54z²−243 (genus11) with degree at most26. On D, symmetric and antisymmetric sums under b-flip have degrees at most52. The function b has pole degree24 there. Division of the antisymmetric difference by b gives degree at most76; these two invariant functions descend to the parameter line, halving degrees. Thus deg R≤26, deg S≤38 (degrees of rational functions = max of reduced numerator and denominator degrees).

To impose a finite condition, let Sigma contain all 24 points over z=infinity and all 8 over z=0 (the covers are unramified there). At other degeneration positions the projective half-spin monodromy is trivial on the cover: at ±1 and ±9 every triple-concurrence parameter has even order, at ±3 each simple triple reflection is killed by the a-ramification of order2, and at the quartic roots the reflection is killed by b-ramification. In the simultaneous simple triple cases the vanishing cycles are disjoint so the local reflections commute. Therefore the finite map h of degree28 to the modular coarse line can have odd ramification index above any elliptic value h^6=-1 only at Sigma (conservative: we allow all 32, even if fewer are needed). In divisor terms require

    div_0(h^6+1) = 2D0 + Σ_{P in Sigma'} P, Sigma' ⊂ Sigma.

Independently, the finite-candidate claim follows by the following deformation count. For a fixed source curve, degree28 maps into P1 have tangent space contained in H^0(h^*T_P1), a line bundle of degree56. Fix a partition of the ramification above each of the six fixed target values and any assignment of the odd-index points in Sigma; allow even-index points to move. Preserving a prescribed moving point of index e forces a tangent section to vanish at least e−1 at that point (derive by expansion h(t+epsilon a) near t=0). At a fixed odd point one imposes at least as many conditions, including preserving its value. The six fibers have total degree 168. Even-index points account for at least (168−32)/2=68 vanishing orders if one counts odd-index contributions appropriately: an odd e=2k+1 contributes e−1=2k≥k, an even e contributes e−1≥e/2. Thus the sum of the required vanishing orders is at least (168-number_of_odd_points)/2≥68. Strict inequality 68>56 forces the infinitesimal deformation to vanish. There are finitely many partitions of 28 and finitely many odd assignments; each stratum of the finite-type degree-28 morphism space is zero-dimensional. Hence finitely many candidates. Imposing the symmetry and R,S degree restrictions only further narrows them.

This provides an actual finite algebraic inverse scheme: on the known function field C(q,a,b), write rational R,S with the degree bounds and impose degree28, the symmetry, and the stated elliptic fiber partitions/fixed odd support using polynomial ideal elimination or Riemann–Roch spaces. The curve and conditions have algebraic coefficients, so isolated solutions can be taken over Qbar. Finally compare a candidate with a normalized period/monodromy or Picard–Fuchs connection to identify the actual maps. The argument proves finiteness, not that this finite algebraic system is small enough to solve quickly, and not that every candidate is the geometric period map.

## 6. Scope and arithmetic inversion

After determining R,S and the arithmetic marking, the target j0,j0^c from v36 become the finite intersection equations

    4(h_+^6+1)² + 27 j0 h_+^6 = 0,
    4(h_-^6+1)² + 27 j0^c h_-^6 = 0.

They must be solved with the geometric cover equations. Arithmetic twists of a,b and the actual two level-cover identifications need separate determination; a geometric hit does not yet imply the correct rational-trace compatible systems, nor field-of-definition or scalar-descending equality. The 59 sieve in v91 excludes the rational residue part but not all other residues.

Sources: [v88](../v88-double-pentagon-QM6-K3/), [v89](../v89-QM6-level2-descent/), [v90](../v90-norm-form-QM6-descent/), [v91](../v91-norm-trace-parameter-family/); LPS [Theorem 3.4](https://arxiv.org/abs/1209.5997), BCGP [§9.4.4](https://arxiv.org/abs/1812.09269), Baba–Granath [Theorem 3.10 and Corollary 3.11](https://doi.org/10.4153/CJM-2008-033-7), Voight [Quaternion Algebras](https://jvoight.github.io/quat-book.pdf) §28. Independent symbolic checks in identities.py; local valuation and norm lattice arguments above are mathematical proofs, not a numerical fit. No external peer review of the new derivation has been obtained.
