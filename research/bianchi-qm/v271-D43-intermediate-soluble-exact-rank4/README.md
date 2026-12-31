# v271 — the D43 level-nine intermediate cubic is soluble; exact rank four in the genus-one factor

This follows [v270](../v270-D43-mod9-arithmetic-quotients/README.md). It strengthens the actual inverse problem for 2.0.43.1-256.1-e, not a generic claim that level-nine twists have a rational point. Our K is Q(sqrt(−43)), F=K(θ) is the cusp field of absolute degree 8, and F0 is its reciprocal fixed field of degree 4. The field data and D are the fixed Hecke reconstruction of v268. The genus-ten X remains **unresolved over K**.

## 1. Canonical intermediate genus-one curve

Forget the coordinate of the omitted cusp θ in the degree-27 Kummer cover. Over F let H=F[β], where β satisfies f3(t)=f(t)/(t−θ). The omitted-cusp genus-one quotient from v270 is C:W³=−f3(t)/D(θ). There is an intermediate, degree-nine cover over P¹, equivalently a plane cubic C' in P(H):

    coefficient of β² in [ (U+Vβ+Wβ²)^3 / D(β) ] = 0.

If α=U+Vβ+Wβ² and α³/D(β)=c0+c1β, then t=−c0/c1 and the quotient coordinate on C is −Norm(α)/c1. Indeed Norm D(β)=−1/D(θ). Over the splitting field the cube-root ratios of the three remaining cusp factors give a C3² cover of P¹ ramified at precisely three points, hence genus one. The map C'→C has degree three and is étale. Its geometric kernel is the augmentation line modulo the diagonal in the three-cusp module (F3³ / diagonal), having action by the sign of the cubic permutation times the cyclotomic character. Here disc(f3)=−3 times a square, so that kernel is constant. In particular, after fixing the point P0 of C(F) from v270 as origin, C' is a torsor under the dual of the cyclotomic 3-isogeny E→E', and its fiber over P0 determines a class κ∈H¹(F,Z/3).

## 2. Signed ray-character sieve (independent finite computation)

For every actual F-point on C', its image R in E(F) obeys the dual Kummer class condition. The map C→E' from v270, translated by its value at P0, is φ(R). Let p be a good place of F where the residue size q≡2 mod3, and T'=(0,s) the constant generator on E'. If S is a geometric dual preimage of R, write arithmetic Frobenius πS−S=kT'. Since 3S=φ(R), the characteristic equation gives

    (a_q−2)kT'=[(q+1−a_q)/3]φ(R).

For j=0 here a_q=0, so the signed k is determined by (q+1)/3 times the translated point. At q≡1 mod3, use the conservative necessary conditions: if full E'[3] is rational, membership of the translated point in 3E'(Fq) is equivalent to k=0 (resolve divisibility by x-coordinate division and a square test). Otherwise membership does not pin the signed class, and we retain all compatible possibilities. In particular this routine never uses an unsupported chosen sign in the q≡1 case.

For each split rational prime p of K, require the same projected t∈P¹(F_p) at all places of F above a fixed K-prime, enumerate the possible roots of W³=g(t), and retain only ray characters compatible with the resulting masks. The modulus at primes over 2 has exponent 1 and at primes over 3 exponent 1+floor(3e/2), sufficient to contain all cubic characters by local power lifting; outside these places the isogeny is good, hence unramified. The 7-dimensional ray-character space of size 2187 reduces as follows:

    11 first prime: 2187 -> 486; second: ->108
    23 first prime: 108 ->24; second: ->3
    31 first prime: 3 ->1.

The unique survivor is [1,0,0,0,0,2,2] in the computed ray basis. At the four bad places exact local Tate orthogonality via idelic reciprocity against local φ-Kummer bases gives a kernel of dimension 3, in agreement with the independent Selmer dimension in v270; all its pairings with the survivor vanish. So this survivor is in the true dual Selmer group, not just the ambient ray space. Under the reciprocal involution, the raw ray character is invariant, but the geometric action has the minus sign from the anti-invariance of the normalized generator T'. Hence it is entirely in the one-dimensional anti dual Selmer component.

Restriction from F0 identifies its cyclic cubic field with the pullback of

    M=F0(ξ), ξ³−3ξ−z³−3z²+z+4=0,

where z is the fixed-field generator from v270. This was recovered by the ray class computation and is independently verified algebraically below. The ray coordinates are basis-dependent; the field itself is the intrinsic answer. The finite sieve is not the proof of identification.

## 3. Exact Hilbert 90 / Cardano identification of the original fiber

Work over G=F(ζ3), then in the cyclic cubic extension splitting f3 over G. At the known basepoint P0=(t0,W0) set h=D(β)(t0−β)/W0; its norm is one. If τ generates the cyclic group, Hilbert 90 has the explicit witness η=1+h+hτ(h), so h=η/τ(η) (η is nonzero in this case). Then

    h/τ(h) = Norm(η)/(τ(η))³.

