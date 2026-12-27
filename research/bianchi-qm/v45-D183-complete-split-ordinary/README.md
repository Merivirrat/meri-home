# v45 — D183 level61.1-a,j,b,i: four genuine realizations via complete-split ordinary local placement search

28 December 2026 (UTC+8). Independent discovery and proof replays passed. All ten source trace rows were verified against the pinned blob, and only the four specified genuine labels are claimed realized.

K=Q(a), a²-a+46=0, discriminant -183. The genuine rational weight-two Bianchi target 2.0.183.1-61.1-a has trivial central character and prime level N=(-1+2a,a-31), HNF [[61,30],[0,1]]. Source JohnCremona/bianchi-data, newforms/newforms.183.1-100, blob 8dc1233924182a35514c085d99fd8fa619f8307f lines43–52. This is a different target from the earlier twisted-base-change QM forms of levels9,16.

The elliptic curve

    E: y²+(1+a)y=x³+(1-a)x²-(16+a)x-4

has c4=48+32a, c6=1144+1080a, j=(-202995a-187978)/3721. PARI/GP verifies exact conductor N and all 100 signed target traces. At split2, a=0 is already minimal with supersingular reduction [0,1,1,0,0], trace -2. At a=1 the displayed equation is nonminimal, local change [u,r,s,t]=[(1-a)/23,-529a,-529a,46a-46] producing ordinary reduction [1,1,1,1,0], trace -1. Thus geometrically E and its conjugate cannot be isogenous. The good prime above3 has trace2 and mod5 Frobenius discriminant -8, nonsquare; Caraiani–Newton arXiv:2301.10509v4 Theorem7.1(1) proves modularity independently.

## Residual field

K class group C8, S_K={both primes2,bad61} gives trivial S-class. K(S,2) basis (-1,a-15,2,a-31). Odd trace Legendre rows rank3 and kernel (1,0,0,1), so the only possible residual sign class is delta=31-a. Rational-trace residual C3 is impossible: squarefree 61 with trivial central character is unramified twist Steinberg, with trivial finite 2-adic WD inertia part and residual inertia of order at most2; abelian C3 unramified there and tame cubic impossible at split dyadic residue F2. K class no3. Thus odd traces force residual absolutely irreducible S3.

M=K(sqrt(31-a)) absolute polynomial x^4-x³+8x²+19x+361, disc2042829, certified Cl=C8. The two dyadic K places split in M with respective residue degrees (1,1) and (2); only degree-two prime of M admits tame cubic character. M/K cyclic cubic over sign field unramified at61 because order-two inertia killed by sign, tame at2. Ray modulus the unique dyadic degree-two prime gives cubic quotient C3, uniquely determining the S3 field. Classfield extraction yields

    P=x⁶-2x⁵+4x⁴-14x³+59x²-108x+76,
    f=x³-x²+(a+1)x-a-5.

P irreducible, f*f^sigma=P, disc(f)=16delta. In C, a=(-alpha³+alpha²-alpha+5)/(alpha-1). Certified Cl(C)=C8, discr−1495350828. All 97 good non-dyadic parity rows match via maximal-order prime decomposition. The exact construction below shows E has this residual field, hence common residual S3.

## Three possible ordinary local placements when residual cubic splits completely

The S-unit index form is gamma=u+v(Tr(alpha)-alpha), for beta=u alpha+v alpha². See [v44 general local-proposition note](../v44-D299-multiplicative-pruning/relative-index-local-lemma.md) for the general valuation propositions and known priority (Koutsianas, Wildanger). At ordinary dyadic K place a=1, C completely splits. The first two local alpha roots reduce to0, third to1. Newton polygon gives the two roots in the first pair valuation1, third unit; cross difference valuation0; pair difference valuation4 because disc f exponent8. Ordinary good minimal beta has unique root val -2 (e=1), other two integral, cross difference -2 and small pair difference +2. Because the local cubic is completely split, any alpha root may correspond to the distinguished negative-valuation beta root. Label primes P1,P2,P3 (P3 singleton residue1 for alpha).
- Distinguished beta at P3: complementary alpha difference for gamma3 is pair val4, other two cross val0; gamma valuations (-2,-2,2-4)=(-2,-2,-2).
- Distinguished beta at P1: gamma1 complementary beta pair diff +2 versus alpha cross diff0; gamma2 beta cross -2 versus alpha cross0; gamma3 beta cross -2 versus alpha pair4. Vector (+2,-2,-6).
- Distinguished beta at P2: symmetric gamma vector (-2,+2,-6).

Up to a common base scaling, normalize valuation at P2 to0. The only three patterns become (0,0,0),(4,0,-4),(-4,0,-8). These are exact necessary cases, not assumed choices. At supersingular dyadic a=0, C has one totally ramified relative-degree-three prime, alpha shifted by1 is Eisenstein with all pair differences valuation2/3 (disc exponent4); good SS e=1 minimal beta all differences -2/3, so gamma normalized val -4 at that prime. At bad61 (odd multiplicative) alpha cross val0, pair diff1/2. With D=v(minimal Delta)>0 odd, local index-form invariant is 1-D.

