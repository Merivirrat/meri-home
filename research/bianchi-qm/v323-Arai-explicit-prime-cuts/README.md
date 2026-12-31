# Explicit quaternion-discriminant candidate cuts in ten fixed quadratic fields

This provides explicit finite **necessary prime sets** for the full QM branch of generalized Eichler–Shimura over ten imaginary quadratic fields of class number greater than one. **Six cuts are unconditional**; four use ERH (of the finite abelian number fields specified below). The computation is an application and sharpening of Arai's classical finite-discriminant theorem, not an assertion that all remaining discriminants actually occur. It can be fed into a source-only inverse QM test or the geometric searches in this repository.

## Results

For each listed fundamental field discriminant d_K, if a non-CM full-K-defined rational quaternion surface exists with quaternion algebra B_D, every prime factor of its squarefree quaternion discriminant D belongs to the set in the row. The discriminant must be a product of a positive even number of distinct primes. Counts are upper bounds on remaining possible discriminants, not existence assertions.

| d_K | necessary prime set | max number of discriminants | status |
|---:|---|---:|---|
| −15 | 3,5,7,11,13 | 15 | unconditional |
| −20 | 2,5,11,13,17,19,31,71 | 127 | ERH conditional |
| −23 | 5,7,11,17,23 | 15 | ERH conditional |
| −24 | 2,3,13,17,19,23,47,71 | 127 | unconditional |
| −31 | 3,11,13,17,23,31 | 31 | ERH conditional |
| −35 | 2,5,7,19,31,107 | 31 | unconditional |
| −39 | 3,7,13,17,19,23 | 31 | unconditional |
| −40 | 2,3,5,17,29,71 | 31 | unconditional |
| −47 | 5,11,23,47 | 7 | ERH conditional |
| −51 | 2,3,7,17,47 | 15 | unconditional |

No comparison of a finite number of Hecke traces is being used to conclude geometric nonoccurrence. The cut is intrinsic to the field and works even before a source eigenpacket is specified.

## 1. The split quaternion case of Arai's isogeny-character argument

