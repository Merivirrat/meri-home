# D10 cubic-norm branch: exact integral parameter classification and exact rank

For rational t the pencil norm is P(t)/Q(t), with P=t²+2t+28 and Q=9t²−6t+28. Both are positive for real t. Writing Z³=P/Q, the quadratic in t has discriminant 4(−243 Z⁶+286 Z³−27). Thus its smooth genus-two curve is C:Y²=−243Z⁶+286Z³−27; at Z=1 the two roots in t are 0,1. For rational Z one never has 9Z³=1; a rational t at infinity would also require 1/9 to be a cube. We prove (i) all finite **integral** t on this branch are 0,1; (ii) rank Jac(C)(Q)=2, so rank-strict classical Chabauty over Q does not apply. This is not a complete enumeration of C(Q).

## Integral parameters: unbounded, not a height search

Use the norm-Euclidean ring of Eisenstein integers Z[w], w=(1+√−3)/2, with w²=w−1. For t integral set α=t−2+6w=t+1+3√−3; then Nα=P(t). If P/Q is a rational cube, its two integer valuations are congruent mod 3 at all primes. The resultant Res(P,Q)=2⁸·7·31. Outside 2,3,7,31 the individual exponents in α are multiples of three: conjugates cannot share a prime outside 2,3 since α−ᾱ=6√−3, and sharing between P and Q is impossible. At the inert prime 2 the w coefficient 6 implies v₂(α)≤1. At the ramified prime 3, Q(t)=1 mod 3, so the unique 3-adic valuation of α is 0 mod 3. At p=7 or 31, if both P,Q vanish then t≡0 mod7, respectively t≡1 mod31 (subtract 9P−Q=8(3t+28)). The minimum valuation is exactly 1, by the resultant/Bézout identity. Hence the valuation of α over that prime is 1 mod 3. Its orientation is fixed, since α mod p is its value at that residue class of t: the correct respective prime generators are v=3w−1=(1+3√−3)/2 of norm 7 and u=6w−1=2+3√−3 of norm 31. If the prime is not shared, the exponent is 0 mod 3. Consequently

    α = μ (U+Vw)³,    μ = w^j · 2^k · v^a · u^b,
    j∈{0,1,2},   k,a,b∈{0,1},   U,V∈Z.

These include all units mod cubes; we need only the implication. Extracting the coefficient of w gives a homogeneous cubic equation F_μ(U,V)=6. For all 22 cubics with nonzero U³ coefficient, integer.gp uses PARI's thueinit(F_μ(x,1),1) and thue(...,6), i.e. unconditional certification, not the default GRH setting. For μ=1,2 the equation is 3μ UV(U+V)=6, solved directly by |U|,|V|≤2. Recover t=2+the constant coefficient. The 24 forms give 24 solutions (including equivalent choices), just eight possible t:

    −154, −28, −10, −1, 0, 1, 8, 2520.

Directly testing P(t)/Q(t) leaves exactly 0,1. Both do occur. Within the v316 B₁₀ field-splitting criterion only t=0 is eligible (at t=1 the rational prime 5 splits). The characterization here is of this norm-cube condition, not all sources of residual correlation.

## Actual Jacobian rank

Put F=Q(h), h³=3. With X=hZ and v=Y/3 the equation is v²=−3(X⁶−(286/81)X³+1). The quotient by (X,v)↦(1/X,−v/X³) has u=X+X⁻¹, w'=v(X−1)/X², so

    w'²=−3(u−2)(u³−3u−286/81).

Set c=124/27, x=c/(u−2), y=c w'/(u−2)². This gives the map to E₀ : y²=x³−27x²−18cx−3c². It extends from a dominant map of proper smooth curves. The induced rational homomorphism Jac(C)→Res_{F/Q} E₀ has finite kernel: on base change the conjugate differentials span the full cotangent space, since du/w' = 3(h_i+h_i²Z)dZ/Y for the distinct cube roots h_i. Thus rank Jac(C)(Q)≤rank E₀(F).

The minimal rational model of E₀ is [1,−1,1,−1649,−25391]; scaling the complete-square equation yields E': y²=g(x)=x³−3x²−26376x−1625008. Its 2-root algebra H/F is cubic and irreducible; deg H=9. Standard elliptic full 2-descent injects E'(F)/2 into the norm-square classes of H*/H*², with local Kummer x−ξ. Outside primes dividing 2 disc(g) these classes are unramified, hence have even valuations. The rank.gp file certifies the class group and the S-class group (S={2,3,7,31}); the S-class group is trivial, so ordinary S-units exhaust the required squareclasses. It constructs 15 independent S-unit classes, checks their independence by finite residue symbols and certifies that the norm-square subspace has dimension 8. At each of the five primes of F above S it computes genuine local points (nfislocalpower at precision certified by PARI) and the images of x−ξ, tracking their full squareclass coordinates via a Hilbert-symbol basis at every place of H over the given prime. The collected Kummer images have the full required dimension (#factors−1, plus [F_v:Q₂] when v|2). The local condition is self-orthogonal for the summed quadratic Hilbert symbols on the norm kernel: this is local Tate duality for 2-descent and the even parity permutation-module realization of the Weil pairing, or equivalently the standard explicit norm-algebra formula. Applying these necessary constraints leaves upper dimensions 6,4,4,3,2. There is no rational 2-torsion over F. The real condition is not needed for this upper bound.

For a lower bound, lower.gp verifies two rational degree-two divisors supported at

    9Z²−3Z+1=0,   Y=(192Z−32)/9;
    19Z²+6Z+7=0,  Y=(1915Z−1607)/361.

Subtract the hyperelliptic fibre above Z=1 from each to obtain classes in Jac(C)(Q); the two points of that fibre have opposite images in E₀, so its pushforward is zero in group law. Check their images at the place over 11 where h≡9. The two rational 2-roots e=3,4 yield characters via evaluation x−e. For the divisor with conjugate Z-values take the norm of c hZ−e(hZ−1)², the numerator of x−e, since the denominator (hZ−1)² is a nonzero square and none of the evaluations vanishes. The binary nonsquare-character matrix (rows e=3,4) is [1,0;1,1]. It is invertible. With E₀(F)[2]=0 this proves two independent global nontorsion images, and hence both ranks are exactly two.

Reproduce using PARI/GP 2.17, e.g. gp -fq -s 500M rank.gp, and similarly lower.gp and integer.gp. None of these computations assumes GRH. Neither a complete list of rational points nor worldwide priority is claimed.
