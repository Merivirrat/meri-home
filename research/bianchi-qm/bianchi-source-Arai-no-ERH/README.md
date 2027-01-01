# Removing the ERH-dependent tail of the 12,936-row source-only QM exclusion

**Result.** All 12,936 previously pinned genuine rational weight-two Bianchi rows over ten imaginary quadratic fields now have **unconditional exclusion of the full division-quaternionic-multiplication branch**. The last 474 rows of v440, previously requiring an ERH-based bound on Arai's exceptional set, are addressed by a source-dependent finite divisibility test that does not require ERH. This is neither a proof of generalized Eichler–Shimura nor an unconditional elliptic realization of those forms. It proves that *if* a form among these rows has the conjectured elliptic-or-full-division-QM realization, the latter option is impossible.

## 1. Replace the universal exceptional-prime bound by the source's Hecke coefficients

Use the setting of Arai [*Points on Shimura curves rational over imaginary quadratic fields in the non-split case*, arXiv:1411.1162, §6](https://arxiv.org/pdf/1411.1162). These are the full-K-defined QM surfaces, not the case where only potential QM is present. Enlarge a quaternion order to a maximal one by a K-isogeny as in the prior v323 argument. The algebra splits over K (its action on the two-dimensional K-tangent space gives the embedding), and hence any ramified rational prime p of the quaternion algebra is nonsplit in K. Retain all the small and field-ramified candidates as in v323. For an inert p>7, Arai Proposition 6.1 classifies the local canonical character exponent b. The cases b=12,12p and b=4(p+2),4(2p+1) have finite unconditional candidate cuts from Propositions 6.2 and 6.3, computed and independently rechecked in the previous package.

The remaining case is b=6(p+1), with p=1 mod 4. Arai Lemma 6.5(1), independently of the additional hypothesis in part (2), proves that

    ψ = ρ^(12) χ_p^(-6) : G_K → F_(p²)^*

is everywhere unramified. Here ρ is the canonical isogeny character at the ramified quaternion prime p and χ_p is mod-p cyclotomic. Since K is imaginary, this finite character factors through the ordinary ideal class group. If h is its exponent (the class number is a safe choice), then ψ^h=1. Thus for every good place v not above p, with q=Nv,

    ρ(Frob_v)^(12h) = q^(6h)        in F_(p²).

The two reduced Frobenius eigenvalues are ρ(Frob_v) and its p-power conjugate modulo p, by Arai §3 Equation (3.1); this remains true after taking powers. In a realization of the given source π, the reduced integer characteristic polynomial is T²−a_v(π)T+q, since the four-dimensional Euler polynomial is its square. Therefore, with the exact trace recurrence R_0=2, R_1=t, R_m=t R_(m-1)−q R_(m-2),

    p | R_(12h)(a_v,q) − 2 q^(6h).          (*)

Notice we use only Lemma 6.5(1), NOT its second assertion, the bound on the exceptional set, or ERH. The norm q is invertible modulo p. We deliberately choose good split rational primes q, so p cannot equal q by the quaternion splitting condition. If Arai's other finite cases and small/ramified cases produce a source-independent finite superset B_K, all remaining possible ramified p are in

    B_K ∪ {p>7 : p=1 mod4, (d_K/p)=−1, p divides g_π},

where g_π is the gcd of the integers in (*) for the chosen good split places. If g_π≠0, this is an effective finite set, **unconditionally**, for this source. If g_π=0 we do not infer this conclusion from the chosen set. In particular a single good ordinary degree-one place with nonzero trace has nonzero difference because its two Frobenius roots have different residue-adic valuations, so their (12h)-th powers cannot both equal q^(6h). This is a practical way to avoid bounding the field-only exceptional set when Hecke data are available.

Finally remove a candidate r from this finite set when another good place v away from r gives a nonzero square a_v²−4Nv in Q_r. As in the earlier source-Arai package, the r-adic reduced Frobenius lies in the opposite of the ramified division quaternion algebra, where a split characteristic polynomial with distinct roots would give zero divisors. If at most one possible ramified rational prime survives, no indefinite division quaternion algebra is possible: its nonempty ramification set has positive even cardinality.

Thus the proof uses Arai's classical character theorem directly, in a source-specific way, not an unproved analytic estimate. No global priority claim is made for the classical isogeny-character or local-square criterion.

## 2. Closing all 474 outstanding rows

The previous actual-level and unconditional Arai cuts excluded 12,462 rows. The only remaining ones were over D_K=-20,-23,-31,-47. In each of these fields the class number is certified (2,3,3,5 respectively), and independently rechecking Arai's finite-case cuts gives the following unconditional supersets (small/ramified included):

- -20: 2,5,11,13,17,19,31,71
- -23: 5,7,11,23
- -31: 3,11,13,23,31
- -47: 5,11,23,47

For safety the actual computations retain the slightly larger prior lists including 17 for -23/-31; retaining unnecessary primes only weakens exclusion. For each of the 474 unresolved rows we compute g_π using every supplied good split-prime coefficient in the pinned 100-term source. The maximum gcd in a field is as follows:

| d_K | previously ERH-dependent | max g_π | extra possible inert p>7, p=1 mod4 outside finite list | unconditionally excluded |
|---:|---:|---:|---:|---:|
| −20 | 12 | 17280 | none | 12 |
| −23 | 238 | 147744 | none | 238 |
| −31 | 174 | 23328 | none | 174 |
| −47 | 50 | 864 | none | 50 |
| total | 474 | | none | 474 |

Every gcd is nonzero. Their complete distributions and exact result digests are in `sieve.log`. Each prime factor is certified, and the local-square tests leave strictly fewer than two candidate ramified primes for every label. Combined with the prior unconditional 12,462 rows, the entire pinned 12,936-row catalogue scope is now unconditionally excluded from full division-QM realization. The old field-only Arai cut over these four fields still had an ERH qualification; we do NOT assert a new unconditional uniform bound independent of the source.

## 3. Independent verification and provenance

The primary Python script reads the exact ten pinned-source metadata and Git blob-verified four files, uses exact integer Lucas recurrences and modular-power square tests, computes actual level factors from the preceding generator arithmetic, then forms the source-dependent candidate sets.

The independent GP audit starts again from the pinned input, checks class numbers with bnfcertify and exact norm-labelled HNF of the level, then obtains the ordering of prime norms from prime ideal decomposition (the relative order of equal norms is immaterial here). It computes trace powers via direct quadratic-algebra exponentiation, rather than the Lucas recurrence: if `u=α+βX` represents `X^m mod (X²−tX+q)`, its trace is `2α+tβ`. The square check uses exact finite-field square testing. The 474 gcd distributions, maxima, empty extra-prime sets, and all local-square exclusions agree. The earlier field-only finite A1/A2 intersections were independently replayed byte-identically (prior-audit.log). Inputs are not republished.

Run from the research directory with the original pinned `bianchi-source-Arai/private` files:
    python bianchi-source-Arai-no-ERH/sieve.py
    python bianchi-source-Arai-no-ERH/generate-gp.py
    gp -q -f bianchi-source-Arai-no-ERH/audit.gp

No reliance on the recently claimed AI proof of ERH, any conditional Chebotarev bound, or numerical approximate L-values is involved.
