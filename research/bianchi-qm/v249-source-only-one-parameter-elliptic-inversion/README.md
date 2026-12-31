# v249 — One-parameter source-only inverse from a residual cubic

## Result

For the previously strictly realized D31 Bianchi label 5050.10-c we independently reconstructed an elliptic model from **only the residual cubic and Hecke data**, not from its previous curve equation, using a one-parameter family instead of the unsuccessful doubled-genus-two search. The actual constructed object is the *other* degree-three isogeny vertex in its known K-isogeny class. The source-inverse search gave a unique parameter in the tested box, a unique quadratic twist, the exact conductor and all 100 local coefficients. An explicit K-defined degree-three Vélu map to the previous globally certified model proves the global equality. This is a concrete algorithmic reconstruction of a known system, not a new catalogue label or a general occurrence theorem.

## 1. The inverse family

Fix a cubic residual field T/K of an irreducible S3 mod-2 target, and fix a generator α with monic polynomial f over K; let α_i be its conjugate roots. Every elliptic curve with this two-division field and cubic root embedding is, up to quadratic twist and K-affine change of x, represented in the family

    E_t : y² = F_t(x) = Norm_(T/K)(x−(α−t)²),    t ∈ K,

plus the point t=∞ corresponding to y²=f(x). To prove this, each other cubic generator β is uniquely b₀+b₁α+b₂α². If b₂≠0 complete the square to write β=b₂((α−t)²+c) with t=−b₁/(2b₂), then apply an affine change of x; the leading coefficient scaling only contributes a quadratic twist. If b₂=0, primitivity gives b₁≠0, and an affine change gives f directly. Thus the family is exhaustive for the indicated residual field up to twist (it is a coordinate description of the familiar twisted level-two modular parameter space, not asserted to be new moduli theory).

Its exact discriminant identity is

    disc(F_t)=disc(f) f(Tr(α)−2t)².

This follows by factoring each difference (α_i−t)²−(α_j−t)². It also gives all singular finite parameters. For an odd good residue prime where f has distinct roots, an integral t with a collision introduces one double root and a distinct third (distinct roots of f, and p≠2), so the associated elliptic j has negative valuation; no twist can repair this. For nonintegral t the affine normalized roots ((α−t)²−t²)/(−2t)=α−α²/(2t) reduce to the original f, so t=∞ is the correct projective reduction. We skip a nonreduced numerator-and-denominator residue conservatively rather than use it to reject.

Since twisting changes local traces by a sign at the common good primes, the squared target traces are the direct inverse sieve. The earlier v247 reflection family f(X)f(2t−X) has these E_t as the first elliptic quotients (up to scalar twist); v248 showed it cannot contain the *doubled* occurrence for this D31 target, which does not obstruct constructing a single elliptic quotient.

## 2. Source-only computation

Let a²−a+8=0. The residual cubic for this target was reconstructed from its finite Galois data in v219 and audited in v247:

    f(Z)=Z³−Z²+(2a−1)Z+a+3.

The source is pinned JohnCremona/bianchi-data commit 73d00de01edf963b8ed144f0ac8a9f9460155a96, file newforms.31.1-5120 (blob e8184ca38685d359c49a0d0cbdd11a3147bdd66e). The selected source coefficients/source ordering are in source.gp and primes.txt. No previously computed elliptic model is used in the inverse phase.

* one-param.py computes a complete allowed projective residue parameter list at each of 32 selected absolute degree-one primes, by exact finite-field counts on the monic cubic. A separate GP algorithm (audit-allowed.gp) recomputes *every* residue including infinity using resultants and ellap and verifies all 32 lists exactly.
* invert.cpp performs a CRT-sieved rational search for t=(u+va)/w, |u|,|v|≤256, 1≤w≤256, gcd(u,v,w)=1. Of 56,016,561 such primitive triples, 805,126 are left after the first four (two rational primes) residue conditions at 7 and 19. There are only 163 after the first prime above 59, two after both primes above 67, and one after the first prime above 71. It passes every remaining source constraint:

      t=(-39+5a)/28.

  This is uniqueness inside the indicated box, not a global uniqueness theorem. The parameter at infinity fails one good prime. We never discard an ambiguous local reduction where numerator and denominator both vanish.
