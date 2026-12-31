# Complete D43 QM10 projective mod-three genus-five inversion

Let K=Q(a), a²−a+11=0, s=2a−1 (s²=−43), θ³=2, F=Q(θ) using the real embedding, C=KF, q(X)=3X²−2X+3, q₀=q(−θ), δ=1−3a+4θ²−4θ, and

    b=3/(2(1+θ))+s(1+θ)/(2q₀),               δ=−q₀ b².

**Theorem for this fixed fiber.** The K-points of the smooth genus-five projective inverse curve δZ²=−q(θu) (Z∈C, with standard homogenization) are exactly u=−1, Z=±1/b. The corresponding star parameter 8(2u³)/(1+2u³)² is −16. This is an unconditional fixed-curve calculation, not the general Eichler–Shimura conjecture, an assertion about every lift, or a priority claim. The Hecke-field identification is the separate v290 audit. The proof uses the classical elliptic Chabauty and Mordell–Weil sieve methods.

## 1. Rationality of the parameter

In C the square condition is equivalently q(θu)/q₀ square. Taking relative norm to K gives (108u⁶+92u³+27)/43 square. Since s²=−43, after multiplying by −43 one has y²=−27t⁶−46t³−27 over C for t=θu, with y∈K. The infinity and zero of u would require √−108 or √−27 in K, impossible. Write X=t+1/t and Y=y(t+1)/t². Then

    Y²=(X+2)(−27X³+81X−46).

Use origin the rational branch X=−2; other rational branch X=2/3. In coordinates x=8/(X+2)−3 one obtains E₀:y'²=x(x²−234x−135). Over F this has precisely O,T with T=(0,0). Here is an elementary fixed-field certificate. The two descent images attached to the rational 2-isogeny (curves with coefficients (−234,−135) and (468,55296)) have Selmer dimensions 1,1: exact S-units over the class-number-one cubic, S above 2,3,5, with the real sign imposed on the dual. For every finite place, actual local Kummer points are generated until the two dimensions sum to the full squareclass-space dimension (2+[F_v:Q₂] at 2, else 2); this formula follows from the kernels of the two dual 2-isogenies and [2]. Or use local Tate orthogonality. Each image already contains its nontrivial (0,0) class. Thus rank zero. A degree-one good place over 11 has group order six, bounding all torsion. The only candidate rational x of order three over F is −3 (the cubic factor x³−315x²+675x−2025 has no F-root). Its y'²=−1728 is negative at the real embedding. The exact GP steps are in ranks43.gp/cubic-isogeny.gp.

Complex conjugation σ on K acts trivially on F, hence E₀(F) forces σX=X or σX=M(X), where M(X)=−(33X+68)/(18X+33) is translation by T on the quotient by negation. Indeed the latter sends x→(−135)/x. In the second case put n=uσu>0, v=u+σu∈Q. Since 18XσX+33(X+σX)+68=0, its constant coefficient in the F-basis 1,θ,θ² would be 18(v²/n−2)+68=18v²/n+32>0. (Use 1/θ=θ²/2, 1/θ²=θ/2.) Therefore X is fixed by σ. The two roots t,1/t of T²−XT+1 then give θu=θσu or θ²n=1. The latter is impossible as n∈Q. Thus u∈Q, including any finite branch points in these morphisms. If M has a pole, its image would be infinite whereas σX remains finite; if X=−2 it is already fixed.

For rational u the ratio q(θu)/q₀ belongs to F and is positive at its real embedding. A class of F becoming square in C=F(√−43) is square in F or −43 times a square; positivity excludes the latter. In particular it is a square in F.

## 2. A cubic-field elliptic curve with provable rank two

Set Q(X)=9X⁴+6X³−5X²+6X+9 and Δ=Q(−θ)=43/q₀=−3+12θ−5θ². Since q(X)Q(X)=27X⁶+46X³+27, the norm square condition and the cubic square condition imply there is Y∈F with ΔY²=Q(θu). Here the rational norm (108u⁶+92u³+27)/43 is square in Q: it is positive rational, square in the imaginary quadratic field so necessarily square in Q; also it is the norm of q(θu)/q₀ once this is known square in F.

With H=3Q'²−4QQ'', G=QH'−HQ', the global quartic maps via

    I=Δ(H/(12Q)+59/3),    J=G/(24Y³),   X=θu,
    E: J²=I(I−27Δ)(I−32Δ),          dI/(2J)=dX/(ΔY).

Indeed 3G²=H³−42672HQ²+3073664Q³ by expansion. Zeros Q=0 map to O. Two independent F-points are

    P=(−432θ²+432θ+216, −8856θ²+9288θ+1944),
    R=(−288θ²+588θ−276, −2616θ²−5280θ+11124).