Use [Arai, Points on Shimura curves rational over imaginary quadratic fields in the non-split case, arXiv:1411.1162, §§2,6](https://arxiv.org/pdf/1411.1162). Our setting is specifically the case B_D⊗K split, because the full QM object is defined over K. Enlarge any integral quaternion order to a maximal order by K-isogeny as in v321. Then every p|D is nonsplit in K. Ramified primes and p≤7 are already allowed by Arai. For any other p the split-case Proposition 6.1 classifies local canonical isogeny character exponents b = 12,12p,4(p+2),4(2p+1),6(p+1).

Let q be a prime ideal over a split rational prime q0 with nontrivial ideal class. Choose h_q its class order, β a generator of q^(h_q), and form C'_q={γ^(12h_q)+γbar^(12h_q): γ,γbar roots of X²−mX+q0 for m²≤4q0}. These are integers computed via the standard trace recurrence. The three finite sets needed are

    A1' = C'_q − Tr(β^12),
    A2' = C'_q − q0^(4h_q) Tr(β^4),
    A3' = C'_q − 2q0^(6h_q).

Write P(A) for prime divisors of nonzero members. In the b=12 or 12p case Proposition 6.2 forces p into the intersection of P(A1') over all such ideals. In the b=4(p+2) or 4(2p+1) case Proposition 6.3 gives the corresponding P(A2') condition, requiring p≡1 mod3. In the b=6(p+1) case p≡1 mod4; Proposition 6.4 (proof, final displayed Legendre-symbol conclusion before the Nprime condition) gives either the intersection, over class-group generating families S of nonprincipal split ideals, of the primes dividing at least one A3' for a member of S, OR the following stronger property:

    for EVERY rational prime q0<p/4 which is not inert in K,
    the Legendre symbol (q0/p) equals −1.

Notice that the proof gives this also for ramified q0 and for 2 if noninert, whereas the weaker definition Nprime in §2 retains only odd split q0. We use the stronger conclusion, not identify it with the original Nprime.

The class groups of all ten fields are cyclic and verified by bnfinit plus bnfcertify, of orders 2,2,3,2,3,2,4,2,5,2. For the three intersections we take only the split nonprincipal ideals above rational primes ≤149, and in the third case only those whose individual class generates. Finite subsets of the intersections give safe larger sets, not necessarily exact Psp. The program arai.gp computes the initial prime divisor sets by exact integer factorization (prime factors certified), subsequent intersections by direct modular tests, and checks each principal generator β, norm and ideal class order. The logs list the initial witnesses, residue cuts, and finite intersection output. It filters all candidates by the condition that p not split in K. The final small-prime union safely retains some primes that could be ruled out by further intersections.

## 2. An elementary unconditional tail elimination in six fields

Let K=Q(√−d) with d positive squarefree and an **even** number of distinct prime factors. Suppose p is inert in K and falls in the last exceptional Legendre-symbol case, with p≡1 mod4. If p>4 max_{q|d}q, then every q|d is ramified in K and q<p/4. By the displayed conclusion all (q/p)=−1, so

    (−d/p)=(−1/p) ∏_{q|d}(q/p)=1,

contradicting inertness. Thus for this last case the tail is bounded unconditionally by 4 max_{q|d}q. This applies to d_K=−15,−24,−35,−39,−40,−51. It does not require any zero-free region. The finite sieve for these rows is thus proven complete for the last case even without any ERH. Any ramified p was already handled directly.

## 3. ERH-conditioned tail for the other four fields

For the rest, we use ERH only to make the last exceptional Legendre-symbol case effective. Suppose p≡1 mod4 large. Take L=K·Q(√p)·Q(√2), an abelian degree-eight field; 2 ramifies and its discriminant by the conductor–discriminant formula is ≤(8|d_K|p)^4. Under ERH, [Bach–Sorenson, Explicit bounds for primes in residue classes, Theorem 5.1](https://doi.org/10.1090/S0025-5718-96-00763-6) gives an unramified rational prime splitting completely in L of size ≤(4 log|Disc L|+2.5[L:Q]+5)^2. It is odd. Therefore it has

    q0 ≤ (16 log(8|d_K|p)+25)^2 < p/4

for p≥10^6 and |d_K|≤1000: at p=10^6 use log(8·1000·10^6)<23, giving 393²<250000, and the bound divided by p decreases thereafter. Since q0 splits in both K and Q(√p), quadratic reciprocity gives (q0/p)=1, contradiction. It follows that p<10^6 in the exceptional case, assuming ERH. Using √2 in L ensures the small excluded prime 2 is not the purported witness. The ERH input has recently been claimed in formally checked AI work, but these four cuts remain explicitly labeled conditional here.

The scripts Nprime.py and Nprime-strong.py sieve every positive prime p≡1 mod4, p≤10^6, nonsplit in K, with residue-symbol witnesses; the first implements the weaker split-only condition as a cross-check and the second the stronger noninert condition from Arai's proof. The code uses exact integer modular powers and Eratosthenes sieve. refined.py incorporates the exponent congruences and verifies the elementary tail cutoff for the six unconditional rows. The surviving conditional strong-legendre candidates are only [5] for −20, [5] for −23, [13] for −31, [5] for −47, all already in the computed other-case cuts. In all six unconditional rows likewise the last-case survivors add no unexpected large primes. The logs contain no upstream raw Hecke data.

## 4. Consequences and limitations

For a prescribed Bianchi rational compatible system over one of these fields, if a separate source-side Schur obstruction identifies a division quaternion algebra with a ramified prime outside the applicable cut, a full-QM realization is impossible. This is an actual global necessary criterion, not a search timeout. Conversely a surviving D, even a small one, need not have any full marked K-point. Arai's theorem gives no such sufficiency. The next effective step could enumerate K-points of each surviving higher-genus marked curve using the conditional effective-Mordell/Vojta machinery described in v319, or classical local/Chabauty methods wherever feasible. We have not enumerated them here.

No claim to originality of Arai's theorem, the Chebotarev theorem, or the canonical isogeny-character analysis is made. The project-specific arithmetic is the certified finite intersections, the elementary even-number-of-ramified-primes tail cutoff extracted from the stronger Legendre condition, and the explicit ten cuts for immediate use in the inverse problem. No frozen catalogue labels added.
