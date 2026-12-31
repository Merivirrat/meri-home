# v256 — Exact good-reduction cusp equation and one-cusp norm-one S-unit reduction

## 1. General algebraic reduction

Let E/K be an elliptic reference curve with irreducible residual cubic and a Weierstrass model good and integral outside a finite set S of places containing all places over 2. A long cubic equation after completing the square is G(X)=X³+bX²+cX+d. At places outside S its discriminant is a unit. For the corresponding short equation θ³+Aθ+B=0 put k=3t in the Chen reference parameter t of v253. Let Δ be the short cubic discriminant −4A³−27B², not the elliptic discriminant 16Δ.

The homogeneous cusp polynomial has affine expression

    P(k)=Norm_(T/K)(k²−2kθ−A−2θ²)
        =k⁶+5Ak⁴+20Bk³−5A²k²−4ABk−A³−8B².

With f(k)=k³+Ak+B, C=(A−k²)²−8Bk, and B4=3AC²+36BfC−16A²f², exact polynomial identities give:

    Disc(P)=2¹⁸(−Δ)^5,
    Res(f,P)=Δ³,
    Res(P,B4)=2²⁴Δ¹⁰,
    disc(cubic of the Chen universal elliptic curve)=Δ·(P(k)/3⁶)^4,
    j(k)=−2⁸ B4³/(Δ P⁴).

Indeed the duplication numerator x(2P_point)=C/(4 f(k)) yields f(x(2P_point))=P(k)²/(64 f(k)³), checked symbolically. Substitute in the discriminant identity and d=81/(4f(k)) from v253. This verifies the displayed identities, including the j formula independently of the large Appendix invariant polynomials.

For the long model use the translated parameter h=k−b/3. If e is a root of G, then θ=e+b/3 and k−θ=h−e. Thus the translated cusp polynomial is

    P_G(h)=Norm((h−e)²−G′(e)).

Both P_G and B4(h+b/3) have integral universal coefficients in b,c,d (cusp-symbolic.py). The two discriminant/resultant identities are translation invariant and give no common zero modulo any place outside S, including residue characteristic 3. For an S-primitive homogeneous pair (u,w), a cusp reduction P_G(u,w)=0 mod v therefore has B4 and Δ nonzero mod v; it causes a pole of j, which no quadratic twist can repair. Conversely a noncusp reduction has integral j. The corresponding Chen curve is level-four congruent to E, or in the other multiplier component to its discriminant twist, which are both good outside S. At an odd place v outside S its 2-adic inertia is finite by potentially good reduction and lies in the torsion-free subgroup 1+4M₂(Z₂) by congruence, hence is trivial. Good reduction follows by Néron–Ogg–Shafarevich. This avoids falsely adding the prime 3 merely because of the short coordinate.

**Exact criterion:** good reduction outside S for the two mod-four reference families is equivalent to the S-unit homogeneous cusp condition, evaluated on a locally primitive pair outside S. If the pair (u,w) has a common ideal I, use (P_G(u,w))/I⁶. This ideal is integral and must have support in S. The assertion is for the given mod-four congruence families; arbitrary quadratic twists introducing additional bad primes are not authorized by the criterion. Conductor exponents at S still need to be checked.

## 2. Complete field-degree reduction for the unbounded problem

Choose one root e of G in its residual cubic T and take s²=G′(e), H=T(s). The field has degree at most 6 over K, and may be proper subfield of the full splitting field of the six cusps. If H/T is quadratic, its involution τ fixes e and sends s to −s. Define

    z=(h−e−s)/(h−e+s),
    c_0=(3e+b−2s)/(3e+b+2s).

An exact identity (verified in the short chart, and translated) is

    (1−z)^6 P_G(e+s(1+z)/(1−z))
       =16s^5(3e+b+2s) z (1−c_0 z⁴).

The two selected cusps become 0,∞ and the other four satisfy a single quartic binomial. This identity is proved symbolically by substituting A=s²−3θ² and B=2θ³−s²θ in the short chart; it is a homogeneous polynomial identity over the generic coefficient field.

At every v outside S, s is a unit, because the monic cubic G is separable mod v. The product (3e+b−2s)(3e+b+2s) is the squared difference of the other two roots of G and is an S-unit. Each factor is integral at these places and hence a unit. The fractional linear transform has determinant 2s, a unit outside S. For a locally primitive homogeneous pair the two selected linear cusp factors are integral; if P_G is a unit both must be units, and thus z is a unit. Conversely if z is a unit, its two coordinates are simultaneously units on a locally primitive chart after the transform. The identity then gives precisely the other unit condition 1−c_0 z⁴. This proves:

    S-good h ∈ P¹(K)  ⇔
      z ∈ O_{H,S}* and 1−c_0 z⁴ ∈ O_{H,S}*,
      N_{H/T}(z)=1 (in the quadratic case),
      h=e+s(1+z)/(1−z) belongs to P¹(K).

