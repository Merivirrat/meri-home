# v210 — All twelve genuine level-(32) D=59 rational forms realized; a shorter S3 trace criterion

## Result

This adds eight labels to the four already globally proved in v209. Together they exhaust the **twelve genuine non-CM rational weight-two labels at level (32)** in the pinned 13-row file (the remaining row g is flagged base-change/CM and is not part of the claim). We do not claim completeness in every level of D=59, or first-ever discovery outside the checked public sources. All twelve are beyond the project's previous frozen 180 scope and outside the pinned elliptic catalogue.

Let K=Q(a), a²−a+15=0. The models y²=x³+A x+B are:

| suffix | A | B | j |
|---|---|---|---|
| m | −27a−162 | 216a+648 | −4416+7168a |
| a | −27a−162 | −216a−648 | −4416+7168a |
| j | 27a−189 | 864−216a | 2752−7168a |
| d | 27a−189 | −864+216a | 2752−7168a |
| l | −297a−270 | −1728a+17118 | 680+168a |
| c | −297a−270 | 1728a−17118 | 680+168a |
| k | 297a−567 | 1728a+15390 | 848−168a |
| b | 297a−567 | −1728a−15390 | 848−168a |

Together with labels e,f,h,i from v209 these comprise three four-label conjugation/quadratic-twist orbits. All eight conductors are (32), norm 1024; all 99 good-prime traces and the one bad entry in the source agree exactly. Local factor at (2) is trivial (additive elliptic reduction, conductor five and trivial-central-character Bianchi representation). The global proofs below establish the compatible-system equality, not merely finite trace agreement.

## 1. Four additional C3-residual labels a,d,j,m

The HCF residual-line proof of v209 works without change: their traces at all primes over 3 and 5 are odd; excluding the three possible quadratic sign fields leaves C3, and ray class C9 modulo 2 gives its unique cubic field. The independent noncubic set over HCF in v209 has rank 41/41, usable for every one of these four exact trace comparisons. These curves are non-CM since the two ordinary norm-five primes have traces of absolute values 1 and 3, giving different Frobenius fields −19 and −11, and not conjugate-isogenous for the same absolute-trace disparity. Clifford descent exactly as in v209 completes the equality.

How they were found: on the certified HCF line field broaden the balance-centered S-unit box to deviations ±20; include the nonintegral valuation patterns with k≤30. For X0(2), **the relative trace h=−48 and norm h=−4096 are forced** by the cubic (h+16)^3−jh. The three relative automorphisms give an especially fast trace sieve. Relative norms of the three S-prime generators are 2,2,2, the two units 1,1, and torsion −1, so choose the torsion sign by the norm instead of searching both. In 181 possible valuation patterns this gives 304,261 exponent vectors, reduced by mod3→28,750, mod5→1,616, mod7→229, mod11→49; exact membership yields twelve primitive j values up to duplicates. The new pair j=−4416+7168a and its conjugate agrees with the target absolute traces (96 eligible primes). Twisting by a principal generator of the cube of the product of the unwanted conductor primes gives the exact compact models above. This is an explicitly bounded targeted search, not a claim that the chosen radius covers every admissible unit.

## 2. Four S3-residual labels b,c,k,l: determine the cubic line field from Hecke alone

Their parity is even at 3 and 5 and odd at both primes above 7. A C3-only residual field is excluded by the unique HCF candidate's parity at 3. A possible S3 sign quadratic field must be K(sqrt(d)) for d=−1,2,−2 as in v209. At 7 (split in K), −1 and −2 are nonsquares, while 2 is square. Therefore M=K(sqrt2). The cyclic cubic layer over M has conductor dividing the product of primes above 2. Its certified class group is [3,3], and the corresponding ray class group is [9,3]. Enumerate the four index-three subgroups and predict both conjugate Frobenius traces (report an inconsistency as well as a mismatch when the two choices over a K prime disagree). The stored 100 entries select exactly subgroup H=[3,2;0,1] in the GP basis of S3-ray.gp. The mismatch counts for the four candidates are 38,0,38,20. This uses Hecke parity alone, no elliptic model.

The full residual field N has absolute polynomial
 x^12−14x^10+95x^8−382x^6+949x^4−908x²+900.
Its degree-six subfields containing K have common reduced polynomial
 P=x^6+x^4−4x³+15x²−2x+4,
a nonnormal cubic line field L/K, as computed by GP class-field/subfield routines. Once an actual elliptic curve is found, its residual traces force exactly the same S3 representation (both full residual S3, hence two faithful embeddings identified by conjugation).

L has certified class number three and two primes over 2 with (e,f)=(1,2),(2,2). Use the norm condition |Norm_Q h|=2^24, integral valuations summing to 12, or nonintegral patterns (12+k,−k), k≤40. The bounded radius20 balanced search gives 178,186 vectors. Pure mod-prime j-membership gives 23,639 at p5, 1,128 at p7, 39 at p11; eleven primitive j values survive exact calculations. Only j=680+168a and its conjugate match 94 eligible absolute traces of the target S3 cluster. Standard twisting and conductor screening recover the four compact integral models listed above. Source traces and conductor were independently recounted; all 100 entries match for all four labels, but only the 99 good entries are used for global tests.

Non-CM follows from ordinary primes of norms 3 and 7, traces ±2 and ±3 respectively, with Frobenius fields Q(sqrt(−2)) and Q(sqrt(−19)). Genuineness: the two primes of norm5 have absolute traces 0 and 4, incompatible with geometric conjugate isogeny for a non-CM curve. (The ordinary/supersingular distinction gives another witness.)

### 2a. Classical global proof over the cubic line field