## Bounded search using these placements

Six S_C primes (four over2, two over61), S-class trivial. Certified relative basis matrices in replay yield valuation rows at P1,P2,P3:
    v1=8e1+7e2+7e3+e4+4e5+4e6, v2=e2, v3=e3
and at61 pair/single with invariant e6 after eliminating e5. Quotient by base S-units to set e2=e5=0, e1=r mod3 (r=0,1,2), leaving e3,e4,e6 and the two unit exponents. All three ordinary normalized valuation patterns impose:
    (e3,e4)=(0,-8r-4e6), (-4,32-8r-4e6), (-8,52-8r-4e6).
At61, e6=1-D≤0 even, since D positive odd. Thus only two unit exponents and e6 vary. The exact bounded modular sieve d183a-index-local-sieve.gp checks two unit exponents in [-16,16], e6=0,-2,...,-32, r=0,1,2 and all three placements. 166617 tuples give three modular survivors and three exact subspace hits. The matching one is placement2, r=1,e3=-4,e4=32,e6=-2 and ordinary unit exponents [15,10], giving gamma=(-7132+478a+(7306+211a)alpha)/976. Clearing factor976 yields beta=(174+689a)alpha+(-7306-211a)alpha² with monic cubic coefficients A2=11932-15934a,A4=-3577369400-65319044a,A6=-17452713239344+5324668835928a. Twist d=a-31 is unique exact conductor and signed100-row match among sixteen squareclasses. Scale u0=16(a+30) gives the c4,c6 of E.

This is not a mere check on invariant valuations. The replay tracks an actual cubic root under the twist and global coordinate changes. The x-coordinate in the small displayed equation is d*beta/u0² + (2+7a/8), an exact root of its completed-square monic 2-division cubic. Under the local **coordinate change** (not a quadratic twist) x_min=(x-r_local)/u_local² at a=1 as given above, its exact valuations at P1,P2,P3 are [-2,0,0], so P1 really is the distinguished negative-valuation root. Before local normalization gamma valuations are [4,0,-4,-4] at four dyadic C primes; subtracting two from the a1 valuations gives [2,-2,-6] as required by placement2, and the SS prime retains −4. The successful e6=-2 predicts D=1-e6=3 at61, independently certified by elllocalred; final gamma at61 [1,0] agrees with the complementary differences. Hence the local constraints predict actual verified multiplicative discriminant and distinguished root placement.

## Full S4 discrepancy comparison

Use the rational-trace compatible system via [Berger–Harcos](https://arxiv.org/abs/0707.1338) and [Varma](https://arxiv.org/abs/1411.2520). The common residual S3 representations are absolutely irreducible; apply the explicit minimal trace discrepancy argument of [v39 D260](../v39-D260-genuine-elliptic-inverse/). The scalar-only discrepancy is trivial or sign by rank3 odd trace rows, hence invisible. The remaining possible S4 field forces a nontrivial norm-square class in C(S_C,2), whose nonsquare at a relative-degree-two prime describes a 4-cycle discrepancy and forces trace difference.

C has S-class trivial and nine squareclass basis elements G=(fu1,fu2,-1,s1,...,s6). Their norms to K are (-1,-1,-1,a-15,a-15,a-15,-2,31-a,a-31). Norm-square kernel dimension5 has basis (fu1fu2,-fu1,s1s2,s1s3,fu1*s5*s6). The five independent relative-degree-two residue rows:
    p3 a=2  :10010
    p7 inert:11111
    p11 a=7 :10000
    p13 a=3 :01000
    p13 a=11:10011
all correspond to checked, exactly matching signed traces. Rank5 detects every nontrivial class, so S4 discrepancy impossible. This proves full Galois system equality and automorphic identification by Brauer–Nesbitt/Chebotarev/strong multiplicity one, not finite agreement alone.

Quadratic genus twist -3 gives label 61.1-j; conjugation gives 61.1-b; conjugate twist -3 gives 61.1-i. All four exact level and signed100-entry comparisons are independently checked, and residue comparison preserved by twisting/conjugating. The other genuine orbit d,e,f,g is not claimed solved here.

Reproduce:
    gp -q -f d183a-index-local-sieve.gp
    gp -q -f d183a-replay.gp

No general conjecture, exhaustive global search, or absolute priority claim is made.

The pinned [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt), blob a964907680bac2b277128d5a7b50dc37caf551cb, lists a/b/i/j expressly among the level-61 missing curves. The [earlier 61+10 comparison](../priority-audit-v36-v43/) includes D183 at levels9/16 but not these level61 forms; no exact-label or j-numerator web query located prior equations. This is not comprehensive priority verification. Independent sieve replay returned 166617 tuples, 3 modular survivors and 3 exact hits including the predicted placement.
