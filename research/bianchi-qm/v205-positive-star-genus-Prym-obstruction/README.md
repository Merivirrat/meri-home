# v205 — Positive-star-genus Prym obstruction to quadratic descent

## Scope and result

For a squarefree indefinite quaternion discriminant D and its level-one Shimura curve X, let W be the kernel of a nontrivial Atkin–Lehner sign character, Y=X/W, i the remaining involution and Z=Y/<i> the full star quotient. The following tests exclude non-CM quadratic points on Y with nonrational star image in **42 explicit cases of positive star genus** (D≤600, the indicated sign [-1,+1] for primes in increasing order).

These are separate from the 81 exclusions among the 85 genus-zero-star cases in v204: 123 distinct discriminants in these two specified lists. This is neither an exhaustive classification of all quaternion discriminants nor a proof of generalized Eichler–Shimura. It does not require rank zero of the full Jacobian of Y or the star Jacobian.

## Prym lemma

Put P=im(1-i) inside J_Y. For a genuine quadratic point Q with conjugate Q', write E=Q+Q'. The class delta=[E-iE] lies in P(Q): subtract the pullback of a geometric degree-one point of Z from E to obtain a degree-zero class. Suppose P(Q) is finite of order dividing N. If E=iE, either i interchanges Q and Q' (star image rational) or fixes both (their Shimura lifts are Atkin–Lehner fixed, hence CM). Otherwise E and iE have disjoint support, because each is a Galois orbit. Let n be the order of delta. There is a rational function f with div(f)=n(E-iE), by rational descent of the one-dimensional space of functions of this divisor. It has degree 2n and i*f=c/f, c in Q*.

1. At the r geometric i-fixed points f is finite nonzero and f²=c. They lie in at most two fibers of size at most 2n, so r≤4n≤4N. Here r=2(g_Y−2g_Z+1) by Riemann–Hurwitz.
2. A Q-gonality bound >2N rules out f. At a good prime q, reduction of a degree≤2N pencil gives a pencil of degree≤2N (extend the invertible sheaf to the smooth proper model; semicontinuity preserves two independent sections, then remove base points). Therefore #Y(F_{q^d})>2N(q^d+1) suffices. The quotient has good reduction also at wild quotient primes away from D in these positive-genus cases, by Liu–Lorenzini, Corollary 4.10.
3. At an i-fixed point, the local parameter changes sign, hence the anti-invariant coordinate (f−sqrt(c))/(f+sqrt(c)) has odd order. Each of the two fibers contains an even number of fixed points, at most 2n, since all other points occur in i-pairs. If c is nonsquare the two fibers are Galois conjugate, so all full Galois orbits in the fixed set have even size and r is divisible by four. An odd orbit or r=2 mod 4 excludes this case. If c is square, each full Galois orbit lies in one rational fiber; in particular any orbit of size >2N excludes this case.

For a fixed divisor m in the nontrivial sign coset, CM fixed points of w_m are grouped by quadratic order. The usual CM orientation/class-group description (González–Rotger, Proposition 5.6, 5.8–5.9) and the Atkin–Lehner action imply that the image for each nonempty order is a full Galois orbit on Y: full Atkin–Lehner orbits can be taken using W because w_m itself fixes these points and is outside W. Distinct order blocks remain disjoint. Count each order by the embedding product h(d) times local factors 1−Kronecker(d_K,p) over p|D/m (with zero for p dividing the conductor); divide by |W|. The scripts confirm the sum is the Riemann–Hurwitz count. The rank-zero and torsion computations use the sign-specific Jacquet–Langlands factor (each Shimura w_p corresponds to minus the classical sign), modular-symbol central L-value nonvanishing on each simple summand, and Kolyvagin–Logachev. The torsion upper bound is computed prime-primary using #P(F_p) at good primes different from that primary prime. Exact finite-field point counts use characteristic polynomials of Frobenius.

## Results

