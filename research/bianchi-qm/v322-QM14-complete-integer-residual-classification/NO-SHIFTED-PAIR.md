# No shifted two-subset label at a nonzero rational QM14 parameter

**Theorem.** For every finite nonzero rational x, neither shifted five-letter system at P±T has a K-rational unordered pair of letters, where K=Q(√(−x⁴+13x²−128)). Combined with the two preceding exclusions in SHIFTED-RANK-ZERO.md and NO-SHIFTED-5-LINE.md, each shifted projective image on G_{K(ζ₅)} is exactly A₅. This statement is uniform in K, without integrality or quaternion-splitting assumptions. It does not itself exclude correlation between the two images.

We use the actual five-letter quotient and its two-subset resolvent from UNSHIFTED-EXCEPTION-LOCUS.md. Use the notations w,v, Z, π, E₀, E′ of SHIFTED-RANK-ZERO.md: the optimum degree-five map π:Z→E₀ from a genus-two curve is defined over Q; π* injects and (Jac Z/π*E₀)(Q)=0. For completeness, if the kernel of π* were nontrivial, π would factor through a nontrivial isogeny to E₀ whose degree divides five, leaving an impossible degree-one map from Z to an elliptic curve. E₀:Y²=X³+13X²+128X has E₀(Q)=C₆; its two nonzero 3-torsion points are (4,±28).

## A signed divisor identity over Q

Let B₊,B₋∈E₀(K) be the images of P±T on X/⟨v⟩=E₀. Their difference R=B₊−B₋ is a nonzero rational 3-torsion point, since X→E₀ is a quotient by translation of order two. Under quadratic conjugation B± map to −B∓. The pair on P+T and its conjugate transported to P−T give effective degree-two divisors D_I,D_J on fibers of π at B₊,B₋. Conjugation acts by exchanging these two divisors followed by the hyperelliptic involution ι of Z. Since ι induces minus one on Pic⁰(Z), D=[D_I−D_J]∈Jac(Z)(Q). The quotient E′ has trivial rational group, so D=π*R′ with R′∈E₀(Q) (π* is injective over Qbar). Thus 5R′=π_*D=2R. In C₆ the unique solution is R′=R. Interchange the two marks if necessary so R=(4,28). The two conditions now used are
     
    [D_J−2O_Z]=[D_I−2O_Z]−π*[(4,28)−O_E],   B₋=B₊−(4,28).

These statements are stronger than merely requiring the image of a degree-four correspondence to be zero.

## Explicit calculation of the necessary conditions

In coordinates X=1/z, Y=B/z³ on Z, put H=5(1+36X+1024X²)(1+24X+692X²−5488X³), so Y²=H and O_Z is the unique point at infinity. Write π(X,Y)=(an/ad,Y bn/bd), with

    an=(1+8X)²(1+24X+692X²−5488X³), ad=12500 X⁴,
    bn=(1+8X)(1+22X+394X²−1372X³+10976X⁴), bd=3125000 X⁶.

The script checks the identity defining this map to E₀. The divisor π*O_E is 2P₀+2P₀′+O_Z, with P₀,P₀′ the hyperelliptic pair over X=0: the coordinate an/ad has poles of order four at each P₀ and P₀′ and order two at O_Z, while the x-coordinate on E₀ has pole order two. Hence π*O_E∼5O_Z. For the divisor π*(4,28) take the monic U₅ proportional to an−4ad and V₅=28bd/bn modulo U₅. Its Mumford reduction, representing π*((4,28)−O_E), is

    A=[(X+1/28)², (650/7)X+75/98].

The support point is W=(−1/28,−125/49).

An unordered pair of distinct letters has parameter m in K since the resolvent is rational over Q on its normalized quotient. Let c,d be the numerator and denominator of its previously verified t-map, reproduced in degree24-symbolic.gp. On Z, B₊=(a₀,s₀) with a₀=16c/d and s₀=16 rr·e/d², e²=H₈(m), where
     
    H₈=−5(m−32)(m³−16m²−448m+100352)(m⁴+72m³+5104m²+114688m+802816).