* reconstruct.gp computes the norm polynomial exactly and shifts to short Weierstrass form. The untwisted conductor is [1979600,1579955;0,5]. Its bad support is contained in rational primes 2,5,7,101. Search all quadratic twists supported above {2,5,7,31,101}, which contains the candidate and target bad support and residue characteristic 2. At other primes a ramified quadratic twist of good reduction cannot stay good. The certified class number of K is 3, and the S-squareclass group has dimension 10. Its basis support and valuation independence are exact (one also checks −1 is nonsquare). All 1,024 classes are tested by signed source traces outside the selected bad-support set. These reduce to one by p=71, namely d=−a−11. Its conductor is exactly target HNF [1010,315;0,5].

The resulting curve is

    E_new : y²=x³ + (6244a+6692/3)x
                    − (1363327/12 a + 88607233/108).

This is an actual explicit rational-number-field equation constructed from the source. The smooth reflection genus-two curve

    Y² = −d f(X) f(2t−X)

has degree-two elliptic quotient y²=d F_t(U) with U=(X−t)², and its short model is E_new after the standard quadratic twist coordinate change. Thus it is a constructive single-quotient witness, **not** a doubled witness (consistent with v248's all-parameter local obstruction).

## 3. Independent exact validation after construction

The final independent check first compares all 100 local traces in the pinned source row, including local bad-place factors. Only after this source-driven inverse does it access the previously verified strict model from v219. The unique rational 3-subgroup of E_new has kernel x-coordinate r=−31a+217/3, a root of the exact 3-division polynomial 3x⁴+6Ax²+12Bx−A², with y² at r nonzero. Vélu gives

    A' = A−10(3r²+A),
    B' = B−14(5r³+3Ar+2B),
    x' = −x−4r+2(g(x)+g(r))/(x−r)²,
    y' = y (d x'/dx),

where g=x³+Ax+B. The driver verifies the polynomial identity g(x)(dx'/dx)²=x'³+A'x'+B' exactly in K(x); the map has degree 3. A further K-coordinate scaling by u=(6−3a)/5 gives the previous strict model (A'u⁴,B'u⁶)=(81648a−2083104,−70462224a+1134930960). Thus the constructed model is globally certified by an **explicit isogeny**, not only by finite trace agreement. Its distinct j makes it the other vertex of the precisely two-vertex K-isogeny class established in v230.

## 4. Reproduce

    python one-param.py
    gp -fq audit-allowed.gp
    g++ -O3 -std=c++17 invert.cpp -o invert
    ./invert 256 256
    gp -fq reconstruct.gp

For the 100-local-trace validation, obtain the pinned upstream newforms.31.1-5120 file (not redistributed here) and run

    python make-source-all.py /path/to/newforms.31.1-5120
    cat reconstruct.gp verify-tail.gp | gp -fq

The bundled prime-order.txt is the positional prime-ideal metadata, not the upstream full coefficient row. All derived comparison logs are included. The independent root computation passed the full local list, the S-unit support/rank check and the exact isogeny identity.

## Status and next approach

This one-parameter inverse is complete at the moduli level for an elliptic realization with the fixed cubic residual field, but the height box for its parameter is not a general proven bound; nor does this solve full-QM occurrence. The transferability of the method should be tested on many pinned residual fields. It is far more targeted than the six-parameter genus-two search in v248: any rational root generator already lies in the quadratic-polynomial-in-α parameterization. No global novelty claim: the underlying twisted X(2) parameterization and Vélu are classical. The completed work is the particular source-only inverse sieve, explicit recovery, and globally certified control.
