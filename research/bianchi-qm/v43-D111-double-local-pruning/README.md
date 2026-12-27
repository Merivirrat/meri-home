# v43 — D111: four genuine level-223 inverse realizations and combined local index restrictions

28 December 2026 (UTC+8). Independent discovery and arithmetic replay succeeded; all four pinned public source trace rows match the replay arrays. The [updated general local-proposition note](relative-index-local-lemma.md) extends v42 to good odd places and a restricted supersingular dyadic case.

K=Q(a), a²-a+28=0, discriminant -111. Target 2.0.111.1-223.1-a, rational weight-two Bianchi newform with trivial central character at the prime N=(13+4a,-33+7a), HNF [[223,59],[0,1]]. Source JohnCremona/bianchi-data newforms/newforms.111.1-1000, Git blob 528b37d988d4994209d994e4f9d3667197de88cf, lines223–226. Four label rows of 25 Hecke coefficients are given.

The small exact curve is

    y²+a xy+(1+a)y=x³+(6-4a)x²+(9-3a)x-34-21a.

Its c4=441a-6044, c6=-62073a-193868, j=(-1156559283a+52751873348)/11089567. Exact conductor N and all 25 signed coefficients are verified by PARI/GP. Prime ordering is norm then increasing HNF b for (p,b+a), per bianchi-progs/code/primes.cc Quadprimes_above. At split 2 both displayed reductions are already smooth: a=1 gives [1,0,0,0,1] with trace -1 (ordinary), a=0 gives [0,0,1,1,0] with trace -2 (supersingular). The differing Newton polygons prove geometric nonisogeny with the conjugate, and trace -1 at a=1 gives a mod5 Frobenius discriminant -7, nonsquare, so Caraiani–Newton arXiv:2301.10509v4 Theorem7.1(1) proves modularity.

## Residual field

K has certified class group C8. S_K consists of both dyadic primes and the bad prime above 223; S-class group is trivial. Basis of K(S,2) is (-1,-3a-1,2,-a-59). Odd trace rows show rank3, unique nontrivial annihilator (1,1,0,1), giving sign delta=-(-3a-1)(-a-59)=25-181a.