P is the Hessian image of u=−1,Y=1. The split two-torsion descent in mixed-full.gp/ranks43.gp over the certified cubic class-number-one field gives dim Sel₂=4. All roots 0,27Δ,32Δ are distinct outside S above 2,3,5,43. Kummer coordinates are the first two root differences, including derivative values at branch points. At each finite S-place the indicated local square-RHS witnesses span dimension 2+[F_v:Q₂] for dyadic v, else 2; at the one real place the local image has sign x positive and either sign for x−27Δ. The full S-unit squareclass basis is validated by independent quadratic residue rows at good primes. This proves rank ≤2; independence, and also index prime to 7, follow from the 7-adic matrix below. The torsion is (Z/2)². Independence can alternatively be verified from the good-prime mod-2 squareclass matrix in gens43.gp.

## 3. Inert-7 elliptic Chabauty, no sign ambiguity between factors

The prime 7 is inert unramified in F. The good group E(F₃₄₃) has order M=324. The projective q(θU,V)/q₀ squareclass test in F₃₄₃ allows exactly u≡−1,3,5 mod7 and no infinity; every needed square root of Q(θu)/Δ is nonzero there. Use common power basis 1,θ,θ² of O_{F₇} over Z₇ and normalized logarithm L(B)=log([M]B)/7. This is integral on E(F₇) because [M] kills the residue group. Mod7 its coordinates equal (−I([M]B)/J([M]B))/7, by the formal logarithm at a good odd place. The two global columns A=[L(P),L(R)] reduce to

    0   3
    3   0
    1   6

of rank two. This proves independence and 7-saturation in E(F)/torsion: any relation aP+bR=7S+torsion would force a,b divisible by 7. Thus any global point has coordinates λ=(n,m)∈Q²∩Z₇² relative to P,R modulo torsion, and its exact local log is Aλ. No claim of full prime-to-7 saturation is used.

On a disk u=c+7w choose one unramified square-root branch Y(w) (Y=1 at c=−1), and write b_c=L(B_c(0)) modulo 7 for its Hessian point. Its log derivative modulo 7 is d_c=Mθ/(ΔY(0)). The three degree-one rows, in this same power basis, are:

    c      b_c       d_c       (n,m,w) mod7
   −1     0,3,1     5,6,4       1,0,0
    3     4,1,1     0,3,2       3,6,5
    5     1,2,2     0,3,4       4,5,1

Each matrix [A,−d_c] is invertible modulo 7; the last column of results solves Aλ−d_c w=b_c. Reversing the square root negates the two global coordinates, not w. Crucially there is *one* local cubic field, so no independent signs across three embeddings at 7.

For completeness: L(B_c(w))'=Mθ/(ΔY(w)). The binomial expansion of Y(0)/Y(w) has coefficient of w^k in 7^k O because Q(θ(c+7w))/Q(θc) is a unit and has its w^k coefficient in 7^k O. Integral from zero: coefficients of w^j, j≥2, have valuation ≥j−1−v₇(j)≥1, tending to infinity. Let Λ be the determinant with first two columns the exact (integral) log matrix A. Every global B has Λ(L(B))=0; the choice of sign does not affect vanishing. On the c=−1 disk, Λ(b) is exactly zero at w=0, and the linear coefficient is a unit by the invertible 3×3 reduction, so the analytic function is w times a unit on all Z₇. Thus only w=0 is globally possible in this disk. The other disks require λ≡±(3,6), ±(4,5), respectively.

## 4. Remove the other disks by small, independently reproduced congruences

At 499 and 727 the cubic splits completely: θ mod p is 10,97,392 and 9,348,370. All three E groups have the same order 504 at 499, or 756 at 727. Multiplication by 72 or 108 respectively kills the prime-to-7 part and yields an exponent-7 group. A global point thus has projected values (n,m) acting on the projected P,R with the SAME n,m mod7, because P,R span over Z₇. Test *every* (U:V)∈P¹(F_p), including infinity. Impose the original q(θU,V)q₀ square condition in all three components, compute the Hessian and multiply by 72/108 (using O for a quartic branch), and compare x coordinates to the three group combinations. Comparison of x permits either sign in every component, so never rejects by incompatible square-root conventions.

At 499 neither sign of (4,5) occurs; both signs of (3,6) are possible only at u=204. At 727 neither sign of (3,6) occurs. The known ±(1,0) persists at u=−1 at each prime. Hence the two spurious analytic disks are impossible. The single true u, together with the directly checkable δ=−q₀b², gives exactly the two claimed points on the original fiber.

## Replay

    gp -s170M -q -f ranks43.gp
    gp -s170M -q -f jet7.gp
    python3 finite43.py

Tests use exact PARI/GP 2.17.2 and Python integer arithmetic; finite43.py has no external dependency. The logs document the finite computations, rather than an extra precision or bounded-height hypothesis. No BSD, GRH, class-number heuristic, or analytic-rank assertion enters.