Over L=N^(C2) the residual traces are even because the residual image lies in the line stabilizer, of order2. The class group of L has odd order3; the 2 S-prime generators, 2 ordinary units and −1 furnish the full squareclass rank5 unramified outside2. 168 lifted Frobenius rows above the good stored K primes yield exact noncubic rank 25/25 for monomials of degree1,2,3. Trace on Frobenius powers follows from common trace a_v and determinant q_v using t1=a_v, t2=a_v²−2q_v, t3=a_v³−3q_v a_v. Livné gives equality of restrictions over L. Over the normal closure N the common restriction is absolutely irreducible by non-CM of the curve; Clifford comparison over K gives a character of S3, trivial or sign. A nontrivial sign remains nontrivial on the order-two stabilizer G_L/G_N, which is impossible because restrictions over L are already identical and their restriction to N is absolutely irreducible (Schur). Thus the four global representations agree. This proof is independent of the refined comparison below.

## 3. A small S3 comparison criterion from spanning only nonidentity residual Frobenii

Here is a direct Faltings–Serre variant, separately proved and reviewed. It avoids computing the full noncubic set over the splitting field. Let O be the ring of integers of a finite 2-adic coefficient field, π its uniformizer, k its residue field. Suppose two continuous rank-two representations ρ1,ρ2 with equal determinant and common absolutely irreducible residual representation r with image GL₂(F₂)=S3 (inside GL₂(k)) are unramified outside S. Let N be the residual splitting field. Suppose a set T of good K primes satisfies:
- exact traces agree at all v in T;
- the Frobenius vectors of primes of N over those v in T whose residual element has order 2 or 3 span Gal(N_(S_N,2)/N), the maximal elementary abelian two-extension unramified outside S_N.
Then the representations are isomorphic.

**Proof.** Start after residual conjugacy. Assume ρ1≡ρ2 mod π^n, n≥1. Let θ(g)=(ρ1(g)ρ2(g)^(−1)−I)/π^n mod π. Determinant equality gives θ(g) traceless; θ is an adjoint cocycle. Put d(g)=θ(g)r(g), the first difference (mod π). Exact trace agreement at g=Frob_v gives tr(θ(g)r(g))=0. Let m be the order of r(g). The cocycle norm θ(g^m)=(1+Ad(r(g))+…+Ad(r(g))^(m−1))θ(g).

- m=2: in a basis r(g)=[[1,1],[0,1]], write θ(g)=[[a,b],[c,a]]. The norm operator gives c*r(g) and tr(θ(g)r(g))=c. Hence θ(g²)=0 at the probe.
- m=3: the norm lies in the centralizer of r(g) inside sl₂(k), which consists of scalars because tr r(g)=1 and tr I=0 in char2. Moreover tr(θ(g³)r(g))=3 tr(θ(g)r(g))=tr(θ(g)r(g)). Hence θ(g³)=0 at the probe.

On G_N the cocycle is an additive homomorphism, equivariant under conjugation, so it factors through the maximal elementary abelian two-extension. The lifted Frobenii are conjugates of g^m; their norms therefore vanish. The spanning hypothesis forces θ|G_N=0. For every g, θ(g^m)=0, and the same norm identities force tr d(g)=0 for m=2,3; for m=1 this is tracelessness. Thus tr d≡0 globally.

For clarity, this suffices to improve the entire congruence without a separate pseudocharacter theorem. The product identity holds: d(gh)=d(g)r(h)+r(g)d(h). Any relation Σ c_i r(g_i)=0 implies Σ c_i d(g_i)=0, because its trace paired with every r(h) vanishes by applying the product identity and tr d≡0. By absolute irreducibility/Burnside the r(h) span M₂(k), whose trace pairing is nondegenerate. Thus d extends to a k-linear derivation of M₂(k), which is inner. Correct the conjugating matrix by I+π^n X for a lift of the implementing matrix X (with sign chosen to cancel d). Induct to arbitrarily high congruence; the infinite product converges in GL₂(O), giving conjugacy. QED.

In our D59 S3 example the full splitting field N has certified odd class number three and three dyadic primes. Its unramified quadratic space has rank 3+5+1=9. Applying the full noncubic Livné test over N using all 291 available lifted Frobenii gives rank 95, **not** 129/129. But the new criterion's linear span is rank8 from residue order2, rank3 from order3, and **rank9/9 combined**, with basis already taken from primes over rational primes 3,5,7. Thus the handful of exact signed trace coefficients there independently suffices *after* the residual field comparison. See livne-S3.gp, rank-nontrivial.py and rank-nontrivial.log. This is an adaptation of the known Faltings–Serre cocycle method, not an independently verified worldwide novelty claim. It is a useful reduction of the linear algebra required in this specific setting and might be applied systematically in other S3 examples. The classical cubic-line Livné check provides a separate complete proof even without this refinement.

## Sources, scope and reproduction

Same pinned Hecke and elliptic catalogue as v209, with absent D=59 norm1024 labels verified there. [Dieulefait–Guerberoff–Pacetti, Faltings–Serre modularity of elliptic curves over imaginary quadratic fields](https://arxiv.org/abs/0804.2302) §4 for classical comparison; [Alpöge, Faltings' lemma](https://arxiv.org/pdf/2109.07917#page=5) for the general finite method. Preliminary priority search found the standard few-prime Faltings–Serre method, not an exhaustive review of the exact order-power spanning formulation here. Do not claim priority.

The attached GP and Python scripts reproduce the bounded inverse, signed traces, cubic-line field and both global comparison ranks. The C3 rank reuses the already public v209 proof. `python verify-eight.py` checks all eight source traces and ray subgroup parity predictions. Independent arithmetic and theory review used native 6.2 and root, not external peer review. No generalized Eichler–Shimura theorem is proved. 
