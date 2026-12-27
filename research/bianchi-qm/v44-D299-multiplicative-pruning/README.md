# v44 — D299: four genuine squarefree-level realizations and multiplicative local pruning

28 December 2026 (UTC+8). Independently replayed discovery and proof scripts, including predicted local discriminants and source-data arrays. This extends the general local index-form constraints to multiplicative reduction in both odd and dyadic residue characteristic.

K=Q(a), a²-a+75=0, discriminant -299. Target 2.0.299.1-92.1-a has rational Hecke values and trivial central character at level N=(22+2a,-24+2a), HNF [[46,22],[0,2]], the inert prime above 2 times the ramified prime above 23, each exponent one. Source JohnCremona/bianchi-data newforms/newforms.299.1-100, blob 8831e5615aed43a91c87bf3210d997181042e4ab lines17–22. Genuine labels a,b,e,f; c,d are base change and not considered here.

The constructed exact curve is

    y²+(1+a)xy+a y=x³+(36+3a)x²-(187+15a)x+465+a.

Its c4=2997a-1199, c6=3070835-347220a, j=(-77156450a-202530821)/368. PARI/GP verifies exact prescribed conductor and all25 signed target traces, using standard norm then split HNF b order. Both split3 reductions are ordinary with traces -2,+1 and distinct endomorphism fields Q(sqrt(-2)),Q(sqrt(-11)), excluding any geometric isogeny with the conjugate. At p3 trace -2, Frobenius discriminant -8 is nonsquare mod5; Caraiani–Newton arXiv:2301.10509v4 Theorem7.1(1) proves modularity independently. Local minimal reduction independently verifies multiplicative at both bad places with vDelta=4 at inert2 and vDelta=1 at ramified23, precisely the exponents predicted by the index-form search below.

## Residual field and exact parity