42 tested D, 23 ramification, 5 gonality, 14 fixed-orbit partition.

| D | g(Z) | dim P | r | N | method |
|---:|---:|---:|---:|---:|---|
| 201 | 1 | 3 | 6 | 1 | ramification |
| 235 | 1 | 2 | 4 | 1 | gonality |
| 253 | 3 | 3 | 2 | 1 | gonality |
| 274 | 1 | 3 | 6 | 1 | ramification |
| 309 | 1 | 3 | 6 | 1 | ramification |
| 335 | 1 | 9 | 18 | 3 | ramification |
| 341 | 2 | 8 | 14 | 3 | ramification |
| 346 | 1 | 3 | 6 | 1 | ramification |
| 381 | 1 | 5 | 10 | 1 | ramification |
| 391 | 3 | 9 | 14 | 3 | ramification |
| 394 | 2 | 4 | 6 | 1 | ramification |
| 415 | 2 | 6 | 10 | 1 | ramification |
| 417 | 2 | 4 | 6 | 1 | ramification |
| 453 | 2 | 4 | 6 | 1 | ramification |
| 454 | 2 | 5 | 8 | 1 | ramification |
| 458 | 1 | 7 | 14 | 3 | ramification |
| 469 | 6 | 9 | 8 | 2 | gonality |
| 489 | 4 | 8 | 10 | 1 | ramification |
| 497 | 3 | 8 | 12 | 2 | ramification |
| 502 | 2 | 5 | 8 | 1 | ramification |
| 517 | 6 | 8 | 6 | 1 | ramification |
| 535 | 3 | 9 | 14 | 1 | ramification |
| 538 | 2 | 4 | 6 | 1 | ramification |
| 553 | 7 | 8 | 4 | 2 | gonality |
| 565 | 6 | 9 | 8 | 2 | gonality |
| 566 | 2 | 9 | 16 | 3 | ramification |
| 586 | 2 | 6 | 10 | 1 | ramification |
| 597 | 3 | 5 | 6 | 1 | ramification |
| 214 | 1 | 2 | 4 | 1 | partition |
| 262 | 1 | 2 | 4 | 1 | partition |
| 278 | 1 | 4 | 8 | 3 | partition |
| 298 | 1 | 2 | 4 | 1 | partition |
| 321 | 2 | 7 | 12 | 4 | partition |
| 326 | 1 | 6 | 12 | 3 | partition |
| 334 | 2 | 5 | 8 | 2 | partition |
| 358 | 2 | 3 | 4 | 1 | partition |
| 362 | 1 | 5 | 10 | 3 | partition |
| 386 | 2 | 6 | 10 | 3 | partition |
| 482 | 2 | 6 | 10 | 3 | partition |
| 515 | 4 | 9 | 12 | 3 | partition |
| 526 | 4 | 7 | 8 | 2 | partition |
| 554 | 3 | 8 | 12 | 3 | partition |

The five gonality witnesses (D,q^d,#Y) are (235,4,11),(253,4,11),(469,4,22),(553,9,58),(565,4,24). The two scripts and logs are separate exact PARI/GP replays of the first 28 and the 14 orbit-partition instances. No claim of global first priority is made. The theoretical contribution here is the anti-Prym-only test and its concrete positive-star-genus application, not a new general theorem of Shimura reciprocity.

Selected primary references:
- Padurariu–Saia, [Shimura curves and their Atkin–Lehner quotients, Theorem 2.4 (Jacquet–Langlands signs)](https://arxiv.org/pdf/2509.25368#page=6).
- González–Rotger, [Non-elliptic Shimura curves of genus one, §5](https://arxiv.org/pdf/math/0612732#page=15).
- Liu–Lorenzini, [Models of curves and finite covers, Cor. 4.10](https://dinolorenzini.franklinresearch.uga.edu/sites/default/files/inline-files/papers/LorenziniLiuCompositio.pdf#page=23).
