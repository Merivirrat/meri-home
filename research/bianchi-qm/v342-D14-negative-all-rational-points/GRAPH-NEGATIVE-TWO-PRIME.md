# A two-prime exclusion on the negative genus-three curve itself

Keep the notation of GRAPH-NEGATIVE-EXACT-RANK.md. In the smooth small coordinates, the entire residue disk (0:1:1) at 3 contains *no rational point*, even without the condition that ν=1/h−4 be a rational square. This strengthens the independent tame-unit obstruction for *rational x*. It does not eliminate possible additional rational points in the P disk.

Write E=J(Q), Γ=⟨G₁,G₂,T⟩, where T is the nonzero rational two-torsion. The index [E:Γ] is coprime to 10. Indeed the rank and rational torsion have already been proved. At 5 the two rows at 11 and 19 in GRAPH-NEGATIVE-RANK-TWO.md prove independence mod 5. At 3, G₁ has order 30, G₂=14G₁ and T is not 15G₁. As #J(F₃)=60, G₁,T directly generate all of J(F₃); their mod-2 classes are independent, while G₂ maps to zero modulo 2. At 2 the mixed-bitangent image of G₂=b/6 is nonzero by the five independent 2-adic witnesses of the rank proof. Thus G₁,G₂,T are independent modulo 2 over Q.

We compute T as follows. In the small quartic coordinates use the conics

    q₁=686xz+49y²+343yz+2401z²,
    q₂=−42xy−392xz−14y²+98yz.

The conic net relation is q₂²−q₁q₃ = cF for a third rational conic q₃ and nonzero scalar c, with c and its coefficients integral at 3 and 19 and c a unit there (by substituting z↦3z into GRAPH-THETA-MODULES' negative Prym net and dividing both of the first two by 9; the third conic is also divided by 9). Smoothness precludes a common zero of all three conics, so the contact divisor D=(q₁=q₂=0) has 2D=div(q₁) on C. Equivalently this relation follows in characteristic zero, and the script checks the representative is nonzero of order two at both good places. Then T=D−H, H a hyperplane section: the two conics generate the ideal of the complete intersection; H⁰(4H−(D+H)) is represented by z times their six linear multiples. This gives the six-column T space in the verifier. The represented class is nonzero, hence the unique rational T. (One may also use the exact generic conic-rank argument: q₁ is not a square.)

Suppose Z∈C(Q) reduces to R=(0:1:1) at 3. Set U=[Z−P]. The computed identity [R−P]=8G₁+T in J(F₃) gives the following necessary restrictions on common 2,5-primary coefficients of U:

    U = aG₁+bG₂+tT on the 2,5-primary reductions,
    a+14b ≡ 8 (mod 10),       t=1.

For precision, choose n=[E:Γ] coprime to 10, express nU in Γ, and multiply its coefficients by one common inverse of n modulo 80. At 3 first project by [3] so that [3]G₁ has order 10 and [3]T is still an independent order-two element. At 19 apply [79], since the independently counted #J(F₁₉)=6320=79·80. Thus one choice of integer representatives a,b and t∈{0,1} applies to both finite tests; no saturation at 3 or 79 is assumed.

Set g=79G₁, k=79G₂ over F₁₉. The exact group relations are

    ord(g)=10,        2k=8g,        79T=T=5g.

If b=2j, then a+8j≡8 mod10 and 79U=(a+8j+5)g=3g. If b=2j+1, then a+8j≡4 and 79U=9g+k. For all eighteen points Z₀∈C(F₁₉), the exact section-space test checks 79[Z₀−P] is neither of these two classes. This contradiction excludes the entire 3-adic disk.

Replay with **graph-negative-two-prime.py 3** and **graph-negative-two-prime.py 19**. All Jacobian tests use verified section-space arithmetic, not numerical coordinates or fingerprints. The theorem is an elementary Mordell–Weil sieve specialized to this curve, not a new general sieve.
