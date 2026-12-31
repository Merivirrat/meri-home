# All rational points on the negative D14 graph quotient

In coordinates of the integral good-at-3 plane quartic F=G(x,y,3z)/27, the complete set is
**C₋(Q) = { A=(1:0:0), B=(0:1:0), P=(0:0:1), Q=(3:3:1) }.**
The conclusion is about the auxiliary curve itself, not just its points for which 1/h−4 is a rational square. No height cutoff and no conjecture on Sha are assumed. The two globally correlated finite nonzero rational parameters remain exactly ±24/5 on the positive branch; the four points here give none on the negative branch.

Our inputs are the certified rank and 2-torsion in GRAPH-NEGATIVE-EXACT-RANK.md; the two independent mod-five rows in GRAPH-NEGATIVE-RANK-TWO.md; and the mod-nine certificate in the negative graph parameter completeness proof, which gives at most the known A and B in their own 3-adic disks and excludes the disk (1:2:1). Of the five F₃-residue disks it remains to treat R=(0:1:1) and P. We recall both arguments, including the independent good-place point counts. Our methods are standard Mordell–Weil sieving and Chabauty for a known rank-two genus-three Jacobian.

## Simultaneous coefficients and the disk at R

Write U=[Z−P] for a hypothetical rational point Z. Let G₁=A−P, G₂=B−P and T the rational order-2 class. By GRAPH-NEGATIVE-TWO-PRIME.md (or the following checks), the index of Γ=⟨G₁,G₂,T⟩ in J(Q) is coprime to 10: at 5 we have the independent two rows, while at 2 the reductions G₁,T are independent modulo 2 in J(F₃), G₂ is zero there, and G₂ has nonzero 2-adic Kummer image. Indeed #J(F₃)=60, G₁ has order 30, G₂=14G₁ there, and the order-two T is not 15G₁.

Consequently write a,b,t (t=0 or 1) for coefficients of U valid on all the 2,5-primary finite reductions below. Explicitly, multiply U by the prime-to-10 index to enter Γ, then multiply the coefficients by a common inverse of that integer modulo a common multiple of 10,80 and 200 supported on 2,5. At 3 project by 3, whose image has exponent 10; at 19 and 31 project by respectively 79 and 161. No index assumption at 3,19,31,79 or 161 enters.

In the R disk [R−P]=8G₁+T over F₃, so t=1 and a+14b≡8 mod 10. At 19 put g=79G₁, k=79G₂; ord(g)=10, 2k=8g and T=5g. Thus 79U is 3g for even b or 9g+k for odd b. None of the 18 points of C(F₁₉) has either image under Z₀↦79[Z₀−P]. This excludes the entire R disk.

## The P disk forces just two disks at a different prime

Suppose now Z reduces to P in characteristic 3. Then t=0 and a+14b≡0 mod 10.

* At 31 put g=161G₁, k=161G₂. The curve has 34 residue points, ord(g)=50, and 2k=38g. If b=2j+1 then a+38j≡6 mod 10; hence 161U lies in the five-element set {k+(6+10s)g : 0≤s<5}. Exact reduction checks show that **none** of the 34 points has any of these five images. Thus b is even.
* At 19 write b=2j. Now a+8j≡0 mod 10, so 79U=(a+8j)g=0. An independent enumeration checks that the zero preimage on C(F₁₉) consists of exactly the reductions of **P and Q**. These two reductions are distinct.

The full orders used in the prime-to-10 projections have an independent elementary verification. Count points over F_{p^r}, r=1,2,3, using all lines through P. The affine cubic on a direction t is 343(t−1)z³+49(t²−3t+2)z²+(t³−19t²+20t−8)z+2t², and the other line has polynomial z+49z²+343z³. Count each distinct root once and add P. The counts are (18,380,6810) at 19 and (34,992,29518) at 31. The genus-three reciprocal Weil polynomial and Newton identities give #J(F₁₉)=6320=79·80 and #J(F₃₁)=32200=161·200, as used above.

## First congruence at 19

We need a uniqueness test only at the two remaining F₁₉ points, not on all residue disks of C. Work in J(Z/19²). Let Hᵢ=6320Gᵢ, which lie in the first formal kernel, and let D_P,D_Q be the Abel displacements of P,Q upon moving their local smooth parameters by 19. Exact arithmetic verifies, for 0≤i,j<19,

    iH₁+jH₂=0     iff (i,j)=(0,0);
    iH₁+jH₂=D_P    never;
    iH₁+jH₂=D_Q    never.

These statements give two independent vectors in the first congruence quotient and show that neither Abel tangent line lies in their plane. To see why this is enough, use the integral formal logarithm on the first kernel at the odd unramified prime 19; at every depth it preserves the first nonzero coefficient. The logarithms of the two rational Hᵢ, divided by 19, are independent modulo 19 and span a saturated rank-two direct summand of the 19-adic tangent lattice. Rational rank is exactly two, so every logarithm of a rational point in the formal kernel belongs to their Q₁₉-span. Consequently its leading nonzero direction belongs to the same reduced plane, even if the rational point is much deeper than level two. An additional rational curve point in either disk would have nonzero leading Abel direction along its disk tangent by the immersion of the canonical curve into its Jacobian, contradicting the two displayed tests. Thus the only rational points in those disks are P and Q themselves. This finishes the determination.

## Reproduction and integrity of the comparisons

Run graph-negative-complete.py with argument 3,19,31,361 for the finite/first-order certificates, and graph-negative-finitecounts.gp for the point counts. The Python verifier is standalone (NumPy only) and includes the same section-space arithmetic over a field/small finite local ring as the earlier Kummer/Chabauty certificates. At the three finite primes the order relations and nonmatches use direct Khuri–Makdisi additions and primitive zero checks. It constructs the rational T using the length-four contact divisor of the rational conic pair, as in GRAPH-NEGATIVE-TWO-PRIME.md.

To accelerate the first-order scan, for a candidate equality of degree-eight divisor classes represented by free six-dimensional section spaces A',B', fix a primitive b in B'. Equality implies existence of a primitive a in A' with aB' contained in bA': it is obtained by the isomorphism given by a rational function multiplying one divisor ideal to the other. The product bA' is a direct summand: six unit pivots are checked. The resulting linear system for a over Z/361 has residual kernel dimension at most one (nonzero map of equal-degree line bundles on the smooth fiber); the script normalizes the sole free coordinate to 1 and checks whether it solves all equations. This requires only necessity to certify each nonmatch; every apparent match is independently checked by a full KM subtraction and primitive zero test. Ordinary linear algebra over a field is not substituted for solving modulo 19².

No new general Jacobian algorithm, general generalized Eichler–Shimura proof or priority claim is made.