Here rr is given explicitly in the script, which verifies cd(16c²+13cd+8d²)=rr²H₈. The two possible e signs are both allowed. With u=(m−896/m)/2−18 and v=m³/[8(m+32)], the two z-coordinates satisfy z²−uz+v=0. Thus the Mumford pair for D_I−2O_Z is

    U=monic(v X²−uX+1),  V=s₀ bd/bn mod U.

Check U divides H−V². To subtract A, interpolate the unique polynomial P of degree ≤3 congruent to V mod U and to −A_V mod A_U. The X-support of the reduced answer is the monic U₁ proportional to (H−P²)/(U A_U); its Y-coordinate is −P mod U₁. On the other hand the x-coordinate of B₋ is a₁=[(s₀+28)/(a₀−4)]²−13−a₀−4. Both points of D_J must project to B₋. Consequently both coefficients r₀,r₁ in the remainder of an−a₁ad modulo U₁ vanish.

**Specialization guards.** For x∈Q*, F(x)<0, and ξ±=(14x±2y)/(x²+4) have nonzero real and imaginary parts. Hence t±=−ξ±²/16 are finite and nonrational. They cannot be the roots of 16t²+13t+8 because those generate Q(√−7), whereas 7 is inert in K. In particular the five-letter fibers are unramified, s₊s₋≠0, m∉{0,−32,∞}, and rr≠0 by its identity. The resolvent coordinate m is indeed regular for a K-rational pair here: in the quadratic-factor equations of v315 the potential recovery denominator u²+22u+296 has discriminant −700, whose roots generate Q(√−7), excluded by the same local argument. The coefficient 2u+40 could vanish only at u=−20; the constant-remainder equation would then give rational v, and the linear remainder would force rational t (impossible). Hence the rational recovery from the quadratic formula, and the formulas for m,u,v, are valid. The pair has two distinct finite nonzero z-roots: z=0,∞ map to t=∞. Roots of bn on this chart map to s=0; z=−28 maps to t=2. Thus V and the interpolation with A_U are defined, and a₀≠4. Each D_J consists of two finite points with distinct X-coordinates and is already reduced relative to O_Z. In particular its degree cannot drop to one in a legitimate specialization; if the cubic interpolant lost its leading coefficient then H−P² would have degree five and the reduced answer would have degree one. So reducing to a monic quadratic U₁ and taking its remainder introduces no missed genuine solutions.

For each r=p(m)+q(m)e form b=lcm(den(p),den(q)) and take the polynomial norm N=(bp)²−H₈(bq)² **before cancellation**. This prevents an inadmissible loss if the conjugate coefficient has a pole above the same m. At a legitimate solution both cleared coefficients vanish in the chosen branch, so both polynomial norms vanish. The two norm polynomials have gcd with irreducible-factor (degree,multiplicity) data (3,2),(6,1),(10,2),(11,8). Their primitive squarefree gcd G has degree 30. A simple independent certificate avoiding reliance on factorization over Q is

    167 ∤ lc(G),    gcd(G mod 167, m^(167²)−m)=1 in F₁₆₇[m].

Any rational irreducible factor of degree one or two would keep its degree modulo 167 and share a root in F_{167²}. Thus no possible m∈K, completing the proof. This is exact elimination, not a finite height search.

**Reproduction.** From the directory containing bianchi-genus-one-qm14, run PARI/GP with “gp -fq bianchi-genus-one-qm14/degree24-symbolic.gp”; it reads degree24-base.gp and outputs degree24-symbolic.log. All inputs are small rational functions on explicit curves. The companion rank-zero result uses Cremona's complete conductor enumeration, credited there.

**Scope.** For every eligible nonzero integer x, the two now-full projections are independent by SHIFTED-GRAPH-PELL.md. Away from 0,±4 the unshifted projection is full by UNSHIFTED-EXCEPTION-LOCUS.md, and all three are independent: a proper subdirect relation for three simple factors would identify the unshifted system with one shift, hence by conjugation with the other, contradicting shifted independence. At ±4 the shifted pair is A₅² and the unshifted projection on G_{K(ζ₅)} is C₂. At 0 the unshifted mark has CM and the shifted t=2 has a rational five-letter label. This resolves the integer exception set, not the general Eichler–Shimura conjecture. For arbitrary nonintegral rational x, graph-only correlations are not ruled out by the present theorem. No priority claim.
