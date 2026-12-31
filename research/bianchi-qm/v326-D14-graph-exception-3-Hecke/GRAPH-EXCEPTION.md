# A nonintegral rational graph exception and the complete 3-Hecke explanation

**Result.** The two shifted marks for x=±24/5 form a genuine exception to independence of their level-5 projective representations: both projections are full A₅ over K(ζ₅), but their pair image is an automorphism graph, not A₅². Here K=Q(√−29), and this field splits B₁₄ (v₂(x)=3). Stronger, the two star points are interchanged by an actual cyclic Morita 3-isogeny (degree 3² on the surfaces), up to the standard full-marking Atkin–Lehner changes. Therefore this is a twisted classical base-change case, not a new genuinely non-base-change packet. This characteristic-zero conclusion uses the independent Hecke calculation, not equality modulo 5. Among finite nonzero **rational** x these are the only two coordinates connected by the level-3 Hecke correspondence. There could still be other residual graph exceptions not on this correspondence.

Write s=√−29. At x=24/5, y=88s/25, ξ±=(420±44s)/169 and t±=−(7516±2310s)/28561; sign x or choice of y only interchanges the star parameters. The positive comparison equation has the point h=25/676, S=8660/13 with ∂R₊/∂S nonzero (5 modulo 17). Its ν=576/25 is genuinely a rational square; this point lifts through the sign quotient on the unramified locus. This discovery was suggested by the auxiliary height-H≤1000 search with **height of h**, not height of x; the proof is independent of that box. The negative equation similarly has h=−9/28, S=2820, with nonvanishing partial derivative at 17, but ν=−64/9 cannot give rational x. The two identity points at h=0 and 1/4 were already known.

## Independent exact identification of the two five-letter fields

Put M=200000·2310, let f₀(z)=(z+8)²(z³+24z²+692z−5488) and q₀(Z)=13⁵ f₀(Z/13)+200000·7516 Z. With Z=13z the two integral quintics over K are q±=q₀±M sZ. Their product N=q₀²+29M²Z² is irreducible over Q, and in the absolute field defined by N we recover s=−q₀(Z)/(MZ). Over this field q₋ factors in degrees 1 and 4. The unique linear root gives a polynomial W(Z,s) of degree four in Z printed explicitly in graph-exception-field.log. Substitution proves q₋(W)=0, W(W(Z,s),−s)=Z, and the exact field trace of ZW is 13²·8660/13. Thus we have an explicit K-isomorphism identifying the five-letter Galois sets and both normal closures, with involutive descent under conjugation. Full individual image follows independently from the uniform subgroup exclusions. Equivalently the unscaled trace pairing reproduces the simple plane root S; there is no collision or numerical matching involved.

The fixed element Z+W has degree five over Q and its field is isomorphic to the field of X⁵+25X³−30X²−16, with field discriminant 2060450000=2⁴5⁵7²29² and Galois closure S₅. Its compositum with K is the preceding degree-ten field (degrees five and two are coprime). This is a residual quintic-field descent, not a claim of a new number field or a classical elliptic curve.

## Why the relation is present in characteristic zero

[Fang-Ting Tu, Lemma 12(2), Pacific J. Math. 269 (2014)](https://msp.org/pjm/2014/269-2/pjm-v269-n2-p14-s.pdf) gives the actual marked-at-3 covering X₀¹⁴(3)/W₁₄→X₁₄/W₁₄ by

    G(z)=4(1+2z²)(1−5z)²/[9(1+z)⁴],   w₃(z)=−z.

Direct substitution gives G(s/7)=t₊ and G(−s/7)=t₋=σ(t₊). Hence the two stars, regardless of changing a chosen full lift within its W₁₄-orbit, are geometrically isogenous with quaternionic multiplication respected up to the standard marking identifications. At a non-CM point the endomorphism algebra is the quaternion algebra and its center is Q; an inner automorphism of the marking can be corrected by Skolem–Noether, and the compatible Hom space between the conjugates is a line. Its Galois action of finite image gives a sign character. Together with the established modularity of the surface, this puts the pair in the earlier twisted-base-change/building-block criterion. Non-CM follows already from the full residual A₅ image. The two possible residual extension classes modulo 3 at a particular prime do not invalidate an actual 3-isogeny; a degree divisible by 3 can change the integral lattice.

## Complete intersection with this one Hecke correspondence

For a nonzero finite rational x, t± are finite nonrational, excluding z=±1 and ∞. For r=z² the sum and product at the two ends of a 3-edge are

    8(2r+1)(25r³+191r²+71r+1)/[9(r−1)⁴],
    16(25r−1)²(2r+1)²/[81(r−1)⁴].

Equate these to (1−70h+392h²)/2 and (1+28h)²/16 from GRAPH-EQUATIONS.md. After clearing denominators, eliminating r gives, up to a nonzero constant,

    (28h+9)(676h−25)(10816h³−2096h²+108h−1)(21952h³−22736h²+532h+113).

The two cubics are irreducible over Q. At the two rational roots the two equations have precisely the common r=1/7,−29/49, respectively. The first root has ν=−64/9, and the second ν=(24/5)². The exhibited z proves sufficiency in the rational-square case. This proof bounds no isogenies of other degrees.

**Replay.** From the directory containing bianchi-genus-one-qm14, run “gp -fq -s 256M bianchi-genus-one-qm14/graph-hecke3.gp”; it includes graph-exception-field.gp. Separate optional graph-smallpoints.py constructs local masks then factors each surviving degree-60 polynomial over Q exactly. It tests finite h of the specified height only; it makes no all-rational-points assertion. The classical Hecke map and building-block theory are credited above/in companion notes; no priority claim.
