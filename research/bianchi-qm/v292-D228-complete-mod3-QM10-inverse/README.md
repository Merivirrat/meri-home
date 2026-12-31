# Complete rational-point inversion of one D228 QM10 projective level-three fiber

**Theorem (fixed curve, no height bound).** Put K=Q(a), a²=−57, F=Q(s), s²=−3, L=K(s), ζ=(s−1)/2, δ=−8−ζ=(−15−s)/2, q(X)=3X²−2X+3. On the genus-five projective intersection of quadrics associated to the étale algebra K×L in the v290 construction, the square-root equations in the finite chart are

    Z₁²=q(u),               δ Z₂²=−q(ζu),          Z₁∈K, Z₂∈L.

The complete K-point set has u=−3 and (Z₁,Z₂)=(±6,±s(3−4s)/a), independently. The corresponding star parameter 8u³/(1+u³)²=−54/169. This proves exhaustiveness for this presented fiber only; neither all QM families nor generalized Eichler–Shimura follow. This uses classical elliptic-curve Chabauty (cf. [N. Bruin, publications](https://www.cecm.sfu.ca/~nbruin/publications.html)) and a small Mordell–Weil sieve. No first-in-literature claim.

## 1. Why a K-parameter must actually lie in Q

Multiply the three quadrics using N(δ)=57 over F/Q and use a²=−57. One obtains a K-point of H: y²=−27u⁶−46u³−27. Concretely, (a Z₁ N_{L/K}Z₂)²=−27u⁶−46u³−27. Its infinity would require √−27∈K, impossible; the same excludes u=0. For u≠0 put X=u+1/u and Y₊=y(u+1)/u², Y₋=y(u−1)/u². Then

    Y₊²=(X+2)f(X),    Y₋²=(X−2)f(X),    f(X)=−27X³+81X−46.

For r=−2,+2, take the rational branch point X=r as elliptic origin on (X−r)f(X). The other rational branch is e=2/3, with conjugate irrational branches e₂,e₃=(−1±2√6)/3. (They are **real**.) The substitution X'=f(r)/(X−r), Y'=f(r)Y/(X−r)² gives coefficients a₂=−243,a₄=−81rf(r),a₆=−27f(r)². Shift the X' solution 3,75 respectively corresponding to e to zero. The curves become y²=x(x²+A x+B), with (A,B)=(−234,−135),(−18,−3375).

Both these elliptic curves have precisely two Q-points. For the standard rational 2-isogeny descent, the homogeneous spaces are N²=D U⁴+A U²V²+(B/D)V⁴ for signed squarefree divisors D of B. The dual replaces (A,B) by (−2A,A²−4B). Exhausting primitive projective residue pairs mod 2⁸,3⁵,5⁴ gives only {1,−15} and {1,6} for the two images, each attained by the identity and (0,0). The standard rank formula |im α||im α'|=2^(2+rank) gives rank zero. Both groups reduce to order six at 7 (torsion injects for this good p>2). The unique rational root of the 3-division polynomial is −3, resp. −75, with negative RHS −1728, resp. −270000; hence no rational 3-torsion. Details in finite.py.

For σ the nontrivial automorphism of an imaginary quadratic K, each elliptic point R arising above satisfies R+σR=O or T (the rational 2-torsion). Thus σX=X or M_r(X), where M_r is the Möbius involution induced on the quotient by negation by translation by T. On the four 2-torsion branches it exchanges r↔e and e₂↔e₃. The two M_r are distinct (different partners of e) and agree at precisely e₂,e₃, neither in K. Consequently σX=X. Now u is rational or σu=1/u. In the second case with u nonrational and y≠0, Y₊ and Y₋ are both nonzero with squares rational; their ratio (u−1)/(u+1) is purely imaginary. Exactly one Y is rational, so X is a rational 2-torsion branch on the corresponding elliptic quotient, forcing this Y to be zero, a contradiction. If y=0 then X=e (the other f-roots are not in K), giving u=(1±2√−2)/3. This is the genuine sole nonrational possibility over all imaginary quadratics and occurs only for K=Q(√−2). The omitted u=±1 or projective 0,∞ are rational anyway. In particular u∈Q for D228.

## 2. Force the rank-one elliptic branch

Write q(U,V)=3U²−2UV+3V² and Q(X)=q(ζX)q(ζ²X)=9X⁴+6X³−5X²+6X+9. Positivity implies the rational q(u) is a square in Q whenever square in K. In F, the only classes made square in L=F(√−57) are h=1 and h=−57. Thus −q(ζu)/(hδ) must be a square in F for one h. No issue with zero: q(ζu)=0 would imply N q(ζu)=0, but for rational u its two factors can vanish only simultaneously, contrary to their disjoint roots (also direct discriminant check). Similarly q(u)>0.

At the two split primes above 19, ζ=11,7 respectively. At ζ=11, v(δ)=1 as its norm is 57. If h=1, for a primitive projective pair one must have q(11U,V)=0 mod19. The only two classes are u=5,6. At ζ=7 they give −δ q(7u)=8,18, both nonsquares modulo 19. Thus h=−57. Since Q(ζu)=q(u)q(ζ²u) and δδ'=57, we now have a global Y∈F with

    δY²=Q(X),             X=ζu.

Indeed q(ζ²u)=57δ' times a square, and 57δ'/δ=(57/δ)².

## 3. Ranks and a normalized global direction

For H₄=3Q'²−4QQ'' and G=Q H₄'−H₄ Q', covariant coordinates

    I=δ(H₄/(12Q)+59/3),       J=G/(24Y³)

map the quartic to E/F: J²=I(I−27δ)(I−32δ), with dI/(2J)=dX/(δY). These are rational morphisms of smooth projective curves after removing the apparent coordinate poles (a simple root Q=0 maps to O). The identity 3G²=H₄³−42672H₄Q²+3073664Q³ is checked symbolically in finite.py. At u₀=−3, Y₀=3s−9 maps to P=(19s−179,758−356s), an infinite-order point, verified exactly. The genus-one Jacobian is E: the classical binary-quartic invariants I₀=889,J₀=−48026 give y²=x³−27I₀x−27J₀ with roots −177,66,111, then (x+177)/9 and twisting by δ. Only the displayed morphism and exact rank of E are necessary here.

rank-log.gp plus descent.gp shows dim Sel₂(E/F)=3. Details: F has class number 1, the 2-primary virtual S-units are represented by a 6-element independent S-unit squareclass basis for S above 2,3,5,19, containing every colliding-root place. The two coordinates of the Kummer map are x and x−27δ, using the usual derivative values at the three branches. At all odd good places outside S their admissible classes are exactly unramified. For each S-place the program builds the local image from genuine square-RHS abscissae and 2-torsion, stopping only once its dimension reaches the exact theoretical size 2+[F_v:Q₂] at v|2, or 2 at odd v. The squareclass coordinates are valuation and residual character away from 2 and a full-rank matrix of exact Hilbert symbols at 2. The successive remaining dimensions are 9,7,5,4,3. The fully rational 2-torsion and P therefore give rank exactly 1. E(F)_tors is (Z/2)².

Write λ(R) for the coefficient of R relative to P modulo torsion in the rank-one space over Q, so λ(P)=1. It lies in Z₁₃: at one good place over 61 the group has order 52 and [4]P has order 13. Thus P is not 13-divisible even up to torsion, and the index of ZP modulo torsion is prime to 13. In particular at either place over 61, [4]R=(λ(R) mod13)[4]P. Indeed use mR=nP+T with 13∤m; [4] kills T and maps to an exponent-13 group.

## 4. One disk plus one auxiliary residue check

At p=13 the required conditions are q(U,V) square and 57δ q(ζU,V) square at both split embeddings. Enumeration on P¹(F₁₃), including V=0 and allowing zero, gives only u≡−3. Both local quartic Y-values there are nonzero. For u=−3+13w with w∈Z₁₃ choose the analytic square-root branch specializing at w=0 to Y₀ at each embedding. Write R_i(w) for its E-point; the actual two components of a global Y give some independent signs times these points. Let M=48, killing both residue groups (orders 12,16). In the formal group with invariant differential dI/(2J), write L_i=log([M]P_i) and r_i(w)=log([M]R_i(w))/L_i; these equal 1 at zero. A global point forces signed agreement ±r₁=±r₂=λ(R) exactly: multiply by an index to reduce to the identity nP plus torsion, whose logarithm is zero.

With t=−I/J the normalized formal parameter, L_i=t([48]P_i) modulo 13² (standard formal logarithm over Z₁₃; t is divisible by 13). Exact p-adic arithmetic yields:

    s mod169   t([48]P)/13 mod13  ζ mod13  δ mod13  Y₀ mod13  D_i mod13
      45                11           9        9        9        6
     124                 4           3        2       12        8

Here D_i=48·13ζ_i/(δ_i Y₀,i L_i). The invariant differential gives r_i'(w)=D_i·Y₀,i/Y_i(w). In the series for Y₀/Y_i=(Q(ζ_i(−3+13w))/Q(−3ζ_i))^(−1/2), the coefficient of w^k is divisible by 13^k, by the binomial series at a unit. After integration all r_i coefficients of w^n for n≥2 have valuation ≥n−1−v₁₃(n)≥1 and tend to infinity. Thus r₁−r₂=w·(a 13-adic analytic unit) since 6−8≠0 mod13; the equal-sign branch forces w=0. Opposite signs give 2+(6+8)w≡0 mod13, w≡−2, then λ(R)≡±2 mod13.

At 61 the same projective squareclass filters leave u mod61 in {20,26,27,52,54,58}; both copies have #E(F₆₁)=52. For every possible square root in each copy compute the corresponding R and compare [4]R to n[4]P in both simultaneously, n mod13. The complete surviving list is u≡58 and n∈{1,12}, disjoint from ±2. Independent opposite local signs were **allowed** in this finite test, hence no false exclusion from a choice of square root. It follows that u=−3 exactly. Directly, q(−3)=36 and −q(−3ζ)/δ=(3−4s)²/19, yielding the four K-points in the statement.

## Replay

Run from this directory, e.g. with PARI/GP 2.17.2 and Python/SymPy:

    python3 finite.py
    gp -s120M -q -f rank-log.gp

The artifacts are fixed-field certificates, not general-purpose rank solvers or a claim about other levels, fields or twists. They do not require LMFDB, GRH, BSD or a primitive Mordell–Weil generator. The quadrics' identification with the stated projective Hecke fiber uses the separate v290 audit.