Use the 2-adic representation attached to the weight-two Bianchi form (cyclotomic determinant and unramified outside the level and 2) by [Berger–Harcos](https://arxiv.org/abs/0707.1338) and [Varma](https://arxiv.org/abs/1411.2520). As in the previous examples, odd traces with rational trace field imply residual C3 or S3. The cyclic C3 alternative is excluded by semistable Steinberg inertia (order≤2 on residual at bad223), split dyadic residue fields F2 (no tame cubic abelian character, wild 2-primary), and certified Cl(K) prime-to-3. Thus absolute residual S3. The sign quadratic field M has reduced polynomial x^4-x³+74x²+199x+973, discriminant10990332 and class C8. The residual normal cubic extension over M is unramified at bad223 since Steinberg residual inertia's order is at most two, killed by sign; at the dyadic primes only the one with residue degree2 admits tame cubic ramification. The dyadic (e,f) data are (2,1),(1,2). Ray modulus the latter prime gives unique cubic quotient C3. Exact bnrclassfield and sextic subfield extraction produce residual cubic

    f=x³-x²+(5-a)x+3a-3,
    P=x⁶-2x⁵+10x⁴-12x³+51x²-180x+252.

P irreducible, f*f^sigma=P and disc(f) has squareclass delta. Embedding a=(alpha³-alpha²+5alpha-3)/(alpha-3) in C=Q(alpha). C class C8, disc -4879707408, certified. Maximal-order prime decomposition reproduces all 23 non-dyadic good parity rows. The local Galois and ray justification is the same as D471: squarefree level with trivial central character forces an unramified twist of Steinberg (nontrivial principal series has even conductor, supercuspidal ≥2), so finite WD inertia is trivial and every 2-adic inertia element unipotent. Mod2 unipotents in GL2(F2) have order≤2; an inertia subgroup cannot contain two distinct transpositions without also containing a 3-cycle.

## Two local search restrictions

See the independent relative-index-local-lemma.md for general propositions, scope, and prior art. For beta=u alpha+v alpha² and gamma=u+v(Tr(alpha)-alpha), disc(beta)=disc(f) Norm(gamma)^2. Here Tr(alpha)=1.

At dyadic ordinary a=1, base normalized e=v(2)=1, f coefficient valuations ascending [2,4,0,0], so alpha has one unit singleton and two pair roots of valuation1. Cross differences kappa=0, pair difference lambda=3 by disc(f) valuation6. Local relative quadratic pair ramification d=2. Ordinary good curve root differences are cross -2e, pair +2e, so normalized index valuation relation
    v_pair(gamma)-d*v_single(gamma)=d*(lambda-kappa-4e)=-2.
The C dyadic primes in order have local relative (e,f)=(3,1) over a=0, (2,1) and (1,1) over a=1. At a=0 the target is supersingular over local e=1; alpha shifted by 1 has coefficient valuations [1,1,1,0] (Eisenstein), roots all val1/3, discriminant valuation2 implies all differences1/3. A good supersingular 2-division cubic in e=1 has all root differences -2/3, so gamma normalized valuation -3 at this relative cubic prime. The supersingular condition is used only at e=1; more generally the straight Newton segment needs v(a1)>=2e/3 or the explicit coefficient inequalities.

At the good odd prime above 3, where alpha has extra index, f mod3=x²(x-1); the local singleton reduces to1 and the irreducible unramified quadratic pair to0. The C prime decomposition is relative degrees1,2 with no relative ramification. Cross alpha differences valuation0, pair difference3 by disc valuation6. Good reduction in odd characteristic forces all minimal beta root differences units, so gamma valuations are exactly -3 at singleton, 0 at pair, modulo common base scaling. This exact allocation is much stronger than only requiring weighted sum -3. It avoids enumerating other extraneous index-prime allocations.

C has five primes S over S_K, S-class trivial, and two ordinary units. The index allocation above 3 is achieved with base generator bg of D_single^(-3)*S1^4 (D_single unique degree-one prime over ram3). The extra S1 factor clears class but lies over the other dyadic place, so at ordinary a=1 base generator has valuations0. In the certified S-unit valuation matrix, at the ordinary pair/single primes the remaining generator s2 after base-field scaling has invariant +1; generator s3 can be eliminated via base unit 2. Hence exponent of s2 must be -2. The S-unit embedding from K also eliminates s4 and restricts s1 exponent modulo3. Only ordinary units fu1,fu2 and s5 exponent remain variable (plus s1 exponent 0,1,2).

The bounded search d111-index-dyadic-sieve.gp checks 3*33³=107,811 exponent tuples with remaining box [-16,16]^3. Exactly one modular survivor and exact subspace hit:

    gamma=bg*s2^(-2)*fu1*fu2*s5^(-2)
         =(-156-42a+(61+25a)alpha)/8028.

Clearing factor8028 gives beta=(-95-17a)alpha+(-61-25a)alpha². Monic cubic coefficients A2=-1854-36a, A4=-299160-23112a, A6=1157554746+80835246a. Quadratic twist search (enlarged S to include conjugate 223 prime, which is extra bad in the initial beta model) gives unique d=142a-1830 among 32 squareclasses with exact N and all25 signed traces. Scale u0=(1686-318a)/5 gives c4,c6 of small E. All this is checked by exact arithmetic in replay.

Exact gamma valuations: at the three dyadic C primes the S-unit hit is [-6,-2,0], clearing coefficients gives [0,2,2], and final twisted scaled model gives [-3,-4,-1]. At ordinary a=1 the relative invariant is always -2; at supersingular a=0 final value -3 agrees with local calculation. At good index3 the corresponding stages are [-3,0], [1,4], [-3,0], reproducing the precise ordinary-good odd-prime allocation. This is an explicit verification of two independent local arithmetic pruning conditions.

The overall approach is related to longstanding S-unit/2-division-field methods for prescribed reduction (Koutsianas arXiv:1511.05108, Exp Math 2019; Wildanger JNT82 (2000) on index/unit forms). The separate general note distinguishes standard prior methods from our specific automorphic-directed local search pruning. These example searches are bounded, not first effective Shafarevich algorithms.

## Exact global comparison

Use the explicit minimal-discrepancy Faltings–Serre lemma from [v39 D260](../v39-D260-genuine-elliptic-inverse/). Absolute residual S3 and determinant equality give a discrepancy cocycle into M2^0(F2)=F2*I ⊕ irreducible two-dimensional W. A scalar-only contribution must be trivial or residual sign by odd-trace kernel, both invisible in trace. Nonzero W discrepancy yields S4 extension unramified outside S_K, containing the normal V4 quotient residual splitting field. Its cubic subfield C then admits quadratic extension with nontrivial norm-square class, whose relative-degree-two nonsquare tests correspond exactly to order-four Frobenius and hence nonzero leading trace discrepancy.

C has five S primes, S-class trivial, two ordinary units; basis of C(S,2) is (fu1,fu2,-1,s1,...,s5), dimension8. Exact norms to K are (1,1,-1,-3a+4,-2,2,11a-20,-11a+20). K(S,2) dimension4 and norm-square kernel basis (fu1,fu2,-s2*s3,-s4*s5). Four independent relative-degree-two symbol rows:
    p3,a=2: 1101
    p5,a=2: 0111
    p7,a=1: 1000
    p29,a=24: 1001.
All underlying good signed trace coefficients agree exactly. Full rank4 implies any nontrivial norm-square class yields order-four discrepancy Frobenius on one checked prime, contradiction. Thus all discrepancies excluded; Brauer–Nesbitt and Chebotarev give global equality of the 2-adic representations and strong multiplicity one the exact named Bianchi eigensystem. This is a rigorous inverse realization, not merely agreement of 25 stored traces.

Quadratic genus twist -3 (unramified over K) gives 223.1-b, and a->1-a gives conjugate level Nbar HNF [[223,163],[0,1]] labels 223.2-a/b with same twist. All four levels and all four signed 25-entry Hecke rows are verified. The residual uniqueness and discrepancy comparison is preserved by twist/conjugation.

Reproduce:
    gp -q -f d111-index-dyadic-sieve.gp
    gp -q -f d111-replay.gp

No proof of the general generalized Eichler–Shimura conjecture or absolute priority is asserted.

The pinned [missing_curves.txt](https://github.com/JohnCremona/bianchi-data/blob/73d00de01edf963b8ed144f0ac8a9f9460155a96/missing_curves.txt), blob a964907680bac2b277128d5a7b50dc37caf551cb, lists all four level-223 labels as no curve having the given traces. Exact label and j-numerator searches found no prior model, not a comprehensive priority assessment. Independent replay checked precisely 107,811 tuples and recovered the single exact hit.
