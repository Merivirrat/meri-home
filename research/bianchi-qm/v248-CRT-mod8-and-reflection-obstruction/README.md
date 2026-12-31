# v248 — A mod-8 interpolation trap and a whole-family geometric obstruction

Keep the D31 residual cubic and target Hecke trace data of v247, selected from the pinned upstream snapshot (see source.gp, primes.txt). All results below concern the specified residual-field constructions and the independently identified target D31 5050.10-c, not the general Eichler–Shimura conjecture.

## 1. Flexible finite congruences are insufficient, even for an entire geometric family

The reflection family C_t:y²=c f(x)f(t−x) from v247 passes the exact doubled mod-4 Frobenius coefficient condition at all good degree-one places. Further, the CRT procedure constructs one explicit K-integral parameter

    t = 352428068568973281986913694159
          + 314555069389461057915003356797 a,   a²−a+8=0,

whose 32 selected good degree-one reductions all match the literal doubled Frobenius polynomial modulo 8. This is independently replayed in crt-verify.gp. Each local residue t is checked for smooth reduction, and the simultaneous parameter is obtained by exact ideal CRT (no reference to the old elliptic equation). All 32 primes also permit flexible six-pattern mod16 matches; the same source includes a strict mod16 obstruction at the p=19 root a≡6. All 17 smooth finite t residues there and both singular cells are explicitly checked.

The much stronger result in local-19-proof.md shows that **no smooth member of this entire reflection family for the D31 target, including ANY scalar twist and finite parameter over K, can even be geometrically isogenous to the target elliptic square**. At p=19 and a≡6 the target is ordinary with geometric elliptic endomorphism field Q(√−15). In the 17 smooth parameter reductions, neither of the two elliptic quotients jointly has the required pair of absolute traces 4 and 4. In one of the two singular residues the first or second elliptic quotient has nonintegral j, hence cannot have potentially good reduction. For a nonintegral parameter both quotient reductions after a possible finite twist are copies of y²=f(x), whose trace is 8 and geometric endomorphism field Q(√−3). This proves the obstruction for all local parameters, not a finite coefficient or height scan. Ordinary geometric endomorphism fields are invariant under geometric isogeny. None of this forbids realizing a **single** target elliptic quotient; this distinction is important.

Root replay of local-19.gp matches byte-for-byte and yields exactly the 17 smooth trace pairs, 2 singular residues and 1 strict mod8 residue, no strict mod16 smooth residue. Root also replayed and verified all 32 local matched coefficients in the CRT output.

## 2. Larger source-only regular branch family

Let α be the root of f=X³−X²+(2a−1)X+a+3 in the residual cubic field. The squareclass d₀=37+7a agrees with disc(f), so take γ=u+√d₀ v, where

    u=α+u₂ α²,
    v=v₀+v₁ α+v₂ α²,       u₂,v_i∈K.

The sextic is Norm((X−u)²−d₀ v²). It is a polynomial equation constructed entirely from the residual field, with no original elliptic equation. We scanned u₂=c+da with |c|,|d|≤2 (25 choices), and v_i=m_i+n_i a with all six integer coefficients in [−4,4], excluding v=0 and retaining one of ±v (265,720 choices per u₂): **6,643,000 parameter choices**. We do not assert these are distinct curves or all primitive residual generators; generic ones are regular branch models. For each local nonsingular reduction the finite-field Hasse–Witt determinant and exact b₁=trace on H¹ are compared against all six orthogonal Artin trace/determinant patterns from v246. These include every possible common scalar quadratic twist. Singular reductions are conservatively skipped, never used to reject; this ensures a valid good-reduction mismatch is required for exclusion.

All 6,643,000 choices are excluded by the selected places with p≤47. See scan-all.log. A finite collection is not a universal exclusion of all regular branch parameters. Root's C++ norm computation uses the determinant of the 3×3 multiplication matrix X²I−2X U+U²−d₀ V² in the residual cubic algebra. It computes exact b₁ by character summation and the two-by-two Hasse–Witt matrix by polynomial powering. Independent GP resultant and complete hyperelliptic Euler-polynomial tests reproduce 240 constant-midpoint and 360 varying-midpoint local classifications (including singular detection). Data for these audits regenerate deterministically from the supplied code.

Replay in directory:
    g++ -O3 -std=c++17 vary.cpp -o vary
    for u in -2 -1 0 1 2; do for w in -2 -1 0 1 2; do ./vary 4 "$u" "$w"; done; done
    g++ -O3 -std=c++17 audit.cpp -o audit; ./audit > audit-data.gp; gp -fq audit.gp
    g++ -O3 -std=c++17 audit-vary.cpp -o audit-vary; ./audit-vary > audit-vary-data.gp; gp -fq audit-vary.gp
    gp -fq local-19.gp
    gp -fq crt-verify.gp

The two result types serve different purposes: the pilot gives exact negative finite tests over a new parameter grid; the p=19 theorem gives a rigorous whole-family geometric nonoccurrence for the reflection doubled construction even though finite congruences can be forced by CRT. We should now look at a single quotient or the full non-reflection moduli rather than merely increase the same boxes. No global priority claim.
