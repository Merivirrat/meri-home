# v42 — D68: four genuine level-901 realizations and general local index-form exponent pruning

28 December 2026 (UTC+8). Independently replayed both discovery scans and all exact arithmetic, checked all four 100-entry source rows against the pinned blob. The [general ordinary dyadic proposition and complete-in-principle construction](relative-index-local-lemma.md) are included separately.

Let K=Q(w), w²=-17, fundamental discriminant -68. The rational weight-two genuine Bianchi target is 2.0.68.1-901.1-a of trivial central character and squarefree level N=(-17+6w), ideal HNF [[901,748],[0,1]], consisting of the unique prime above 17 and the prime above 53 with w=47. Source JohnCremona/bianchi-data newforms/newforms.17.1-1000, blob 74dd96c80961726a4a589112d578c7adc641b5d5, lines711–714.

The exact small elliptic curve is

    E: y²+wxy+wy=x³+(2+3w)x²+(-4+2w)x-8+2w.

Its c4=-1767-312w, c6=-76059+12636w and j=(1231792029w+22212465030)/2530909. PARI/GP replay verifies exact level N and all 100 signed target coefficients, using HNF prime order. At split 3, the w=1 chart of the written model is nonminimal; its smooth local minimal coefficient vector is [2,2,1,1,0] with trace -3, while the w=2 chart reduces to [2,2,2,0,2] with trace 0. At the dyadic prime the trace is -1 (ordinary). At split 7 the traces -1 and 2 are ordinary with geometric endomorphism fields Q(sqrt(-3)) and Q(sqrt(-6)), distinct. Hence E and its conjugate cannot be geometrically isogenous. At the first good prime over 3 with trace -3, the Frobenius discriminant -3 is nonsquare modulo 5, giving irreducible mod5 Tate representation and modularity by Caraiani–Newton arXiv:2301.10509v4 Theorem 7.1(1).

## Residual determination