The three geometric choices of the fiber of C'→C over P0 are obtained by extracting a cube root of this ratio, so their splitting field over G is G(cuberoot Norm η). The script fiber-field.gp evaluates all of these identities in the actual number fields and compares with the Cardano radical B of the depressed cubic of §2. Four exact tests of being a cube for (Norm η,B,(Norm η)/B,(Norm η)B) yield **(false,false,true,false)**. Thus the fields agree over G, and hence their cyclic degree-three descents agree over F (G/F has degree two). This proves the correct fiber class up to the harmless choice of generator of the order-three kernel. It does not use finite-prime density or a conjectural Selmer-to-Mordell–Weil implication.

## 4. A rational point realizing the dual class, and rank exactly two

Put ν=−1308z³+6973z²−18391z+16439, so the anti-part is E'_-:y²=x³+ν². Its isogeny target is E''_-:y²=x³−27ν², isomorphic to the anti-part of E. Denote the cubic polynomial of §2 by m. On the plane cubic

    Z³ = c m(X),     c= nfbasis_F0([2645,89,1196,718])/3,

there is the exact point

    X=nfbasis_F0([0,1,0,0]),   Z=nfbasis_F0([−4,0,−1,−1]).

Here nfbasis denotes the fixed PARI integral basis computed from the displayed quartic. The equality is checked exactly and 16disc(c m)/ν² is a sixth power in F0. Standard binary cubic covariants give the map to E''_-: for g=c m, H the Hessian (with the normalization in v270), J=2g'H−3gH', set point coordinates (4H/Z²,−4J/Z³) and divide by the corresponding square/cube powers of the sextic scale. The covariant identity follows immediately on a diagonalized binary cubic and thus holds identically for smooth binary cubics.

The resulting point R has

    x_R=−871z³/12+2193z²/4−6541z/4+8983/4,
    y_R=−180545z³/24+339939z²/8−918995z/8+914333/8.

It has infinite order. Under the constant-kernel isogeny from E'_-, a preimage x-coordinate satisfies

    T³−x_R T²+4ν²=0.

The script anti-point-direct.gp finds **no root in F0**, and all three roots in M. For one such root T, putting β=2ν/T gives the independent exact certificate

    Tr_(M/F0) β=0,  Norm_(M/F0) β=−2ν.

Thus the dual class is nontrivial and cuts out precisely the field M. Replacing R by −R if needed matches either orientation of κ. It follows that C'(F) is nonempty: the actual degree-nine intermediate is soluble, not a Hasse obstruction.

An independent explicit point Q on E'_- is obtained by the dual map from R. Its coordinates are given by anti-rank-two.gp. At the two degree-one places of F0 above 11 the rational 2-division root x=6 yields quadratic Kummer rows respectively [0,1] and [1,0] on the original P_- of v270 and Q, hence they are independent modulo 2, and independent in the free Mordell–Weil group (the torsion has odd order as checked in v270). Combining with the proven rank upper bound two:

    rank E'_-(F0)=2 exactly,
    3 ≤ rank E'(F) ≤ 4.

### The plus-component is also exactly rank two

Two distinct dual Selmer lines in the plus component gave two further binary cubics and explicit F0 points (see plus-rank-two.gp). The script verifies the cubic equations, sextic twists and rational isogeny maps on E'_+ directly, without assuming the ray-class identification. At the same two degree-one places above 11, the respective rational 2-division roots 2 and 10 give quadratic Kummer rows [0,1] and [1,1] for the two resulting points. They are independent modulo 2 and hence in the free group. The plus upper bound is two from v270. We now have the exact ranks

    rank E'_+(F0)=rank E'_-(F0)=2,
    rank E'(F)=rank E(F)=4.

Four explicit independent non-torsion points are available, not necessarily a saturated Mordell–Weil basis. A single-place relative elliptic Chabauty method over K has rank equal to [F:K], so no strict conventional rank inequality is asserted. A simultaneous two-place split-prime restriction may still exploit the joint codimension; actual p-adic differential ranks and residue coverage are required.

No finiteness conjecture for Sha, analytic rank evaluation, or unproved rank-parity statement is needed. The actual anti dual Selmer class is attained, independently of the class-field calculation.

## 5. Limit and next step

Both genus-one stages over the cusp field now have points; this does NOT give an X(9)(K)-point, since that would require the full four-cusp cover and a common parameter descending to K. The precise solvability of the intermediate stops the simplistic isogeny-only obstruction and moves the problem to the compatibility of the genus-one factors and the residual genus-two arithmetic constraint. The next step is to use the intermediate explicit identification with a rank-two anti and rank-two plus Mordell–Weil decomposition, not to continue merely enlarging a height box. Claim is new to this exact project and no absolute priority is asserted.

Reproduction: PARI/GP 2.17.2, run ray-sieve.gp, ray-orthog.gp, anti-dual.gp, fiber-field.gp, anti-point-direct.gp, anti-rank-two.gp and plus-rank-two.gp. All scripts load only the included exact input and earlier ranks. The last four are quick independent exact certificates not dependent on the ray sieve.
