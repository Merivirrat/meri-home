# The D10 cubic-ratio obstruction never occurs at an integral parameter

This is the other graph obstruction of v343. With the same notation let P=t²+2t+28, Q=9t²−6t+28, R=3t²+2t−24, F=−2(51t²−2t+26), s²=F. We prove that (R+2s)/(R−2s) is never a cube in Q(s) for t∈Z. In particular the union of the norm and ratio exceptional conditions occurs at integral t exactly for t=0,1; only 0 is eligible for the v316 D10 algebra. This does not prove that every eligible parameter has both full A4 projections, and does not settle nonintegral rational t.

## Restriction to finite Thue equations

F<0, and the ratio is defined since (R+2s)(R−2s)=PQ. At rational p outside {2,3,7,19,31,37} dividing P, the resultants Res(P,Q)=2⁸·7·31 and Res(P,R)=2⁴·19·37 imply p∤Q R. Then F≡R²/4 is a nonzero square mod p, so p splits in Q(s). At one place above it R+2s has valuation v_p(P), R−2s has valuation zero; the roles are reversed at the other. If the ratio is a cube, v_p(P) must be divisible by 3.

In the norm-Euclidean Eisenstein ring Z[w], w=(1+√−3)/2, put α=t−2+6w. Its norm is P, and the conjugates can share prime factors only over 2 and 3, since their difference is 6√−3. Thus the exponents at primes outside the exceptional set are multiples of three. The inert 2 exponent is at most 1 because the w coefficient is 6. At 3, P=(t+1)²+27, so the ramified prime exponent is 0,2,3 according to t+1 (and hence residue 0,2 modulo 3). For each p in {7,31,19,37}, the valuation mechanism above still works unless p divides P and Q or R. From the two resultants and direct residues the only exceptional t modulo p are 0,1,11,10 respectively; evaluate α at these values to identify the unique corresponding prime. We can use the generators π7=3w−1, π31=6w−1, π19=3w−5, π37=3w+4, with norms 7,31,19,37 and reduction w=5,26,8,11 respectively. Thus the necessary factorization is

    α = μ(U+Vw)^3
    μ = w^j 2^k (2w−1)^e π7^a π31^b π19^c π37^d ,
    j∈{0,1,2}, k∈{0,1}, e∈{0,2}, a,b,c,d∈{0,1,2}, U,V∈Z.

This gives 972 choices including redundant ones. If μ=A+Bw, the coefficient of w requires B U³+3(A+B)U²V+3AUV²−B V³=6. The forms.py script uses only necessary finite residue tests on this equality, exhaustively for moduli 4,9,7,13,19,31,37,61,73,109. It leaves precisely 40 choices. The generated forms.gp contains all 40; it can be regenerated locally. The solver handles μ=1,2 by the factorized equation 3μUV(U+V)=6 and directly enumerates |U|,|V|≤2 (any solution has nonzero U,V,U+V). All other forms in the reduced list have irreducible degree-three polynomial, and PARI/GP thueinit(g,1) certifies the complete Thue solution set unconditionally, not under GRH. The solver errors if an unhandled reducible cubic occurs.

All 99 solutions of these 40 forms give exactly 33 candidate integral values of t=2+constant coefficient of μ(U+Vw)^3. Each is tested by exact number-field polynomial factorization: the roots in Q(s) of X³−(R+2s)/(R−2s). Every test is negative. This is an exhaustive reduction, not a height search. Cubicity in Q(s,ζ₃) is equivalent to cubicity in Q(s) because the extension degree divides two. Combining with v346 therefore gives exactly the stated integral exclusion.

Replay: Python 3 forms.py, PARI/GP 2.17 gp -fq -s 500M solve.gp. Source, finite-pruning log, and exact result log included. No worldwide priority claim is made.

Independent alternative check (independent.py): for a putative cube root v in the quadratic field, Norm(v)=1, so its rational trace x has x³−3x=2(R²+4F)/(PQ). For each of the 33 integer candidates the script certifies a prime p at which this rational scalar is p-integral and the cubic has no root in F_p. Any rational solution of the monic equation with p-integral coefficients is p-integral, so this is a direct independent exclusion without number-field root computations.