For the 2-adic representation of the target use [Berger–Harcos](https://arxiv.org/abs/0707.1338) and [Varma](https://arxiv.org/abs/1411.2520), giving the compatible system with cyclotomic determinant and unramifiedness outside N and 2. At bad odd23, trivial central character and conductor exponent one imply Steinberg up to unramified twist; finite WD inertia is trivial, 2-adic inertia unipotent, and residual inertia has order at most two. We deliberately do not assume a stronger local compatibility assertion about the residual at the bad dyadic place: we allow every possible tame cubic character there when identifying residual fields.

Odd residual trace implies either C3 or S3 residual trace (rational trace with division local Schur algebra, or reducible pair of characters, can only have cyclic C3 or trivial trace in this case). The cyclic C3 alternative is unramified away from2 (bad23 residual inertia order≤2), and tame at2; the ray group modulo (2) is C3. Each prime above3 has nonzero cubic ray character (1 or2). One stored trace there is even, excluding cyclic C3. Thus absolutely irreducible S3 residual representation over F2.

Certified Cl(K)=C8 and S-class group C4 for S={2,23}. Basis K(S,2)=(-1,2,23,-7a-100), with the last generator from the fourth power of the S-class generator multiplied by the prime over23. Odd-trace sign rows have rank3 and unique nontrivial annihilator (1,0,1,1), giving delta=161a+2300. M=K(sqrt(delta)) has reduced quartic x^4+23x²+207, discriminant32899568, class group C24×C2 certified. At2 there is one prime with absolute e=2,f=2, whose tame cubic conductor exponent is at most one. At odd23 sign kills order-two inertia. The ray group for the single dyadic prime has cubic quotient C3². The even trace at p3,a=0 forces the coordinate (0,2) to vanish, so second coefficient zero, and odd trace at p3,a=1 forces first coefficient nonzero. All other parity rows are checked and the sole kernel corresponds to characters (1,0),(2,0). bnrclassfield of this kernel extracts the unique residual cubic

    P=x⁶-2x⁵+14x⁴-6x³+110x²-104x+87,
    f=x³-x²+(7-a)x+a+3.

P irreducible and f*f^sigma=P, disc(f) squareclass delta. In C, a=(alpha³-alpha²+7alpha+3)/(alpha-1). Certified Cl(C)=C8, discriminant -9836970832. Exact maximal-order prime decomposition reproduces all23 good parity rows. (The conjugate cubic fails ten parity rows.)

## Local index-form constraints and the search

See relative-index-local-lemma.md, especially Propositions2–4, for the exact ordinary, good odd, supersingular restricted and multiplicative valuation facts and their relation to earlier literature (Koutsianas, arXiv:1511.05108 / Exp Math 2019; Wildanger JNT82 (2000)). We do not infer the exact minimal discriminant from level data; the following inequalities and parity restrictions lead to a candidate whose predicted exponents are subsequently verified.

For beta=u alpha+v alpha² with trace(alpha)=1, gamma=u+v(1-alpha) and disc(beta)=disc(f)*Norm(gamma)^2. At the good split3 place a=0, the relative extension is singleton plus unramified quadratic; alpha singleton reduces to0, pair to2 (cross differences 0 valuation). Disc(f) exponent10 forces pair difference valuation5. Good odd minimal completed-square cubic has unit discriminant, all root differences units; thus gamma valuations at the singleton and pair are -5 and 0 modulo base scaling. This fixes the extraneous index allocation exactly.

Choose J=(3,a) extended to C and a base generator bg of D1^(-5)*J*S3 (D1 is the singleton prime over3, S3 the relative ramified pair prime over23); the certified class group calculation gives principal ideal. This is one viable base coset, and our bounded discovery search does not assert full coverage of every possible coset. S_C consists of the two primes above2 and the two above23; S-class group C4. S-unit valuation matrix has rows
    [1,0,0,0], [0,1,0,0], [0,0,2,1], [0,0,0,1].
Quotienting by base-field S-unit scalings 2 and23 eliminates s2,s3, leaving fu1,fu2,s1,s4.

At dyadic inert2, e=1 in K. In C the pair has relative e=2, singleton e=1. The alpha root pair has common residue t, singleton distinct residue1; cross differences valuation0. Disc(f) exponent2 gives pair difference valuation1. A multiplicative minimal dyadic curve has b2 unit (c4 unit implies a1 unit), completed-square cubic one root of valuation -2e and two integral; with D=v(Delta)>0 the pair difference valuation 2e+D/2. Therefore index-factor invariant v_pair-2v_single is -6-D. Base coset has no dyadic valuations, and s1 exponent equals the invariant, so it is at most -7. At ramified odd23 the alpha singleton and pair residues are distinct (17 and13); pair difference valuation1/2 by disc exponent1. Relative e=2 for pair. Multiplicative minimal odd-place roots have cross0 and pair difference D/2 (double root and distinct simple root, c4 unit). Thus invariant 1-D. The chosen base generator contributes +1, s4 contributes minus its exponent; s4 exponent is D, positive odd (parity from alpha discriminant squareclass). The conductor tells us the type, not D; we use only these constraints.

The bounded modular sieve d299-index-local-sieve.gp uses fu1,fu2 exponents [-16,16], s1 range -40..-7, s4 positive odd1..31. It checks 592416 tuples modulo1009 and gives one exact subspace hit [8,-5,-10,1]:

    gamma=(2029-79a+(-113+65a)alpha)/2592.

Clearing factor2592 gives beta=(1916-14a)alpha+(113-65a)alpha². Its monic cubic coefficients A2=-10197-927a, A4=40188015-2264787a, A6=1795806558+3933971037a. Enlarging twist S by the good index prime over3 (initial beta model has additive extra reduction) gives squareclass basis [-1,2,a-3,a-12,a]. Unique candidate d=53a-1050 gives exact N and all25 signed traces, and scaling by u0=(4590-72a)/7 yields c4,c6 of E.

The found exponent s1=-10 predicts D_2=4; s4=1 predicts D_23=1. These are independently checked (not assumed from level) by Tate's local algorithm elllocalred, as above. Exact gamma valuations measured in C:
   at2: original S-unit [-10,0], clearing [0,5], final scaled twist [-4,3];
   at3: original [-4,1,0], clearing [0,5,4], final [-5,0,0];
   at23: original [2,1], clearing [2,1], final [0,0].
The dyadic invariant stays -10 and odd23 invariant stays 0, as predicted. The odd3 good index allocation is reproduced precisely in the final model.

## Exact global comparison

The full minimal-discrepancy Faltings–Serre argument from [v39 D260](../v39-D260-genuine-elliptic-inverse/) applies to the unique common absolutely irreducible residual S3 representation. Scalar discrepancy gives a quadratic char in K(S,2) constrained by odd rows to trivial or residual sign, invisible in trace. An S4 discrepancy gives a nontrivial norm-square class in C(S_C,2), and nonsquare at relative-degree-two place forces Frobenius 4-cycle and nonzero leading trace discrepancy (the explicit W⊕scalars module/transfer proof was given in D260).

C S-class group C4; basis of C(S_C,2) is fu1,fu2,-1,s1,s2,s3,s4,g4, where g4 generates Q^4*S3 for a generator Q of S-class. Norms to K are
    -1,1,-1,2,-2,-23,-23,8666a-5575.
The norm-square kernel has dimension4 with basis (fu2,-fu1,fu1*s1*s2,s3*s4). Four independent relative-degree-two residue symbol rows are:
    p3 a=0:  0001
    p5 a=0:  1101
    p13 a=7: 0101
    p19 a=15:0110.
The exact signed Frobenius traces at these good K places agree. Hence every nontrivial norm-square class would produce a detected discrepancy, impossible. Both scalar and S4 cases excluded, the semisimple 2-adic Galois systems agree globally via Brauer–Nesbitt and Chebotarev; strong multiplicity one identifies the Bianchi form exactly. This is not merely finite trace matching.

Unique unramified genus twist 13 gives 92.1-b; substituting a->1-a gives 92.1-e; conjugate twisted by13 gives 92.1-f. All four conductors N (N stable under conjugation) and all four 25-entry trace rows are independently verified. Same residual uniqueness and discrepancy proof transported through twists/conjugation. We make no assertion here about labels c,d (base change), worldwide priority, or the general conjecture.

Reproduce:
    gp -q -f d299-index-local-sieve.gp
    gp -q -f d299-replay.gp

The pinned [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt), blob a964907680bac2b277128d5a7b50dc37caf551cb, lists a/b/e/f explicitly as non-base-change forms for which no curves gave the traces. D299 is absent from the 61+10 labels in the [December 12 preprint comparison](../priority-audit-v36-v43/). Exact label and j-numerator queries located no previous equations; absolute priority remains unverified. Independent discovery replay checked exactly 592416 tuples and returned one exact hit.
