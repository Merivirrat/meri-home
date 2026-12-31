# A single 7-adic obstruction removes every shifted rational-line case

With the notation of the companion notes, for every x∈Q the two shifted six-line representations have **no Kₓ-rational line at level 5**. Thus the F₂₀ case cannot occur, irrespective of integrality, eligibility or the potentially sparse exceptional locus for other subgroup types. This is a statement about the shifts, not the unshifted mark. The rank-zero map for the six-label sign quotient remains correct but is unnecessary on its rational-square ν=x² locus.

At 7, Kₓ is always the unramified quadratic extension: when x is integral, F(x)≡−(x²+4)² mod 7 is a nonzero nonsquare, and when x is not integral F(x)/x⁴≡−1 mod 7. Write y²=F(x), ν=x², and
 t±=−(49ν+F(x)±14xy)/(4(ν+4)²).
Both star parameters are integral units, congruent to 2≡1/4 modulo 7. For integral x this follows from F≡−(ν+4)² and ν+4 a unit, and for negative v₇(x) by leading terms.

In the coordinate w=1/(1+3Z), a rational line would satisfy
 t=t(w)=−5(100w³−150w²+90w−13)²/(81(25w²−32w+16)).
The homogenized equation at integral t≡2 has leading coefficient −50000, a unit at 7, so there is no root at infinity and w is integral over the local ring. Reduction at 7 gives a nonzero scalar times w³(w−1)³, even over the quadratic residue field. At w=0,1 the denominator is a unit and t′(w)≡0 mod 7 (the fiber there has multiplicity three). A root in the unramified quadratic extension must have w congruent to 0 or 1 modulo its uniformizer 7. Taylor expansion therefore gives
 t≡t(0)=−845/1296 or t≡t(1)=−5 mod 49.
Both are the same **rational** residue 44 modulo 49.

This is impossible in all three valuation regimes. For v₇(x)=0, the anti-invariant part ∓14xy/(4(ν+4)²) is 7 times a unit spanning the nonrational residue line (y/(ν+4)≡±√−1); the rational part cannot cancel it modulo 49. For v₇(x)>0, including x=0 as a limit, the identity
 t±−2=−7(ν²+18ν±2xy)/(4(ν+4)²)
gives t±≡2 mod 49. Finally for v₇(x)<0 the identity
 t±−1/4=−7(5ν−8±xy)/(2(ν+4)²)
gives t±≡1/4≡37 mod 49. Neither 2 nor 37 is 44. The smooth marked points at x=∞ have t=1/4 as well. The t-cover is étale at t=2 and 1/4 in characteristic zero; for finite rational x no shifted star branch collision can furnish an omitted line: ξ± cannot vanish (x² would have to equal −32), and ξ±² giving one of the branch parameters of discriminant −7 would force a w₁₄-fixed translated quadratic point of CM discriminant −56, whose original marked x-coordinate has degree at least four: ξ satisfies ξ⁴−13ξ²+128 irreducible over Q (quadratic subfield Q(√−7), norm of ξ² is 128, not a rational square). Conversely a rational line in the marked degree-six cover in any event maps to a w-point on this compact rational t-cover, so the local argument also gives a necessary condition at collisions.

**Consequence:** among nonzero rational x, the S₄ case is already eliminated by the five-letter rank-zero result, and the rational-line case is now eliminated locally. Only the unordered-pair (S₃×S₂) individual-obstruction case remains, at at most 24 nonzero squared coordinates ν in the degree-24 fiber. This does not eliminate graph-only subdirect cases for arbitrary nonintegral rational x; those are separately ruled out for eligible nonzero integers by the Pell proof.