As before, use the rational-trace 2-adic compatible Galois representation of the target with cyclotomic determinant and local-global compatibility ([Berger–Harcos](https://arxiv.org/abs/0707.1338), [Varma](https://arxiv.org/abs/1411.2520)). The only bad places are the squarefree 17/53 levels with trivial central character, so their local automorphic representation is an unramified twist of Steinberg; finite Weil–Deligne inertia is trivial and 2-adic inertia unipotent. Residual inertia there has order at most two. In dimension two with rational traces, nonzero odd residual traces come from either residual C3 or S3 (division local Schur algebra or reducible pair of characters can only supply C3 or trivial, as discussed in D260). A cyclic residual C3 would be unramified at bad 17,53, and at dyadic 2 since its residue field is F2; wild inertia at 2 cannot contribute order3 and abelian tame inertia order divides q-1=1. Certified Cl(K)=C4 rules it out. The odd-trace rows therefore force absolutely irreducible S3 over F2.

S_K consists of the three primes over 2,17 and the bad prime over 53. Certified S-class group C2 and ordinary units give K(S,2) of dimension five. Basis (-1,2,w,w+6,1+w) verified by support and independence; 1+w has ideal P2*P3² giving the extra 2-torsion S-class. Exact normalized Legendre bits on odd trace rows have rank4, with unique nontrivial annihilator (1,1,1,1,0), so residual sign delta=-2w(w+6)=34-12w. The quartic M=K(sqrt(delta)) has absolute polynomial x^4-68x²+3604, discriminant 66659584 and certified class group C24×C2². Its unique dyadic prime has (e,f)=(4,1). The cubic normal extension over M is unramified at every prime (at 17 and 53 order-two residual inertia is killed by sign; at 2 the residue field F2 excludes tame cubic, and wild is 2-primary). The class group's cubic quotient is uniquely C3. Exact bnrclassfield and degree-six subfield extraction produce

    f=x³-(w+1)x²+(1-w)x-2w-20,
    P=x⁶-2x⁵+20x⁴-8x³+126x²+28x+468.

P is irreducible and f*f^sigma=P; disc(f)=4delta. In C=Q(alpha) with P(alpha)=0, w=(alpha³-alpha²+alpha-20)/(alpha²+alpha+2). Its class group C4 and discriminant -4532851712 are certified. The maximal-order prime decomposition in C reproduces all 97 good non-dyadic parity rows exactly. The construction below shows E has this cubic 2-division field, since rational Tschirnhaus transformation, quadratic twisting, and Weierstrass scale preserve the splitting field. Thus both residual S3 systems agree.

## Construction and the ordinary dyadic affine exponent

Take beta=u alpha+v alpha² and gamma=u+v(Tr(alpha)-alpha). The index form factorization gives disc(beta)=disc(f) Norm(gamma)². Here disc(f) has no extraneous prime outside S_K; C has six primes S_C above S_K, certified S-class group C2, and two independent ordinary units. The base-field S-unit embedding has valuation-normalized coordinates recorded in replay, exactly reducing the relative free exponents to five generators fu1,fu2,s2,s4,s6. The initial [-8,8]^5 search checked 1,419,857 tuples, four modular survivors and three exact subspace hits; none matched the target. The stronger dyadic local restriction was then used.

The general proposition is stated and proved in [relative-index-local-lemma.md](relative-index-local-lemma.md), separately from D68. In a minimal good ordinary dyadic Weierstrass equation, b2 is a unit. The monic completed-square 2-division cubic has one root of valuation -2e, the other two integral, and the latter pair difference valuation 2e (where e=v(2)), by Newton polygon and discriminant Delta/16. Consequently local 2-division splitting degree is at most two; impossible local irreducible cubic candidates are discarded at once. Given a residual cubic with local singleton and irreducible quadratic pair, if cross and pair differences between alpha roots have valuations kappa and lambda, and relative pair ramification index d, then the scaling-invariant relation on gamma is

    v_pair(gamma)-d*v_single(gamma)=d*(lambda-kappa-4e).

Here normalized base e=2. The ascending coefficient valuations of f at the dyadic prime are [2,1,1,0]. Its Newton polygon gives a singleton valuation 1 and pair valuations 1/2, so kappa=1/2. Disc(f) valuation6 gives lambda=2. The pair prime of C has absolute e=4, hence relative d=2; singleton absolute e=2. Therefore invariant v_pair-2v_single is -13. The C S-unit valuation matrix has first two rows [2,1,0,0,0,0] and [0,1,0,0,0,0]. Base unit 2 has coordinates s1=1,s2=2, exactly preserving this invariant. Eliminating s1 using this base scaling leaves the exponent of s2 forced to +13. That is an exact necessary equation, not a heuristic restriction.

With s2 exponent fixed at13, search only fu1,fu2,s4,s6 in [-16,16]^4. The modular sieve d68-index-dyadic-sieve.gp checks 1,185,921 tuples, three modular survivors and one exact subspace hit, exponents [2,-3,0,-2]. The corresponding gamma is

    s2^13 * fu1^2 * fu2^(-3) * s6^(-2)
     =(-1064+248w+(-224-104w)alpha)/53.

Multiplication by 53/8 gives beta=(60-10w)alpha+(28+13w)alpha². Its monic cubic coefficients are A2=1158+72w, A4=413348+57390w, A6=43784780+11154416w. Enlarging the twist support to include the other prime over 53 (initial cubic model has an extra additive place there) gives a 64-squareclass search. Unique exact signed target/conductor match is d=23+5w, followed by Weierstrass scale u0=(46+10w)/3 to produce c4,c6 of E. Replay verifies this exactly.

All computed gamma valuations at the two dyadic primes are also shown exactly: the S-unit hit is [13,13], clearing coefficients by53/8 gives [1,7], twisting by d gives [3,8], and scaling x by u0² gives [-9,2], precisely the minimal normalized [d*(-2e-kappa), 2e-lambda]. Every row has invariant -13. This is an independent arithmetic check of the local exponent logic.

Our effective-search framework is related to the earlier Koutsianas prescribed-good-reduction S-unit algorithm (arXiv:1511.05108, Exp Math 2019, DOI 10.1080/10586458.2017.1325791), §4.3 and Props4.1–4.2, and classical index-form algorithms including Wildanger, JNT 82 (2000), 188–224. We claim a targeted optimization from automorphic ordinary information, not the first effective Shafarevich method or novelty of the elementary local lemma. See the separate general note for a complete-in-principle formulation; these reported searches are bounded.

## Full Faltings–Serre exact comparison

The S4 discrepancy lemma in [v39 D260](../v39-D260-genuine-elliptic-inverse/) applies. At the minimal nonzero 2-adic trace discrepancy, congruent representations with absolutely irreducible S3 reduction give a cocycle into M2^0(F2)=F2 I ⊕ W; W is irreducible dimension two. A scalar-only discrepancy is trivial or residual sign by the rank-four odd-trace rows, both invisible in trace. If W-image is nonzero, it gives S4 containing residual splitting field, and a norm-square nontrivial class in C(S_C,2). At a relative-degree-two prime of C, nonsquare symbol means 4-cycle discrepancy Frobenius, which forces nonzero trace discrepancy. This is proved explicitly by block-swap transfer and the affine W⋊S3 computation in the earlier note, not presumed from finite equality.

The six-prime S_C-class group is certified C2. A basis of C(S_C,2) consists of fu1,fu2,-1,s1,...,s6,g2, where g2 generates Q²*S1 for a generator Q of S-class. Their norms to K equal

    -1,1,-1,2,-2,w,w,w+6,-w-6,-7w-297.

Exact squareclass computations show norm-kernel dimension5 with basis (fu2,-fu1,fu1*s1*s2,s3*s4,fu1*s5*s6). The following five relative-degree-two good places in C yield independent quadratic rows:

    p7 w=2:   01101
    p11 w=4:  00101
    p13 w=10: 11001
    p13 w=3:  11110
    p23 w=12: 10101.

All target signed coefficients at the underlying good primes agree exactly with E. Every hypothetical nontrivial norm-square class is therefore detected and would force a 4-cycle and leading trace discrepancy at a checked place. Contradiction rules out the S4 case. Brauer–Nesbitt and Chebotarev now give global equality of semisimple Galois systems and strong multiplicity one gives equality of the Bianchi eigensystems. This establishes the inverse object rigorously, independently of the finite trace matching alone.

## Conjugates and twists

The unique unramified quadratic genus character of K is represented by -1 (discriminant -68=-4*17). E twisted by -1 gives 901.1-b; its conjugate and conjugate twisted by -1 give 901.2-a/b, at conjugate level HNF [[901,153],[0,1]]. All four exact conductors and 100-entry signed trace rows are verified in replay. Twisting preserves residual mod2 and parity, and conjugating transports primes and norm-kernel tests, so all four global identifications follow rigorously.

Reproduce:
    gp -q -f d68-index-sieve.gp
    gp -q -f d68-index-dyadic-sieve.gp
    gp -q -f d68-replay.gp

No claim of proof of the general generalized Eichler–Shimura conjecture or worldwide priority is made.

The pinned [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt), blob a964907680bac2b277128d5a7b50dc37caf551cb, explicitly lists 901.1-a/b and 901.2-a/b as non-twisted-base-change forms with no curve giving the traces. Exact-label and exact j-numerator web searches did not locate prior models, but a comprehensive priority assessment is still required. No general S-unit enumeration novelty is claimed.