For a split chosen cusp pair (H=T) omit the norm-one condition, retaining the exact descent test. The value z=1 gives h=∞ in either case, and is allowed because 1−c_0 is an S-unit. Zero and infinity in the z-coordinate are the two excluded cusps. The other four cusps are precisely the zeros of 1−c_0z⁴.

Hence the unbounded parameter enumeration reduces to the **standard effective two-variable S-unit equation** x+y=1 in this one cusp field (x=c_0z⁴, y=1−x), retaining fourth-power, norm-one and K-descent conditions. Use the effective finiteness and algorithms of Evertse–Győry, [Unit Equations in Diophantine Number Theory](https://www.cambridge.org/core/books/unit-equations-in-diophantine-number-theory/12F79D4D2D65EC5D47A265DCCA82B62F), Ch. 4–5. Thus the parameter enumeration is effective without a general effective Mordell theorem. This is an algorithmic reduction, not a claim to have completed its unbounded computation. Classical effective Shafarevich of elliptic curves and S-unit techniques are prior art; no novelty is claimed for their general existence. The useful specialization is the one-cusp degree reduction and quartic/norm-one structure rather than adjoining the full cusp splitting field.

## 3. D31 control — full primitive t-box and one-cusp rank

For the blind reference of v253, A=22/3−21a, B=(2177a−22513)/108, a²−a+8=0. The polynomial used in the first scan is the cleared integral sextic 1458 Norm(9t²−6tθ−A−2θ²), with coefficient support computed from its resultant. Prime 3 is included in this initial scan to simplify its chosen denominator normalization; the long-model criterion above removes that artificial prime.

For t=(u+va)/w with rational primitive triples, the norm of the common ideal (u+va,w) is gcd(w,u²+uv+8v²), by the gcd of the two-by-two lattice minors. Thus for S={2,3,5,101}, the exact primitive cusp condition is equivalent to the positive integer norm of the cleared sextic divided by that common ideal norm to the sixth power having every prime factor in S.

The full finite box |u|,|v|≤256, 1≤w≤256 contains 56,016,561 primitive triples. The exact GMP scan finds ten finite S-smooth parameters and ∞. The independent implementation direct-power evaluation and nineteen-prime conservative presieve (independent-scan.cpp, followed by exact norm stripping) finds those identical ten parameters, after 42,541,623 triples survive its presieve. Both use signed 128-bit coefficient arithmetic with a verified sufficient bound in the radius256 (indeed radius512) box and arbitrary-precision integer norms. For example, with weighted coefficient size |a|+8|b|, multiplication in Z[a] is submultiplicative, and the homogeneous evaluation is at most Σ_i (|C_i,0|+8|C_i,1|)(9·512)^i 512^(6−i), equal to 26777704247070040093506928640 (95 bits), far below 2^127; intermediate sizes are bounded by the same order. No floating comparisons are used.

All 11 parameter ideals are independently verified in GP. All 22 elliptic models (the two mod-four pairing families at each parameter) have good reduction outside S. Exactly two have conductor norm5050 and all 100 signed Hecke input coefficients; they are precisely the two globally certified isogeny vertices found via the independent mod-eight procedure v253/v255. This is a completed bounded box, not a proof of absence of large t.

For the one-cusp field, the reduced absolute degree-twelve polynomial is

    X¹²+32X¹⁰+435X⁸+3188X⁶+13264X⁴+30300X²+32320.

Its absolute discriminant factors as 2¹²·5³·31⁶·101³. The minimal S={2,5,101}; there are respectively 4,9,5 primes over these rational primes in H and 3,5,3 in T. Both fields are totally imaginary. Hence S-unit ranks are 23 and13. The relative norm map contains squares of base S-units in its image, so its norm-one subgroup has free rank10. The H class group (order6) and genuine S-unit basis are certified unconditionally by PARI bnfcertify and bnfunits; the integer kernel computation includes the torsion parity constraint, not an assumption that the class group is odd. torus.gp reconstructs the embedding K⊂T⊂H and the quadratic involution, computes the complete norm-one generator basis, verifies its generators exactly, and expresses all ten bounded parameters and infinity in that lattice. The two strict target parameters have exact exponent vectors recorded in the derived log.

## 4. Reproduce

First generate the pinned Hecke input locally: GP=gp python fetch-source.py; copy the generated source-traces.gp to rows.gp. No full upstream coefficient row is distributed. Run Python cusp-symbolic.py. Compile smooth.cpp with C++17 and libgmp, run radius256; independently compile independent-scan.cpp with C++17 and libgmpxx/libgmp, run radius256. The scripts derive the exact same candidate list as survivors.gp. Run gp -fq check.gp to verify exact conductor/trace controls, and gp -fq torus.gp to obtain the norm-one basis. The pinned newforms file hash, source label and provenance are the same as v253. Independent whole torus replay and conductor recheck match the original logs.

For the next step we are developing finite-field descent and squareclass constraints on that rank-ten lattice; that effort is separate from this bounded certificate. No universal Eichler–Shimura proof or new strict label is claimed here.
