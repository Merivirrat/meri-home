# Exact mod-25 inverse occurrence via a single degree-five Kummer equation

Let K be imaginary quadratic and let a prescribed paired rank-two mod-25 Galois module R have cyclotomic determinant. Suppose its reduction V=R mod 5 has full projective residual image PGL2(F5), and the prescribed connected full-level-5 twist X has a K-rational noncuspidal point. In the semistable compatible-system setting, the latter is automatic by the companion local symplectic theorem and genus-zero Hasse principle. We do not assume the mod-25 twist has a point.

**Main result:** after selecting any level-5 reference point, exact genuine full linear **paired** mod-25 realization can be reduced to a single degree-five Kummer test in a field of degree twelve over K, with the parameter required to lie in K. The test involves the quotient of two explicit homogeneous quintics and is of genus sixteen over that field. Alternatively a split character gives a genus-twelve test over a field of degree sixty, or three genus-twelve tests over the full residual splitting field. This is a constructive inverse reduction, not a general rational-point algorithm for the resulting curves and not a proof of mod-25 or actual compatible-system occurrence.

For classical modular twist constructions and the explicit principal-level-5 cusp coordinate see [Fernández–Lario, On elliptic Galois representations and genus-zero modular units, JTNB 19 (2007), Proposition 4.1](https://www.numdam.org/item/JTNB_2007__19_1_141_0.pdf). For congruence curves at other composite or prime-power levels see e.g. [Fisher, On families of 9-congruent elliptic curves](https://www.impan.pl/shop/en/publication/transaction/download/product/91171). Kummer descent of modular twists is a classical framework; no worldwide priority claim for this particular finite reduction is made.

## 1. Reference and relative lift class

Write X=P¹_K with a chosen rational parameter t. Let U be its noncuspidal locus. Select t0 in U(K), corresponding to an actual E0/K with a paired isomorphism V≃E0[5]. Take compatible symplectic bases of the prescribed mod-25 module and E0[25] lifting this identification. Write R(g) and R0(g) for the two action matrices, with their common mod-5 value r(g). Since the determinants agree exactly modulo 25, there is a well-defined trace-zero matrix

    R(g) R0(g)^(-1)=1+5 delta(g) (mod 25),
    delta(g) in M=sl2(F5).

The function delta is a continuous cocycle in Z¹(K,M), with Galois action on M by Ad r. Changing the chosen compatible lift basis changes it by a coboundary.

Since K is imaginary quadratic, K∩Q(mu5)=Q (the unique quadratic subfield of Q(mu5) is real). Thus the residual determinant is onto F5*. Full projective image implies that the linear image is all GL2(F5). Indeed its intersection with SL2 maps onto PSL2 via the commutator subgroup. There can be no section of SL2(F5)→PSL2(F5): the only nontrivial involution in SL2(F5) is the central -I, whereas PSL2(F5) has noncentral involutions. So the intersection contains SL2, and determinant surjectivity gives GL2. Put L=K(V); it has degree 480 and contains mu5.

Over U, consider the relative level-25 cover of the reference E0[25] with prescribed residual identification V. Its fibers are the paired level-25 lifts of the given level-5 frame. It is a finite étale torsor under the finite étale additive group scheme M with conjugation action as above: the kernel of the projective reduction SL2(Z/25)/{±1}→SL2(F5)/{±1} is exactly {1+5X: tr X=0}. The signs have already been removed consistently by fixing the residual frame. Equivalently on the fine elliptic level locus use the actual universal elliptic curve and lift the symplectic frame; there are exactly 125 lifts, acted on freely by precomposition with 1+5X.

For t in U(K), the fiber of this reference cover is a torsor class c_t in H¹(K,M), computed as (R_t R0^(-1)−1)/5 with a symplectic lift of the given level-5 identification to geometric level 25. The reference t0 has trivial fiber class (identity lift). The level-25 target is realized over t if and only if

    c_t = delta in H¹(K,M).

This is the full linear paired criterion, not merely equality of projective traces or splitting fields. A point of its fiber gives the actual paired isomorphism.

## 2. Cusp inertia, intrinsic labels and descent of characters

Over an algebraic closure the X(25)→X(5) cover has degree 125, branched only at the twelve cusps, each ramification degree five. The genus is 476: Riemann–Hurwitz gives 2g−2=−250+12·25·4=950.

Use the intrinsic labels w in (V minus {0})/{±1} for the twelve geometric cusps: w is the preimage by the level frame of the chosen root-of-unity generator of the multiplicative subgroup on a Tate curve. Use the alternating exponent pairing < , > for the chosen primitive fifth root zeta and the usual Tate convention e_n(zeta_n,q^(1/n))=zeta_n. One may fix this convention by choosing the initial frame correspondingly; all the following character and root labels use this same convention.

The positive local inertia generator of the relative cover at the cusp w is

    1+5 N_w,     N_w(x)=<w,x> w.

To check this, in the Tate parameter at a level-5 cusp write q=s^5. The 25th-root parameter q^(1/25) changes by zeta25^5 on a positive loop in s, while the roots-of-unity generator stays fixed. On the basis (zeta25,q^(1/25)) this is the upper root transvection 1+5E12. Change to the frame of the cusp: the first residual vector is w, and the displayed formula follows by symplectic conjugation. The indeterminacy w→−w does not change N_w. The same formula can be seen directly by conjugating a width-five cusp generator in the principal congruence subgroup.

Arithmetic Galois sends the cusp label to

    w ↦ det(r(g))^(-1) r(g) w,   modulo ±.

Indeed Galois transports the level vector and sends the chosen multiplicative generator zeta to zeta^det; to return to zeta one multiplies the resulting vector by det^(-1). This determinant factor is essential when descending branch exponents.

Fix a nonzero v in V. The nilpotent character

    h_v(X)=<v,Xv>        (additive exponent in F5)

defines a homomorphism M→mu5 by X↦zeta^h_v(X). Let H be the subgroup of GL2(F5) stabilizing {v,−v}, and F=L^H. Its degree over K is 12 (the orbit of nonzero vectors modulo ±). For g in H,

    h_v(Ad(g)X)=det(g) h_(g^(-1)v)(X)=det(g) h_v(X),

which is precisely the cyclotomic action on mu5. Thus h_v is a map of G_F-group schemes M→mu5, even though F need not contain mu5.

Push out the relative M-torsor over U_F by h_v. It is a mu5-torsor, whose Kummer exponents at the cusps are

    h_v(N_w)=−<v,w>².

Taking representatives −2,…,2 modulo five, exactly five cusps have exponent +1, five exponent −1, and two exponent zero: the pairing values ±1, ±2 each occur for ten nonzero vectors, hence five labels, while the four vectors on the line v give two labels. The positive and negative sets are separately stable under H, because
     
    <v,det(g)^(-1)g w>=<g^(-1)v,w>=±<v,w>.

They are therefore rational divisors D_+,D_- on P¹_F. Both have degree five. Let f_v(t) be a rational function with exact divisor D_+−D_-. It can be computed as a ratio of homogeneous binary quintics over F from the labeled cusps, using linear factors over L and Galois descent. Constants do not matter after the following normalization.

The generic Kummer class of the pushout torsor is f_v times a constant, up to a fifth power. In fact the difference of its valuation divisors and the divisor of f_v is a multiple of five at every closed point, and Pic(P¹_F)=Z has no five-torsion. Dividing out that principal fifth power leaves a constant. The torsor fiber at t0 is trivial, since the reference frame lifts there. Therefore its exact class is
     
    f_v(t)/f_v(t0) in F(t)^*/F(t)^{*5}.

The functions are units at all noncuspidal points, so this normalized class also describes their fibers, including t=infinity when that point is noncuspidal. The genus of this degree-five cyclic cover over an algebraic closure follows from its ten ramified points: g=2(10−2)=16.

## 3. The single exact arithmetic test over the smaller field

Restrict delta to G_F and apply h_v. This is a well-defined class in H¹(F,mu5)=F^*/F^{*5}, because of the equivariance proved above. Compute a representative D of that class. One can compute it purely by finite Galois and linear algebra operations on the known finite matrices: over F(mu5) the class is a cyclic degree-five character, compute a nonzero eigenvector beta for a generator with additive character 1, and beta^5 gives its Kummer class. To descend back to F, take the norm and then the inverse exponent to [F(mu5):F] modulo five, which exists since this degree divides four. The restriction-corestriction formula on Kummer classes verifies the descent.

**Exact criterion for t in U(K):**

    f_v(t)/f_v(t0) = D z^5  for some z in F^*.              (1)

Necessity follows by applying h_v to c_t=delta. To prove sufficiency, let eta=c_t−delta. Over L the Galois action on M is trivial and eta restricts to a homomorphism G_L→M. Condition (1) makes its composition with h_v zero. Because eta is the restriction of a global cocycle, conjugating its argument by any g over K conjugates its value by Ad r(g) (the inhomogeneous terms cancel on G_L). Thus all conjugate characters h_w for w nonzero vanish on it. They span M^*: for a basis X=[[a,b],[c,−a]], the characters for v=(1,0),(0,1),(1,1) have exponents c,−b,c−b−2a, which are independent. Hence eta restricts to zero in H¹(L,M). The inflation-restriction kernel is H¹(GL2(F5),M), which vanishes:

Let U5 be the upper-unipotent Sylow subgroup of order five. Restriction to U5 is injective by corestriction, since [GL2(F5):U5]=96 is prime to five. For its generator u, Ad(u) is unipotent of length at most three, so the order-five norm operator is (Ad(u)−1)^4=0. Therefore H¹(U5,M)=M/(Ad(u)−1)M is one-dimensional, generated by the lower root F. A diagonal normalizer element diag(a,d) acts on this quotient of cocycles by (d/a)²: its conjugation of the generator contributes d/a, as does its Ad action on the lower root. Taking a/d=2 gives the nontrivial multiplier 4 in F5. The restriction of a global class must be normalizer-invariant, so it is zero. This proves H¹(GL2(F5),M)=0. A separate direct finite linear algebra replay is included in check.py (and also shows the analogous H¹ for SL2 alone has dimension one, so the full residual image matters).

Consequently eta=0 and the chosen point t indeed lifts to a paired target level-25 point over K. This proves the sufficiency of (1). Geometric conditions tested over a larger field have here been promoted to exact global linear realization, not just potential realization.

### Explicit cusp formula and alternative split characters

For example choose v=e1 in a symplectic frame. On canonical X(5) over the cyclotomic field, use Fernández–Lario Proposition 4.1 Hauptmodul s, with simple pole at the cusp infinity and zero at 2/5, satisfying

    j=(s^20+228s^15+494s^10−228s^5+1)^3 /
          (s^5 (s^10−11s^5−1)^5).

The finite cusp values in their table, in terms of zeta, are recorded in check.py. At a rational upper-half-plane cusp a/c the multiplicative-vector label, using analytic basis (1/5,tau/5) and the above frame convention, is (a,−c) modulo ±: under the isomorphism from the curve at gamma tau to that at tau the level basis is precomposed with J gamma^t J, with J the coordinate-swap matrix, whose inverse first column is (a,−c). This sign has no effect on h_e1(N)=−c². Thus the positive five cusp values are the orbit of 1+zeta²+zeta³ under fifth-root scaling; the negative five are the orbit of 1+zeta+zeta^4. Their fifth powers are respectively (11−5sqrt(5))/2 and (11+5sqrt(5))/2. Over L the function can therefore be chosen as

    (s^5−(11−5sqrt(5))/2)/(s^5−(11+5sqrt(5))/2).

Transport to the chosen K-rational parameter t by the labeled projective descent of X; then normalize by the reference value at t0. The stable positive and negative divisors determine this ratio over F up to a scalar, so no unwarranted arithmetic invariance of the canonical coordinate s itself is being assumed.

More generally any nonzero character h on M gives a binary quadratic form w↦h(N_w). If the form is split with two distinct lines of zeros, its nonzero exponents occur at eight cusps; the symmetric representatives have positive degree six and negative degree six, with genus 2(8−2)=12. For a nilpotent form there are ten, as above; for an anisotropic form twelve and genus twenty. Over L one may take the three independent split forms mn, m²−n², m²−4n² as three Kummer tests, each genus twelve. Over smaller fields the cyclotomic character action on h is

    (g·h)(X)=det(g) h(Ad(g^(-1))X).

The orbit sizes of a nonzero nilpotent, split, anisotropic character under this action are respectively 12,60,40 (explicit replay included). A single split character test over its stabilizer field of degree sixty also suffices for t in K: its orbit spans M^*, and the same inflation-restriction argument applies. This trades field size against genus; no universal method computing rational points of these cyclic covers is implied.

## 4. Limits

At every completed local field in the semistable setting the fixed paired level-25 twist is already locally soluble by the exact local orientation theorem (ell=5). Therefore the above criterion need not yield any simple local contradiction in that setting. Its value is a precise smaller-degree equation and a fully specified class-field input for arithmetic descent or rational-point methods. A rational point over F alone with parameter not in K is not the sought solution. Neither the genus-sixteen nor genus-twelve equations have an unconditional general effective rational-point algorithm here. No inference from a finite numerical search, or from local solubility, to global mod-25 occurrence is made.
